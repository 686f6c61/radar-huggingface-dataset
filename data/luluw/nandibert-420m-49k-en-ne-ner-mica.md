# luluw/NandiBERT-420M-49k-en-ne-NER-mica

## Resumen

NandiBERT-420M-49k-en-ne-NER-mica es un modelo de reconocimiento de entidades nombradas (NER) para ingles, nepali y texto romanizado nepali (tambien llamado Neglish). Lo publica el usuario luluw sobre el encoder NandiBERT-450M de FrontiersMind, un modelo base orientado a lenguas indicas e ingles. El resultado es un checkpoint fusionado que incorpora adaptadores MiCA en el encoder y una cabeza sigmoide multi-etiqueta B/I para cuatro tipos de entidad: persona (PER), localizacion (LOC), organizacion (ORG) y fecha (DATE).

El modelo resuelve un problema concreto: la mayoria de sistemas NER estan entrenados para texto en escritura nativa, y fallan cuando el nepali aparece transliterado al alfabeto latino, un formato muy habitual en redes sociales, mensajes y foros. Este checkpoint declara un F1 por solapamiento de 0,9345 sobre un conjunto de test de 9291 ejemplos, con un F1 de 0,9293 especificamente en el segmento romanizado, lo que lo hace util para pipelines de extraccion de informacion en dominios ruidosos.

Tecnicamente es un encoder transformer de 418,4 millones de parametros con vocabulario de 49k tokens, entrenado con secuencia maxima de 1024 tokens y ajustado mediante PEFT con adaptadores MiCA. No es un modelo generativo: su salida es una clasificacion token a token, por lo que se integra como componente dentro de pipelines mayores de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (nandi_encoder, codigo personalizado) con cabeza de clasificacion token a token |
| Parametros totales | 418.447.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ne (nepali, incluye romanizado), en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (encoder + `ner_classifier.safetensors`) |
| Etiquetas de entidad | PER, LOC, ORG, DATE (esquema B/I multi-etiqueta con sigmoide) |
| Modelo base | luluw/NandiBERT-420M-49k-en-ne-trim y FrontiersMind/NandiBERT-450M |
| Metodo de ajuste | MiCA (PEFT, `init_lora_weights="mica"`) |
| Tamano del repo | 1,7 GB |

## Arquitectura y entrenamiento

El modelo parte del encoder NandiBERT-450M de FrontiersMind, recortado y adaptado en el checkpoint intermedio NandiBERT-420M-49k-en-ne-trim. Sobre ese encoder se aplica un ajuste fino con MiCA, una variante de LoRA con inicializacion guiada por SVD. La asignacion de rango es por grupo de modulos: r = 64 en los modulos de atencion y r = 128 en los modulos MLP. Los adaptadores se fusionan en el encoder, de modo que el checkpoint publicado no requiere cargar adaptadores por separado.

La cabeza de clasificacion es una capa lineal de `hidden_size` a `num_tags` que se guarda aparte en `ner_classifier.safetensors` y se aplica con activacion sigmoide, lo que permite etiquetas B e I independientes por token en lugar de una softmax excluyente. El entrenamiento usa 3 epocas, batch efectivo de 32 (4 de batch por 4 de acumulacion en 2 GPU T4), learning rate 3e-4 y secuencia maxima de 1024 tokens. Se aplica augmentation de capitalizacion sobre el texto en escritura latina, un detalle relevante para el segmento romanizado, donde las mayusculas son inconsistentes.

El modelo requiere `trust_remote_code=True` porque el encoder usa codigo personalizado no incluido en el paquete estandar de transformers. La carga tipica descarga el encoder con `AutoModel`, construye la capa lineal a partir de `ner_config.json` y aplica el umbral de 0,5 sobre las probabilidades sigmoides para reconstruir los spans.

## Capacidades

- Reconocimiento de entidades nombradas en cuatro categorias: persona, localizacion, organizacion y fecha.
- Procesamiento de nepali en escritura devanagari, nepali romanizado (Neglish) e ingles, ademas de texto con escritura mixta.
- Extraccion de spans con offsets de caracteres, lo que permite mapear las entidades al texto original sin re-tokenizar.
- Clasificacion multi-etiqueta por token mediante sigmoide, con umbral ajustable en inferencia.
- Manejo de fechas en formatos numericos y textuales dentro del texto de entrada.
- Extraccion de caracteristicas del encoder (`feature-extraction`) ademas de la tarea de token classification.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de extraccion.

## Casos de uso

- Extraccion de entidades en redes sociales y foros nepalis: el modelo esta entrenado explicitamente para texto romanizado, de modo que puede procesar publicaciones donde el nepali aparece escrito con alfabeto latino y mayusculas inconsistentes, un escenario donde los NER convencionales fallan.
- Anonimizacion y pseudonimizacion de datos: detectar PER, LOC, ORG y DATE en textos antes de almacenarlos o compartirlos permite enmascarar informacion personal en corpus de investigacion o datasets de entrenamiento.
- Enriquecimiento de bases de datos periodisticas: indexar articulos en ingles y nepali extrayendo personas, organizaciones y localizaciones para construir grafos de entidades y busqueda facetada.
- Procesamiento de documentos administrativos y formularios: identificar fechas y organizaciones en correspondencia o registros para alimentar sistemas de gestion documental.
- Analisis de opinion y monitorizacion de marca: extraer organizaciones y localizaciones de menciones publicas para agregar sentimiento por entidad en paneles de analitica.
- Preprocesado para pipelines RAG: etiquetar entidades en los documentos antes de la indexacion vectorial, de modo que las consultas puedan filtrarse por persona, organizacion o fecha ademas de por similitud semantica.
- Construccion de datasets de NER para lenguas de bajos recursos: usar el modelo como etiquetador debil sobre texto no anotado y revisar manualmente las predicciones de alta confianza para ampliar corpus anotados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto de test de 9291 ejemplos, con dos metricas: coincidencia exacta del span y solapamiento parcial.

| Metrica | Precision | Recall | F1 |
|---|---|---|---|
| Solapamiento, global | 0,9498 | 0,9196 | 0,9345 |
| Coincidencia exacta, micro | no disponible | no disponible | 0,7001 |
| Tasa de falsos positivos en frases sin entidades | no disponible | no disponible | 3,37 % |

Desglose por tipo de entidad (F1 por solapamiento):

| Entidad | F1 exacto | F1 solapamiento | Soporte |
|---|---|---|---|
| Persona (PER) | 0,6991 | 0,9576 | 4969 |
| Localizacion (LOC) | 0,6923 | 0,9149 | 4052 |
| Organizacion (ORG) | 0,6913 | 0,9134 | 3247 |
| Fecha (DATE) | 0,7709 | 0,9706 | 898 |

Desglose por escritura (F1 por solapamiento):

| Segmento | n | Precision | Recall | F1 |
|---|---|---|---|---|
| Todas las escrituras | 9291 | 0,9498 | 0,9196 | 0,9345 |
| Romanizado / Neglish | 6625 | 0,9476 | 0,9117 | 0,9293 |
| Devanagari | 2198 | 0,9491 | 0,9301 | 0,9395 |
| Ingles | 238 | 0,9751 | 0,9833 | 0,9792 |
| Escritura mixta | 228 | 0,9898 | 0,9898 | 0,9898 |

No se han publicado comparaciones con otros modelos NER en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB solo para pesos, mas activaciones; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- VRAM estimada en fp16/bf16: en torno a 0,9 GB de pesos, con margen para batches pequenos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); para lotes grandes en produccion, A10G, L4, A100 o H100 ofrecen mayor throughput.
- Cabe en GPU consumer: si, incluidas GPUs de gama baja y portatiles con 4-6 GB de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el encoder personalizado); el codigo de ejemplo de la model card carga el encoder y la cabeza por separado, por lo que no funciona como pipeline estandar de `token-classification` sin envolverlo. La conversion a ONNX o a formatos de llama.cpp/Ollama no esta documentada y requeriria trabajo adicional por el codigo personalizado.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con 418 M de parametros y secuencias de hasta 1024 tokens, se espera un throughput alto en GPU, pero no hay cifras publicadas.
- CPU: viable para inferencia de baja concurrencia dado el tamano moderado del modelo, aunque sin datos medidos.

## Comparativa con modelos similares

No se han publicado comparaciones directas con otros modelos NER nepali-ingles en la informacion disponible. La tabla siguiente recoge solo los datos verificables del propio modelo frente a referencias genericas de la categoria, marcando como no disponible lo que no se conoce.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NandiBERT-420M-49k-en-ne-NER-mica | 418 M | 1024 tokens | Encoder NER, 4 entidades, multiescritura | no disponible | Hugging Face |
| NandiBERT-450M (base) | ~450 M | no disponible | Encoder multilingue sin cabeza NER | no disponible | Hugging Face (FrontiersMind) |
| Alternativas NER nepali-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre cuatro tipos de entidad (PER, LOC, ORG, DATE); no detecta MISC, cantidades, productos ni otras categorias habituales en NER.
- La coincidencia exacta de spans es notablemente inferior al solapamiento (F1 exacto 0,7001 frente a 0,9345), lo que indica que los limites de las entidades son imprecisos; para tareas que exijan spans exactos conviene revisar o postprocesar.
- Tasa de falsos positivos del 3,37 % en frases sin entidades: puede generar entidades espurias en texto limpio, relevante en sistemas de anonimizacion donde un falso positivo tiene coste.
- Secuencia maxima de 1024 tokens: los documentos largos deben trocearse, con riesgo de perder entidades que crucen la frontera entre fragmentos.
- El modelo requiere `trust_remote_code=True` y carga manual de la cabeza de clasificacion; no es plug-and-play con el pipeline estandar de transformers.
- La licencia no esta declarada, lo que impide asumir uso comercial sin contactar con el autor.
- El soporte de ingles se evalua sobre solo 238 ejemplos, por lo que las cifras de ese segmento tienen alta varianza.
- El modelo base se presenta como encoder para lenguas indicas; el ajuste se limita a nepali e ingles, y no hay evidencia de generalizacion a otras lenguas indicas.
- Riesgo de sesgo: el corpus de entrenamiento no esta descrito, de modo que no se puede evaluar el sesgo geografico, de genero o de representacion de nombres.
- Al ser un modelo discriminativo, no genera explicaciones ni texto; cualquier alucinacion se manifiesta como etiquetas incorrectas, no como texto inventado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luluw/NandiBERT-420M-49k-en-ne-NER-mica
- Modelo base NandiBERT-450M: https://huggingface.co/FrontiersMind/NandiBERT-450M
- Checkpoint intermedio: https://huggingface.co/luluw/NandiBERT-420M-49k-en-ne-trim
- Repositorio de transformers: https://github.com/huggingface/transformers
- Documentacion de PEFT: https://huggingface.co/docs/peft
