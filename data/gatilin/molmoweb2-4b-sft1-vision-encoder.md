# gatilin/molmoweb2-4b-sft1-vision-encoder

## Resumen

MolmoWeb 2 4B SFT stage 1 vision encoder es un componente extraido de forma no oficial del modelo multimodal `allenai/molmoweb2_4B_stage1`, publicado por el usuario gatilin en Hugging Face. No se trata de un modelo completo, sino de un subconjunto de pesos correspondiente exclusivamente al codificador visual y al merger del modelo original: 297 tensores bajo el prefijo `model.visual.*`, con un total de 333.514.240 parametros y un tamano de repositorio de 0,7 GB. El modelo de lenguaje y el pipeline de inferencia multimodal completo no estan incluidos.

El componente se presenta como un vision encoder para extraccion de caracteristicas de imagen (`image-feature-extraction`), pensado para integrarse en el codigo oficial de Transformers mediante la clase `Qwen3_5VisionModel`. Su interes es practico: permite reutilizar la torre visual de MolmoWeb 2 4B de forma aislada, sin cargar el modelo completo, para tareas de representacion visual, prototipado o investigacion de arquitecturas multimodales.

Es relevante ahora porque los componentes extraidos de modelos grandes facilitan el estudio y la reutilizacion modular de arquitecturas multimodales bajo licencia Apache 2.0. No obstante, su naturaleza no oficial y la ausencia de validacion end-to-end limitan su uso en produccion sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (componente visual de Qwen3.5, clase `Qwen3_5VisionModel`) con patch embedder, bloques transformer y merger visual |
| Parametros totales | 333.514.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente visual; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente corresponde a la torre visual del modelo `allenai/molmoweb2_4B_stage1`, extraida en la revision `734667a9932b4b2ed649ef81c605401d0d61b83c`. Incluye 297 tensores fuente bajo `model.visual.*`: el patch embedder visual, los bloques transformer y el merger visual. Los nombres de tensor y los valores almacenados se preservan respecto al original. La clase oficial de Transformers utilizada para cargarlo es `Qwen3_5VisionModel`, lo que sugiere una arquitectura de vision transformer compatible con la familia Qwen3.5.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO en la informacion proporcionada. El autor indica que los buffers no persistentes de RoPE se reconstruyen deterministicamente en el loader, ya que no forman parte del checkpoint. La validacion realizada consiste en un smoke test en CPU con FP32 sobre una imagen de COCO128 redimensionada a 64 × 64, usando los ajustes de patch, normalizacion y merge del modelo fuente, con salidas finitas. Esta prueba no cubre el presupuesto de pixeles por defecto del procesador de imagen completo, video, modelo de lenguaje ni calidad end-to-end.

## Capacidades

- Extraccion de caracteristicas visuales a partir de imagenes, mediante el codificador visual y el merger.
- Generacion de embeddings visuales utilizables como entrada a un modelo de lenguaje multimodal (no incluido en este repositorio).
- Procesamiento de imagenes con el procesador y la configuracion visual del modelo fuente (`source_config.json`, `preprocessor_config.json`).
- Integracion con la clase oficial `Qwen3_5VisionModel` de Transformers mediante el helper `load_visual`.
- No responde preguntas por si mismo, no realiza recuperacion multimodal ni reproduce el comportamiento completo del modelo original.
- No se documentan capacidades de tool calling, agentes, multilingueismo, thinking mode, audio ni video en este componente.

## Casos de uso

- Investigacion de arquitecturas multimodales: cargar solo la torre visual para estudiar representaciones internas, attention maps o el comportamiento del merger sin el coste de cargar el modelo completo de 4B.
- Prototipado de pipelines de vision-lenguaje: usar el encoder como extractor de features y emparejarlo con un LLM propio para experimentar con arquitecturas de conexion visual-texto.
- Extraccion de embeddings de imagen para sistemas de recuperacion o clustering visual, aprovechando la representacion producida por el merger.
- Benchmarking de componentes: comparar la calidad de las features visuales de MolmoWeb 2 frente a otros encoders (CLIP, SigLIP) en tareas de clasificacion o similitud, siempre con validacion propia.
- Educacion y divulgacion: analizar de forma aislada como se estructura un vision transformer con patch embedder, bloques y merger en la familia Qwen3.5.
- Base para fine-tuning de la torre visual en tareas especificas de dominio, partiendo de pesos preentrenados bajo Apache 2.0, asumiendo la necesidad de validar el componente antes de usarlo.
- Integracion en entornos con recursos limitados: al ocupar 0,7 GB, permite experimentar con la parte visual sin desplegar el modelo multimodal completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es un smoke test en CPU FP32 con una imagen de COCO128 a 64 × 64, cuyas salidas fueron finitas, sin metricas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP32 para los pesos del componente; en FP16/BF16 en torno a 0,35 GB, mas memoria para activaciones segun resolucion de imagen y batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para pruebas; A100, H100 o RTX 4090 no son necesarias para este componente aislado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1660, RTX 3060, RTX 4090) e incluso en CPU para pruebas reducidas.
- Opciones de despliegue: carga mediante Transformers con la clase `Qwen3_5VisionModel` y el helper `load_visual`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo completo.
- Latencia y throughput: no disponibles. El unico dato es que el smoke test en CPU proceso una imagen de 64 × 64 correctamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/molmoweb2-4b-sft1-vision-encoder | 333,5 M (solo vision) | no aplica | no disponible | apache-2.0 | Hugging Face, no oficial |
| allenai/molmoweb2_4B_stage1 (modelo completo) | ~4 B (aproximado por nombre) | no disponible | no disponible | apache-2.0 | Hugging Face, oficial |
| Encoders visuales tipo CLIP/SigLIP | variable (decenas a cientos de millones) | no aplica | ampliamente benchmarkeados | variable | amplia |

La comparacion con encoders visuales estandar no es directa, ya que este componente esta disenado para integrarse con un LLM concreto y no se han publicado metricas propias.

## Limitaciones y advertencias

- Componente no oficial: no es un release de los autores originales de MolmoWeb 2, sino una extraccion independiente; puede no coincidir exactamente con el comportamiento del modelo fuente.
- No incluye el modelo de lenguaje ni el pipeline multimodal completo: no puede responder preguntas ni realizar tareas end-to-end por si solo.
- Validacion limitada: solo se realizo un smoke test en CPU FP32 con una imagen de 64 × 64; no se cubre el presupuesto de pixeles por defecto, video, ni calidad de tarea.
- Procedencia parcialmente verificada: el autor indica que los metadatos del espejo en ModelScope coinciden con el SHA-256 y tamano del shard oficial de Hugging Face, pero los ficheros fuente completos no se descargaron ni hashearon de forma independiente.
- Riesgo de sesgos y alucinacion: no evaluado en este componente; los sesgos del modelo fuente no estan documentados en la informacion disponible.
- Limitaciones de idioma y contexto: no disponibles; al ser un encoder visual, no aplica contexto de texto.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card y LICENSE del modelo fuente para los terminos completos y la atribucion.
- Para produccion: requiere validacion propia de calidad, integracion con el procesador de imagen correcto y verificacion de compatibilidad con la version de Transformers usada.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/molmoweb2-4b-sft1-vision-encoder
- Modelo fuente: https://huggingface.co/allenai/molmoweb2_4B_stage1
- Revision fuente: `734667a9932b4b2ed649ef81c605401d0d61b83c`
- Ficheros de referencia en el repo: `source_config.json`, `preprocessor_config.json`, `extraction.json`, `tensor_mapping.json`, `validation.json`, `requirements.txt`
