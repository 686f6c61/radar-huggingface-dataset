# cyttic/trocr-bigram2-BY

## Resumen

trocr-bigram2-BY es un modelo de reconocimiento optico de caracteres (OCR) basado en la arquitectura TrOCR de tipo vision-encoder-decoder, publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (fine-tuning) del checkpoint cyttic/exp2-frozen-benyehuda-cont, orientado a la transcripcion de texto en imagenes a texto plano mediante la tarea image-text-to-text.

El modelo cuenta con aproximadamente 299,5 millones de parametros y un repositorio de 3,6 GB en formato safetensors, lo que lo situa en la categoria de modelos OCR de tamano medio, manejables en GPU de consumo con cuantizacion o en GPU de datacenter sin ella. El nombre sugiere un enfoque de decodificacion con bigramas y un posible entrenamiento sobre un corpus asociado a "BY" (probablemente relacionado con el hebreo o un dataset especifico del autor, aunque no se especifica en la informacion disponible).

La relevancia de este modelo es limitada y muy especifica: se trata de un experimento academico o de investigacion con 14 descargas y 0 likes en el momento de la consulta, sin model card completa (la mayoria de secciones indican "More information needed") y con una licencia CC BY-NC-SA 4.0 que restringe el uso comercial. Resulta adecuado para evaluar enfoques de fine-tuning de TrOCR sobre dominios concretos, pero no para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, basada en transformer) |
| Parametros totales | 299.495.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR (Transformer-based Optical Character Recognition), un esquema encoder-decoder donde un encoder de vision procesa la imagen de entrada y un decoder autorregresivo genera la secuencia de texto correspondiente. El checkpoint base es cyttic/exp2-frozen-benyehuda-cont, del que hereda la mayor parte de los pesos, y sobre el que se ha realizado un ajuste fino adicional. El nombre "bigram2" sugiere el uso de decodificacion o modelado con bigramas, aunque la model card no detalla esta innovacion.

El entrenamiento se realizo durante 3 epocas con un total de 46.500 pasos, learning rate de 2e-5, batch size efectivo de 16 (8 x 2 de acumulacion de gradientes), optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-8, scheduler lineal con 4.650 pasos de warmup y semilla 42. El dataset de entrenamiento no se especifica ("unknown dataset"). La evolucion del entrenamiento muestra una reduccion monotona de la perdida de validacion desde 1,5914 en el paso 2.000 hasta 0,5801 en el paso final, con el CER bajando de 0,1658 a 0,0300 y el WER de 0,3630 a 0,0860. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Reconocimiento optico de caracteres (OCR): transcripcion de texto presente en imagenes a texto plano.
- Procesamiento image-text-to-text: entrada de imagen y salida de secuencia de texto.
- Evaluacion mediante CER (Character Error Rate) y WER (Word Error Rate), con valores finales de 0,0300 y 0,0860 respectivamente en el conjunto de evaluacion.
- Capacidad multilingue: no disponible (no se especifica que idiomas cubre).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision adicional, audio: no disponible.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede transcribir texto de imagenes de documentos a texto editable, con un CER del 3 % y un WER del 8,6 % en el conjunto de evaluacion, adecuado para digitalizacion de archivos con revision humana posterior.
- Extraccion de texto en pipelines de OCR de bajo volumen: por su tamano de ~300M de parametros, puede desplegarse en una GPU de consumo para procesar lotes pequenos de imagenes en entornos de investigacion o prototipado.
- Evaluacion de tecnicas de fine-tuning de TrOCR: sirve como referencia para comparar estrategias de ajuste (learning rate, congelacion de capas, decodificacion con bigramas) sobre el checkpoint base exp2-frozen-benyehuda-cont.
- Procesamiento de formularios y tickets en entornos controlados: si el dominio de entrenamiento coincide con el tipo de documento, el modelo puede extraer campos de texto para su posterior parseo estructurado.
- Investigacion academica en OCR: util como punto de partida para experimentos de reconocimiento de texto en idiomas o alfabetos especificos (el sufijo "BY" podria indicar un dominio concreto, no confirmado).
- Benchmarking interno de modelos OCR: sus metricas CER/WER documentadas permiten comparar frente a otros modelos TrOCR o basados en vision-encoder-decoder en el mismo conjunto de evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (model-index sin entradas adicionales; los datos provienen de la tabla de entrenamiento de la model card):

| Metrica | Valor final (paso 46.500) |
|---|---|
| Loss (validacion) | 0,5801 |
| CER | 0,0300 |
| WER | 0,0860 |

Evolucion destacada durante el entrenamiento:

| Paso | Validation Loss | CER | WER |
|---|---|---|---|
| 2.000 | 1,5914 | 0,1658 | 0,3630 |
| 10.000 | 1,0718 | 0,0751 | 0,1970 |
| 20.000 | 0,7896 | 0,0452 | 0,1306 |
| 30.000 | 0,6629 | 0,0363 | 0,1068 |
| 40.000 | 0,5991 | 0,0333 | 0,0946 |
| 46.500 | 0,5801 | 0,0300 | 0,0860 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que la tarea del modelo es OCR y no generacion de texto general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos (299,5M x 4 bytes), mas activaciones y buffers, estimandose 2-3 GB en total.
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB para pesos, con un total estimado de 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. En datacenter, A100 o H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria nativa, segun la model card), y potencialmente ONNX Runtime o TorchScript para optimizacion; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI (estos ultimos no son adecuados para arquitecturas vision-encoder-decoder como TrOCR).
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-bigram2-BY (este) | 299,5M | No disponible | OCR (image-text-to-text) | CC BY-NC-SA 4.0 | Hugging Face, 14 descargas |
| microsoft/trocr-base-printed | ~334M (arquitectura TrOCR base) | No disponible | OCR texto impreso | MIT (segun modelo original de Microsoft) | Hugging Face, ampliamente usado |
| microsoft/trocr-large-printed | ~558M (arquitectura TrOCR large) | No disponible | OCR texto impreso | MIT (segun modelo original de Microsoft) | Hugging Face, ampliamente usado |

Nota: los datos de parametros de los modelos de Microsoft son aproximados y corresponden a la arquitectura TrOCR estandar; no se dispone de comparativas de rendimiento directas en la informacion proporcionada. La licencia CC BY-NC-SA 4.0 de este modelo es mas restrictiva que la MIT de los modelos base de Microsoft, lo que limita su uso comercial.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion expresa; obliga a compartir bajo la misma licencia las obras derivadas y exige atribucion.
- Model card incompleta: la mayoria de secciones indican "More information needed", incluyendo descripcion, usos previstos, limitaciones y datos de entrenamiento.
- Dataset de entrenamiento desconocido: no se especifica la composicion, el dominio ni los idiomas del corpus, lo que impide evaluar su generalizacion fuera del dominio de evaluacion.
- Idiomas soportados no disponibles: no se confirma que idiomas o alfabetos reconoce; el sufijo "BY" sugiere un dominio especifico no documentado.
- Riesgo de alucinacion en OCR: como todo modelo generativo, puede producir caracteres o palabras inexistentes en la imagen, especialmente en texto degradado o de baja resolucion.
- Metricas limitadas: solo se reportan CER y WER en un conjunto de evaluacion no descrito; no hay evaluacion en benchmarks publicos ni comparativas con modelos establecidos.
- Adopcion muy baja: 14 descargas y 0 likes, sin evidencia de uso en produccion ni validacion por terceros.
- Sin soporte documentado de cuantizacion: no se indican formatos GGUF, AWQ, GPTQ ni similares, lo que limita opciones de despliegue optimizado.
- Arquitectura vision-encoder-decoder: no es compatible con servidores de inferencia orientados a LLM puros (vLLM, TGI en configuracion estandar), requiriendo transformers o soluciones especificas para modelos de vision.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/trocr-bigram2-BY
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Repositorio de TrOCR (referencia de arquitectura): https://github.com/microsoft/unilm/tree/master/trocr
- Paper de TrOCR: https://arxiv.org/abs/2109.10282
