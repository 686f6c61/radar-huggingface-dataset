# goodmai/gemma-4-26B-A4B-it-qat-4bit

## Resumen

Gemma-4-26B-A4B-it-qat-4bit es una cuantizacion de 4 bits del modelo multimodal Gemma 4 en su variante instruct, publicada por el usuario goodmai como espejo del repositorio original de mlx-community. El modelo base es un transformer disperso de tipo mixture-of-experts (MoE) con 25.805.936.206 parametros totales y aproximadamente 4.000 millones de parametros activos por token, tal como indica el sufijo A4B. Esta pensado para inferencia en Apple Silicon mediante la libreria MLX y su ecosistema mlx-vlm, que anade capacidad de procesamiento de imagen y texto.

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo artefacto: arquitectura MoE de gran tamano total, cuantizacion QAT (quantization-aware training) a 4 bits y ejecucion nativa en hardware de Apple sin Python. El repositorio ocupa 15,6 GB en safetensors, un tamano coherente con 26.000 millones de parametros a 4 bits mas las cabezas de vision. El pipeline declarado es image-text-to-text, lo que lo situa en la categoria de modelos vision-language conversacionales.

No obstante, la informacion disponible es muy limitada: la model card es practicamente un duplicado de la del repositorio upstream y no aporta datos sobre contexto, licencia, composicion del dataset ni resultados de evaluacion. Todo lo que sigue se limita a lo que puede inferirse de los metadatos, los tags y el contenido citado, y se marca explicitamente como no disponible aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), segun tags y nombre del modelo |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4.000 millones (inferido del sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (QAT, quantization-aware training) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 15,6 GB |
| Pipeline | image-text-to-text |
| Libreria de inferencia | mlx / mlx-vlm |

## Arquitectura y entrenamiento

El modelo es una variante de Gemma 4 con arquitectura mixture-of-experts: de los 25.800 millones de parametros totales, solo un subconjunto de aproximadamente 4.000 millones se activa por token, lo que reduce el coste computacional por paso de decodificacion manteniendo una capacidad de representacion propia de un modelo mucho mayor. Al tratarse de un modelo image-text-to-text, incorpora un codificador visual que proyecta las imagenes al espacio de embeddings del transformer de lenguaje, permitiendo conversaciones multimodales.

La cuantizacion es de tipo QAT a 4 bits, es decir, el modelo fue entrenado teniendo en cuenta el ruido de cuantizacion, lo que en teoria preserva mejor la calidad que una cuantizacion post-entrenamiento agresiva. No consta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Comprension de imagenes y respuesta en texto (image-text-to-text), segun el pipeline declarado.
- Razonamiento y respuesta a instrucciones en su variante instruct (sufijo it).
- Capacidad de ejecucion nativa en Apple Silicon mediante MLX, sin dependencia de Python en el caso del runtime Basalt.
- No consta soporte explicito de tool calling ni function calling en la informacion disponible.
- No consta soporte de agentes o razonamiento multi-paso documentado.
- Capacidades multilingues limitadas al ingles segun el campo language.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo puede recibir una imagen y generar una descripcion o responder preguntas sobre ella, ejecutandose en un Mac con Apple Silicon mediante mlx-vlm, lo que evita enviar datos visuales a servicios externos.
- Asistente conversacional de escritorio: con 26.000 millones de parametros totales y unos 4.000 millones activos, es viable mantener conversaciones multi-turno en un portatil de gama alta con memoria unificada suficiente, usando el runtime Basalt o mlx-vlm.
- Prototipado de aplicaciones vision-language: al ser un modelo image-text-to-text cuantizado a 4 bits, sirve para validar pipelines de captioning, VQA o extraccion de informacion de documentos sin necesidad de GPUs dedicadas.
- Investigacion sobre eficiencia de MoE: el modelo permite estudiar el equilibrio entre parametros totales y activos en hardware de consumo, comparando latencia y calidad frente a modelos densos de tamano similar.
- Automatizacion de tareas de accesibilidad: generacion de descripciones alternativas de imagenes para lectores de pantalla, ejecutada localmente en el dispositivo del usuario.
- Evaluacion de cuantizacion QAT: util como referencia para medir la degradacion de calidad de un modelo multimodal a 4 bits frente a su version en precision completa, en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 15,6 GB solo para los pesos en 4 bits, mas overhead de activaciones y cache KV; se recomienda un minimo de 18-20 GB de memoria disponible.
- Hardware objetivo: Apple Silicon con memoria unificada de 24 GB o superior (series M2 Pro/Max, M3 Pro/Max, M4 Pro/Max y equivalentes).
- No es un modelo pensado para GPUs NVIDIA de consumo en este formato: los pesos estan en safetensors para MLX, no en GGUF.
- Opciones de despliegue: mlx-vlm (Python) y Basalt v0.11.0 (runtime Swift nativo para macOS 27+).
- No consta soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| goodmai/gemma-4-26B-A4B-it-qat-4bit | 25,8 B | ~4 B | no disponible | no disponible | safetensors (MLX) |
| mlx-community/gemma-4-26B-A4B-it-qat-4bit | 25,8 B | ~4 B | no disponible | no disponible | safetensors (MLX) |
| Modelos densos de ~7 B en 4 bits | ~7 B | 7 B | variable | variable | GGUF / safetensors |

La comparativa directa con alternativas de la misma categoria no puede completarse con rigor porque no se dispone de datos de rendimiento ni de contexto del modelo evaluado. El unico comparable claro es su repositorio upstream en mlx-community, del que este es un espejo.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse presumiblemente con datos web en ingles, es esperable sesgo linguistico y cultural hacia ese idioma.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de descripcion de imagenes ambiguas o documentos densos.
- Idiomas soportados limitados al ingles segun los metadatos; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Licencia no disponible: no puede confirmarse el uso comercial permitido. Es imprescindible verificar la licencia del modelo base Gemma 4 antes de cualquier despliegue en produccion.
- La cuantizacion a 4 bits, aunque sea QAT, puede degradar tareas sensibles como OCR fino o razonamiento visual complejo.
- El repositorio es un espejo de terceros (goodmai) con solo 200 descargas y 0 likes; no es el canal oficial de distribucion.
- Dependencia del ecosistema MLX: no hay pesos GGUF ni soporte de motores de inferencia estandar, lo que limita el despliegue fuera de Apple Silicon.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/gemma-4-26B-A4B-it-qat-4bit
- Repositorio upstream: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit
- Runtime Basalt (GitHub, v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Demo de ejecucion en el navegador: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2Fgemma-4-26B-A4B-it-qat-4bit&role=chat
