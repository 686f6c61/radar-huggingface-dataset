# Lucasgitguy-co/Ultimate-OCR-v2

## Resumen

Ultimate-OCR-v2 es un ajuste fino (fine-tune) del modelo Xiaomi-OCR-0-Mirage, desarrollado por Lucasgitguy-co, orientado al reconocimiento de texto en campos recortados de formularios escaneados en ingles. El modelo resuelve un problema concreto: la transcripcion fiable de campos individuales en documentos estructurados (formularios), donde la precision caracter a caracter es critica. Se distribuye bajo licencia Apache 2.0 y con un total de 852.985.920 parametros segun los pesos en safetensors.

El modelo parte de la familia Qwen3.5 (tag `qwen3_5`) y se entrena sobre el dataset FUNSD mediante LoRA de rango 8 aplicado a las capas de lenguaje del modelo base. El pipeline declarado es image-text-to-text, es decir, entrada de imagen con salida de texto. El repositorio ocupa 1,7 GB e incluye el modelo fusionado, el procesador, scripts de inferencia, evaluacion y predicciones.

La relevancia actual del modelo radica en su mejora medible frente al modelo base en la tarea de transcripcion de campos: reduce el character error rate del 5,77% al 3,79% y eleva el exact match del 64,5% al 74,5% sobre 200 campos reservados de 50 paginas del conjunto de test de FUNSD. Es, por tanto, una especializacion acotada y verificable, no un modelo OCR generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5, tag `qwen3_5`) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (quants dinamicos calibrados), MLX; safetensors en el repo original |
| Idiomas soportados | no disponible (entrenado sobre formularios escaneados en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (original), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un fine-tune del reconocedor Xiaomi-OCR-0-Mirage, que a su vez pertenece a la familia Qwen3.5 con pipeline image-text-to-text. El entrenamiento se realizo con LoRA de rango 8 sobre las capas de lenguaje del modelo base, partiendo de recortes de campos de formularios escaneados en ingles del dataset FUNSD. La estrategia de destilacion es destacable: MiniCPM-OCR-1.0 transcribe cada recorte de entrenamiento y, cuando su transcripcion coincide caracter a caracter con la anotacion humana tras eliminar espacios en blanco, el modelo alumno aprende esa transcripcion (incluidos los saltos de linea); cuando discrepan, el alumno aprende la referencia humana y revisa ese campo una vez.

El profesor (MiniCPM-OCR-1.0) coincidio con la anotacion humana en 768 de 894 campos de entrenamiento. El pipeline de entrenamiento se ejecuta en Modal sobre una unica GPU A10G con timeout de dos horas por funcion, y almacena etapas completadas y checkpoints del optimizador en el volumen `ultimate-ocr-v2`. El script de inferencia original de Mirage aporta el prompt, la preparacion de imagen y las bounding boxes opcionales. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de texto (OCR) en recortes de campos de formularios escaneados en ingles.
- Transcripcion caracter a caracter con preservacion de saltos de linea.
- Deteccion opcional de bounding boxes (requiere `rapidfuzz`, `huggingface_hub` y `cactus-compute 4.2.0`).
- Parsing de pagina completa mediante la tarea `doc` del script de inferencia.
- Inferencia conversacional (tag `conversational`) a traves del pipeline image-text-to-text.
- Decodificacion greedy para transcripcion determinista.
- Soporte de backend `transformers` en el script incluido.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni vision general mas alla del OCR de documentos.

## Casos de uso

- Digitalizacion de formularios administrativos: el modelo transcribe campos recortados de formularios escaneados con un character error rate del 3,79% y un exact match del 74,5%, adecuado para pipelines de extraccion semiestructurada donde se valida posteriormente cada campo.
- Procesamiento por lotes de archivos historicos: al estar entrenado sobre FUNSD (formularios escaneados con ruido), es apropiado para digitalizar lotes de documentos con calidad de escaneo variable.
- Extraccion de campos con bounding boxes: usando el modo `--json` se obtienen coordenadas de los campos detectados, util para reconstruir la estructura del formulario en un sistema de gestion documental.
- Preprocesado para RAG documental: la transcripcion de campos alimenta indices de busqueda sobre documentos escaneados sin capa de texto.
- Validacion de pipelines OCR existentes: sirve como referencia especializada para comparar contra motores OCR comerciales en la tarea concreta de campos de formulario en ingles.
- Despliegue en entornos con recursos limitados: con 852 millones de parametros y variantes GGUF y MLX, puede ejecutarse en hardware de consumo y en Apple Silicon para tareas de OCR por lotes.
- Fine-tuning posterior: el repositorio incluye scripts de entrenamiento y la carpeta `training/` documenta como reajustar el modelo a otros dominios de formularios.

## Benchmarks y rendimiento

Resultados sobre 200 campos reservados de 50 paginas del conjunto de test de FUNSD:

| Modelo | Character error rate | Exact match |
|---|---:|---:|
| Xiaomi-OCR-0-Mirage (base) | 5,77% | 64,5% |
| Ultimate-OCR-v2 | 3,79% | 74,5% |

El informe incluye character error rate sensible a mayusculas y exact match tras normalizacion de espacios. Estas metricas miden unicamente transcripcion de campos; el orden de lectura de pagina completa, la deteccion de cajas, tablas, formulas y OCR multilingue requieren benchmarks separados segun la propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 852.985.920 parametros, en precision completa (fp16) el peso ronda 1,7 GB, por lo que la VRAM necesaria es modesta y depende del backend y de la resolucion de imagen.
- GPU recomendadas: el entrenamiento se ejecuto en una unica NVIDIA A10G; para inferencia son suficientes GPUs de gama media.
- Cabe en GPU de consumo: si, dado el tamano del modelo; las variantes GGUF y MLX permiten ejecucion en GPUs de consumo y en Apple Silicon.
- Opciones de despliegue: `transformers` (backend documentado en el script `mirage_ocr.py`), GGUF (via llama.cpp u Ollama, con quants dinamicos calibrados), MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Dependencias documentadas: Torch 2.14.0, torchvision 0.29.0, Transformers 5.22.1 y Pillow; para bounding boxes, `rapidfuzz`, `huggingface_hub` y `cactus-compute 4.2.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER / exact match (FUNSD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-v2 | 852.985.920 | no disponible | 3,79% / 74,5% | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| Xiaomi-OCR-0-Mirage | no disponible | no disponible | 5,77% / 64,5% | no disponible | HF (modelo base) |
| MiniCPM-OCR-1.0 | no disponible | no disponible | no disponible (usado como profesor) | no disponible | HF (openbmb) |

No se dispone de datos de benchmarks de MiniCPM-OCR-1.0 en la informacion proporcionada; solo consta su uso como modelo profesor en la destilacion.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre formularios escaneados en ingles (FUNSD); el rendimiento en otros idiomas no esta validado.
- Las metricas publicadas cubren solo transcripcion de campos recortados; no hay benchmarks de orden de lectura de pagina completa, deteccion de cajas, tablas, formulas ni OCR multilingue.
- El exact match del 74,5% implica que aproximadamente uno de cada cuatro campos no se transcribe de forma exacta, por lo que se recomienda validacion humana o post-procesado en produccion.
- Riesgo de alucinacion en campos con texto degradado o ilegible no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados; al derivar de un dataset de formularios en ingles, puede presentar sesgo hacia tipografias y estructuras de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero el script de inferencia, LICENSE y NOTICE incluidos provienen del repositorio Xiaomi-OCR-0-Mirage y deben revisarse por separado.
- El modelo base Xiaomi-OCR-0-Mirage no tiene licencia declarada en la informacion disponible, lo que conviene verificar antes de un despliegue comercial.
- El entrenamiento depende de Modal y de un volumen concreto (`ultimate-ocr-v2`); la reproducibilidad requiere acceso a esa infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage
- Modelo profesor: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Dataset FUNSD: https://guillaumejaume.github.io/FUNSD/
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v2
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
