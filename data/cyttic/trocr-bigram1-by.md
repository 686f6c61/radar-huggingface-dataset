# cyttic/trocr-bigram1-BY

## Resumen
trocr-bigram1-BY es un modelo de reconocimiento optico de caracteres (OCR) basado en la arquitectura TrOCR (vision-encoder-decoder) y ajustado por el usuario cyttic a partir del checkpoint cyttic/exp2-frozen-benyehuda-cont. Su proposito es transcribir texto presente en imagenes a secuencia de caracteres, tarea conocida como image-to-text o image-text-to-text, con especial enfasis en el corpus Ben-Yehuda (probablemente texto historico en hebreo o relacionado con ese corpus, aunque el autor no lo documenta).

El modelo cuenta con 299.495.168 parametros y se distribuye en formato safetensors bajo licencia CC BY-NC-SA 4.0, lo que restringe su uso a fines no comerciales. El autor reporta en la model card metricas de evaluacion muy buenas sobre un conjunto no especificado: CER de 0,0292 y WER de 0,0855 tras 46.500 pasos de entrenamiento (3 epocas). El nombre "bigram1" sugiere un enfoque de decodificacion o modelado de n-gramas, aunque no se detalla en la documentacion.

Es relevante como ejemplo de fine-tuning de TrOCR sobre un dominio especializado y como referencia de metricas de OCR alcanzables con un encoder-decoder de ~300M de parametros, si bien la ausencia de documentacion sobre el dataset y el idioma limita su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, transformer encoder-decoder) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura TrOCR, un esquema vision-encoder-decoder en el que un encoder visual procesa la imagen y un decoder autorregresivo genera la secuencia de texto. El checkpoint base es cyttic/exp2-frozen-benyehuda-cont, del que hereda la mayor parte de los pesos; el ajuste se realizo con el Trainer de Hugging Face y la libreria Transformers 5.15.0 sobre PyTorch 2.11.0.

Los hiperparametros documentados son: learning rate 2e-05, batch size de entrenamiento 8 con acumulacion de gradientes de 2 (batch efectivo 16), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 4.650 pasos de warmup, 3 epocas y semilla 42. El entrenamiento alcanzo 46.500 pasos, con una perdida de validacion final de 0,5721. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO (en OCR no es habitual). Tampoco se describe ninguna innovacion tecnica adicional; el sufijo "bigram1" no se explica en la model card.

## Capacidades
- Reconocimiento optico de caracteres (OCR) sobre imagenes: transcribe texto de imagenes a secuencia de caracteres.
- Generacion de texto condicionada a imagen mediante pipeline image-text-to-text.
- Evaluacion con metricas de OCR: CER (Character Error Rate) y WER (Word Error Rate).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (el idioma no esta declarado).
- No se documentan capacidades especiales adicionales (vision ya es la modalidad de entrada; no hay audio ni modo thinking documentado).

## Casos de uso
- Digitalizacion de documentos historicos: el modelo puede transcribir imagenes de paginas escaneadas a texto plano, aprovechando su ajuste sobre el corpus Ben-Yehuda para documentos de ese dominio concreto.
- Reconocimiento de texto en imagenes de archivo: util para proyectos de preservacion digital donde se necesita convertir lotes de imagenes en texto indexable, con CER reportado de 0,0292 sobre el conjunto de evaluacion del autor.
- Extraccion de texto para pipelines de busqueda: integrable en un flujo que recibe imagenes y produce cadenas de texto que alimentan un indice o base de datos documental.
- Evaluacion comparativa de OCR: sirve como referencia de metricas CER/WER para comparar con otros modelos TrOCR o motores OCR en el mismo corpus.
- Prototipado de investigacion en OCR: al estar construido sobre Transformers y safetensors, se puede cargar con la libreria transformers y ajustar de nuevo sobre otros dominios.
- Transcripcion de manuscritos o impresos especializados: si el dominio de entrenamiento coincide con el material objetivo, el modelo puede emplearse para transcripcion asistida con revision humana posterior.
- Filtrado de calidad en digitalizacion masiva: usar el CER/WER como senal para detectar paginas mal escaneadas o mal transcritas en un proceso por lotes.

## Benchmarks y rendimiento
El autor declara resultados en la model card (model-index sin entradas formales, pero con tabla de entrenamiento). Los datos disponibles son los de evaluacion final y la evolucion durante el entrenamiento:

| Metrica | Valor final (step 46500) |
|---|---|
| Loss (validacion) | 0,5721 |
| CER | 0,0292 |
| WER | 0,0855 |

Evolucion seleccionada del entrenamiento:

| Step | Validation Loss | CER | WER |
|---|---|---|---|
| 2000 | 1,7186 | 0,1700 | 0,3654 |
| 10000 | 1,0734 | 0,0732 | 0,1948 |
| 20000 | 0,7873 | 0,0430 | 0,1263 |
| 30000 | 0,6481 | 0,0347 | 0,1012 |
| 40000 | 0,5890 | 0,0306 | 0,0888 |
| 46500 | 0,5721 | 0,0292 | 0,0855 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas anteriores corresponden al conjunto de evaluacion interno del autor, no especificado.

## Requisitos de hardware
- VRAM estimada para inferencia: con 299,5M de parametros en fp32 se requieren aproximadamente 1,2 GB solo para pesos; en fp16/bf16 unos 0,6 GB; en int8 unos 0,3 GB. A esto hay que sumar memoria para el encoder visual y las activaciones, por lo que una estimacion practica es de 2 a 4 GB en fp32 y de 1 a 2 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque las GPU de gama alta no aportan ventaja significativa dado el tamano reducido.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660 6 GB, RTX 3050 8 GB, RTX 4090 24 GB) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline image-text-to-text), y en principio cualquier runtime compatible con safetensors; no se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-bigram1-BY | 299,5M | no disponible | CER 0,0292 / WER 0,0855 (eval interno) | CC BY-NC-SA 4.0 | Hugging Face |
| TrOCR base (microsoft/trocr-base-handwritten o printed) | ~334M | no disponible | no disponible en esta ficha | MIT (segun modelo original) | Hugging Face |
| TrOCR large | ~558M | no disponible | no disponible en esta ficha | MIT (segun modelo original) | Hugging Face |

La comparativa se limita a la familia TrOCR por ser la arquitectura de referencia; no se dispone de datos de rendimiento de los modelos originales de Microsoft en la informacion proporcionada, por lo que no se puede establecer una comparacion numerica directa. Cualquier otro modelo OCR (Tesseract, EasyOCR, PaddleOCR) queda fuera del alcance de los datos disponibles.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un corpus especifico (Ben-Yehuda) puede presentar sesgo hacia ese dominio y degradarse en otros tipos de documento.
- Riesgo de alucinacion: como todo modelo generativo autorregresivo, puede producir caracteres o palabras inexistentes en la imagen, especialmente con entradas de baja calidad o fuera de dominio.
- Limitaciones de contexto o idioma: el idioma no esta declarado; la longitud de contexto no esta documentada; no se garantiza soporte multilingue.
- Restricciones de licencia: CC BY-NC-SA 4.0 prohibe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; ademas requiere atribucion. No es apta para productos comerciales sin permiso del autor.
- Caveats para produccion: la model card esta generada automaticamente y contiene secciones "More information needed"; no se especifica el dataset de evaluacion, por lo que las metricas CER/WER no son verificables de forma independiente. El modelo tiene 17 descargas y 0 likes, sin evidencia de uso en produccion. El nombre "bigram1" no se explica y podria implicar un esquema de decodificacion no estandar.
- El checkpoint depende de cyttic/exp2-frozen-benyehuda-cont; si ese modelo base no esta disponible o cambia, la reproducibilidad puede verse afectada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-bigram1-BY
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Repositorio de Transformers (libreria utilizada): https://github.com/huggingface/transformers
- Documentacion de TrOCR en Transformers: https://huggingface.co/docs/transformers/model_doc/trocr
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
