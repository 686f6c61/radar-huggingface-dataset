# ibradise/ethiopian-absa-models

## Resumen

`ibradise/ethiopian-absa-models` es una coleccion de checkpoints de analisis de sentimiento basado en aspectos (ABSA) para resenas de clientes en amharico y afaan oromoo sobre aplicaciones de banca movil etiope (Telebirr, Commercial Bank of Ethiopia/CBE) y plataformas de comercio electronico. La desarrolla el usuario ibradise como prototipo academico de investigacion, y se distribuye bajo licencia MIT. El pipeline final es `t012_absa_heads/`, construido sobre el encoder `castorini/afriberta_large` (AfriBERTa) tras una extension del vocabulario de 70.006 a 70.298 tokens y un ajuste MLM propio.

El modelo resuelve dos tareas simultaneas sobre una resena: deteccion de presencia de 10 aspectos (cabecera sigmoide de 10 salidas) y clasificacion de polaridad por aspecto en 3 clases (positivo, negativo, neutro; cabecera de 10 x 3). No extrae spans de evidencia ni atribuye sentimiento a clausulas concretas. Su relevancia es limitada pero clara: es uno de los pocos artefactos publicos de ABSA para lenguas etiopes de bajos recursos, con linaje de entrenamiento reproducible y evaluacion congelada documentada.

Pesos publicados en el repo: 2,0 GB, en formato Safetensors con libreria PyTorch. La inferencia verificada por el autor es solo CPU en float32, con truncado a 128 tokens. El autor lo etiqueta explicitamente como `research-prototype`, no apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo XLM-RoBERTa de 10 capas, hidden size 768, 6 cabezas de atencion; cabeceras ABSA personalizadas (mean pooling, 10 salidas sigmoide de aspecto, 10 x 3 softmax de sentimiento) |
| Parametros totales | No disponible (el modelo base AfriBERTa large es de ~560 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como limite oficial; la inferencia verificada trunca las resenas a 128 tokens |
| Tipos de cuantizacion | No disponible; el runtime verificado usa float32 en CPU |
| Idiomas soportados | Amharico (`am`) y afaan oromoo (`om`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`safetensors==0.8.0`), libreria PyTorch |
| Modelo base | `castorini/afriberta_large`, revision `231d92411ab8a99add67eda412ee948c74a4b179` |
| Vocabulario | 70.298 tokens (extension del tokenizer de AfriBERTa con 150 lexemas de dominio, 292 IDs nuevos y 8 IDs base reutilizados) |
| Entorno verificado | Python 3.12.3, `torch==2.16.0+cpu`, `transformers==5.27.1`, `tokenizers==0.23.3`, `safetensors==0.8.0`, `accelerate==1.16.0` |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

El linaje parte de AfriBERTa large, un encoder de 10 capas con hidden size 768 y 6 cabezas de atencion. En la TASK 009/010 se extendio el tokenizer con 150 lexemas de dominio (banca movil y comercio electronico etiope) y se redimensionaron los embeddings y la LM head de 70.006 a 70.298 tokens, dando lugar al checkpoint `afriberta_extended_resized`. La TASK 011 adapto el encoder con enmascarado de lenguaje sobre un pool completo de 6.161 textos, una epoca y 771 pasos de optimizador; existe un piloto archivado de 50 pasos y 400 ejemplos (`afriberta_mlm_adapted_pilot50`) que fue descartado en favor del entrenamiento completo.

La TASK 012 anadio las cabeceras ABSA mediante full fine-tuning sobre 3.087 etiquetas anotadas, con mean pooling del encoder como representacion de la resena. La extension del tokenizer se selecciono antes de la particion train/validation/test, lo que el autor senala como una limitacion transductiva leve. No hubo reentrenamiento posterior a la TASK 012; la TASK 014 (segunda revision de etiquetas con IA) se cancelo sin producir artefactos. No se documenta uso de RLHF, DPO ni datos sinteticos adicionales.

## Capacidades

- Deteccion de presencia de aspecto sobre resenas individuales con 10 etiquetas: `ui`, `transaction_speed`, `reliability`, `customer_service`, `security`, `payment_experience`, `app_performance`, `delivery_experience`, `product_quality`, `other`.
- Clasificacion de polaridad por aspecto en tres clases: `positive`, `negative`, `neutral`, mediante una distribucion softmax independiente por aspecto.
- Procesamiento multilingue restringido a amharico y afaan oromoo.
- Salida de pares aspecto-sentimiento de extremo a extremo (pair micro/macro F1).
- Umbrales de aspecto ajustados disponibles en `t012_absa_heads/thresholds.json`, aunque su ganancia sobre el umbral 0,5 no es una mejora limpia en test.
- No soporta tool calling, function calling, agentes, multi-step reasoning, generacion de codigo, matematicas, vision, audio ni modo de razonamiento extendido. No predice spans de evidencia ni segmenta clausulas.

## Casos de uso

- Analisis exploratorio de resenas de banca movil: agregar polaridades por aspecto sobre volcados de resenas de Telebirr o CBE para identificar que dimensiones (`transaction_speed`, `reliability`, `security`) concentran quejas, con umbral de aspecto ajustable segun la tolerancia a falsos positivos.
- Docencia e investigacion en NLP de bajos recursos: reproducir el pipeline completo (extension de tokenizer, adaptacion MLM, fine-tuning de cabeceras y evaluacion en test congelado) como material de curso o punto de partida metodologico.
- Analisis comparativo de e-commerce entre categorias: aplicar el modelo a resenas de productos para separar `delivery_experience` y `product_quality` del resto de aspectos y detectar categorias con patrones de queja sistematicos.
- Demo local con Gradio: el proyecto incluye una demo Gradio para inspeccionar caso a caso las predicciones de aspectos y polaridades sin enviar datos a la nube, util en entornos academicos sin GPU.
- Etiquetado asistido previo a revision humana: usar las predicciones como pre-anotacion para reducir el coste de etiquetar un nuevo corpus, dejando la validacion final a hablantes nativos.
- Filtrado de ruido en corpus de anxo: clasificar en `neutral` las resenas sin carga valorativa apreciable sobre un aspecto para priorizar manualmente los casos `negative` de mayor riesgo operativo.
- Validacion de un pipeline de evaluacion propio: servir como referencia para comprobar que la infraestructura de inferencia CPU float32 con truncado a 128 tokens reproduce las metricas publicadas.

## Benchmarks y rendimiento

Metricas publicadas por el autor (decimales, umbral de aspecto 0,5 por defecto; el sentimiento se evalua condicionado al aspecto gold):

| Vista de evaluacion | Aspecto micro/macro F1 | Sentimiento acc/macro F1 | Par extremo a extremo micro/macro F1 |
|---|---:|---:|---:|
| Validacion play, etiquetas borrador (n = 463) | 0,4253 / 0,3331 | 0,8346 / 0,7395 | 0,3680 / 0,2020 |
| Test congelado, etiquetas borrador (n = 463) | 0,4064 / 0,2898 | 0,8276 / 0,7432 | 0,3405 / 0,2035 |
| Test congelado, subconjunto auditado por estudiante (n = 54) | 0,3111 / 0,2740 | 0,7260 / 0,6547 | 0,2333 / 0,1870 |

El subconjunto auditado esta enriquecido en casos dificiles y excluye 6 filas dudosas. Con umbrales ajustados en validacion, el aspecto macro F1 en test es inferior al obtenido con 0,5, por lo que no constituye una mejora limpia sobre held-out. No se han publicado comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible un desglose por cuantizacion. El repo ocupa 2,0 GB y la inferencia verificada es CPU float32; en GPU cabria holgadamente en 8 GB, pero el dato no esta confirmado por el autor.
- GPU recomendadas: no documentadas. El runtime verificado es `torch==2.16.0+cpu` en CPU.
- Cabe en GPU de consumo: previsiblemente si por tamano, aunque no hay verificacion publicada.
- Opciones de despliegue: el proyecto referencia una demo local Gradio y ejecucion directa con PyTorch/Transformers/Accelerate. No se documentan exportaciones a vLLM, llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput: no disponibles. Se documenta unicamente el truncado a 128 tokens y la ejecucion en CPU float32.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la informacion disponible. Como referencia de categoria, el modelo se apoya en `castorini/afriberta_large`, encoder multilingue para lenguas africanas de licencia MIT, pero no hay datos de rendimiento comparable.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ibradise/ethiopian-absa-models` | ABSA encoder fine-tuned (am, om) | No disponible | Truncado a 128 tokens en inferencia | MIT | Hugging Face, 0 descargas, 2 likes |
| `castorini/afriberta_large` | Encoder MLM multilingue | No disponible | No disponible | MIT | Hugging Face |
| Alternativas ABSA para amharico/afaan oromoo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las 3.087 etiquetas originales son `assistant_draft` / `pending_review`, no anotaciones gold de hablantes nativos.
- El subconjunto auditado de 54 filas lo reviso un unico estudiante, esta enriquecido en casos dificiles y no es verdad de referencia nativa.
- La deteccion de aspectos es el cuello de botella: F1 macro de 0,2898 en test con umbral 0,5.
- Los aspectos raros (`product_quality`, `delivery_experience`) y el sentimiento `neutral` son debiles.
- El truncado a 128 tokens puede perder contenido final en resenas largas.
- La extension del tokenizer se eligio antes de la particion de datos: limitacion transductiva leve.
- Los umbrales ajustados no generalizan al test congelado; no deben presentarse como mejora held-out.
- No predice spans de evidencia ni atribuye sentimiento a clausulas concretas.
- Uso fuera de alcance declarado: decisiones automaticas sobre clientes, pagos, credito o calidad de servicio; sistemas criticos de seguridad o monitorizacion en produccion sin validacion y calibracion por hablantes nativos; afirmaciones de rendimiento en dominios generales fuera de resenas de e-commerce y banca movil.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el estado de prototipo de investigacion hace desaconsejable su despliegue sin reentrenamiento y calibracion.
- El repositorio contiene checkpoints intermedios no validos para ABSA (`afriberta_extended_resized`, `afriberta_mlm_adapted_pilot50`); solo `t012_absa_heads/` es el modelo final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibradise/ethiopian-absa-models
- Modelo base AfriBERTa large: https://huggingface.co/castorini/afriberta_large (revision `231d92411ab8a99add67eda412ee948c74a4b179`)
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
