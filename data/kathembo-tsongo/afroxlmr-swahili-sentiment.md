# kathembo-tsongo/afroxlmr-swahili-sentiment

## Resumen

`kathembo-tsongo/afroxlmr-swahili-sentiment` es un modelo de clasificación de texto publicado en Hugging Face por el usuario kathembo-tsongo. Por su nombre y por la arquitectura declarada en los metadatos (`xlm-roberta`), se trata de un ajuste fino de la familia XLM-RoBERTa orientado al análisis de sentimiento en suajili (swahili), una de las lenguas con mayor número de hablantes de África Oriental. El repositorio contiene 278.045.955 parámetros en pesos y ocupa 1,1 GB, lo que concuerda con un encoder de tipo base (XLM-R base tiene 278 M de parámetros).

El modelo se distribuye en formato `safetensors` y es compatible con la librería `transformers`, además de estar etiquetado para `text-embeddings-inference` y ser compatible con endpoints de inferencia. Resulta relevante por dos motivos: cubre una tarea de NLP de bajo recurso (clasificación de sentimiento en suajili) y lo hace partiendo de un encoder multilingüe consolidado, lo que reduce el coste de entrenamiento frente a modelos monolingües.

La información disponible es muy escasa: la model card es la plantilla automática de Hugging Face sin rellenar, no se especifica licencia, idiomas declarados, dataset de entrenamiento ni métricas de evaluación. Cualquier uso en producción debería ir precedido de una validación propia sobre datos representativos del dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, según tag `xlm-roberta`) |
| Parametros totales | 278.045.955 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`, probablemente fp32/fp16; no confirmado) |
| Idiomas soportados | no disponible (el nombre sugiere suajili; no declarado en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification |
| Tamano del repositorio | 1,1 GB |
| Libreria | transformers |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura corresponde a un encoder transformer de la familia XLM-RoBERTa, según el tag `xlm-roberta` de los metadatos del Hub. Con 278.045.955 parámetros, el tamaño coincide con la variante base de XLM-RoBERTa (12 capas, dimensión oculta 768, 12 cabezas de atención), que emplea tokenización SentencePiece con un vocabulario multilingüe de 250.000 tokens. Al ser un modelo de clasificación, se espera una cabeza de clasificación superpuesta al encoder, aunque el número de clases (por ejemplo, positivo/negativo o positivo/neutro/negativo) no está documentado.

No hay información sobre el procedimiento de entrenamiento: ni el dataset utilizado, ni el número de tokens, ni si hubo ajuste fino completo o con adaptadores, ni hiperparámetros, ni si se aplicó algún tipo de regularización o balanceo de clases. La model card es la plantilla automática de Hugging Face con todos los campos marcados como "[More Information Needed]". Tampoco se documenta ninguna innovación técnica específica (decodificación especulativa, atención lineal, etc.), lo cual es esperable en un encoder de clasificación ajustado.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, orientado presumiblemente a análisis de sentimiento en suajili.
- Representaciones contextuales: al ser un encoder XLM-RoBERTa, puede extraer embeddings de frases o tokens para tareas downstream (similitud, clustering, recuperación).
- Multilingüismo potencial: XLM-RoBERTa se preentrenó sobre 100 idiomas; el ajuste específico podría degradar el rendimiento en idiomas distintos del suajili, pero no hay datos para confirmarlo.
- No soporta generación de texto: es un modelo encoder-only, no un modelo causal.
- No hay evidencia de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Longitud de entrada limitada por la arquitectura XLM-RoBERTa (habitualmente 512 tokens), aunque no está confirmado en la documentación.

## Casos de uso

- Análisis de sentimiento en redes sociales en suajili: clasificar tuits, comentarios de Facebook o mensajes de foros en suajili para monitorizar la opinión pública en Kenia, Tanzania o Uganda. El modelo está etiquetado específicamente para esta tarea y lengua.
- Moderación de contenido en plataformas locales: detectar mensajes con carga negativa o tóxica en comunidades de África Oriental, usando la salida de clasificación como señal previa a una revisión humana.
- Encuestas y feedback de clientes: procesar respuestas abiertas en suajili de encuestas de satisfacción o formularios de atención al cliente para agregar sentimiento por producto, región o periodo.
- Análisis de reseñas de comercio electrónico: clasificar reseñas de productos en suajili en marketplaces locales para generar puntuaciones agregadas y alertas de calidad.
- Monitorización de medios de comunicación: seguimiento de medios digitales en suajili para detectar cambios de tono en la cobertura de temas políticos o económicos.
- Investigación en NLP de bajo recurso: servir como línea base o punto de partida para experimentos de clasificación en suajili, o para generar etiquetas débiles que alimenten modelos mayores.
- Extracción de embeddings para búsqueda semántica en suajili: usar las representaciones del encoder para indexar documentos y recuperar pasajes similares en aplicaciones de FAQ o atención al cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación (accuracy, F1, precisión, recall) ni comparaciones con otros modelos. Tampoco hay información sobre el conjunto de test utilizado ni sobre el protocolo de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB en fp32 (278 M de parámetros × 4 bytes); aproximadamente 0,55 GB en fp16/bf16. Con cuantización a int8 se podría reducir a unos 0,3 GB, aunque no hay versiones cuantizadas publicadas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o RTX 4090 pueden ejecutar el modelo con holgura; también funciona en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` (según los tags del Hub), y servidores compatibles con endpoints de Hugging Face. No hay versiones GGUF ni ONNX publicadas en el repositorio.
- Latencia y throughput estimados: no disponibles. Para un encoder de 278 M de parámetros en una GPU moderna, se esperan latencias de decenas de milisegundos por lote pequeño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kathembo-tsongo/afroxlmr-swahili-sentiment | 278 M | no disponible (arquitectura XLM-R, hasta 512 tokens) | Clasificación de sentimiento (suajili) | no disponible | Hugging Face |
| xlm-roberta-base (FacebookAI) | 278 M | 512 tokens | Encoder multilingüe genérico | MIT | Hugging Face |
| afro-xlmr-base (Davlan) | 278 M | 512 tokens | Encoder multilingüe para lenguas africanas | MIT (según el modelo base) | Hugging Face |
| bert-base-multilingual-cased (Google) | 110 M | 512 tokens | Encoder multilingüe genérico | Apache 2.0 | Hugging Face |

La comparativa se basa en modelos de la misma familia y tamaño, ya que no hay información sobre otros ajustes específicos de sentimiento en suajili en los datos proporcionados. El modelo aquí descrito se diferencia de los encoders genéricos por estar ajustado a una tarea concreta, pero no hay métricas que permitan afirmar que supera a las alternativas.

## Limitaciones y advertencias

- Model card vacía: todos los campos de documentación están sin rellenar, incluidos desarrollador, licencia, idiomas, datos de entrenamiento y evaluación. No se puede verificar el origen de los datos ni el proceso de ajuste.
- Licencia no disponible: no se especifica licencia, lo que impide determinar si el uso comercial está permitido. En producción habría que contactar con el autor o asumir el riesgo legal.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos demográficos, regionales o de dominio. Un modelo de sentimiento entrenado con datos de una región concreta puede generalizar mal a otras variantes del suajili.
- Riesgo de alucinación: en un modelo de clasificación, el riesgo se traduce en etiquetas incorrectas o sobreconfiadas, especialmente en textos ambiguos, sarcásticos o con mezcla de idiomas (code-switching suajili-inglés, muy común en la región).
- Limitaciones de contexto: la arquitectura XLM-RoBERTa limita la entrada a 512 tokens; textos más largos requieren truncado o segmentación, lo que puede perder información relevante.
- Idiomas: aunque el nombre indica suajili, no se declara oficialmente el conjunto de idiomas soportados; el rendimiento en otros idiomas no está garantizado.
- Sin benchmarks: no hay evidencia cuantitativa de calidad; cualquier despliegue debería incluir una evaluación propia sobre datos representativos.
- Repositorio con 0 descargas y 0 likes: no hay señal de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kathembo-tsongo/afroxlmr-swahili-sentiment
- Paper de XLM-RoBERTa (referenciado en los tags como arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental de ML (citada en la plantilla de la model card): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre emisiones de carbono en ML: https://arxiv.org/abs/1910.09700
