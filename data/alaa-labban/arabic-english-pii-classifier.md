# Alaa-Labban/arabic-english-pii-classifier

## Resumen

El Arabic-English PII Classifier es un modelo de clasificación de texto obtenido mediante fine-tuning de `FacebookAI/xlm-roberta-base` (278 millones de parámetros) sobre un corpus propio de 994 mensajes etiquetados en árabe e inglés. Su tarea es asignar cada fragmento de texto a una de tres categorías —genérico, público o PII sensible— bajo el marco de la Ley de Protección de Datos Personales (PDPL) de Arabia Saudí. Lo desarrolla Alaa Labban como componente de IA de un proyecto de fin de grado en la Universidad King Abdulaziz (2026).

El modelo resuelve un problema concreto de prevención de fuga de datos (DLP): decidir si un documento contiene datos personales sensibles antes de que se comparta. No localiza entidades individuales, sino que clasifica pasajes completos, lo que lo hace adecuado como filtro previo en pipelines de escaneo documental. Su relevancia actual radica en la escasez de clasificadores PII bilingües árabe-inglés alineados con normativa regional del Golfo.

Se distribuye con licencia MIT, en formato safetensors, con un repositorio de 1,1 GB y pipeline `text-classification`. El punto de operación recomendado por el autor para decisiones de bloqueo es un umbral de 0,85 sobre la clase `sensitive_pii`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación de secuencia |
| Parametros totales | 278.045.955 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización no documentada por el autor) |
| Idiomas soportados | árabe (ar), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer multilingüe, al que se añade una cabeza de clasificación sobre la representación del token especial de secuencia. La salida es una distribución sobre tres clases: `generic`, `public` y `sensitive_pii`. El entrenamiento se realizó con el `Trainer` de Hugging Face durante 3 épocas, con longitud máxima de 256 tokens y selección del mejor checkpoint por exactitud de validación.

El corpus de entrenamiento consta de 994 mensajes etiquetados (432 genéricos, 306 públicos y 256 sensibles), de los cuales 125 son árabes, con partición estratificada 80/20 y semilla 42. No se documenta el uso de RLHF, DPO ni aumentación de datos. La innovación principal no es arquitectónica sino de dominio: la taxonomía de tres clases está alineada explícitamente con las categorías de la PDPL saudí, y el modelo se integra en un escáner de archivos que bloquea documentos antes de su compartición.

## Capacidades

- Clasificación de texto en tres clases (`generic`, `public`, `sensitive_pii`) para pasajes en árabe o inglés.
- Detección de datos personales sensibles orientada a decisiones de bloqueo con umbral configurable (el autor recomienda 0,85).
- Funcionamiento bilingüe árabe-inglés en el mismo modelo, sin necesidad de enrutado por idioma.
- Integración directa con `transformers.pipeline("text-classification")`.
- Capacidad de transferencia cero a otros idiomas y dominios PII: 85,9 % de recall sobre 1.000 filas con PII del dataset AI4Privacy pii-masking-200k en inglés, francés, alemán e italiano.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio; es un clasificador discriminativo, no un modelo generativo.

## Casos de uso

- Prevención de fuga de datos en compartición de documentos: el modelo actúa como filtro previo en un escáner DLP que bloquea archivos cuando la puntuación de `sensitive_pii` supera 0,85, tal como implementa el autor en su repositorio.
- Cumplimiento de la PDPL saudí: clasificación automática de comunicaciones y documentos internos para identificar tratamientos de datos personales que requieran evaluación de impacto o medidas de seguridad adicionales.
- Moderación de envíos en correo corporativo: análisis por fragmentos de 256 tokens (unos 800 caracteres en árabe) para detectar números de identidad nacional, teléfonos u otros identificadores antes del envío.
- Etiquetado asistido de datasets de privacidad: uso del clasificador para preetiquetar grandes volúmenes de texto bilingüe y reducir el coste de anotación humana, con revisión posterior de los casos cercanos al umbral.
- Filtrado en pipelines de ingesta de datos para entrenamiento: descarte de documentos con PII sensible antes de incorporarlos a corpus de entrenamiento de otros modelos.
- Auditoría de repositorios documentales: escaneo por lotes de archivos históricos para inventariar qué documentos contienen datos sensibles y priorizar su anonimización.
- Detección en entornos multilingües más allá del par árabe-inglés: su recall del 85,9 % en cero disparos sobre francés, alemán e italiano permite usarlo como primera barrera en organizaciones con documentación europea, siempre con validación propia.

## Benchmarks y rendimiento

Evaluación sobre partición retenida de 199 mensajes no vistos en entrenamiento:

| Metrica | Valor |
|---|---|
| Exactitud | 94,97 % |
| F1 macro | 0,950 |
| Recall de PII sensible | 100 % (51/51) |
| Precisión de PII sensible con umbral 0,85 | 89,5 % |
| Exactitud en filas árabes (n=19) | 84,2 % |
| Exactitud en filas inglesas (n=180) | 96,1 % |

Evaluación en cero disparos sobre 1.000 filas con PII del dataset AI4Privacy pii-masking-200k (inglés, francés, alemán, italiano): 85,9 % de recall.

No se han publicado comparaciones con otros clasificadores PII en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278 millones de parámetros); en fp16 alrededor de 0,6 GB, más el overhead de activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en T4, L4, RTX 3060 y superiores. Para alto throughput, A10G o L4 son suficientes dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más de VRAM (GTX 1650, RTX 3050 en adelante). También puede ejecutarse en CPU con latencias de decenas de milisegundos por fragmento.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (TEI) para clasificación, o exportación a ONNX Runtime para inferencia en CPU. vLLM y TGI no son la vía natural para un encoder de clasificación, aunque TGI soporta tareas de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Arabic-English PII Classifier | 278 M | 256 tokens | ar, en | MIT | Clasificación de pasaje en 3 clases alineada con PDPL |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | 100 idiomas | MIT | Encoder multilingüe genérico, sin fine-tuning PII |
| Microsoft Presidio (analyzer) | no aplica (basado en reglas y NER) | no aplica | multilingüe | MIT | Detección y localización de entidades PII mediante reglas y modelos NER |
| Modelos NER tipo `dslim/bert-base-NER` | ~110 M | 512 tokens | en | MIT | Etiquetado de entidades (PER, ORG, LOC), no clasificación de sensibilidad |

La diferencia clave frente a Presidio y los modelos NER es que este clasificador no localiza entidades: emite una etiqueta por pasaje. Eso lo hace más simple de integrar como filtro binario de bloqueo, pero impide usarlo para anonimización selectiva por entidad.

## Limitaciones y advertencias

- El entrenamiento se basa en solo 994 mensajes redactados para el proyecto; el comportamiento sobre texto corporativo real, más ruidoso, no se ha medido.
- La partición retenida contiene únicamente 19 mensajes árabes, por lo que la exactitud del 84,2 % en árabe es indicativa y no concluyente.
- Ventana máxima de 256 tokens: los textos largos deben trocearse (el autor sugiere unos 800 caracteres en árabe), lo que puede fragmentar entidades y degradar la clasificación en los bordes de cada trozo.
- Clasifica pasajes completos y no localiza entidades individuales; no sirve por sí solo para anonimizar o enmascarar campos concretos.
- Riesgo de falsos positivos: con umbral 0,85 la precisión es del 89,5 %, de modo que aproximadamente uno de cada diez bloqueos será incorrecto; conviene prever revisión humana o cola de excepciones.
- Sesgo de dominio y de idioma: el corpus es pequeño, de un único origen y con fuerte predominio del inglés (180 de 199 filas de evaluación), lo que puede infrarepresentar variedades dialectales del árabe y jerga sectorial.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantía del autor sobre idoneidad regulatoria; la alineación con la PDPL es conceptual y no una certificación de cumplimiento.
- No es un modelo generativo: no admite instrucciones, razonamiento ni tool calling, y no debe emplearse fuera de la tarea de clasificación para la que fue entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alaa-Labban/arabic-english-pii-classifier
- Repositorio con código, evaluación y escáner de documentos: https://github.com/AlaaLabban/arabic-english-pii-classifier
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset de evaluación en cero disparos: https://huggingface.co/datasets/ai4privacy/pii-masking-200k
