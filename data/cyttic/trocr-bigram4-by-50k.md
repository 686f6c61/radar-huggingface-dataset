# cyttic/trocr-bigram4-BY-50k

## Resumen

`trocr-bigram4-BY-50k` es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (vision-encoder-decoder) y publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo `cyttic/exp2-frozen-benyehuda-cont`, orientado a la tarea image-text-to-text, es decir, transcribir texto contenido en imágenes a secuencia de caracteres.

El modelo cuenta con aproximadamente 299,5 millones de parametros y un tamano de repositorio de 3,6 GB en formato safetensors. Los resultados declarados por el autor en el conjunto de evaluacion son una perdida de 1,2304, un CER (Character Error Rate) de 0,0891 y un WER (Word Error Rate) de 0,2221, lo que indica una calidad de transcripcion moderada, adecuada para experimentacion pero no para produccion sin validacion adicional.

Su relevancia actual es limitada: se trata de un modelo de investigacion con pocas descargas (17) y sin documentacion detallada en la model card, pero resulta representativo de los flujos de ajuste fino de TrOCR sobre corpus especificos (en este caso, aparentemente relacionados con el proyecto Ben-Yehuda, posiblemente corpus historico o multilingue).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema vision-encoder-decoder en el que un codificador de vision procesa la imagen de entrada y un decodificador de texto genera la transcripcion caracter a caracter. El modelo base es `cyttic/exp2-frozen-benyehuda-cont`, del que hereda la mayor parte de los pesos; el ajuste fino se realizo sobre un dataset no especificado en la model card ("unknown dataset"). El nombre del modelo sugiere el uso de un esquema de decodificacion con bigramas y un entrenamiento de 50k pasos o ejemplos, aunque no hay confirmacion en la documentacion.

Los hiperparametros de entrenamiento declarados son: learning rate de 2e-05, batch size de entrenamiento de 8 con acumulacion de gradientes de 2 (batch total de 16), optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal con 900 pasos de warmup, 3 epocas y semilla 42. Se ejecutaron 9000 pasos en total. El entrenamiento se realizo con Transformers 5.15.0, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2.

La evolucion del entrenamiento muestra una mejora sostenida: la perdida de validacion baja de 1,5824 (paso 2000) a 1,2304 (paso 9000), el CER de 0,1527 a 0,0891 y el WER de 0,3377 a 0,2221. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes: transcripcion de texto en imagenes a secuencia de caracteres.
- Procesamiento image-text-to-text mediante pipeline de Transformers.
- Generacion autoregresiva de texto a partir de representaciones visuales.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking) ni capacidades multimodales mas alla de la vision de entrada.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- No se documentan capacidades de audio, video ni generacion de imagenes.

## Casos de uso

- Digitalizacion de documentos historicos: el modelo puede transcribir imagenes de manuscritos o impresos antiguos a texto plano, aprovechando su entrenamiento sobre el corpus Ben-Yehuda (posiblemente relacionado con hebreo historico). Es adecuado por su arquitectura TrOCR especializada en lineas de texto.
- Extraccion de texto en pipelines de archivo: integrado en un flujo de procesamiento por lotes que recibe imagenes escaneadas y produce transcripciones, con un CER de 0,0891 como referencia de calidad esperada.
- Preprocesamiento para busqueda documental: convertir imagenes de documentos en texto indexable para motores de busqueda o sistemas RAG, aunque requiere validacion humana por el WER de 0,2221.
- Prototipado de investigacion en OCR: servir como punto de partida para experimentos de ajuste fino adicional sobre dominios especificos, dado que el modelo base y los hiperparametros estan documentados.
- Evaluacion comparativa de tecnicas de decodificacion: el sufijo "bigram4" sugiere un esquema de decodificacion especifico que puede compararse frente a decodificacion estandar en tareas de transcripcion.
- Analisis de corpus linguistico: transcripcion de imagenes de texto para estudios filologicos o historicos, aprovechando la posible especializacion del modelo base en el corpus Ben-Yehuda.
- Educacion e investigacion academica: uso en entornos no comerciales (la licencia CC BY-NC-SA 4.0 lo permite) para ensenar tecnicas de fine-tuning de modelos vision-encoder-decoder.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los declarados por el autor en la model card (model-index sin entradas adicionales). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor (mejor epoca, paso 9000) |
|---|---|
| Loss (validacion) | 1,2304 |
| CER | 0,0891 |
| WER | 0,2221 |

Evolucion durante el entrenamiento:

| Epoca | Paso | Loss validacion | CER | WER |
|---|---|---|---|---|
| 0,6667 | 2000 | 1,5824 | 0,1527 | 0,3377 |
| 1,3333 | 4000 | 1,3824 | 0,1130 | 0,2694 |
| 2,0 | 6000 | 1,2706 | 0,0976 | 0,2401 |
| 2,6667 | 8000 | 1,2389 | 0,0900 | 0,2238 |
| 3,0 | 9000 | 1,2304 | 0,0891 | 0,2221 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en precision FP32 (299,5 M de parametros), y alrededor de 600-800 MB en FP16/BF16. La memoria adicional para procesar imagenes depende de la resolucion de entrada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en FP16. Para entrenamiento o ajuste fino, se recomienda una GPU con 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: Transformers (pipeline image-text-to-text), endpoints compatibles segun los tags del Hub. No hay pesos GGUF publicados para llama.cpp u Ollama, y no se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-bigram4-BY-50k | 299,5 M | no disponible | CER 0,0891 / WER 0,2221 | CC BY-NC-SA 4.0 | Hugging Face (17 descargas) |
| TrOCR base (microsoft/trocr-base-handwritten) | ~334 M | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| TrOCR large (microsoft/trocr-large-printed) | ~558 M | no disponible | no disponible en esta ficha | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. La diferencia principal frente a los TrOCR de Microsoft es la licencia (CC BY-NC-SA 4.0 frente a MIT, lo que restringe el uso comercial) y el ajuste fino sobre un corpus especifico.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- La model card no documenta el dataset de entrenamiento ("unknown dataset"), lo que impide evaluar sesgos y cobertura.
- Riesgo de alucinacion en la transcripcion: con un WER de 0,2221, aproximadamente una de cada cinco palabras puede ser incorrecta en el conjunto de evaluacion.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita su uso en entornos multilingues sin validacion previa.
- El modelo tiene muy pocas descargas (17) y cero likes, sin evidencia de uso en produccion ni validacion por la comunidad.
- El nombre sugiere un esquema de decodificacion con bigramas ("bigram4") que no esta documentado; puede requerir codigo especifico no incluido en el repositorio.
- La documentacion de la model card esta mayormente sin completar ("More information needed"), lo que dificulta la reproducibilidad.
- No hay pesos cuantizados publicados (GGUF, etc.), lo que obliga a usar Transformers o convertir manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-bigram4-BY-50k
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Paper de TrOCR (referencia de la arquitectura): https://arxiv.org/abs/2109.10282
- Repositorio de TrOCR en Microsoft: https://github.com/microsoft/unilm/tree/master/trocr
