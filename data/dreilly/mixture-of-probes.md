# dreilly/Mixture-of-Probes

## Resumen

Mixture of Probes (MoP) es un conjunto de checkpoints de investigacion publicados por Dominick Reilly y colaboradores (con afiliaciones que incluyen Sony AI, segun la autoria de Yuki Mitsufuji) para el articulo "Mixture of Probes: Learning with Privileged Modalities in Multimodal LLMs Through Probing", presentado en NeurIPS 2026. El modelo parte de VideoLLaMA3-7B-Image, un VLM de 7 mil millones de parametros de DAMO-NLP-SG, y lo adapta mediante LoRA junto con modulos de sondeo (probes) y proyectores especificos para cada modalidad.

El problema que aborda es el aprendizaje con modalidades privilegiadas: durante el entrenamiento se dispone de sensores adicionales (por ejemplo, profundidad o audio) que no estaran disponibles en inferencia. MoP entrena rutas de sondeo que destilan esa informacion privilegiada hacia la representacion del modelo base, de modo que en produccion el sistema puede funcionar con una unica modalidad de entrada (RGB egocentrico, RGB exocentrico, video silencioso o audio) manteniendo parte de la capacidad aprendida con las modalidades extra.

Se distribuyen dos checkpoints: `mop-adl` (orientado a actividades de la vida diaria, con entradas RGB egocentrica, RGB exocentrica o profundidad) y `mop-music` (con entrada de audio o video silencioso). El repositorio pesa 2,8 GB e incluye adaptadores LoRA y pesos de probes/proyectores, no el modelo base completo, que debe prepararse por separado. Es relevante para investigadores que trabajen en destilacion entre modalidades y en asistentes multimodales con sensores heterogeneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (base VideoLLaMA3-7B-Image) con adaptadores LoRA y modulos de sondeo (probes) por modalidad |
| Parametros totales | 7 mil millones (modelo base); el repo solo contiene adaptadores LoRA y pesos de probes/proyectores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en precision de entrenamiento; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (adaptadores LoRA y pesos de probes/proyectores); modelo base descargado aparte |

## Arquitectura y entrenamiento

El modelo se construye sobre VideoLLaMA3-7B-Image, un VLM que combina un codificador visual con un LLM de 7B. Sobre esa base, MoP anade adaptadores LoRA y un conjunto de "probes": modulos ligeros que se activan durante el entrenamiento para explotar modalidades privilegiadas (profundidad, audio) y que permiten que el modelo aprenda representaciones enriquecidas que luego se aprovechan cuando solo hay una modalidad estandar en inferencia. El checkpoint `mop-adl` cubre entradas RGB egocentrica, RGB exocentrica y profundidad; `mop-music` cubre audio y video silencioso.

La innovacion principal es el esquema de sondeo con modalidades privilegiadas: en lugar de requerir todos los sensores en produccion, el entrenamiento destila la informacion de las modalidades extra en el espacio latente del VLM. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF o DPO. El articulo esta publicado en NeurIPS 2026 y referenciado con el identificador arXiv 2607.08839.

## Capacidades

- Respuesta a preguntas sobre video (video-question-answering) y comprension multimodal.
- Procesamiento de RGB egocentrico (primera persona) y exocentrico (tercera persona).
- Entrada de profundidad en el checkpoint `mop-adl`.
- Entrada de audio y de video silencioso en el checkpoint `mop-music`.
- Aprendizaje con modalidades privilegiadas: uso de sensores extra en entrenamiento y despliegue con una sola modalidad.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico multi-paso.
- Capacidades multilingues: no disponibles.
- No se documenta modo de razonamiento explicito (thinking mode) ni salidas de audio.

## Casos de uso

- Investigacion en destilacion multimodal: usar `mop-adl` para estudiar como la profundidad en entrenamiento mejora la comprension de escenas con solo RGB en inferencia, comparando frente al modelo base.
- Asistentes de primera persona para actividades de la vida diaria: `mop-adl` responde preguntas sobre video egocentrico de wearables o gafas inteligentes donde solo hay camara RGB.
- Analisis de video musical o de contenido audiovisual: `mop-music` responde preguntas sobre audio o sobre video silencioso, util en catalogacion y busqueda de archivos multimedia.
- Robotica y navegacion asistida: el checkpoint con profundidad permite entrenar politicas o asistentes que en produccion solo disponen de camara monocular.
- Evaluacion comparativa de VLMs: servir como linea base de investigacion para medir el efecto de modalidades privilegiadas en tareas de VQA de video.
- Prototipado academico de asistentes multimodales: al ser adaptadores LoRA sobre un VLM de 7B, permite iterar con recursos moderados reutilizando el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio (2,8 GB) contiene solo adaptadores LoRA y pesos de probes/proyectores; el modelo base VideoLLaMA3-7B-Image debe descargarse por separado y anade varios GB.
- VRAM estimada para inferencia del modelo base de 7B: aproximadamente 14-16 GB en FP16/BF16; alrededor de 8-10 GB en cuantizacion de 8 bits y 5-6 GB en 4 bits, aunque no se documentan cuantizaciones oficiales para estos checkpoints.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a escala; RTX 4090 (24 GB) suficiente para inferencia en FP16 del base de 7B.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 8-12 GB, siempre que se adapte el pipeline de VideoLLaMA3.
- Opciones de despliegue: el flujo oficial usa los scripts del repositorio de codigo (`scripts/eval_adl.sh`, `scripts/eval_music.sh`) y `huggingface-cli` para descarga; no se documenta integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mixture of Probes (este) | 7B (base) + LoRA | no disponible | RGB ego/exo, profundidad, audio | no disponible | Hugging Face (adaptadores) |
| VideoLLaMA3-7B-Image | 7B | no disponible | Imagen/video | no disponible | Hugging Face |
| Qwen2.5-VL-7B | 7B | 128k (segun model card publica) | Imagen/video | Apache 2.0 (segun model card publica) | Hugging Face |
| LLaVA-OneVision-7B | 7B | 32k (segun model card publica) | Imagen/video | Apache 2.0 (segun model card publica) | Hugging Face |

Nota: los datos de Qwen2.5-VL y LLaVA-OneVision corresponden a sus model cards publicas; los de MoP y VideoLLaMA3 no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no hay informacion sobre licencia, por lo que el uso comercial no esta garantizado y debe verificarse antes de produccion.
- Solo se distribuyen adaptadores y probes; requiere descargar y preparar el modelo base VideoLLaMA3-7B-Image con el script del repositorio.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- No se documentan benchmarks ni evaluaciones independientes; el rendimiento real frente al base no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion inherente a los VLMs de 7B, especialmente en preguntas sobre video largo o audio ambiguo.
- Los checkpoints estan especializados por dominio (`mop-adl` para actividades diarias, `mop-music` para audio/musica); no son intercambiables sin reentrenamiento.
- Sin soporte documentado de tool calling ni agentes; no apto para pipelines que requieran function calling.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dreilly/Mixture-of-Probes
- Paper (arXiv): https://arxiv.org/abs/2607.08839
- Project page: https://dominickrei.github.io/Mixture-of-Probes/
- Modelo base: https://huggingface.co/DAMO-NLP-SG/VideoLLaMA3-7B-Image
