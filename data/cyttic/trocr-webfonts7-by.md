# cyttic/trocr-webfonts7-BY

## Resumen

`cyttic/trocr-webfonts7-BY` es un modelo de reconocimiento optico de caracteres (OCR) basado en la arquitectura TrOCR (Vision Encoder Decoder), publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo base `cyttic/exp2-frozen-benyehuda-cont`, orientado a la transcripcion de texto en imagenes, presumiblemente de fuentes tipograficas web (segun el nombre "webfonts7-BY").

El modelo cuenta con aproximadamente 299,5 millones de parametros y se distribuye en formato safetensors dentro de la libreria `transformers`, con un tamano de repositorio de 3,6 GB. Su pipeline declarado es `image-text-to-text`, lo que lo situa en la categoria de modelos de vision-lenguaje especializados en lectura de texto en imagenes.

Su relevancia radica en que ofrece un punto de partida ya entrenado para tareas de OCR con metricas de error declaradas (CER de 0,0306 y WER de 0,0893 en el conjunto de evaluacion), aunque la documentacion del autor es muy escasa y la licencia CC-BY-NC-SA-4.0 restringe el uso comercial. Es un modelo de nicho, con solo 9 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Encoder Decoder (TrOCR) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR (Transformer-based Optical Character Recognition), que combina un codificador de vision (vision encoder) con un decodificador de texto (text decoder) en un esquema encoder-decoder. Esta arquitectura esta disenada especificamente para convertir imagenes que contienen texto en secuencias de texto transcrito.

El entrenamiento se realizo como ajuste fino del modelo `cyttic/exp2-frozen-benyehuda-cont` sobre un conjunto de datos que el autor describe como "unknown dataset" (conjunto desconocido). Los hiperparametros declarados incluyen una tasa de aprendizaje de 2e-05, tamano de lote de entrenamiento de 8 con 2 pasos de acumulacion de gradiente (lote total de 16), optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, planificador de tasa de aprendizaje lineal con 4650 pasos de calentamiento, y 3 epocas de entrenamiento con semilla 42. El entrenamiento se ejecuto durante 46.500 pasos, con una perdida final de validacion de 0,6263. Las versiones de framework utilizadas fueron Transformers 5.15.0, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card indica "More information needed" en esas secciones.

## Capacidades

- Reconocimiento optico de caracteres (OCR): transcribe texto presente en imagenes a texto plano, segun la arquitectura TrOCR y el pipeline `image-text-to-text`.
- Procesamiento de fuentes tipograficas: el nombre del modelo ("webfonts7-BY") sugiere especializacion en fuentes tipograficas de la web, aunque no se detalla en la documentacion.
- Generacion de texto a partir de imagen: el decodificador genera la secuencia de texto correspondiente a la imagen de entrada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): vision (entrada de imagen) como parte de la arquitectura; no se declaran otras capacidades especiales.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede transcribir texto de imagenes de documentos, gracias a su arquitectura encoder-decoder especializada en OCR y a su metrica CER de 0,0306 en evaluacion.
- Extraccion de texto de capturas de pantalla: util para convertir capturas de interfaces web o aplicaciones en texto editable, aprovechando su posible especializacion en fuentes web.
- Procesamiento de formularios y facturas: el modelo puede leer campos de texto en imagenes de formularios, aunque no se declara soporte de layout o deteccion de regiones.
- Indexacion de archivos historicos digitalizados: para convertir imagenes de documentos en texto buscable, siempre que el uso sea no comercial por la licencia.
- Automatizacion de lectura de etiquetas o carteles: transcripcion de texto en imagenes de productos o senalizacion, con la precision declarada en evaluacion.
- Pipeline de accesibilidad: conversion de imagenes con texto en texto legible para lectores de pantalla o sistemas de asistencia, sujeto a las restricciones de licencia.

## Benchmarks y rendimiento

El model-index oficial no declara resultados de benchmarks (lista `results` vacia). Sin embargo, la model card incluye metricas de evaluacion del entrenamiento:

| Metrica | Valor en evaluacion final |
|---|---|
| Loss | 0,6263 |
| CER (Character Error Rate) | 0,0306 |
| WER (Word Error Rate) | 0,0893 |

Evolucion destacada durante el entrenamiento (seleccion de pasos):

| Step | Validation Loss | CER | WER |
|---|---|---|---|
| 2000 | 1,7241 | 0,1611 | 0,3585 |
| 10000 | 1,1194 | 0,0751 | 0,1951 |
| 20000 | 0,8390 | 0,0475 | 0,1327 |
| 30000 | 0,6965 | 0,0344 | 0,1034 |
| 40000 | 0,6498 | 0,0317 | 0,0935 |
| 46500 | 0,6263 | 0,0306 | 0,0893 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 299,5 millones de parametros en precision completa (FP32) se requeririan aproximadamente 1,2 GB solo para pesos; en FP16/BF16 unos 0,6 GB; en cuantizacion de 8 bits unos 0,3 GB. A esto hay que sumar el codificador de vision y las activaciones, por lo que una estimacion practica es de 2-4 GB de VRAM en FP16.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM deberia ser suficiente (RTX 3060, RTX 4060, RTX 4090). Para despliegue en produccion se podria usar A100 o H100, aunque el modelo es pequeno y no las requiere.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: al estar en formato transformers/safetensors, es compatible con la libreria `transformers` de Hugging Face. No se declara compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI; al ser un modelo encoder-decoder de vision, las opciones de cuantizacion GGUF no estan confirmadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-webfonts7-BY | 299,5 M | no disponible | CER 0,0306 / WER 0,0893 (eval. propia) | CC-BY-NC-SA-4.0 | Hugging Face |
| TrOCR (Microsoft, base/large) | ~334 M (base) | no disponible | no disponible en esta ficha | MIT (segun version) | Hugging Face |
| Otros OCR basados en transformers | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa detallada con alternativas concretas. La comparativa con TrOCR de Microsoft se menciona por la arquitectura comun, pero no se dispone de metricas comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta sesgos.
- Riesgo de alucinacion: como modelo generativo de texto a partir de imagen, puede producir transcripciones incorrectas, especialmente con texto degradado o fuentes no vistas en entrenamiento. El WER de 0,0893 indica que aproximadamente 1 de cada 11 palabras puede contener errores en el conjunto de evaluacion.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el nombre "BY" podria sugerir un idioma o variante concreta, pero no se confirma. La longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia CC-BY-NC-SA-4.0 prohibe el uso comercial y exige atribucion y compartir bajo la misma licencia. No es apta para productos comerciales sin autorizacion.
- Caveats para produccion: la model card esta generada automaticamente y contiene secciones sin completar ("More information needed"); el dataset de entrenamiento es desconocido; no hay documentacion sobre el preprocesado de imagenes ni sobre el formato esperado de entrada; el modelo tiene muy poca traccion (9 descargas, 0 likes) y no ha sido validado por la comunidad.
- Dependencia de versiones: entrenado con Transformers 5.15.0 y PyTorch 2.11.0+cu128, versiones muy recientes que pueden no estar disponibles en todos los entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-webfonts7-BY
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
