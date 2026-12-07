# gatilin/qwen4-35b-a3b-vision-encoder

## Resumen

`gatilin/qwen4-35b-a3b-vision-encoder` es un componente extraido de forma no oficial del modelo multimodal Qwen/Qwen4-35B-A3B. Concretamente, empaqueta la torre visual completa (el codificador de imagenes) junto con el merger que proyecta las caracteristicas visuales al espacio del modelo de lenguaje. No es un modelo autonomo: no genera texto, no responde preguntas y no reproduce el comportamiento del modelo original. Su utilidad es permitir reutilizar el front-end visual de Qwen4-35B-A3B en pipelines propios de extraccion de caracteristicas, investigacion o ensamblaje de sistemas multimodales a medida.

El paquete contiene 333 tensores bajo el prefijo `model.visual.*`, que incluyen el patch embedder, los bloques transformer visuales y el merger, con nombres y valores preservados respecto al checkpoint fuente (revision `849378c8db0d4537b7c6731738147378729d8920`). El total de parametros almacenados es de 446.571.248 (unos 447 millones), lo que corresponde exclusivamente a la parte visual; el modelo de lenguaje y el pipeline multimodal completo no estan incluidos.

Es relevante para quienes necesitan el codificador visual de una familia Qwen4 MoE sin descargar el modelo completo de 35B parametros (con 3B activos en el mezclador de expertos), y para quien quiera estudiar o auditar la parte visual de forma aislada. La licencia es Apache 2.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual transformer (ViT) con patch embedder y merger, extraido de Qwen4-35B-A3B; clase oficial `Qwen4MoeVisionModel` |
| Parametros totales | 446.571.248 (solo componente visual) |
| Parametros activos | no disponible (el componente no es MoE; el MoE pertenece al modelo de lenguaje no incluido) |
| Longitud de contexto | no disponible (depende del presupuesto de pixeles del procesador de imagen fuente) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el componente es visual, sin capacidades linguisticas propias) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (333 tensores `model.visual.*`), con `extraction.json`, `tensor_mapping.json`, `validation.json`, `source_config.json` y `preprocessor_config.json` |

## Arquitectura y entrenamiento

El componente es la torre visual de un modelo multimodal Qwen4-35B-A3B. Incluye el patch embedder (que convierte la imagen en tokens de parche), los bloques transformer visuales y el merger que alinea las caracteristicas visuales con la dimension de entrada del modelo de lenguaje. No se ha entrenado de forma independiente: los pesos son los del checkpoint fuente, extraidos y remapeados sin modificar valores. El loader reconstruye los buffers RoPE no persistentes (deterministas) que no forman parte del checkpoint.

La validacion documentada incluye una prueba de humo en CPU con FP32 sobre una imagen de COCO128 redimensionada a 64 x 64 usando el patch, la normalizacion y la configuracion de merge del modelo fuente; las salidas fueron finitas. El autor advierte que esta prueba a resolucion reducida no cubre el presupuesto de pixeles por defecto del procesador de imagen completo, ni video, ni el modelo de lenguaje, ni la calidad end-to-end de tareas. No se documentan datos de entrenamiento, numero de tokens ni etapas de RLHF/DPO para este componente (pertenecen al modelo fuente, no incluido).

## Capacidades

- Extraccion de caracteristicas visuales: produce embeddings de imagen a partir de los parches y el merger, aptos para tareas de retrieval, clasificacion o alineamiento multimodal.
- Integracion con la clase oficial `Qwen4MoeVisionModel` de Transformers mediante el helper `load_visual`.
- Uso como front-end visual en pipelines multimodales propios, combinado con un modelo de lenguaje externo.
- Compatibilidad con el procesador de imagen y la configuracion visual del modelo fuente (`preprocessor_config.json`, `source_config.json`).
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes ni capacidades multilingues por si mismo.
- No incluye modo thinking, audio ni el pipeline multimodal completo.

## Casos de uso

- Investigacion de representaciones visuales: cargar el codificador aislado para estudiar como Qwen4-35B-A3B codifica imagenes, sin el coste de memoria del modelo de lenguaje de 35B parametros.
- Ensamblaje de sistemas multimodales a medida: usar el codificador como extractor de caracteristicas y conectar su salida a un LLM propio (por ejemplo, un proyector y un modelo de texto de otra familia) para construir un pipeline VLM personalizado.
- Extraccion de embeddings para busqueda visual: generar vectores de imagen y almacenarlos en un indice vectorial para recuperacion por similitud, dado que el componente aisla la parte visual.
- Auditoria y verificacion de pesos: el repo incluye `tensor_mapping.json` y `extraction.json` con SHA-256 y mapeo de tensores, lo que facilita comprobar la fidelidad de la extraccion frente al checkpoint fuente.
- Prototipado en CPU o GPUs modestas: con 447M parametros, el componente se puede ejecutar en entornos con recursos limitados para pruebas de integracion del procesador de imagen y del merge.
- Docencia y experimentacion con arquitecturas ViT+merger: sirve como ejemplo real de como se estructura la torre visual de un modelo MoE multimodal de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es una prueba de humo en CPU FP32 con una imagen de COCO128 a 64 x 64 cuyas salidas fueron finitas; no se reportan metricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: el componente tiene 446.571.248 parametros; en FP32 son aproximadamente 1,8 GB, en FP16/BF16 unos 0,9 GB. El tamano del repo es de 0,9 GB, coherente con pesos de 16 bits.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para inferencia en precision media; una RTX 3060, RTX 4060, RTX 4090 o superior son suficientes. Para lotes grandes o resoluciones altas, A100/H100 aportan margen.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: el autor indica cargar mediante el helper `load_visual` y la clase oficial `Qwen4MoeVisionModel` de Transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este componente aislado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros codificadores visuales extraidos (por ejemplo, de familias Qwen-VL o LLaVA) ni con ViT independientes como SigLIP o CLIP. Tampoco se ofrecen datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: no responde preguntas, no hace retrieval multimodal ni reproduce el comportamiento completo de Qwen4-35B-A3B.
- Exportacion no oficial: no es un lanzamiento de los autores originales; el autor del repo es un tercero.
- Validacion limitada: la prueba de humo usa una imagen a 64 x 64 y no cubre el presupuesto de pixeles por defecto, video, el modelo de lenguaje ni la calidad end-to-end.
- Los ficheros fuente completos no se descargaron ni hashearon de forma independiente; solo se verifico el mirror de ModelScope y la lectura de rangos seleccionados.
- Riesgo de sesgos y alucinacion: los sesgos del codificador visual heredan los del modelo fuente, no documentados en esta ficha; al no generar texto, el riesgo de alucinacion textual no aplica directamente, pero las representaciones pueden reflejar sesgos del dataset de entrenamiento original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe consultar la model card y LICENSE del modelo fuente para los terminos completos.
- Advertencia para produccion: al ser un componente aislado y no oficial, no se recomienda como sustituto del modelo multimodal completo en sistemas que requieran respuestas fiables; usar solo en pipelines controlados y con validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/qwen4-35b-a3b-vision-encoder
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision fuente citada: `849378c8db0d4537b7c6731738147378729d8920` (en el repo del modelo base)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
