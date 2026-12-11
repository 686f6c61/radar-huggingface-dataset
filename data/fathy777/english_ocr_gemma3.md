# Fathy777/English_OCR_gemma3

## Resumen
English_OCR_gemma3 es un adaptador LoRA publicado por el usuario Fathy777 sobre el modelo base google/gemma-3-4b-it, orientado a tareas de reconocimiento optico de caracteres (OCR) en ingles. No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero (PEFT) que reutiliza los pesos multimodales de Gemma 3 4B Instruct y anade un adaptador de bajo rango entrenado con el framework LLaMA-Factory. El repositorio ocupa 0,7 GB, lo que corresponde practicamente en su totalidad a los pesos del adaptador y a los ficheros de configuracion.

El modelo resuelve un problema concreto: adaptar un modelo de lenguaje e imagen de proposito general a la extraccion de texto a partir de imagenes en ingles, con un coste de entrenamiento muy reducido (531 pasos, 3 epocas, batch efectivo de 16). Es relevante para desarrolladores que quieran desplegar un OCR basado en un VLM sin entrenar un modelo completo y manteniendo la licencia Gemma.

La informacion publicada es escasa: la model card es la generada automaticamente por el Trainer, no incluye descripcion de uso, composicion del dataset ni resultados de benchmarks mas alla de la perdida de validacion (0,7031). El autor no ha documentado idiomas soportados ni ejemplos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal denso Gemma 3 4B Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base google/gemma-3-4b-it tiene aproximadamente 4 000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion dependeria del modelo base) |
| Idiomas soportados | No disponible (el nombre del modelo sugiere ingles para la tarea OCR) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento
El adaptador se aplica sobre google/gemma-3-4b-it, un transformer denso multimodal de la familia Gemma 3 que procesa texto e imagenes. El ajuste se realizo con LLaMA-Factory y PEFT 0.18.1, con Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.0.0 y Tokenizers 0.23.3. El entrenamiento uso 2 GPUs en modo multi-GPU, precision mixta nativa (AMP), optimizador AdamW (betas 0,9 y 0,999, epsilon 1e-8), learning rate de 1e-4, scheduler coseno, batch de entrenamiento de 1 por dispositivo con 8 pasos de acumulacion (batch efectivo de 16) y 3 epocas completas, lo que suma 531 pasos.

El dataset se denomina train_ocr_data en la model card, pero no se detalla su composicion, numero de muestras ni proporciones de texto e imagen. La curva de perdida muestra una bajada desde 1,0032 en el paso 50 hasta 0,3732 en el paso final, con una perdida de validacion minima de 0,6405 en el paso 350 y un ligero repunte posterior hasta 0,7031, lo que sugiere un posible inicio de sobreajuste en las ultimas epocas. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Extraccion de texto a partir de imagenes (OCR) en ingles, segun el nombre y el proposito declarado del adaptador.
- Procesamiento multimodal heredado del modelo base Gemma 3 4B Instruct (entrada de imagenes y texto).
- Generacion de texto conversacional, ya que el modelo base es una variante instruct.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; el modelo base lo soporta, pero el adaptador no lo documenta.
- Razonamiento multi-paso y uso como agente: no documentado para este adaptador.
- Capacidades multilingues: no documentadas; el nombre indica un enfoque en ingles.
- Modo thinking, vision o audio adicional: no disponible en la informacion proporcionada.

## Casos de uso
- Digitalizacion de documentos escaneados: el adaptador puede recibir una imagen de una pagina y devolver el texto transcrito, aprovechando la torre visual del modelo base Gemma 3 4B.
- Extraccion de datos de facturas y recibos en ingles: util para pipelines de contabilidad automatizada donde se necesita pasar de imagen a texto estructurado.
- Procesamiento de formularios y tickets: integrable en flujos de back office para volcar campos de texto impreso a bases de datos.
- Indexacion de archivos historicos: conversion de PDFs escaneados a texto para busqueda semantica o sistemas RAG.
- Preprocesado para OCR en aplicaciones moviles o de escritorio: al ser un adaptador ligero (0,7 GB), puede combinarse con el modelo base cuantizado para desplegar en entornos con recursos moderados.
- Prototipado rapido de asistentes de lectura de documentos: permite validar un flujo OCR con un coste de inferencia contenido frente a modelos de mayor tamano.
- Automatizacion de la transcripcion de etiquetas o carteles en ingles dentro de tareas de vision por computador.

## Benchmarks y rendimiento
La model card declara un unico resultado en el conjunto de evaluacion: perdida de validacion de 0,7031 al final del entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, exact match de OCR, CER/WER) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 0,7031 |
| Perdida de validacion minima | 0,6405 (paso 350) |
| Perdida de entrenamiento final | 0,3732 (paso 531) |

## Requisitos de hardware
- El adaptador en si ocupa 0,7 GB en disco; para inferencia hay que cargar ademas el modelo base google/gemma-3-4b-it.
- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de 4 000 millones de parametros en precision de 16 bits requiere del orden de 8-10 GB solo para pesos, mas memoria para el procesamiento de imagenes y el contexto; en cuantizacion de 4 bits puede reducirse a unos 3-4 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no especificadas. Por tamano, el modelo base cabe en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3090 o RTX 4090) y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Despliegue: al ser un adaptador PEFT, se carga con la libreria peft y Transformers; tambien puede servirse con vLLM o TGI si se fusiona con el modelo base, y con llama.cpp u Ollama solo tras convertir los pesos a GGUF, algo no documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| English_OCR_gemma3 (este) | Adaptador sobre 4B | No disponible | OCR en ingles | gemma | Hugging Face, 0 descargas |
| google/gemma-3-4b-it | Aproximadamente 4B | No disponible en esta ficha | Multimodal general | gemma | Hugging Face, ampliamente usado |
| Adaptadores OCR sobre otros VLM (por ejemplo, sobre Qwen2-VL) | Variable | Variable | OCR multilingue | Variable | Comunidad |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- La model card es la generada automaticamente por el Trainer y carece de descripcion de uso, dataset y limitaciones; el autor no ha completado la documentacion.
- Solo se declara una perdida de validacion, sin metricas de calidad OCR (CER, WER, exactitud por campo), por lo que no es posible evaluar su rendimiento real.
- El repunte de la perdida de validacion en las ultimas epocas (de 0,6405 a 0,7031) sugiere riesgo de sobreajuste al dataset de entrenamiento.
- El enfoque parece limitado al ingles; no se documentan otros idiomas.
- Riesgo de alucinacion inherente al modelo base: puede inventar texto que no aparece en la imagen, especialmente con documentos de baja calidad o manuscritos.
- Sesgos del modelo base Gemma 3 no evaluados para esta adaptacion.
- Licencia gemma: el uso comercial esta sujeto a los terminos de uso de Gemma de Google; es necesario revisarlos antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion por parte de la comunidad.
- No se documentan requisitos de hardware ni instrucciones de inferencia; el usuario debe conocer el procedimiento de carga de adaptadores PEFT.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Fathy777/English_OCR_gemma3
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
