# loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom

## Resumen

`loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `qwen3-4b-thinking-2507.Q4_K_M.gguf` del repositorio `Ma7ee7/Qwen3.8_4B_Distilled_GGUF`. El autor, `loom-draft`, lo produce con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el bucle de generacion, y lo empaqueta para su ejecucion en GPUs AMD mediante el runtime ROCm/hrx-system de Loom.

El modelo subyacente es una destilacion de 4B parametros de la familia Qwen3, cuantizada en Q4_K_M y orientada a modo pensamiento ("thinking"). El paquete no modifica los pesos: aporta los kernels y el preset de ejecucion para servir el GGUF con `loom-serve` o con Lemonade sobre hardware AMD Strix Halo.

Su relevancia es fundamentalmente de infraestructura: sirve como banco de pruebas para medir el rendimiento del runtime Loom frente a llama.cpp ROCm en el mismo GGUF y el mismo equipo. Se trata de un draft runtime, no de un modelo nuevo ni de un fine-tune publicado con model card propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun el nombre del checkpoint base); detalles internos no disponibles |
| Parametros totales | ~4B (inferido del identificador `qwen3-4b-thinking-2507`; no confirmado en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom; el GGUF se sirve con `-c 65536` en la comparativa con llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Descargas / likes | 107 descargas, 0 likes |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se detallan numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Lo unico deducible del identificador `qwen3-4b-thinking-2507` es que se trata de un modelo de la familia Qwen3 de aproximadamente 4B parametros, con capacidad de modo pensamiento, y que el checkpoint distribuido es una destilacion (`Distilled`) cuantizada en Q4_K_M.

La innovacion tecnica del paquete no esta en los pesos sino en el runtime: `loom-port` genera kernels y un preset de ejecucion especificos para el GGUF sin modificar el checkpoint. El preset fija un pool de memoria con `--pool_backing=fixed` (reserva comprometida por adelantado en lugar de crecimiento elastico) y permite espera activa de finalizaciones de GPU con `completion_spin_ns=4294967295`. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo pensamiento/razonamiento: el nombre del checkpoint (`thinking-2507`) sugiere soporte de etiquetas think, aunque la model card marca la fila "reasoning / thinking" como "not determined".
- Tool calling / function calling: marcado como "not determined" en la model card; no hay evidencia de soporte verificado.
- Capacidades de agente y razonamiento multi-paso: no determinadas.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).
- Ajuste de esfuerzo de razonamiento (reasoning effort): no aplicable.
- Muestreo: marcado como "not determined".

## Casos de uso

- Evaluacion de rendimiento de runtimes en AMD: el paquete incluye una comparativa medida contra llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, el mismo runner Strix Halo y los mismos prompts, lo que permite reproducir y auditar el benchmark de decode y prefill.
- Servicio local de chat en Strix Halo: con `loom-serve` o Lemonade se expone un endpoint OpenAI-style con 40.960 tokens de contexto por peticion y hasta 4.096 tokens de salida, adecuado para asistentes locales en equipos con GPU AMD integrada.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens permite resumir o extraer informacion de documentos de decenas de miles de tokens, aunque el prefill degrada fuertemente con la longitud (111,5 tok/s a 32k frente a 1.574,1 tok/s a 1k).
- Integracion en pipelines de CI para validacion de kernels: las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) estan definidas para verificar los kernels generados contra implementaciones de referencia y contra la salida de llama.cpp; el paquete sirve como sujeto de prueba de ese proceso.
- Prototipado de agentes conversacionales de un solo hilo: con concurrencia de 1 peticion y 4.096 tokens de salida, encaja en flujos secuenciales de razonamiento corto-medio donde no se requiere paralelismo.
- Banco de pruebas de cuantizacion Q4_K_M: al servir el mismo GGUF que llama.cpp, permite comparar latencia y calidad de salida entre motores sin variar los pesos.
- Despliegue experimental en Lemonade: `lemonade pull loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom` permite incorporar el modelo a un entorno de servidor local, con la advertencia de que la version publicada de hrx-loom 0.3.0 aun no puede servir estos programas.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D08, limite de potencia 85 W, Linux, 2026-12-20) frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 77,5 | +3 % |
| Decode tok/s, contexto 2k | 68,2 | +3 % |
| Decode tok/s, contexto 32k | 27,4 | -6 % |
| Prefill tok/s, documento 1k | 1.574,1 | -30 % |
| Prefill tok/s, documento 2k | 1.192,8 | -45 % |
| Prefill tok/s, documento 8k | 447,9 | -75 % |
| Prefill tok/s, documento 16k | 232,7 | -84 % |
| Prefill tok/s, documento 32k | 111,5 | -89 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia: medianas de 6 sesiones (cada sesion, mediana de sus muestras: 3 para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto). Loom se cronometra desde el cliente y llama.cpp desde su servidor. Sin barrido de ajuste en ninguno de los dos motores. llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Roofline no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

Estado de las puertas de correccion: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" (sin evidencia registrada).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de ~4B parametros ocupa del orden de 2,5-3 GB de pesos, mas la cache KV para 40.960 tokens de contexto, que en la practica eleva el consumo por encima de los 4-6 GB segun configuracion.
- GPU objetivo del paquete: AMD Strix Halo (APU con memoria unificada), unico dispositivo con medidas publicadas.
- Compatibilidad con GPU consumer: no hay datos para NVIDIA ni para GPUs AMD discretas; el paquete esta generado contra ROCm/hrx-system y un preset especifico.
- Opciones de despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`, o compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull`), y llama.cpp ROCm como referencia de comparacion.
- Latencia y throughput: 77,5 tok/s de decode en prompt corto y 1.574,1 tok/s de prefill a 1k tokens en Strix Halo a 85 W; el prefill cae a 111,5 tok/s a 32k tokens.
- Concurrencia: 1 peticion simultanea en el preset; la fila de 4 streams no tiene valor medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom | ~4B (Q4_K_M) | 40.960 tokens (preset) | 77,5 tok/s decode corto en Strix Halo; sin benchmarks de calidad | MIT | Paquete Loom en HF; requiere runtime draft |
| Ma7ee7/Qwen3.8_4B_Distilled_GGUF (base) | ~4B (Q4_K_M) | no disponible | no disponible | no disponible en la informacion | GGUF en HF |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | ~4B (Q4_K_M) | 65.536 tokens (`-c`) | Decode +-3 % respecto a Loom; prefill hasta 89 % mejor a 32k | MIT (herramienta) | Ampliamente disponible |

No se dispone de datos para comparar con otros modelos de 4B de la familia Qwen3 ni con alternativas de la misma categoria distintas del checkpoint base y del motor de referencia.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con loom-port `85a695125d` contra ROCm/hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence"; no hay verificacion publicada de que la salida coincida con la de llama.cpp ni con la matematica exacta del modelo.
- Rendimiento de prefill muy inferior a llama.cpp en contextos largos: -30 % a 1k, -75 % a 8k y -89 % a 32k, lo que penaliza cargas de documento largo.
- Concurrencia limitada a 1 peticion; no hay medida de throughput agregado con 4 streams.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.
- Capacidades sin determinar: tool calling, razonamiento/thinking, muestreo y esfuerzo de razonamiento figuran como "not determined" o "not applicable" en la model card; no deben asumirse en produccion.
- Idiomas no declarados en los metadatos del repo; no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo, toxicidad o tasas de alucinacion para este checkpoint.
- Licencia MIT declarada en el repo, pero el checkpoint base no tiene licencia indicada en la informacion disponible; conviene verificar los terminos del modelo original antes de uso comercial.
- El paquete no modifica los pesos: cualquier limitacion del checkpoint `qwen3-4b-thinking-2507.Q4_K_M.gguf` se hereda integra.
- Tamano de repo reportado como 0,0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que los metadatos no reflejan el contenido real.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom
- Checkpoint base: https://huggingface.co/Ma7ee7/Qwen3.8_4B_Distilled_GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50585576073
- `info.json` del paquete: https://huggingface.co/loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom/blob/main/info.json
