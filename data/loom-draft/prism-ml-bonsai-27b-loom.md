# loom-draft/prism-ml-Bonsai-27B-loom

## Resumen

`loom-draft/prism-ml-Bonsai-27B-loom` es un paquete de despliegue para el runtime Loom (entorno de ejecucion de modelos sobre GPU AMD, integrado en el proyecto ROCm/hrx-system), no un modelo nuevo. Empaqueta el checkpoint GGUF sin modificar `prism-ml/Bonsai-27B-gguf` (concretamente el fichero `Bonsai-27B-Q1_0.gguf`, cuantizacion Q1_0) en forma de programas `.loom` y una tarjeta `model.json`, generados automaticamente con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El modelo subyacente, Bonsai-27B, es un transformer de 27.000 millones de parametros desarrollado por prism-ml; esta ficha cubre exclusivamente el paquete Loom que lo hace ejecutable en hardware AMD Strix Halo (APU con memoria unificada). Su relevancia es practica: demuestra que un modelo de 27B cuantizado a 1 bit puede servirse con una API compatible con OpenAI (`/v1/chat/completions`) en una APU de consumo, con un rendimiento en decodificacion aproximadamente un 36-37 % inferior al de llama.cpp ROCm pero con prefill competitivo (hasta +2 % en documentos de 1k tokens).

Es un artefacto en estado de borrador: la model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo y que es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bonsai-27B; el paquete Loom solo aporta kernels y runtime) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q1_0 (GGUF, fichero `Bonsai-27B-Q1_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (el paquete no incluye los pesos; se descargan con `loom-fetch`) |
| Modelo base | `prism-ml/Bonsai-27B-gguf` |
| Concurrencia | 1 peticion simultanea |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Descargas / likes | 149 / 0 |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: es una compilacion del GGUF `Bonsai-27B-Q1_0.gguf` a programas `.loom` mediante `loom-port` (commit `85a695125d`), construido contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. La generacion es puramente mecanica ("the generator alone, no LLM in the loop"), es decir, no hay destilacion, cuantizacion adicional ni fine-tuning: los pesos son los del checkpoint original, sin modificar.

No se dispone de informacion sobre la arquitectura interna de Bonsai-27B (tipo de atencion, capas, cabeceras, datos de entrenamiento, tokens vistos, uso de RLHF/DPO) en la documentacion proporcionada. Tampoco hay cabecera MTP en el GGUF, lo que descarta la decodificacion especulativa con este artefacto ("no MTP head in the GGUF and no drafter published for this exact model").

La innovacion tecnica del paquete es el propio runtime Loom sobre AMD: kernels generados para la GPU, API compatible con OpenAI, y dos opciones de despliegue relevantes para el rendimiento: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion (limite del preset).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no determinado ("not determined" en la tabla de features).
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene ("not supported by Loom (the upstream model has it)").
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local en una APU AMD Strix Halo: el paquete permite servir un modelo de 27B cuantizado a Q1_0 con una API compatible con OpenAI en un equipo de consumo, sin GPU dedicada, usando `loom-serve` y el endpoint `/v1/chat/completions`.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 371,9 tok/s en documentos de 1k y 236,8 tok/s en 32k, es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o expedientes que caben en una sola ventana.
- Integracion con herramientas existentes: al exponer `/v1/chat/completions`, cualquier cliente o framework que hable el protocolo de OpenAI puede apuntar a `http://127.0.0.1:8080` sin adaptadores.
- Prototipado y evaluacion de modelos cuantizados a 1 bit: util para medir la perdida de calidad de Q1_0 frente a cuantizaciones mayores en tareas reales antes de comprometerse con un despliegue.
- Entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su uso y redistribucion en productos internos o comerciales, siempre que se respete la licencia del modelo base.
- Despliegue en portatiles o mini-PC con memoria unificada: al no requerir VRAM dedicada, encaja en escenarios de inferencia offline con presupuesto de 85 W, el limite de potencia usado en las mediciones.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones.

## Benchmarks y rendimiento

Mediciones publicadas en la model card (AMD DevLab Dispatch Strix Halo, limite de 85 W, Loom con espera activa frente a llama.cpp ROCm `llamacpp-rocm/b1412` con `-ngl 99 -cram 0 -c 65536 -np 1`; mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 24,9 | -36 % |
| Decode tok/s, contexto 2k | 24,1 | -37 % |
| Decode tok/s, contexto 32k | 17,4 | -37 % |
| Prefill tok/s, documento 1k | 371,9 | +2 % |
| Prefill tok/s, documento 2k | 370,9 | -1 % |
| Prefill tok/s, documento 8k | 348,8 | -6 % |
| Prefill tok/s, documento 16k | 310,0 | -13 % |
| Prefill tok/s, documento 32k | 236,8 | -28 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card.

## Requisitos de hardware

- Hardware de referencia: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch con limite de potencia de 85 W.
- VRAM estimada: no disponible de forma explicita; al ser memoria unificada y un GGUF Q1_0 de 27B, el peso de los pesos es reducido, pero el paquete no publica cifras de consumo.
- GPU recomendadas: AMD Strix Halo es el unico hardware validado en la documentacion. No consta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (con `hrx-loom[hf]==0.3.0` y `loom-fetch`, o compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), y Lemonade (`lemonade pull loom-draft/prism-ml-Bonsai-27B-loom`), aunque la model card advierte de que las versiones publicadas de Lemonade y hrx-loom 0.3.0 aun no pueden servir estos programas.
- Latencia y throughput: 24,9 tok/s de decode en prompt corto, 17,4 tok/s con 32k de contexto, 371,9 tok/s de prefill en 1k y 236,8 tok/s en 32k.
- Concurrencia: 1 peticion simultanea; no hay medicion de 4 streams.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion disponible es frente al mismo GGUF servido con llama.cpp ROCm, cuyos margenes se recogen en la tabla de benchmarks. No hay datos de calidad, parametros activos ni contexto de modelos alternativos de prism-ml o de terceros.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` (`85a695125d`) y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Rendimiento inferior en decodificacion: entre un 36 % y un 37 % menos de tokens por segundo que llama.cpp ROCm en todas las filas de decode medidas.
- Prefill degradado en contextos largos: -28 % frente a llama.cpp en documentos de 32k tokens.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen evidencia registrada, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Sin decodificacion especulativa: el GGUF no tiene cabecera MTP y no hay drafter publicado para este modelo exacto.
- Capacidades sin determinar: tool calling, modo thinking y muestreo figuran como "not determined".
- Sin vision en Loom: aunque el modelo original soporta entrada de imagen, Loom no la soporta.
- Concurrencia limitada a una sola peticion simultanea y salida maxima de 4.096 tokens.
- Cuantizacion Q1_0: es una cuantizacion extremadamente agresiva (1 bit), con el riesgo de degradacion de calidad que ello implica; no hay benchmarks de calidad publicados que la cuantifiquen.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos del modelo base ni sobre tasas de alucinacion.
- Licencia MIT en el paquete; deben verificarse aparte las condiciones del modelo base `prism-ml/Bonsai-27B-gguf`.
- Los resultados de busqueda web obtenidos corresponden a productos no relacionados (la herramienta de grabacion de video Loom y la marca de ropa Loom), por lo que no aportan informacion tecnica.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/prism-ml-Bonsai-27B-loom
- Modelo base: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50626257341
