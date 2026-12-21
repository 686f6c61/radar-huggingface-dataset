# loom-draft/Qwen-Qwen3-4B-loom

## Resumen

Qwen-Qwen3-4B-loom es un paquete de despliegue para AMD Loom del checkpoint GGUF Qwen/Qwen3-4B-GGUF (cuantizacion Q4_K_M) de Qwen, publicado por el usuario loom-draft. No es un modelo entrenado desde cero ni un fine-tune con cambios de pesos: es un artefacto que contiene programas `.loom` y una tarjeta `model.json` generados por la herramienta loom-port a partir del GGUF original sin modificar, orientados a ejecutar el modelo sobre GPUs AMD (en concreto Strix Halo) mediante el runtime hrx-loom.

Su relevancia es de infraestructura mas que de modelado: demuestra una via alternativa a llama.cpp para servir modelos GGUF en hardware AMD con backend ROCm, con una API compatible con OpenAI (`/v1/chat/completions`). El paquete esta marcado por el propio autor como runtime en borrador: requiere compilar `loom-serve` desde un commit concreto de loom-port y no funciona todavia con la version publicada de hrx-loom 0.3.0 ni con Lemonade.

Al tratarse de un envoltorio de despliegue, las caracteristicas del modelo subyacente (Qwen3-4B) son las del checkpoint original, mientras que las cifras propias del paquete se limitan a rendimiento, contexto configurado y estado de las puertas de correctitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (corresponde al modelo base Qwen3-4B) |
| Parametros totales | no disponible en la informacion proporcionada (el identificador indica 4B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-4B-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | Qwen/Qwen3-4B-GGUF |
| Herramienta generadora | loom-port (commit 85a695125d), sin LLM en el bucle |
| Runtime | hrx-loom (hrx-system cffb8e5e85) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura nueva: reproduce el checkpoint Qwen3-4B en cuantizacion Q4_K_M y lo traduce a programas `.loom` mediante loom-port, un generador que no emplea un LLM en el proceso. El autor no documenta detalles de arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base paso por RLHF o DPO; toda esa informacion corresponde a la model card de Qwen/Qwen3-4B-GGUF, que no forma parte de la informacion proporcionada.

La innovacion tecnica del artefacto es el propio formato de ejecucion: kernels generados para el runtime hrx-loom sobre AMD ROCm, con opciones de servidor como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete se publica como borrador y exige compilar `loom-serve` desde el commit indicado de loom-port.

## Capacidades

- Generacion de texto y conversacion mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida configurado en el preset.
- Servido en local sobre GPUs AMD mediante hrx-loom y `loom-serve`.
- Integracion con Lemonade documentada (`lemonade pull loom-draft/Qwen-Qwen3-4B-loom`), aunque el autor advierte de que la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Tool calling: no determinado en la tarjeta del paquete.
- Razonamiento / modo thinking: no determinado en la tarjeta del paquete.
- Sampling: no determinado en la tarjeta del paquete.
- Decodificacion especulativa: no aplica (no hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen y audio: no aplica.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Evaluacion de alternativas de runtime en AMD: el paquete sirve para comparar hrx-loom frente a llama.cpp ROCm con el mismo GGUF, el mismo runner y los mismos prompts, tal como hace el propio autor en su benchmark. Es util para equipos que quieran medir decode y prefill en Strix Halo antes de adoptar el runtime.
- Servicio local de chat en un equipo con GPU AMD Strix Halo: con `loom-serve` y el preset incluido se expone un endpoint `/v1/chat/completions` en `127.0.0.1:8080`, util para prototipos de asistente personal o herramientas internas que ya hablan el formato OpenAI.
- Pruebas de integracion con Lemonade: el flujo `lemonade pull` permite validar el paquete dentro de una plataforma de servido local, siempre que se use un build de hrx-loom que incluya la revision indicada.
- Procesado de documentos largos en local: el contexto de 40.960 tokens por peticion permite resumir o consultar documentos extensos en una sola pasada, aunque el prefill cae de forma marcada a partir de 8k tokens (451,2 tok/s a 8k frente a 1.585,4 tok/s a 1k).
- Generacion de texto por lotes de una sola peticion: con concurrencia limitada a 1, encaja en flujos secuenciales donde no se necesita paralelismo, como la generacion de borradores o la reescritura de textos uno a uno.
- Banco de pruebas para desarrolladores de kernels: las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) descritas en la tarjeta permiten a quien contribuya al runtime comprobar los kernels generados contra implementaciones de referencia y contra llama.cpp.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime (no del modelo en tareas de calidad) en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, runner y prompts. Valores medianos de 6 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 77,7 | +4 % |
| Decode tok/s, contexto 2k | 69,2 | +4 % |
| Decode tok/s, contexto 32k | 27,7 | -5 % |
| Prefill tok/s, documento 1k | 1.585,4 | -29 % |
| Prefill tok/s, documento 2k | 1.199,6 | -44 % |
| Prefill tok/s, documento 8k | 451,2 | -75 % |
| Prefill tok/s, documento 16k | 233,5 | -84 % |
| Prefill tok/s, documento 32k | 111,6 | -89 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint es Q4_K_M de un modelo de 4B, pero la tarjeta no publica cifras de memoria.
- GPU medidas: AMD Strix Halo (runner DevLab Dispatch X2-LA05-S01-D03) a 85 W de limite de potencia, con backend ROCm.
- Otras GPU recomendadas (A100, H100, RTX 4090): no disponibles; el paquete esta orientado a AMD y al runtime hrx-loom.
- Cabe en GPU de consumo: no confirmado; el unico hardware documentado es Strix Halo, una APU con memoria unificada.
- Opciones de despliegue: `loom-serve` (compilado desde loom-port 85a695125d con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el preset, y Lemonade (documentado, aunque la version publicada de hrx-loom 0.3.0 no puede servir estos programas). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: ver tabla de benchmarks (77,7 tok/s en decode con prompt corto; 1.585,4 tok/s de prefill a 1k; 111,6 tok/s de prefill a 32k).
- Roofline: no calculado segun el autor.

## Comparativa con modelos similares

La comparacion natural es con el propio checkpoint original servido en llama.cpp ROCm, que es la referencia del autor:

| Aspecto | Qwen-Qwen3-4B-loom | Qwen3-4B-GGUF en llama.cpp ROCm |
|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF directo |
| Runtime | hrx-loom / `loom-serve` (borrador) | llama.cpp `b1412` |
| Decode, prompt corto | 77,7 tok/s | ~4 % por debajo segun el margen publicado |
| Prefill, 1k | 1.585,4 tok/s | ~29 % por encima segun el margen publicado |
| Prefill, 32k | 111,6 tok/s | ~89 % por encima segun el margen publicado |
| Contexto por peticion | 40.960 tokens | configurable con `-c` (el benchmark uso 65.536) |
| Licencia | MIT | MIT (heredada del modelo base) |
| Madurez | Borrador, requiere build concreto | Version estable publicada |

No se dispone de datos para comparar con otros modelos de 4B (por ejemplo, variantes de la familia Llama o Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: el autor indica explicitamente que los programas provienen de un commit concreto de loom-port y que la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; hay que compilar `loom-serve` desde ese commit.
- Puertas de correctitud sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta escenarios de alto trafico.
- Prefill mucho mas lento que llama.cpp en documentos largos (hasta un 89 % por debajo a 32k tokens), lo que penaliza cargas con prompts extensos.
- Tool calling, razonamiento y sampling figuran como "not determined": no se debe asumir su funcionamiento en produccion.
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto.
- Hardware validado muy concreto (Strix Halo a 85 W); el rendimiento en otras GPU AMD o en GPU de consumo no esta documentado.
- Sesgos, riesgo de alucinacion y limitaciones de idioma del modelo subyacente: no disponibles en la informacion proporcionada; deben consultarse en la model card de Qwen/Qwen3-4B-GGUF.
- Licencia MIT declarada en el paquete, pero el uso comercial del modelo base depende de los terminos del checkpoint Qwen3-4B original, que no se detallan aqui.
- El repositorio figura con 0,0 GB de tamano y 55 descargas, lo que sugiere un artefacto pequeno (programas y tarjeta) y poca validacion por parte de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-4B-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch run 50635974477): https://github.com/loom-fun/loom-port/actions/runs/50635974477
