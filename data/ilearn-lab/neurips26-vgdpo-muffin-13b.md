# iLearn-Lab/NeurIPS26-VGDPO-Muffin-13B

## Resumen

VGDPO-Muffin-13B es un modelo multimodal de tipo vision-lenguaje desarrollado por iLearn-Lab (Shandong University y Southern University of Science and Technology) como artefacto de investigacion para el articulo "From Squeezing to Grounding: Visual Guided DPO for Multimodal Hallucination Mitigation", aceptado en NeurIPS 2026. Se trata de un fine-tuning del modelo base Yirany/Muffin-13B (13.628.976.128 parametros) mediante la tecnica Visual-Guided Direct Preference Optimization (VGDPO), cuyo objetivo es reducir las alucinaciones en modelos multimodales reforzando el anclaje visual durante la optimizacion de preferencias.

La innovacion principal del trabajo es el uso de perturbaciones visuales basadas en mosaicos (mosaic-based visual perturbations) como senal de contraste durante el entrenamiento DPO, junto con un objetivo opcional de contraste visual. El modelo conserva la arquitectura del Muffin-13B original (familia beit3_llava, segun los tags del repositorio), que combina un codificador visual BEiT-3 con un decoder de lenguaje de 13B, y se distribuye en formato safetensors con licencia Apache 2.0.

El modelo es relevante para investigadores que trabajan en mitigacion de alucinaciones multimodales y en tecnicas de alineacion tipo DPO aplicadas a vision-lenguaje. No obstante, su proposito es eminentemente academico: el repositorio tiene un volumen de descargas muy bajo (24) y no se han publicado resultados de benchmarks en la informacion disponible, por lo que no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en beit3_llava (codificador visual BEiT-3 + decoder de lenguaje), fine-tuning VGDPO sobre Yirany/Muffin-13B |
| Parametros totales | 13.628.976.128 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Yirany/Muffin-13B, un modelo multimodal de la familia beit3_llava que empareja un codificador visual BEiT-3 con un decoder de lenguaje de aproximadamente 13B parametros. Sobre esa base, iLearn-Lab aplica Visual-Guided Direct Preference Optimization (VGDPO), un marco de alineacion que sustituye el DPO estandar por una variante en la que las preferencias se construyen a partir de perturbaciones visuales en mosaico: la hipotesis es que, al forzar al modelo a distinguir entre respuestas correctas e incorrectas bajo distintas alteraciones de la imagen, se refuerza el anclaje visual y disminuye la tendencia a alucinar.

El entrenamiento utiliza el dataset helehan/topic-overwrite, segun los metadatos de la model card. VGDPO incorpora ademas un objetivo opcional de contraste visual. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron fases adicionales de RLHF o SFT mas alla del DPO visual. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto, heredadas del modelo base Muffin-13B.
- Descripcion de imagenes y respuesta a preguntas visuales (VQA) con enfasis en la fidelidad al contenido visual, objetivo declarado del fine-tuning VGDPO.
- Mitigacion de alucinaciones visuales: el entrenamiento DPO guiado visualmente busca reducir afirmaciones no sustentadas por la imagen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas soportados no se documentan.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Investigacion en mitigacion de alucinaciones: servir como punto de comparacion frente al modelo base Muffin-13B para medir el efecto de VGDPO en metricas de fidelidad visual (por ejemplo, CHAIR o POPE), ya que el modelo se publica precisamente como artefacto reproducible del articulo.
- Descripcion de imagenes con control de fidelidad: en pipelines de alt-text o catalogacion de imagenes donde una alucinacion (objeto inexistente, atributo erroneo) tiene coste alto, el anclaje visual reforzado por VGDPO es el objetivo del entrenamiento.
- Asistencia a personas con discapacidad visual: generacion de descripciones de escenas que prioricen lo realmente presente en la imagen, reduciendo la invencion de detalles.
- Analisis de documentos e imagenes tecnicas: extraccion de informacion de capturas, diagramas o fotografias donde la precision sobre el contenido visual es critica.
- Evaluacion de tecnicas de alineacion: uso como sujeto de estudio en experimentos que comparen DPO estandar frente a DPO guiado visualmente sobre la misma base de 13B.
- Prototipado academico de asistentes multimodales: despliegue en entornos de laboratorio para experimentar con prompting y evaluacion cualitativa antes de optar por modelos multimodales comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K, POPE, CHAIR ni metricas equivalentes para este checkpoint concreto; el articulo asociado (OpenReview DdP4SoPK7L) es la referencia a consultar para los resultados experimentales.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16/fp16, aproximadamente 27 GB solo para parametros (coincide con el tamano del repo, 27,3 GB); se necesita margen adicional para el codificador visual, activaciones y cache KV.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para inferencia en precision completa o bf16 sin cuantizar.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, 3090) en bf16; requeriria cuantizacion a 8 bits o inferior, que no se distribuye oficialmente y habria que generar.
- Opciones de despliegue: al ser un modelo beit3_llava, los frameworks habituales son los de la familia LLaVA (transformers con clases especificas, vLLM si existe soporte para la arquitectura, o TGI). llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGDPO-Muffin-13B (este) | 13,6B | no disponible | VLM con DPO guiado visual | Apache 2.0 | Hugging Face, 24 descargas |
| Yirany/Muffin-13B (base) | ~13B | no disponible | VLM beit3_llava sin VGDPO | no disponible en la informacion | Hugging Face |
| VGDPO-LLaVA-1.5-13B | ~13B | no disponible | VLM LLaVA-1.5 con VGDPO | no disponible en la informacion | Hugging Face (Tanh01) |
| VGDPO-LLaVA-1.5-7B | ~7B | no disponible | VLM LLaVA-1.5 con VGDPO | no disponible en la informacion | Hugging Face (Tanh01) |

Los dos ultimos son los otros checkpoints publicados por el mismo grupo de investigacion y constituyen la comparacion mas directa para evaluar el efecto de VGDPO a distintos tamanos y bases.

## Limitaciones y advertencias

- Modelo de investigacion: publicado como artefacto de un paper de NeurIPS 2026, con 24 descargas y sin benchmarks publicados en la informacion disponible; no hay evidencia independiente de su calidad en produccion.
- Riesgo de alucinacion: aunque VGDPO se disena para mitigarla, el modelo sigue siendo un VLM de 13B y puede generar afirmaciones no sustentadas por la imagen, especialmente en escenas complejas o imagenes de baja calidad.
- Sesgos: no documentados en la model card; al heredar los datos del modelo base y del dataset helehan/topic-overwrite, puede reproducir sesgos presentes en ellos.
- Idiomas: no se especifican los idiomas soportados; no debe asumirse un buen rendimiento en castellano sin evaluacion previa.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con entradas largas o multiples imagenes.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Yirany/Muffin-13B y los datos de entrenamiento pueden tener condiciones adicionales que conviene verificar antes de un despliegue comercial.
- Cuantizaciones: no se distribuyen versiones GGUF, AWQ ni GPTQ; el despliegue en hardware de consumo requiere trabajo adicional de conversion y validacion.

## Enlaces

- Hugging Face: https://huggingface.co/iLearn-Lab/NeurIPS26-VGDPO-Muffin-13B
- Modelo base: https://huggingface.co/Yirany/Muffin-13B
- Paper (OpenReview): https://openreview.net/pdf?id=DdP4SoPK7L
- Codigo: https://github.com/Liuwq-bit/VGDPO
- Checkpoint VGDPO-LLaVA-1.5-7B: https://huggingface.co/Tanh01/VGDPO-LLaVA-1.5-7B
- Checkpoint VGDPO-LLaVA-1.5-13B: https://huggingface.co/Tanh01/VGDPO-LLaVA-1.5-13B
- Checkpoint VGDPO-Muffin-13B (autor alternativo): https://huggingface.co/Tanh01/VGDPO-Muffin-13B
