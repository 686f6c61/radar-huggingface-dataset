# cyttic/trocr-mix-font00-s42

## Resumen

`cyttic/trocr-mix-font00-s42` es un modelo de reconocimiento optico de caracteres (OCR) basado en la arquitectura TrOCR (vision-encoder-decoder) y publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (fine-tuning) del checkpoint `cyttic/exp2-frozen-benyehuda-cont`, orientado a la transcripcion de texto en imagenes a texto plano (pipeline `image-text-to-text`).

El modelo cuenta con aproximadamente 299,5 millones de parametros y un repositorio de 3,6 GB en formato safetensors. Su relevancia practica radica en que ofrece metricas de error muy bajas en el conjunto de evaluacion declarado por el autor: CER de 0,0228 y WER de 0,0647, lo que lo hace util para tareas de digitalizacion de documentos con tipografias concretas (el nombre sugiere un entrenamiento mixto con la fuente "font00").

La ficha se elabora a partir de la informacion disponible en el Hub; la model card del autor esta generada automaticamente y contiene campos sin completar ("More information needed"), por lo que varios detalles de entrenamiento y uso no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, familia `vision-encoder-decoder` de Transformers) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema encoder-decoder para OCR: un encoder de vision procesa la imagen del texto y un decoder autorregresivo genera la secuencia de caracteres. El checkpoint parte de `cyttic/exp2-frozen-benyehuda-cont`, lo que indica un ajuste fino sobre un modelo previo del mismo autor, presumiblemente continuado sobre un corpus hebreo (por el sufijo "benyehuda"), aunque este extremo no esta confirmado en la informacion disponible.

Los hiperparametros declarados en la model card son: learning rate de 2e-05, batch de entrenamiento de 8 con acumulacion de gradiente de 2 (batch total 16), optimizador AdamW fused con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal con 4650 pasos de warmup, 3 epocas y semilla 42. El entrenamiento se ejecuto con Transformers 5.15.0, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2. No se documenta el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO (no aplica en un modelo OCR de este tipo).

## Capacidades

- Reconocimiento optico de caracteres: conversion de imagenes de texto en cadenas de texto (pipeline `image-text-to-text`).
- Transcripcion de lineas o regiones de texto con metricas de error bajas en el conjunto de evaluacion (CER 0,0228; WER 0,0647).
- Generacion autoregresiva de texto a partir de la representacion visual (encoder-decoder).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo "thinking".
- No se documentan capacidades multimodales mas alla de imagen a texto ni soporte de audio.
- Capacidades multilingues: no disponible (los idiomas no estan declarados; el nombre del checkpoint base sugiere hebreo, sin confirmar).

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo transcribe imagenes de texto a texto plano con un CER del 2,28 %, adecuado para pipelines de archivo y gestion documental donde se requiere alta fidelidad en la lectura.
- Extraccion de texto en formularios y facturas: al operar sobre regiones recortadas de imagen, puede alimentar pipelines de extraccion de campos combinados con reglas o post-procesado.
- Procesamiento de corpus historicos o literarios: el checkpoint base asociado a "benyehuda" sugiere uso en digitalizacion de textos en hebreo, aunque la confirmacion del idioma no esta disponible.
- OCR en entornos de investigacion: util para experimentos de reconocimiento de tipografias especificas (el identificador "font00" apunta a un entrenamiento centrado en una fuente concreta).
- Automatizacion de lectura de etiquetas y tickets: con imagenes de baja resolucion y texto impreso, el modelo puede integrarse en flujos de captura de datos.
- Evaluacion comparativa de modelos OCR: sirve como referencia con metricas CER/WER publicadas para contrastar con otros motores de OCR en el mismo dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluacion):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,4231 |
| CER | 0,0228 |
| WER | 0,0647 |

Evolucion durante el entrenamiento (seleccion de pasos):

| Paso | Epoca | Validation Loss | CER | WER |
|---|---|---|---|---|
| 2000 | 0,1290 | 2,2019 | 0,2139 | 0,4353 |
| 10000 | 0,6452 | 0,9551 | 0,0663 | 0,1667 |
| 20000 | 1,2903 | 0,6199 | 0,0368 | 0,0999 |
| 30000 | 1,9355 | 0,4941 | 0,0275 | 0,0753 |
| 40000 | 2,5806 | 0,4379 | 0,0237 | 0,0668 |
| 46500 | 3,0 | 0,4231 | 0,0228 | 0,0647 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el model-index del autor esta vacio (`results: []`).

## Requisitos de hardware

- VRAM estimada para inferencia: con 299,5 millones de parametros, en precision completa (fp32) el modelo ocupa aproximadamente 1,2 GB de pesos; en fp16/bf16, unos 0,6 GB. Sumando activaciones y overhead de inferencia, se estima un consumo de 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, incluso en GPUs con 4-6 GB de VRAM en fp16.
- Opciones de despliegue: Transformers (libreria declarada), con soporte de `endpoints_compatible` en el Hub; no se documentan conversiones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-mix-font00-s42 | 299,5 M | no disponible | CER 0,0228 / WER 0,0647 | cc-by-nc-sa-4.0 | Hugging Face |
| TrOCR (Microsoft, base/large) | ~334 M (base) / ~558 M (large) | no disponible | no disponible en esta ficha | MIT (segun publicacion original) | Hugging Face |
| Modelos OCR alternativos (Tesseract, EasyOCR) | no aplica (no transformer) | no aplica | no disponible | Apache 2.0 / MIT | repositorios publicos |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada en esta busqueda y se indican solo como referencia de categoria; no se dispone de cifras verificadas para una comparacion numerica directa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion expresa; ademas, obliga a compartir bajo la misma licencia las obras derivadas.
- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed"), por lo que no hay documentacion sobre el dataset de entrenamiento, el dominio de aplicacion ni las limitaciones declaradas por el autor.
- El idioma y la tipografia de entrenamiento no estan confirmados; el rendimiento fuera del dominio (otras fuentes, otros idiomas, imagenes ruidosas) es desconocido.
- Riesgo de alucinacion en OCR: como todo modelo generativo, puede producir caracteres o palabras plausibles que no aparecen en la imagen, especialmente con texto degradado o baja resolucion.
- No se documenta el comportamiento con texto manuscrito, tablas, formulas o layouts complejos.
- No se dispone de informacion sobre sesgos, robustez frente a dominios adversos ni evaluacion fuera del conjunto de validacion declarado.
- Para produccion, conviene validar con un conjunto propio y considerar post-procesado (correccion ortografica, diccionarios) para mitigar errores de transcripcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-mix-font00-s42
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
