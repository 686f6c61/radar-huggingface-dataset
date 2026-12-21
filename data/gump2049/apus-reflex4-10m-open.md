# gump2049/APUS-Reflex4-10M-Open

## Resumen

APUS-Reflex4-10M-Open es un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por gump2049 (APUS AI Lab) bajo licencia Apache 2.0. Se trata de un snapshot completo de 33 shards SafeTensors (114,7 GB) que mantiene intactos los tensores del backbone original y añade en el shard 33 tres grupos de parámetros: una ruta de decisión nativa en BF16, una cabeza de decisión en FP32 con un bucle latente de seis ranuras, y un selector HASA Mix-v6G-5G para contexto de documento largo.

El modelo está orientado a tres tareas concretas sobre un único servicio unificado: generación de texto corta (ruta original de Qwen4), preguntas sobre documentos largos (ruta de memoria con el selector HASA) y decisiones sobre un conjunto fijo de opciones con probabilidades por opción (ruta de decisión). El presupuesto de contexto probado es de 10.485.760 tokens, de ahí el sufijo "10M" del nombre, aunque el autor advierte explícitamente de que esto no garantiza la recuperación de información.

Su relevancia radica en que empaqueta en un solo snapshot todas las rutas de servicio sin necesidad de descargar un modelo base, adaptadores o cuentas adicionales, y expone una API HTTP local (`/v1/generate`, `/v1/memory`, `/v1/decisions`) pensada para despliegue en una única GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (tag `qwen4_moe`), con extensiones de decisión y memoria |
| Parametros totales | 57.240.558.390 (metadatos del Hub); el nombre del modelo indica 35B-A3B heredados del base |
| Parametros activos | 3B (según el identificador del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 10.485.760 tokens probados (presupuesto de contexto, incluye salida reservada) |
| Tipos de cuantizacion | No disponible (los pesos publicados son BF16 y FP32; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (33 shards + índice `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos según el identificador del base. Los shards 1 a 32 son idénticos a los del modelo original y el shard 33 conserva sus tensores originales añadiendo tres bloques nuevos: los pesos BF16 de la ruta de decisión nativa, la cabeza de decisión en FP32 junto con un bucle latente de seis ranuras compartido por ambas rutas de decisión, y el selector HASA Mix-v6G-5G empleado para preguntas sobre documentos y decisiones largas.

La versión publicada corresponde a la release "4.1 Refine". El proceso unificado comparte el backbone y solo activa las proyecciones de decisión cuando se solicita la ruta correspondiente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal más allá del mecanismo de selección HASA para contexto largo. El autor indica que un cargador genérico de modelos no puede ejecutar las rutas de memoria y decisión: es necesario el lanzador incluido (`runtime/bundled_serve.sh`).

## Capacidades

- Generación de texto corta mediante la ruta original de Qwen4 (`/v1/generate`), con `max_new_tokens` entre 1 y 4.096 (por defecto 48).
- Preguntas sobre documentos largos (`/v1/memory`): el documento y la pregunta se envían juntos en el prompt y el selector HASA Mix-v6G-5G filtra la evidencia relevante.
- Toma de decisiones sobre un conjunto fijo de opciones (`/v1/decisions`), devolviendo probabilidades por opción (`probs`) alineadas con `option_ids` y `stages`.
- Ruta de decisión nativa con entrada de texto, opcionalmente una imagen o seis fotogramas ordenados (capacidad multimodal limitada a ese formato).
- Ruta de decisión larga (`route=long`) solo texto: documento, pregunta y opciones, con evidencia de solo lectura antes de la cabeza de decisión.
- Refinamiento iterativo de la decisión mediante el parámetro `depth` (1 para T1, 2 o 3 para refinamiento adicional; por defecto 3).
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso más allá del bucle latente de refinamiento de decisiones.

## Casos de uso

- Clasificación binaria o multietiqueta sobre reglas de negocio: el ejemplo oficial comprueba si un pedido alcanza el umbral de envío gratuito antes de impuestos; el modelo devuelve la opción seleccionada y la distribución de probabilidad, lo que permite auditar la confianza de cada decisión.
- Preguntas sobre documentos extensos: la ruta `/v1/memory` permite enviar un documento y una pregunta en el mismo prompt y obtener una respuesta corta, útil para resúmenes de actas, avisos o normativa con presupuesto de contexto de hasta 10,5M tokens.
- Sistemas de decisión con imagen: la ruta nativa acepta una imagen o seis fotogramas ordenados, adecuada para verificación visual de estados (por ejemplo, comprobar si un paquete está en una ubicación concreta) antes de elegir entre opciones predefinidas.
- Enrutamiento y triaje en pipelines internos: el servicio expone tres endpoints diferenciados y un único worker secuencial, lo que encaja en procesos batch donde las peticiones largas pueden esperar sin requisitos de baja latencia.
- Evaluación de modelos de decisión en investigación: al publicar la cabeza de decisión en FP32, el bucle latente y las probabilidades por etapa, el snapshot sirve como banco de pruebas reproducible para estudiar calibración y refinamiento iterativo.
- Despliegue local aislado: el snapshot incluye todos los pesos y un lanzador con verificación SHA256, pensado para entornos sin acceso a un hub de modelos una vez descargado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de validación en H200 con respuestas incorrectas y cobertura de pruebas, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas comparables.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el snapshot pesa 114,69 GB en BF16/FP32 y la implementación de referencia usa una única NVIDIA H200 (141 GB de HBM3e).
- GPU recomendadas: NVIDIA H200 (referencia oficial). No se documentan pruebas en A100, H100 ni GPUs de consumo.
- GPU de consumo: no cabe en GPUs consumer por el tamaño del snapshot y la ausencia de cuantizaciones publicadas.
- Almacenamiento: al menos 245 GiB de scratch local en NVMe para las peticiones más grandes, además de unos 2 GiB temporales para reconstruir el shard 33 y el selector Mix al arrancar.
- Entorno: Linux x86-64, Python 3.12, `uv` y driver CUDA compatible; el primer uso de vLLM en H200 descarga kernels de FlashInfer y compila con CUDA.
- Opciones de despliegue: lanzador propio `runtime/bundled_serve.sh unified --install` sobre vLLM; un cargador genérico no ejecuta las rutas de memoria y decisión. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el servicio procesa peticiones de forma secuencial en un único worker en `127.0.0.1:8001`, y el autor advierte de que las peticiones largas pueden retrasar las cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| APUS-Reflex4-10M-Open | 57,2B totales (3B activos según el base) | 10.485.760 tokens probados | Apache 2.0 | Hugging Face, snapshot completo de 114,7 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible en la información | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible con los datos disponibles es frente a su modelo base Qwen/Qwen4-35B-A3B: APUS-Reflex4-10M-Open conserva los tensores originales en los shards 1 a 32 y añade en el shard 33 las rutas de memoria y decisión, con un presupuesto de contexto declarado de 10,5M tokens y una licencia Apache 2.0 explícita.

## Limitaciones y advertencias

- El propio autor advierte de que el presupuesto de 10.485.760 tokens no garantiza la recuperación de información; la validación en H200 incluye respuestas incorrectas.
- El modelo solo cubre inglés y chino; no se documenta rendimiento en castellano ni en otros idiomas.
- La ruta de decisión nativa admite como máximo una imagen o seis fotogramas ordenados; no es un modelo de visión general.
- El servicio procesa peticiones secuencialmente en un único worker, por lo que no es adecuado para cargas concurrentes de baja latencia.
- Los pesos publicados no incluyen cuantizaciones, lo que impide el despliegue en GPUs de consumo o de VRAM reducida.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B y no se detallan en la información disponible las condiciones del modelo base.
- El autor recomienda revisar el código y verificar el origen del snapshot antes de ejecutarlo, dado que el lanzador instala paquetes Python y descarga kernels en el primer arranque.
- Riesgo de alucinación en las rutas de generación y memoria: el autor no publica tasas de error cuantificadas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/APUS-Reflex4-10M-Open
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Índice de pesos: `model.safetensors.index.json` (en el repositorio del modelo)
- Manifiesto del servicio unificado: `apus-unified.json` (en el repositorio del modelo)
- Sumas de verificación: `SHA256SUMS` (en el repositorio del modelo)
- Lanzador de referencia: `runtime/bundled_serve.sh` y `runtime/smoke.py` (en el repositorio del modelo)
- README en chino: `README_zh.md` (en el repositorio del modelo)
