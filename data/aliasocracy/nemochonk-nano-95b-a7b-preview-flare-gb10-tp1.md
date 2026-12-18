# aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1 es un paquete de inferencia precompilado (runtime core) para el motor Hyperflare (`flare`) de NVIDIA, derivado del checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. No es un modelo entrenado desde cero, sino un artefacto de despliegue optimizado especificamente para el hardware NVIDIA DGX Spark con GPU GB10 (`sm_121`), con paralelismo tensorial TP=1 (un unico rango).

El modelo subyacente es un Mixture of Experts (MoE) de 95.000 millones de parametros totales con 7.000 millones activos por token (la nomenclatura A7B lo indica), lo que permite un coste de computo por token comparable a un modelo denso de ~7B manteniendo la capacidad de uno de 95B. El paquete incluye 47 payloads que suman 58,2 GiB y soporta una longitud de contexto de 1.048.576 tokens con chunk de prefill de 4.096 tokens y hasta 16 peticiones concurrentes.

Su relevancia radica en que permite ejecutar un MoE de 95B en un dispositivo de escritorio con GB10 mediante un runtime especifico (Hyperflare), con verificacion de firma Ed25519 del publicador y decodificacion especulativa configurable (anchuras 1, 2 y 4). Es un artefacto de nicho, orientado a quien dispone de DGX Spark y quiere el modelo base en formato listo para `flare`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; runtime Hyperflare (`flare`) |
| Parametros totales | 95B (segun nomenclatura del modelo base) |
| Parametros activos | 7B (segun nomenclatura A7B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | No disponible (payloads propietarios de Hyperflare, 58,2 GiB en 47 blobs) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | Payloads de Hyperflare (`publisher.json` + blobs firmados con Ed25519); no safetensors/GGUF estandar |
| Hardware objetivo | NVIDIA GB10 (`sm_121`), DGX Spark, rama `gb10` |
| Paralelismo tensorial | TP=1 (1 rango) |
| Chunk de prefill | 4.096 tokens |
| Concurrencia maxima | 16 peticiones |
| Decodificacion especulativa | Anchuras 1, 2 y 4 |
| Tamano del repo | 62,5 GB |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un Mixture of Experts de 95B parametros totales y 7B activos por token. La nomenclatura "NemoChonk-Nano" y el prefijo "Nemo" sugieren una linea de modelos Mistral/NVIDIA, pero la informacion disponible no detalla la arquitectura interna (numero de capas, dimensiones, numero de expertos, funcion de enrutamiento) ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO). Todo ello debe considerarse no disponible en esta ficha.

El artefacto publicado por `aliasocracy` no modifica los pesos del modelo base: es un "Hyperflare GB10 TP1 Core" generado con el runtime `flare` de NVIDIA (repositorio `NVIDIA/hyperflare-inference`). Las innovaciones tecnicas documentadas pertenecen al runtime y no al modelo: verificacion de firma Ed25519 del publicador antes de descargar los blobs, empaquetado en 47 payloads de 58,2 GiB, configuracion TP=1 para un unico dispositivo GB10, chunk de prefill de 4.096 tokens, hasta 16 peticiones concurrentes y decodificacion especulativa con anchuras 1, 2 y 4. El contexto maximo anunciado es de 1.048.576 tokens.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 1.048.576 tokens (segun la model card del paquete).
- Razonamiento y generacion de codigo: capacidades esperables de un MoE de 95B/7B activos, aunque no se documentan evaluaciones concretas en la informacion disponible.
- Decodificacion especulativa configurable (anchuras 1, 2 y 4) para acelerar la generacion.
- Servicio concurrente de hasta 16 peticiones simultaneas.
- Verificacion criptografica de integridad del paquete (firma Ed25519 del publicador `aliasocracy`).
- Soporte de tool calling, function calling, agentes, modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).

## Casos de uso

- Despliegue local en DGX Spark: ejecutar un MoE de 95B en un unico dispositivo GB10 con `flare run aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1`, aprovechando TP=1 y los 58,2 GiB de payloads para evitar configuracion manual de sharding.
- Procesamiento de documentos largos: el contexto de 1.048.576 tokens permite analizar libros completos, expedientes o bases de codigo extensas en una sola pasada, con chunk de prefill de 4.096 tokens para gestionar la memoria.
- Servicio de inferencia multiusuario en un nodo: con hasta 16 peticiones concurrentes, es adecuado para un pequeno equipo interno que comparta un unico DGX Spark como backend de un asistente o API interna.
- Generacion de codigo asistida en local: un MoE de 95B/7B activos ofrece capacidad de un modelo grande con coste de computo de uno de ~7B, util para autocompletado y generacion de codigo sin salida a la nube.
- Evaluacion y benchmarking de runtimes: al ser un core especifico de Hyperflare para GB10, sirve para medir latencia y throughput de la decodificacion especulativa (anchuras 1, 2, 4) frente a configuraciones alternativas.
- Prototipado de agentes con contexto largo: la combinacion de contexto de 1M tokens y concurrencia de 16 peticiones permite mantener estado de conversacion extenso en flujos multi-turno, siempre que el modelo base soporte las capacidades de agente requeridas (no documentadas aqui).
- Archivado reproducible de un checkpoint: la firma Ed25519 y el `publisher.json` permiten verificar la procedencia del paquete antes de desplegarlo en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del paquete no incluye metricas de MMLU, HumanEval, GSM8K ni similares, ni datos de latencia o throughput medidos.

## Requisitos de hardware

- Hardware objetivo: NVIDIA DGX Spark con GPU GB10 (`sm_121`), rama `gb10` del runtime Hyperflare.
- Tamano del paquete: 58,2 GiB de payloads (47 blobs); el repositorio completo ocupa 62,5 GB.
- Paralelismo: TP=1, es decir, un unico dispositivo; no requiere varios rangos.
- VRAM estimada: no disponible de forma explicita; el paquete de 58,2 GiB debe residir en la memoria del GB10, por lo que se necesita un dispositivo con al menos esa capacidad mas margen para KV cache y buffers.
- GPU recomendadas: GB10 (unica soportada segun la model card). No se documenta compatibilidad con A100, H100, RTX 4090 u otras.
- Cabe en GPU de consumo: no disponible; el runtime esta compilado para `sm_121` y no se indica soporte para arquitecturas consumer.
- Opciones de despliegue: exclusivamente `flare` (Hyperflare); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica la concurrencia maxima (16 peticiones), el chunk de prefill (4.096 tokens) y las anchuras de especulacion (1, 2, 4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1 | 95B totales / 7B activos | 1.048.576 tokens | mistral-5-ecosystem-open-weight-license | Paquete Hyperflare para GB10 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible en esta ficha | mistral-5-ecosystem-open-weight-license | Checkpoint base en Hugging Face |
| Otros MoE de ~95B/7B activos | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa posible con la informacion disponible es frente al checkpoint base del que deriva: mismo modelo y misma licencia, pero el paquete Flare anade empaquetado, firma Ed25519 y optimizacion para GB10 con TP=1. No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un artefacto de runtime, no un modelo nuevo: las capacidades reales dependen del checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, cuyas evaluaciones no se incluyen.
- Hardware muy restringido: solo soporta NVIDIA GB10 (`sm_121`) con el runtime Hyperflare; no es portable a otras GPU ni a motores estandar como vLLM, llama.cpp u Ollama.
- Licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como "other"): hay que revisar el texto completo antes de cualquier uso comercial; no es una licencia permisiva estandar.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingue concreta.
- Sin datos de benchmarks, latencia ni throughput: no es posible estimar calidad ni coste operativo a partir de la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados para este paquete; deben evaluarse en el modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.
- La verificacion Ed25519 protege la integridad del paquete, pero la confianza depende del publicador `aliasocracy`, no del autor original del modelo.
- El contexto anunciado de 1.048.576 tokens no garantiza calidad efectiva en toda la ventana; no se aportan pruebas de recuperacion en contextos largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/9cd610c3f4de49ebdaed5ca745acee74757713d6/LICENSE.md
- Runtime Hyperflare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
