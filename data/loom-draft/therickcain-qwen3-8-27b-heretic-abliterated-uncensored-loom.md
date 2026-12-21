# loom-draft/therickcain-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/therickcain-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una ficha `model.json`) generado a partir del checkpoint GGUF `therickcain/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, en concreto del fichero `RVN-Q4_K_M.gguf`. El autor del paquete es `loom-draft` y el modelo base es un Qwen3.8 de 27.000 millones de parametros con ajuste "abliterated" y "uncensored", es decir, con las capas de rechazo parcialmente eliminadas mediante tecnicas de abliteration.

El paquete no contiene pesos nuevos: es una reempaquetado del mismo GGUF para el runtime Loom de AMD (ROCm/hrx-system), orientado a aceleradores Strix Halo con memoria unificada. La generacion se realizo con la herramienta `loom-port` (commit `85a695125d`) sin intervencion de un LLM en el bucle. Su relevancia es acotada pero practica: permite servir un modelo de 27B en cuantizacion Q4_K_M sobre hardware AMD Strix Halo con un servidor compatible con la API de OpenAI (`/v1/chat/completions`), y publica mediciones comparativas frente a llama.cpp ROCm.

El repositorio tiene un tamano de 0,0 GB, 144 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia MIT. La model card advierte de que el runtime es un borrador ("draft runtime") que no puede servirse todavia con `hrx-loom` 0.3.0 ni con Lemonade, y que requiere compilar `loom-serve` desde el mismo commit de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); no se detalla en la informacion disponible si es denso o MoE |
| Parametros totales | 27B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom); el modelo base podria soportar mas, no confirmado |
| Tipos de cuantizacion | Q4_K_M (fichero `RVN-Q4_K_M.gguf`); no se listan otras variantes en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Modelo base | `therickcain/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` |
| Tamano del repo | 0,0 GB |
| Descargas / likes | 144 / 0 |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-20 |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen3.8 de 27B. El paquete Loom es un artefacto de compilacion: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin modificar los pesos, y el runtime `loom-serve` los ejecuta sobre `amdgpu://` con memoria unificada. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el ajuste "abliterated" se realizo mediante fine-tuning supervisado, DPO u otra tecnica.

Las innovaciones tecnicas documentadas corresponden al runtime, no al modelo: espera activa de finalizacion en GPU mediante `completion_spin_ns=4294967295` (consume CPU mientras hay trabajo en vuelo, pero reduce la latencia de sincronizacion) y asignacion fija del pool de memoria con `--pool_backing=fixed` (reserva la memoria por adelantado en lugar de crecer de forma elastica). La decodificacion especulativa no esta disponible: el GGUF no incluye cabecera MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo "thinking": estado no determinado en la ficha del paquete.
- Tool calling / function calling: estado no determinado.
- Razonamiento multi-paso y uso como agente: estado no determinado.
- Capacidades multilingues: no disponible.
- Entrada de imagen: no soportada por Loom, aunque el modelo base upstream si la soporta.
- Entrada y salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter).
- Concurrencia: 1 peticion simultanea; no hay datos de rendimiento agregado con 4 flujos.
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida con el preset por defecto.

## Casos de uso

- Servicio local de chat sobre Strix Halo: desplegar un modelo de 27B en cuantizacion Q4_K_M en un equipo con memoria unificada AMD mediante `loom-serve` y exponerlo en `127.0.0.1:8080` con la API de OpenAI, sin necesidad de GPU NVIDIA ni de dividir el modelo entre VRAM y RAM.
- Procesamiento de documentos largos: el preset admite 40.960 tokens por peticion y el prefill alcanza 504,1 tok/s con documentos de 2k y 502,3 tok/s con 8k, lo que permite resumir o extraer informacion de articulos tecnicos y contratos en una sola pasada.
- Evaluacion comparativa de runtimes AMD: el paquete incluye mediciones frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF, el mismo runner y los mismos prompts, util para decidir entre ambos motores en produccion.
- Generacion de codigo y asistencia de programacion en entornos con requisitos de confidencialidad: al ejecutarse en local, evita el envio de codigo propietario a servicios externos, siempre que se valide el comportamiento del modelo abliterated en tareas sensibles.
- Prototipado de agentes conversacionales: la API compatible con OpenAI permite conectar clientes existentes, aunque el tool calling y el modo de razonamiento no estan confirmados y deben verificarse antes de usar el modelo en flujos con herramientas.
- Investigacion sobre modelos sin filtros de rechazo: el ajuste "abliterated" y "uncensored" permite estudiar el comportamiento de modelos con capas de seguridad atenuadas, con las precauciones eticas y legales correspondientes.
- Benchmarking de kernels y del runtime Loom: los programas `.loom` generados sirven para validar la compilacion y el rendimiento de `loom-port` sobre ROCm, con las metricas de roofline y throughput publicadas en `info.json`.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D08) con limite de potencia de 85 W, el 2026-12-20, frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts. Los valores son la mediana de 3 sesiones.

| Metrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 484,4 | +43 % |
| Prefill tok/s, documento 2k | 504,1 | +45 % |
| Prefill tok/s, documento 8k | 502,3 | +43 % |
| Prefill tok/s, documento 16k | 423,9 | +25 % |
| Prefill tok/s, documento 32k | 298,9 | -5 % |
| 4 flujos, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en la ficha del paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 27B parametros en Q4_K_M, la huella tipica ronda los 16-18 GB de pesos mas overhead de contexto; el preset reserva un pool de memoria fijo, pero no se publica su tamano.
- GPU recomendadas: AMD Strix Halo con memoria unificada, unico dispositivo validado en las mediciones (runner DevLab Dispatch X2-LA05-S01-D08). No hay datos para NVIDIA (A100, H100, RTX 4090) ni para otras AMD.
- Cabe en GPU de consumo: si, en equipos con memoria unificada de al menos 24-32 GB como Strix Halo; no hay confirmacion para RTX 4090 (24 GB) porque el paquete Loom solo sirve sobre `amdgpu://`.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`), `loom-fetch` para descargar el paquete, Lemonade como cliente de descarga (aunque no puede servirlo todavia con `hrx-loom` 0.3.0). No aplica vLLM, llama.cpp, Ollama ni TGI para este formato `.loom`.
- Latencia y throughput estimados: decode de 13,4 tok/s con prompt corto y 11,0 tok/s a 32k de contexto; prefill de 484-504 tok/s hasta 8k y 298,9 tok/s a 32k. La espera activa (`completion_spin_ns=4294967295`) es la configuracion usada en las mediciones.
- Concurrencia: 1 peticion simultanea con el preset actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/therickcain-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom | 27B | 40.960 tokens (preset Loom) | 13,4 tok/s decode, 504,1 tok/s prefill en Strix Halo | MIT | Paquete `.loom` en Hugging Face, runtime en borrador |
| therickcain/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF | 27B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| llama.cpp ROCm `b1413` sirviendo el mismo GGUF | 27B | 65.536 tokens configurados (`-c 65536`) | Referencia de comparacion: hasta 4 % mejor en decode a 32k y hasta 45 % peor en prefill a 2k | MIT (runtime) | Disponible y estable |

El modelo base upstream (Qwen3.8-27B) y otras variantes de la familia Qwen3 no tienen datos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: el paquete no puede servirse con `hrx-loom` 0.3.0 ni con Lemonade; exige compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia de que las salidas coincidan token a token con la referencia de llama.cpp.
- Modelo "abliterated" y "uncensored": las capas de rechazo estan atenuadas, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o danino y reduce la eficacia de las salvaguardas. No se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad ni de calidad publicadas para este modelo.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4.096 tokens de salida con el preset actual.
- Tool calling, modo de razonamiento y sampling aparecen como "not determined": no deben asumirse en integraciones de agentes.
- Entrada de imagen no soportada por Loom, pese a que el modelo base upstream si la soporta.
- Licencia MIT del paquete: cubre el artefacto de despliegue, pero no se especifica la licencia del modelo base ni las obligaciones derivadas de su uso comercial.
- Rendimiento medido en un unico tipo de dispositivo (Strix Halo, 85 W); los resultados pueden variar en otros equipos y runners.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/therickcain-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/therickcain/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50648816130
