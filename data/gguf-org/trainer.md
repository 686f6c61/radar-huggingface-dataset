# gguf-org/trainer

## Resumen

`gguf-org/trainer` es un conjunto de herramientas de entrenamiento (trainer packs) para crear adaptadores `pig_clip`, pequeñas redes puente que sustituyen al codificador de texto original de diversos modelos de difusión en el motor `ggk`. El repositorio no contiene un modelo de lenguaje generativo al uso, sino los materiales y la interfaz gráfica (GUI local en el navegador) para entrenar adaptadores que permiten prescindir de codificadores de texto pesados como T5-XXL (4,7B), Qwen3-VL-8B o el stack de texto LLaDA2-MoE de 16B.

El artefacto pesa aproximadamente 1,2 GB y declara 596.049.920 parámetros en formato safetensors, correspondientes a los componentes del estudiante (`pig_clip-f16.gguf`) y utilidades asociadas. La licencia es MIT y el proyecto se distribuye como paquete Python (`pip install gguf-trainer`) con backend local: nada se sube a la nube, los modelos y datasets se referencian por rutas del sistema de ficheros.

Su relevancia actual radica en la reducción de requisitos de hardware para pipelines de difusión: en lugar de cargar codificadores de texto de miles de millones de parámetros, el adaptador entrenado permite que un `pig_clip` compacto cumpla esa función en el motor `ggk`, manteniendo los codificadores de visión originales cuando la tarea lo requiere (edición de imagen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores puente (resampler con banco de queries y adaptador alineado a tokens) sobre `pig_clip`; GUI de entrenamiento con backend Python |
| Parametros totales | 596.049.920 (safetensors declarados) |
| Parametros activos | no disponible (no es un modelo MoE desplegable; los teachers MoE se usan solo para destilación) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 en los GGUF exportados (`pig_clip-f16.gguf`, adaptadores `-f16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptadores y estudiante), safetensors (artefacto del repo) |

## Arquitectura y entrenamiento

El proyecto entrena adaptadores que se insertan entre un codificador visual y el motor de difusión `ggk`. Se documentan cinco recetas (trainer packs): LLaDA-Image-Turbo (resampler de 256 queries, receta trainer8, sustituye el stack de texto LLaDA2-MoE de 16B), MageFlow-Edit (adaptador alineado a tokens con extensión de visión, receta trainer5, sustituye Qwen3-VL-4B-Instruct), Qwen-Image 2.1 (adaptador destilado del modelo completo de Hugging Face, con deepstack, posiciones de imagen M-RoPE y tap pre-norm, sustituye Qwen3-VL-8B-Instruct), Ming-Image 0.1 (resampler con banco de 256 filas de caption más un slot por token de prompt Ling, sembrado con PCA congelado de la tabla de embeddings Ling; el tokenizador Ling viaja dentro del GGUF del adaptador) y PixArt (resampler de 120 queries sembrado con los ids de token T5, receta trainer original).

El entrenamiento es de destilación: el estudiante es siempre `pig_clip-f16.gguf` y el teacher es el codificador de texto original descargado de Hugging Face (por ejemplo, `inclusionAI/LLaDA-Image-Turbo`, unos 33 GB, o `Qwen/Qwen3-VL-4B-Instruct`, unos 8,3 GB). El corpus combina datasets públicos de prompts (Stable Diffusion prompts, Midjourney prompts, DiffusionDB, VidProM) y ficheros propios `.txt`/`.jsonl`, con inyección de aproximadamente un 1 % de prompts vacíos para aprender el prompt vacío de CFG. Los packs de imagen añaden datasets de imagen (Flickr30k, COCO captions) y carpetas locales con captions opcionales; las instrucciones de edición se sintetizan a partir de los captions. Los hiperparámetros de referencia son editables: en LLaDA, anchura 1024, profundidad 6, 20k pasos, batch 32, lr 2e-4; en MageFlow, anchura 1024, profundidad 4, 20k pasos, batch 32. El pipeline se ejecuta como proceso separado (detached) y es reanudable tras reinicio.

## Capacidades

- Entrenamiento de adaptadores `pig_clip` para sustituir codificadores de texto en pipelines de difusión del motor `ggk`.
- Cinco recetas predefinidas: LLaDA-Image-Turbo, MageFlow-Edit, Qwen-Image 2.1, Ming-Image 0.1 (Design y Design-Layer) y PixArt.
- Soporte de texto-a-imagen y de edición de imagen (los adaptadores con extensión de visión se emparejan con codificadores visuales sin modificar: `mmproj-qwen3vl-4b-it-f16.gguf`, `mmproj-qwen3vl-8b-it-f16.gguf`, `pig_ming_vision-f16.gguf`, SigVQ opcional).
- Precomputación de shards del corpus, entrenamiento, exportación a GGUF y evaluación integrados en un pipeline por etapas con progreso y ETA.
- Descarga de materiales con reanudación y detección de ficheros ya presentes (en el proyecto, en el directorio de arranque, en `materials/` de otro proyecto o en `GGUF_TRAINER_MATERIALS`).
- Interfaz gráfica local en navegador (`http://127.0.0.1:8655/`) con pestañas de Setup, Train, Hardware, Logs y Output; nada se sube a servicios externos.
- Modo headless: `gguf-trainer download --project DIR`.
- Monitorización en vivo de pérdida, cosine y val-cosine, métricas y lecturas de GPU/CPU/RAM.

## Casos de uso

- Sustitución del codificador de texto en pipelines de texto-a-imagen: entrenar un adaptador para PixArt y evitar cargar T5-XXL (4,7B), reduciendo el consumo de memoria en el motor `ggk` manteniendo el tokenizador T5 en inferencia.
- Edición de imagen con MageFlow-Edit: entrenar el adaptador alineado a tokens con extensión de visión y emparejarlo con `mmproj-qwen3vl-4b-it-f16.gguf` para tareas de edición guiadas por instrucciones.
- Destilación de un codificador grande a uno compacto: usar Qwen-Image 2.1 como caso de destilación desde el modelo completo de Hugging Face (deepstack, M-RoPE, tap pre-norm) para obtener un adaptador que funcione con el codificador visual de 8B sin modificar.
- Investigación en destilación multimodal: comparar recetas (resampler de 256 queries frente a adaptador alineado a tokens) sobre el mismo estudiante `pig_clip` y medir el impacto en val-cosine y en la evaluación del GGUF exportado.
- Preparación de datasets de prompts e imágenes: combinar DiffusionDB, VidProM, Flickr30k y COCO captions con carpetas locales y captions para generar corpus de entrenamiento reproducibles dentro de un proyecto.
- Despliegue de adaptadores en producción con `ggk`: exportar el GGUF a la carpeta de modelos del motor y reutilizar el comando que la pestaña Output genera (botón Copy) para integrarlo en el flujo de inferencia.
- Automatización de entrenamientos en máquinas sin supervisión: lanzar el pipeline como proceso detached y reanudarlo tras un reinicio, con descargas que se reanudan donde se interrumpieron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los adaptadores; el estudiante `pig_clip-f16.gguf` y los adaptadores exportados son ficheros GGUF en f16 de tamaño reducido frente a los teachers.
- VRAM estimada para entrenamiento: depende del teacher. LLaDA-Image-Turbo requiere descargar unos 33 GB de materiales (codificador de texto, QueryFormer, text_projection, tokenizador) más el codificador SigVQ opcional de unos 2,4 GB; MageFlow requiere unos 8,3 GB de teacher. La GUI permite configurar presupuestos de memoria para el teacher.
- GPU recomendadas: no disponible en la información proporcionada; la pestaña Hardware lee GPUs vía `nvidia-smi` y torch, por lo que se espera soporte CUDA.
- Ajuste en GPU de consumo: no disponible; el tamaño del teacher (33 GB en LLaDA) hace improbable el entrenamiento completo en GPUs de consumo sin cuantización u offload, pero no se documentan cifras.
- Opciones de despliegue: el motor `ggk` para los adaptadores exportados; el entrenamiento se ejecuta mediante el backend Python local de `gguf-trainer`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (herramientas de entrenamiento de adaptadores para sustitución de codificadores de texto en pipelines de difusión).

## Limitaciones y advertencias

- No es un modelo de lenguaje: es una herramienta de entrenamiento y un conjunto de adaptadores; no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K).
- Los adaptadores son específicos de cada receta y del motor `ggk`; no son intercambiables entre packs sin reentrenar.
- Los adaptadores de LLaDA son solo de texto y deben emparejarse con el codificador visual SigVQ sin modificar para edición de imagen.
- El adaptador de Ming-Image incluye el tokenizador Ling dentro del GGUF; su sustitución requiere respetar el banco de queries y el sembrado PCA documentado.
- Dependencia de materiales externos de gran tamaño (hasta ~33 GB en LLaDA) y de rutas locales; la detección automática de ficheros puede requerir revisar `GGUF_TRAINER_MATERIALS`.
- Licencia MIT para el repositorio, pero los teachers descargados (LLaDA, Qwen3-VL, T5-XXL, Ling) tienen sus propias licencias que deben verificarse antes de uso comercial.
- No se documentan idiomas soportados ni sesgos; la calidad del adaptador depende de la composición del corpus (prompts públicos y captions), con riesgo de heredar sesgos de esas fuentes.
- Riesgo de sobreajuste a los datasets de prompts empleados; la evaluación se limita al `eval.json` del proyecto y a la evaluación del GGUF exportado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gguf-org/trainer
- Estudiante `pig_clip-f16.gguf`: https://huggingface.co/gguf-org/trainer/blob/main/pig_clip-f16.gguf
- Tokenizador del estudiante: https://huggingface.co/callgg/pig-clip-tokenizer
- Teacher LLaDA-Image-Turbo: https://huggingface.co/inclusionAI/LLaDA-Image-Turbo
- Teacher MageFlow: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio del motor `ggk`: https://github.com/gguf-org/ggk
- Captura de la GUI (Setup): https://raw.githubusercontent.com/gguf-org/ggk/master/media/trainer1.png
- Captura de la GUI (Train): https://raw.githubusercontent.com/gguf-org/ggk/master/media/trainer2.png
