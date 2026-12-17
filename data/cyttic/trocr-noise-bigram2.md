# cyttic/trocr-noise-bigram2

## Resumen

`trocr-noise-bigram2` es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (VisionEncoderDecoder de Hugging Face), publicado por el usuario `cyttic`. Se trata de un ajuste fino (fine-tuning) del modelo base `cyttic/exp2-frozen-benyehuda-cont`, entrenado con el objeto `Trainer` de Transformers y orientado a la transcripción de texto en imágenes, presumiblemente en condiciones de ruido y con un esquema de decodificación basado en bigramas, según sugiere el nombre del repositorio.

El modelo cuenta con 299.495.168 parámetros (aproximadamente 300 millones) en formato safetensors y un tamaño de repositorio de 2,4 GB. La model card es escasa: no describe la arquitectura interna, los datos de entrenamiento ni los idiomas soportados, y declara explícitamente "More information needed" en varias secciones. Los únicos datos concretos de rendimiento son las métricas de evaluación del entrenamiento (CER de 0,0311 y WER de 0,0865 en el mejor checkpoint).

Su relevancia es limitada pero concreta: se trata de un modelo pequeño de OCR ajustado, con licencia no comercial (`cc-by-nc-sa-4.0`), útil como referencia para experimentos de OCR en dominios ruidosos o para quienes necesiten una base TrOCR ya afinada y con métricas de validación trazables. No obstante, la ausencia de documentación y de benchmarks comparativos publicados reduce su utilidad como referencia pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Encoder-Decoder (TrOCR, según la librería y el pipeline declarados) |
| Parametros totales | 299.495.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada por los metadatos del Hub es `vision-encoder-decoder` con pipeline `image-text-to-text`, lo que corresponde al patrón TrOCR: un encoder de visión (típicamente ViT o DeiT) que procesa la imagen y un decoder de texto autoregresivo que genera la transcripción. El modelo deriva de `cyttic/exp2-frozen-benyehuda-cont`, un checkpoint intermedio del mismo autor; no se detalla qué componentes se congelaron ni qué se ajustó. El nombre del repositorio (`noise-bigram2`) sugiere entrenamiento con ruido añadido y algún esquema de decodificación o regularización por bigramas, pero esto no está confirmado en la documentación.

El entrenamiento se realizó con el `Trainer` de Transformers durante 2 épocas y 31.000 pasos, con `learning_rate` de 2e-05, `train_batch_size` de 8, `gradient_accumulation_steps` de 2 (batch total efectivo de 16), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con `warmup_steps` de 0,1 y semilla 42. El dataset de entrenamiento no se identifica ("unknown dataset"). El mejor resultado de validación se alcanzó en el paso 31.000 (época 2,0): pérdida de validación de 0,5353, CER de 0,0311 y WER de 0,0865. La evolución es monotónicamente descendente en pérdida y métricas de error a lo largo de las dos épocas, sin señales de sobreajuste evidente en la ventana observada. No se documenta RLHF, DPO ni ninguna técnica de alineación.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, con salida de texto mediante pipeline `image-text-to-text`.
- Transcripción de texto en escenarios con ruido, según sugiere el nombre del modelo y el ajuste sobre un checkpoint intermedio.
- Evaluación cuantitativa mediante CER (tasa de error de caracteres) y WER (tasa de error de palabras), métricas declaradas en la model card.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documentan capacidades multilingües; los idiomas soportados figuran como no disponibles.
- No se documentan capacidades de visión general (descripción de imágenes, VQA) más allá del OCR.

## Casos de uso

- Digitalización de documentos escaneados con ruido: el modelo está ajustado sobre un checkpoint entrenado presumiblemente con ruido, por lo que puede emplearse para transcribir escaneos de baja calidad, faxes o fotografías de documentos; el CER de 0,0311 en validación indica una precisión razonable en ese dominio concreto.
- Extracción de texto en formularios y facturas: integrado en un pipeline de preprocesado de imagen, el modelo transcribe campos de texto para su posterior parseo estructurado; su tamaño de ~300 millones de parámetros permite desplegarlo en hardware modesto.
- Procesamiento por lotes en archivos históricos: al ser un modelo TrOCR pequeño, puede ejecutarse en GPU de gama media para digitalizar grandes volúmenes de páginas escaneadas, con la salvedad de la licencia no comercial.
- Evaluación de pipelines de OCR: sirve como baseline afinado con métricas CER/WER trazables para comparar contra otros motores de OCR en un corpus propio.
- Investigación académica en reconocimiento de texto ruidoso: el checkpoint intermedio y el ajuste documentado permiten reproducir o extender experimentos de robustez frente a ruido.
- Prototipado de lectura de matrículas o rótulos: para dominios de texto corto y controlado, el modelo puede servir de punto de partida antes de un ajuste específico, siempre que el uso no sea comercial.

## Benchmarks y rendimiento

Los únicos resultados disponibles son las métricas de evaluación del propio entrenamiento, declaradas por el autor en la model card. No hay comparativas con otros modelos publicadas en la información disponible.

| Metrica | Valor (mejor checkpoint, paso 31.000) |
|---|---|
| Loss (validación) | 0,5353 |
| CER | 0,0311 |
| WER | 0,0865 |

Evolución seleccionada durante el entrenamiento:

| Paso | Epoca | Loss validacion | CER | WER |
|---|---|---|---|---|
| 2000 | 0,1290 | 2,0749 | 0,1892 | 0,3917 |
| 8000 | 0,5161 | 1,0724 | 0,0778 | 0,1845 |
| 16000 | 1,0323 | 0,6928 | 0,0457 | 0,1188 |
| 24000 | 1,5484 | 0,5739 | 0,0346 | 0,0934 |
| 31000 | 2,0 | 0,5353 | 0,0311 | 0,0865 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,2 GB solo para pesos, más activaciones; en la práctica, entre 2 y 3 GB para una imagen de entrada típica.
- En fp16/bf16: alrededor de 0,6 GB de pesos, con un total estimado de 1 a 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. Es un modelo apto para GPU de consumo.
- También puede ejecutarse en CPU para cargas por lotes pequeñas, aunque con mayor latencia.
- Opciones de despliegue: `transformers` con pipeline `image-text-to-text` (compatible con `endpoints_compatible` según los tags); no se documentan soportes específicos de vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder-decoder de visión no es habitual su conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-noise-bigram2 | 299,5 M | No disponible | CER 0,0311 / WER 0,0865 (validación propia) | cc-by-nc-sa-4.0 | Hugging Face, 20 descargas |
| cyttic/exp2-frozen-benyehuda-cont (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| TrOCR de Microsoft (referencia de arquitectura) | No disponible en esta ficha | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

La comparativa se limita al modelo base declarado y a la familia TrOCR por arquitectura; no hay datos de rendimiento de los alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- La model card está incompleta: las secciones de descripción, usos previstos, limitaciones y datos de entrenamiento indican "More information needed", por lo que no se conocen la composición del dataset, los idiomas ni el dominio exacto de aplicación.
- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no es apta para productos en producción con ánimo de lucro.
- Riesgo de alucinación en la transcripción: como todo modelo generativo de OCR, puede producir caracteres o palabras que no aparecen en la imagen, especialmente con entradas ruidosas o fuera de distribución.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos por tipo de letra, idioma, calidad de escaneo o dominio.
- Métricas de validación sobre un conjunto no identificado: el CER y el WER declarados no son directamente comparables con resultados de otros modelos sin conocer el corpus de evaluación.
- Sin soporte documentado de cuantización ni de despliegue en motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp), lo que limita su uso en infraestructuras de producción optimizadas.
- Repositorio con muy baja adopción (20 descargas, 0 likes) y sin revisión comunitaria, lo que aumenta el riesgo de problemas no detectados en pesos o configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-noise-bigram2
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
