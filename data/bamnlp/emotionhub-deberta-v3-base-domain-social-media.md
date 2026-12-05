# bamnlp/emotionhub-deberta-v3-base-domain-social-media

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-domain-social-media` es un clasificador de emociones de tipo multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye sobre `microsoft/deberta-v3-base` mediante un ajuste fino supervisado para predecir ocho categorias emocionales (anger, disgust, fear, joy, sadness, surprise, trust y none) con una probabilidad independiente por etiqueta, aplicando umbrales calibrados por clase.

El modelo esta especializado en el dominio de redes sociales en ingles. Resuelve el problema de detectar emociones finas y solapadas en textos cortos e informales, algo que los clasificadores de sentimiento binarios (positivo/negativo) no capturan. Su enfoque multi-etiqueta permite que un mismo texto active varias emociones simultaneamente, lo que refleja mejor la expresividad emocional real en redes sociales.

Con 184,4 millones de parametros y un tamano de repositorio de 0,4 GB, es un modelo compacto y desplegable en hardware modesto. Su relevancia actual radica en que ofrece una alternativa abierta (CC BY 4.0) y ligera frente a soluciones propietarias de analisis emocional, con umbrales de decision publicados y reproducibles, lo que facilita su integracion en pipelines de moderacion de contenido, monitorizacion de marca o investigacion en ciencias sociales computacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base), clasificacion de secuencias multi-etiqueta |
| Parametros totales | 184.428.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite nativo de DeBERTa-v3-base); en el ejemplo de uso se trunca a 256 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float16) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un transformer encoder con atención desacoplada y embeddings de posición relativos, al que se anade una cabeza de clasificación de secuencias con ocho salidas. La funcion de perdida es de tipo sigmoide por etiqueta (multi-label), de modo que cada emocion se predice de forma independiente mediante un umbral especifico calibrado: anger 0.40, disgust 0.20, fear 0.40, joy 0.35, sadness 0.15, surprise 0.75, trust 0.75 y none 0.15. Si ninguna etiqueta supera su umbral, se devuelve la mas probable.

El ajuste fino se realizo con semilla 13 sobre dos corpus anotados: SSEC (Schuff et al., 2017) y MMEmo en su subconjunto de escritura (Khlyzova et al., 2022), ambos en formato unificado del proyecto emotionanalysis.de. No se documenta el numero exacto de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a este tipo de clasificador. La innovacion principal es la calibracion por clase de los umbrales y la publicacion de estos en `card.json`, lo que hace la decision reproducible y ajustable.

## Capacidades

- Clasificacion multi-etiqueta de emociones: predice simultaneamente ocho categorias (anger, disgust, fear, joy, sadness, surprise, trust, none).
- Asignacion de probabilidad independiente por emocion mediante sigmoide sobre los logits.
- Aplicacion de umbrales calibrados por clase con fallback a la etiqueta mas probable.
- Procesamiento de texto en ingles, orientado a registros informales de redes sociales.
- Manejo de textos cortos y conversacionales con truncamiento configurable (hasta 512 tokens).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de capacidades multimodales, de vision ni de audio en esta variante.

## Casos de uso

- Moderacion de contenido en redes sociales: el modelo detecta emociones como anger o disgust en publicaciones y comentarios, lo que permite priorizar revisiones humanas en funcion de la intensidad emocional y reducir la carga de moderadores.
- Monitorizacion de reputacion de marca: analizar menciones en ingles y agregar la distribucion de emociones (joy, trust, sadness, anger) a lo largo del tiempo para detectar crisis reputacionales antes de que escalen.
- Analisis de opinion de clientes: clasificar resenas y tuits con multiples emociones simultaneas, superando el analisis de sentimiento binario y permitiendo segmentar el feedback por perfil emocional.
- Investigacion en ciencias sociales computacionales: estudiar la expresion emocional en corpus de redes sociales con un modelo abierto, reproducible y con umbrales documentados, lo que facilita la replicabilidad de los estudios.
- Enrutamiento inteligente de tickets de soporte: etiquetar automaticamente mensajes de usuarios por emocion predominante y dirigir los casos de anger o fear a agentes especializados o a colas prioritarias.
- Deteccion de discurso de odio y toxicidad como senal auxiliar: combinar la salida emocional con clasificadores de toxicidad para enriquecer sistemas de seguridad y reducir falsos positivos.
- Analisis de campanas de marketing: evaluar la reaccion emocional del publico ante lanzamientos o anuncios en ingles, comparando la mezcla de emociones entre segmentos de audiencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0.560 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en float16; menos de 0,5 GB con cuantizacion a int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en iGPU.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face, ONNX Runtime y exportacion a otros runtimes de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera alta throughput en GPU y latencia de decenas de milisegundos por lote en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-domain-social-media | 184,4 M | 512 tokens | Clasificacion multi-etiqueta de emociones (8 clases) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens | Modelo base (encoder) | MIT | Hugging Face |
| Modelos de sentimiento genericos (p. ej. RoBERTa-base ajustados) | ~125 M | 512 tokens | Sentimiento positivo/negativo | Variable | Hugging Face |
| Clasificadores de emociones GoEmotions (BERT/RoBERTa) | ~110-125 M | 512 tokens | Clasificacion multi-etiqueta (27 clases) | Variable | Hugging Face |

La comparativa directa con alternativas del mismo proyecto emotionanalysis.de no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Entrenado exclusivamente en dominio de redes sociales; puede degradarse en textos formales, tecnicos o literarios.
- Macro-F1 de validacion de 0.560, moderado: los umbrales calibrados pueden no transferirse bien a dominios o distribuciones distintas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente en emociones minoritarias como surprise o trust, con umbrales altos (0.75).
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el autor exige citar los papers de los corpus de entrenamiento (SSEC y MMEmo).
- Los umbrales estan fijados por clase y publicados en `card.json`; en produccion conviene revalidarlos sobre datos propios.
- No es un modelo generativo: no responde preguntas, no genera texto ni soporta agentes.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-domain-social-media
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset SSEC: https://www.emotionanalysis.de/datasets/#ssec@not-specified
- Dataset MMEmo: https://www.emotionanalysis.de/datasets/#mmemo@writer
- Paper SSEC (WASSA 2017): https://aclanthology.org/W17-5203/
- Paper MMEmo (WASSA 2022): https://aclanthology.org/2022.wassa-1.1/
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
