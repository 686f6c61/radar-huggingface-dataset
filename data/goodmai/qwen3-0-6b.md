# goodmai/Qwen3-0.6B

## Resumen

`goodmai/Qwen3-0.6B` es una conversion a formato MLX del modelo Qwen3-0.6B de Alibaba Qwen, publicada por el usuario goodmai en Hugging Face. El repositorio redistribuye los pesos del modelo original en el formato nativo de MLX (Apple Silicon), con el objetivo de ejecutar inferencia local en Macs con chip de la serie M sin necesidad de Python ni de CUDA. El modelo base Qwen3-0.6B es un transformer denso de 0,6 mil millones de parametros (751.632.384 segun los metadatos del Hub) orientado a generacion de texto y conversacion.

La relevancia de esta ficha es practica: se trata de un artefacto de distribucion (repackaging) mas que de un modelo nuevo. La model card no documenta datos de entrenamiento, benchmarks ni licencia propia; unicamente enlaza al modelo upstream `Qwen/Qwen3-0.6B` y a la aplicacion Basalt, un runtime en Swift 6.4 para Apple Silicon que expone una API compatible con OpenAI, Anthropic y MCP. Para evaluar el modelo en si, hay que remitirse al repositorio original de Qwen.

El tamano del repositorio es de 1,5 GB, coherente con pesos en precision alta (bf16/fp16) para 751 millones de parametros mas ficheros auxiliares. No se dispone de informacion sobre cuantizaciones alternativas, idiomas soportados ni licencia en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, segun el modelo upstream) |
| Parametros totales | 751.632.384 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repo contiene pesos MLX en precision alta; tamano 1,5 GB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Pipeline | text-generation |
| Tamano del repositorio | 1,5 GB |
| Descargas / likes | 43 / 0 |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura ni el proceso de entrenamiento. Por los metadatos y la referencia explicita al modelo upstream `Qwen/Qwen3-0.6B`, se trata de un transformer denso de la familia Qwen3 con 751.632.384 parametros, convertido a MLX para su ejecucion en Apple Silicon. La conversion a MLX implica que los tensores se almacenan en el formato que espera el framework `mlx` de Apple, con soporte para ejecucion en GPU unificada de los chips M1/M2/M3/M4.

No hay informacion proporcionada sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas de esta version. Cualquier dato de ese tipo debe consultarse en la model card del modelo original de Qwen, que no forma parte de la informacion disponible en esta busqueda.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de Python si se usa el runtime Basalt.
- Servidor local con API compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`), segun la model card.
- Lanzamiento en un clic mediante el enlace de Basalt incluido en la model card.
- No se documentan capacidades de vision, audio, tool calling nativo, modo de razonamiento ni agentes en la informacion disponible.

## Casos de uso

- Prototipado rapido en Mac: ejecutar un modelo de 0,6B en local con `basalt serve --model goodmai/Qwen3-0.6B --rest` para probar prompts y flujos conversacionales sin GPU dedicada ni entorno Python.
- Desarrollo de clientes compatibles con OpenAI: el endpoint `/v1/*` permite apuntar SDKs existentes (openai-python, openai-node) a un servidor local para pruebas de integracion sin coste de API.
- Integracion con clientes Anthropic: el endpoint `/v1/messages` facilita probar aplicaciones escritas para la API de Anthropic contra un modelo local de bajo coste.
- Orquestacion de herramientas via MCP: `basalt serve --mcp` expone el modelo como servidor MCP, util para experimentar con agentes locales que consumen herramientas del protocolo.
- Filtrado y clasificacion de texto ligera: con 751M parametros y ejecucion en GPU unificada, es adecuado para tareas de etiquetado, resumen corto o reescritura en lotes pequenos sobre corpus locales.
- Educacion y experimentacion: servir de base para comparar el rendimiento de MLX frente a llama.cpp o vLLM en el mismo hardware Apple Silicon, midiendo latencia y consumo.
- Chat offline en portatil: asistente conversacional sin conexion para tareas de baja exigencia (borradores, preguntas frecuentes, generacion de snippets).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en precision alta ocupan aproximadamente 1,5 GB en disco; en memoria unificada de Apple Silicon se necesita ese espacio mas el overhead de KV cache y runtime, estimado en torno a 2-3 GB en total para contextos moderados.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es un modelo pensado para CUDA; el formato MLX no se ejecuta en GPUs NVIDIA sin conversion previa.
- Cabe en consumer GPU: si, en cualquier Mac con Apple Silicon; en GPUs NVIDIA seria necesario reconvertir los pesos a safetensors estandar y usar llama.cpp o vLLM.
- Opciones de despliegue: Basalt v0.11.0/v0.23.0 (Swift 6.4, macOS 27+, sin Python), `mlx_lm` de Apple, y conversion a GGUF para llama.cpp/Ollama si se requiere portabilidad.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-0.6B | 751.632.384 | No disponible | MLX safetensors | No disponible | Hugging Face (43 descargas) |
| Qwen/Qwen3-0.6B (upstream) | 0,6B | No disponible | safetensors | No disponible en esta busqueda | Hugging Face |
| Qwen2.5-0.5B | 0,5B | No disponible | safetensors, GGUF | No disponible en esta busqueda | Hugging Face |
| Llama 3.2 1B | 1,2B | No disponible | safetensors, GGUF | No disponible en esta busqueda | Hugging Face |

La comparativa se limita a parametros y formato porque la informacion proporcionada no incluye datos de contexto, benchmarks ni licencias de los modelos alternativos. La diferencia principal de `goodmai/Qwen3-0.6B` frente al upstream es el formato MLX y el runtime Basalt asociado, no el modelo en si.

## Limitaciones y advertencias

- Es un repackaging: la calidad, sesgos y capacidades dependen integramente del modelo upstream `Qwen/Qwen3-0.6B`, no documentado en esta ficha.
- Licencia no disponible en los metadatos: antes de uso comercial hay que verificar la licencia del modelo original de Qwen y la del runtime Basalt, que la propia model card advierte que cada repositorio lleva su propia licencia de pesos.
- Riesgo de alucinacion: con 0,6B parametros, la tasa de errores factuales es alta en tareas abiertas; no es adecuado para dominios que requieran precision sin verificacion.
- Contexto e idiomas no documentados: no se puede asumir soporte multilingue ni una ventana de contexto concreta sin consultar el modelo upstream.
- Portabilidad limitada: el formato MLX solo se ejecuta en Apple Silicon; para otros entornos hay que reconvertir pesos.
- Modelo de muy baja popularidad (43 descargas, 0 likes): no hay validacion comunitaria ni issues conocidos que permitan evaluar su fiabilidad en produccion.
- La model card incluye enlaces a terceros (Basalt, bas-alt.vercel.app) que deben tratarse como contenido no verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/Qwen3-0.6B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-0.6B
- Runtime Basalt (GitHub, v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Runtime Basalt (GitHub, v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Web de Basalt: https://bas-alt.vercel.app
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- Lanzador en un clic: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3-0.6B&role=chat
- Indice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
