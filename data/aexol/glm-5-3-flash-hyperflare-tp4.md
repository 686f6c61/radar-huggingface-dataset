# aexol/GLM-5.3-Flash-HYPERFLARE-TP4

## Resumen

GLM-5.3-Flash-HYPERFLARE-TP4 es un paquete de ejecución preparado (runtime package) para el modelo GLM-5.3-Flash en su variante cuantizada a FP4 (NVFP4) publicada por NVIDIA como `nvidia/GLM-5.3-Flash-FP4-Local`. Lo distribuye el usuario `aexol` sobre el runtime Hyperflare de NVIDIA, con un despliegue en paralelismo de tensores TP4 pensado para cuatro GPU RTX PRO 6000 Blackwell (GB202, SM120, 96 GB cada una). No es un modelo entrenado desde cero, sino un artefacto de despliegue: un blob `model.safetensors` de 193.790.111.945 bytes (~180,4 GiB) con grafos CUDA capturados y kernels precompilados para esa arquitectura concreta.

Su relevancia radica en que permite servir el modelo con una ventana de contexto de 1.048.576 tokens por petición sin Python en el camino de inferencia, mediante replay de grafos CUDA. El paquete incluye una caché KV de 174,1 GiB con 27.643.904 tokens de capacidad y 1.048 slots de snapshot compartidos, limitada por memoria. Según la model card, el paquete carga y sirve correctamente y supera las pruebas de humo descritas, pero no se ha ejecutado ningún benchmark de rendimiento, por lo que no se emite ninguna afirmación de prestaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-5.3-Flash; el paquete es un artefacto de runtime con grafos CUDA y kernels precompilados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por petición |
| Tipos de cuantizacion | FP4 / NVFP4 (checkpoint base `nvidia/GLM-5.3-Flash-FP4-Local`) |
| Idiomas soportados | no disponible |
| Licencia | `nvidia-open-model-agreement` (etiqueta `other`) |
| Formato de pesos | `model.safetensors` (193.790.111.945 bytes, ~180,4 GiB), rama `gb202` |
| Pipeline | image-text-to-text |
| Contrato de modelo preparado / ABI de ejecución | 3 / 6 |
| Hardware objetivo | 4 × RTX PRO 6000 Blackwell (GB202, SM120, 96 GB), TP4 |
| Capacidades preparadas | concurrencia 4, chunk de prefill 4096 |
| Caché KV en carga | 174,1 GiB · 27.643.904 tokens · 1.048 slots de snapshot compartidos |
| Memoria cargada por GPU | 50,87–50,90 GiB |
| Grafos CUDA capturados | 71 |
| Kernels | 10.792 |
| Firma | Producción, publicador Aexol, clave `2149bebe…`, `development: false` |
| Tamaño del repo | 387,5 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (número de capas, tipo de atención, si es denso o MoE) ni los datos de entrenamiento, el número de tokens, la composición del dataset o si se aplicaron técnicas de RLHF o DPO. Lo que sí se documenta es la capa de despliegue: el paquete emplea el runtime Hyperflare con contrato de modelo preparado 3 y ABI de ejecución 6, y funciona por replay de grafos CUDA capturados (71 grafos, 10.792 kernels) sobre cuatro rangos de tensor-parallel.

El paquete se construyó a partir del checkpoint `nvidia/GLM-5.3-Flash-FP4-Local` en la revisión `76348ddb`, con dos parches de preparación (PRs #217, #218 y #231 de `NVIDIA/hyperflare-inference` sobre el commit `d2b5c5f3`). La rama `main` solo contiene metadatos; el payload real está en la rama `gb202`, que Hyperflare selecciona automáticamente en dispositivos GB202 (forma explícita: `MODEL@gb202`). Existe una versión previa v1 con firma de desarrollo, retirada, cuyo fichero fue eliminado del repositorio; la v2 actual está firmada en producción.

## Capacidades

- Generación de texto y razonamiento: las pruebas de humo devuelven contenido junto a un campo separado `reasoning_content`, lo que indica modo de razonamiento con contenido diferenciado.
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text`.
- Contexto largo: ventana de 1.048.576 tokens por petición; una prueba de aguja en contexto largo devolvió el token esperado exactamente.
- Tool calling / function calling: una petición de tool-call devolvió `tool_calls` con `finish_reason: tool_calls`.
- Concurrencia: 4 peticiones concurrentes (la concurrencia preparada) devolvieron resultados correctos.
- API compatible con OpenAI: endpoint `/v1/chat/completions` y `GET /v1/models` con `max_model_len` de 1.048.576.
- Arranque desatendido: el paquete superó un cold start sin intervención con estado READY, con sonda de readiness y rechazo 401 a peticiones no autenticadas.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de repositorios y documentación extensa: con 1.048.576 tokens de contexto por petición, el modelo puede ingerir bases de código o corpus documentales completos en una sola llamada y responder preguntas sobre ellos sin troceado ni recuperación externa.
- Asistentes de razonamiento con traza separada: el campo `reasoning_content` permite mostrar u ocultar la cadena de razonamiento según la interfaz, útil en herramientas de depuración o en productos donde se quiere auditar el razonamiento antes de mostrar la respuesta final.
- Automatización de agentes con herramientas: el soporte verificado de `tool_calls` con `finish_reason: tool_calls` permite integrar el modelo en bucles de agente que invocan APIs o funciones externas.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` habilita tareas de extracción o descripción sobre capturas, diagramas o páginas escaneadas combinadas con instrucciones textuales.
- Servicio de inferencia de baja concurrencia y alta memoria: con concurrencia preparada de 4 y caché KV de 174,1 GiB, encaja en despliegues internos donde importa más el tamaño de contexto que el throughput agregado.
- Evaluación de contextos largos: la prueba de aguja documentada lo hace adecuado como banco de pruebas para medir recuperación de información en ventanas de un millón de tokens.
- Despliegue sin Python en el camino de servicio: al ejecutarse por replay de grafos CUDA, reduce dependencias de runtime en entornos donde no se quiere mantener una pila de Python para servir el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha ejecutado ningún benchmark de prefill ni de decode, que el paquete no emite ninguna afirmación de rendimiento y que no se ha comparado con el hermano TP2 (`rickybrent/GLM-5.3-Flash-HYPERFLARE-TP2`).

## Requisitos de hardware

- GPU: exactamente cuatro RTX PRO 6000 Blackwell (GB202, SM120, 96 GB cada una). El replay exige la misma arquitectura de GPU en la que se preparó el paquete y exactamente cuatro rangos.
- VRAM: 50,87–50,90 GiB cargados por GPU, más una caché KV de 174,1 GiB en total, limitada por memoria.
- No cabe en GPU de consumo: el requisito de arquitectura GB202/SM120 y de cuatro dispositivos lo excluye de RTX 4090 o similares.
- Almacenamiento: payload de ~180,4 GiB; el repositorio completo ocupa 387,5 GB. La adquisición desde el Hub se estima en ~20 minutos a ~200 MiB/s.
- Despliegue: runtime Hyperflare (`flare run`), con la rama `fix/kernel-attribute-noop-writes` de `aexol/hyperflare-inference` o la imagen precompilada `ghcr.io/aexol/flare:sha-bfabac923aa4`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones para este paquete.
- Compatibilidad de driver: con el driver 580.95.05 una build sin el parche rechaza el conjunto de atributos capturado (`cuGraphKernelNodeSetAttribute CUDA_ERROR_INVALID_VALUE`); los drivers 580.196.07 y 615.71.09 están verificados como funcionales.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-HYPERFLARE-TP4 (este) | no disponible | 1.048.576 tokens | sin benchmarks; solo pruebas de humo | nvidia-open-model-agreement | Hub, rama `gb202`, requiere 4 × GB202 |
| GLM-5.3-Flash-HYPERFLARE-TP2 (`rickybrent`) | no disponible | no disponible | no disponible | no disponible | Hub; mismo checkpoint y línea de preparación |
| GLM-5.3-Flash-FP4-Local (`nvidia`) | no disponible | no disponible | no disponible | nvidia-open-model-agreement | Hub; checkpoint base en FP4 |

La comparación con modelos de otras familias no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la información no documenta evaluación de sesgos.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni pruebas de fidelidad más allá de la prueba de aguja en contexto largo.
- Idiomas: no disponibles; no se declara cobertura lingüística.
- Licencia: `nvidia-open-model-agreement` con etiqueta `other`; las condiciones concretas de uso comercial deben consultarse en el enlace de licencia del modelo base, no se detallan aquí.
- Dependencia estricta de hardware: solo funciona en GB202 (RTX PRO 6000 Blackwell, SM120) y con exactamente cuatro rangos; no hay ruta de ejecución en otras GPU.
- Dependencia de versión del runtime: requiere ABI de ejecución 6 y contrato de modelo preparado 3; builds anteriores lo rechazan antes del replay.
- Firma del publicador: el arranque desatendido exige `--dangerously-approve-key` y `--dangerously-accept-publisher aexol`, lo que implica confiar en una clave de publicador concreta.
- Sin datos de rendimiento: no se ha medido prefill ni decode, por lo que no hay garantías de latencia o throughput en producción.
- Estado del repositorio: descargas 0 y 1 like en el momento de la consulta; la rama `main` solo contiene metadatos y el payload está en `gb202`.
- Versión retirada: la v1 con firma de desarrollo fue retirada y su fichero eliminado; no debe usarse.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/aexol/GLM-5.3-Flash-HYPERFLARE-TP4
- Modelo base: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Licencia del modelo base: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Hermano TP2: https://huggingface.co/rickybrent/GLM-5.3-Flash-HYPERFLARE-TP2
- Runtime Hyperflare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Fork con el parche de carga de grafos CUDA: https://github.com/aexol/hyperflare-inference/tree/fix/kernel-attribute-noop-writes
- Imagen precompilada: `ghcr.io/aexol/flare:sha-bfabac923aa4`
