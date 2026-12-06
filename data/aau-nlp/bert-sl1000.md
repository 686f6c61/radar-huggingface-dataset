# AAU-NLP/BERT-SL1000

## Resumen

BERT-SL1000 es un modelo de etiquetado de secuencias (token classification) basado en `bert-base-uncased` y ajustado por el grupo AAU-NLP sobre el conjunto de datos HiFi-KPI. Su tarea es extraer indicadores clave de rendimiento (KPI) financieros —ingresos, beneficios, ratios y otras métricas— de los informes periódicos que las empresas cotizadas estadounidenses presentan ante la SEC (formularios 10-K y 10-Q). El modelo forma parte del benchmark HiFi-KPI y está optimizado para mantener la coherencia de etiquetas dentro de una taxonomía jerárquica derivada de iXBRL.

La relevancia del modelo radica en su especialización: frente a LLM generativos, un encoder BERT de 109,6 millones de parámetros ofrece una alternativa ligera y determinista para una tarea de extracción estructurada muy concreta. Se entrenó sobre las 1.000 etiquetas más frecuentes del dataset HiFi-KPI, lo que lo hace adecuado para pipelines de extracción de información financiera a gran escala donde el coste por documento y la latencia importan.

El modelo se publica con licencia Apache 2.0, en formato safetensors y compatible con la librería Transformers, lo que facilita su integración en infraestructuras existentes. Su ámbito lingüístico es exclusivamente el inglés, coherente con el corpus de presentaciones regulatorias estadounidenses sobre el que se entrena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), cabeza de token classification |
| Parametros totales | 109.661.417 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT base: 512 tokens como maximo estandar) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantizacion no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 109,6 millones de parámetros, al que se le añade una cabeza de clasificación token a token para resolver la tarea de sequence labeling. El ajuste fino se realiza sobre el dataset HiFi-KPI, un corpus de 1,65 millones de párrafos y 198.000 etiquetas únicas organizadas jerárquicamente y vinculadas a las taxonomías iXBRL que la SEC exige en las presentaciones financieras. BERT-SL1000 se entrena específicamente sobre las 1.000 etiquetas más frecuentes de ese corpus, lo que reduce el espacio de etiquetas y mejora la consistencia en la extracción de KPIs habituales.

La innovación principal no está en la arquitectura —que es BERT estándar— sino en el diseño del dataset y en el objetivo de consistencia jerárquica de etiquetas: el modelo aprende a asignar etiquetas que respetan la estructura taxonómica de iXBRL, algo que los enfoques de extracción planos no garantizan. No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos encoder de token classification).

## Capacidades

- Extracción de entidades financieras (KPI) mediante etiquetado token a token sobre texto de informes 10-K y 10-Q.
- Reconocimiento de entidades nombradas (NER) en el dominio financiero: ingresos, beneficios, ratios y métricas contables.
- Extracción estructurada con coherencia jerárquica de etiquetas, alineada con taxonomías iXBRL.
- Procesamiento de documentos financieros regulatorios en inglés.
- Integración con pipelines de Transformers mediante la tarea `token-classification`.
- No soporta tool calling ni function calling (es un modelo encoder, no generativo).
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión, audio ni generación de texto libre.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Extracción automatizada de KPIs en pipelines de análisis fundamental: el modelo procesa párrafos de informes 10-K y 10-Q y devuelve las entidades financieras etiquetadas, lo que permite alimentar bases de datos de métricas sin intervención manual.
- Normalización de datos financieros para comparación entre empresas: al respetar la jerarquía de etiquetas iXBRL, facilita la transferencia de KPIs entre compañías con taxonomías distintas.
- Enriquecimiento de plataformas de datos de mercado: se puede desplegar como servicio de token classification que etiqueta documentos regulatorios a medida que se publican.
- Auditoría y control de calidad de etiquetado iXBRL: el modelo sirve como verificador automático de las etiquetas que las empresas asignan a sus propios datos financieros.
- Investigación académica en NLP financiero: al ser parte del benchmark HiFi-KPI, se usa como baseline reproducible para comparar nuevos métodos de extracción.
- Procesamiento por lotes de archivos históricos de la SEC: su tamaño reducido permite ejecutarlo sobre grandes volúmenes de documentos con coste computacional bajo.
- Extracción de ratios y métricas derivadas para modelos de scoring crediticio o detección de señales de inversión a corto plazo, dado el foco del paper en retornos a corto plazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos de BERT-SL1000 en la información disponible. El paper asociado (HiFi-KPI) reporta que los modelos basados en encoder alcanzan más de 0,906 de macro-F1 en la tarea de clasificación de KPI sobre HiFi-KPI-Lite, mientras que los LLM llegan a 0,440 de F1 en extracción estructurada, pero no se detallan cifras concretas para esta variante del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 (109,6 M de parámetros) y aproximadamente 0,25 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, RTX 3060, RTX 4090, A100 y H100.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650 o superiores.
- Opciones de despliegue: Transformers con PyTorch, vLLM (soporte de modelos encoder limitado), TGI, ONNX Runtime y llama.cpp no aplica (no es un modelo generativo). Para servir la tarea de token classification se recomienda un servidor HTTP ligero con Transformers o un pipeline de inferencia por lotes.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BERT-SL1000 | 109,6 M | 512 tokens (estandar BERT) | Token classification financiera | Apache 2.0 | Hugging Face |
| BERT base sin ajustar | 109,6 M | 512 tokens | Uso general | Apache 2.0 | Hugging Face |
| Modelos encoder financieros (p. ej. FinBERT) | ~110 M | 512 tokens | Clasificación de sentimiento financiero | Varía | Hugging Face |
| LLM generativos (p. ej. GPT-4, Llama) | Miles de millones | 8K-128K | Extracción estructurada | Propietaria / varía | APIs / Hugging Face |

No se dispone de resultados de benchmarks comparativos directos entre BERT-SL1000 y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo procesa inglés; no es adecuado para informes en otros idiomas.
- Está limitado a las 1.000 etiquetas más frecuentes del dataset HiFi-KPI, por lo que no cubre KPIs poco comunes o taxonomías no vistas durante el entrenamiento.
- La ventana de contexto estándar de BERT (512 tokens) puede requerir segmentación de documentos largos, lo que puede romper la coherencia de entidades que abarcan varios párrafos.
- Riesgo de alucinación bajo en sentido generativo (no genera texto), pero puede producir falsos positivos o etiquetas incorrectas en textos ambiguos o con formatos no estándar.
- El paper señala que los errores de extracción se relacionan principalmente con fechas, lo que sugiere confusión en entidades temporales.
- No se documentan sesgos específicos, pero al entrenarse sobre presentaciones de empresas estadounidenses puede heredar sesgos de representación sectorial o de tamaño de compañía.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda validar el rendimiento en el dominio concreto antes de producción.
- No es un modelo generativo: no puede responder preguntas ni resumir; solo etiqueta tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AAU-NLP/BERT-SL1000
- Dataset HiFi-KPI: https://huggingface.co/datasets/AAU-NLP/HiFi-KPI
- Repositorio de código: https://github.com/aaunlp/HiFi-KPI
- Paper (arXiv): https://huggingface.co/papers/2502.15411
- Paper (ACL Anthology): https://aclanthology.org/2026.lrec-1.30/
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
