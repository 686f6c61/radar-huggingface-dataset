# AmirMohseni/modernbert-large-v3-legal-guidance-prefix-len4096-seed42

## Resumen

ModernBERT-large-v3-legal-guidance-prefix-len4096-seed42 es un modelo de clasificación de texto desarrollado por AmirMohseni (Amirreza Mohseni, con Gerasimos Spanakis como coautor del paper asociado) y construido mediante fine-tuning de `answerdotai/ModernBERT-large`. Su tarea es binaria y muy específica: detectar si en el prefijo acumulado de turnos de usuario de una conversación multi-turno con un LLM ya ha aparecido una necesidad de orientación legal (legal guidance). Es, por tanto, un componente de enrutamiento y detección temprana, no un sistema de asesoramiento jurídico.

El modelo resuelve un problema de ingeniería de producto: decidir en qué momento de una conversación conviene derivar al usuario a recursos legales, sin esperar al final del diálogo. Para ello se entrena sobre todos los prefijos posibles de cada conversación, ponderando cada prefijo por la inversa del número de turnos de usuario de su conversación, de modo que cada conversación aporta un peso total de 1.0 al entrenamiento. La longitud máxima de entrada es de 4096 tokens, lo que permite clasificar prefijos largos sin truncar.

La relevancia actual es doble: por un lado, aplica la arquitectura ModernBERT (transformer encoder con atención eficiente y contexto largo) a una tarea de clasificación jerárquica con etiquetas plateadas; por otro, publica un conjunto de métricas poco habitual en modelos de este tamaño, incluyendo análisis de onset (turno exacto en el que aparece la necesidad legal) y evaluación sobre un gold set de 200 conversaciones adjudicadas por humanos. El modelo es pequeño (395,8 M de parámetros), de licencia Apache 2.0 y solo en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large), clasificación de prefijos con cabeza de clasificación binaria |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors en fp32/bf16; admite cuantización estándar vía transformers/GGUF no documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-large` (revisión resuelta `45bb4654a4d5aaff24dd11d4781fa46d39bf8c13`), un encoder transformer con mecanismos de atención eficiente y soporte nativo de contexto largo, y le añade una cabeza de clasificación para la tarea de detección de orientación legal en prefijos. La formulación del task genera un ejemplo por cada turno de usuario: los prefijos anteriores a `first_guidance_user_turn_id` son negativos, el prefijo de onset y todos los posteriores son positivos, y todas las conversaciones sin orientación legal son negativas en todos sus prefijos. El prefijo final coincide con la serialización completa de la conversación usando solo turnos de usuario, lo que permite comparar con el modelo de referencia del paper.

El entrenamiento se realizó sobre el dataset `AmirMohseni/WildChat-Legal-Classification-V3-Hierarchical` (revisión resuelta `489b87c18e571e8c7e9a3b1c2463b79e50cef120`), con 1.632 conversaciones y 4.865 prefijos en train (2.042 prefijos positivos) y 290 conversaciones y 912 prefijos en validación (376 positivos). Se usó una NVIDIA A100-SXM4-40GB, 3 épocas, learning rate 5e-05, batch efectivo 32, weight decay 0.01, semilla 42 y ponderación de pérdida con igual peso total por conversación. El umbral 0.36 se seleccionó sobre la validación plateada maximizando macro-F1 ponderado por conversación, con F1 de la clase positiva como desempate. No se documenta RLHF ni DPO: es un fine-tuning supervisado con etiquetas plateadas (silver labels) no validadas humanamente para el onset.

## Capacidades

- Clasificación binaria de prefijos de conversación: determina si ya existe una necesidad de orientación legal en el acumulado de turnos de usuario.
- Clasificación a nivel de conversación completa: el prefijo final reproduce la serialización usuario-only del modelo de comparación del paper.
- Detección de onset: estimación del turno de usuario en el que aparece la necesidad legal, con precisión exacta de 0.7388 y tolerancia de un turno de 0.8060 sobre validación plateada.
- Enrutamiento temprano en pipelines de diálogo: pensado para decidir cuándo derivar a recursos legales antes del final de la conversación.
- Manejo de contexto largo: entradas de hasta 4096 tokens, adecuado para prefijos de conversaciones extensas.
- Compatibilidad con `text-embeddings-inference` y `endpoints_compatible`, según los tags del repositorio.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito; es un encoder de clasificación, no un modelo generativo.

## Casos de uso

- Enrutamiento en asistentes legales: el modelo se ejecuta tras cada turno de usuario y, si la probabilidad supera el umbral 0.36, el orquestador activa una respuesta con recursos legales o deriva a un especialista. Es adecuado por su bajo coste (395,8 M de parámetros) y su capacidad de evaluar prefijos largos.
- Moderación y cumplimiento en plataformas de chat: detectar conversaciones con contenido de índole legal para aplicar políticas de revisión, registro o escalado, usando la clasificación por prefijo sin esperar al cierre del diálogo.
- Analítica de producto sobre logs de LLM: procesar por lotes conversaciones históricas para cuantificar qué proporción de usuarios plantea necesidades legales y en qué turno, aprovechando las métricas de onset publicadas.
- Investigación en NLP jurídico: servir como baseline reproducible para estudios de detección temprana de necesidades legales, con dataset, código, run de W&B y artefactos de validación publicados.
- Filtrado previo en pipelines RAG jurídicos: usar la señal de prefijo para decidir si conviene invocar un recuperador sobre una base de normativa, evitando costes innecesarios en conversaciones sin componente legal.
- Evaluación de calidad de asistentes: comparar la distribución de onset detectada por el modelo con la anotación humana para auditar si un asistente responde con orientación legal demasiado tarde.
- Segmentación de conversaciones para etiquetado activo: priorizar para revisión humana aquellas conversaciones con onset detectado, reduciendo el volumen de anotación manual.

## Benchmarks y rendimiento

Resultados de validación sobre el split plateado (umbral 0.36):

| Evaluacion | Macro-F1 | Positive F1 | AUPRC | Accuracy | Balanced accuracy |
|---|---:|---:|---:|---:|---:|
| Todos los prefijos, ponderado por conversación | 0.8741 | 0.8529 | 0.9181 | 0.8777 | 0.8782 |
| Todos los prefijos, sin ponderar | 0.8385 | 0.8144 | 0.8973 | 0.8421 | 0.8419 |
| Prefijos finales/completos | 0.8753 | 0.8667 | 0.9344 | 0.8759 | 0.8757 |

Análisis de onset sobre validación plateada:

| Medida | Valor |
|---|---:|
| Tasa de falsa alarma en conversaciones negativas | 0.1410 |
| Tasa de falsa alarma pre-onset | 0.1119 |
| Tasa de orientación no detectada | 0.1045 |
| Precisión exacta de onset | 0.7388 |
| Precisión con tolerancia de un turno de usuario | 0.8060 |
| Error absoluto medio de turno entre positivos detectados | 0.3500 |

Resultados sobre gold set de 200 conversaciones adjudicadas por humanos:

| Prefijo | Accuracy | Macro-F1 |
|---|---:|---:|
| Tras el turno de usuario 1 (N=200) | 0.825 | 0.819 |
| Tras el turno de usuario 2 (N=104) | 0.865 | 0.865 |
| Tras el turno final de usuario (N=200) | 0.860 | 0.859 |

No se han publicado en la información disponible comparaciones numéricas con otros modelos en las mismas tablas; el paper referencia un modelo de comparación sobre serialización usuario-only, pero sus cifras no se incluyen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en fp16/bf16 para los 395,8 M de parámetros, más activaciones; en la práctica cabe holgadamente en 4-8 GB según longitud de secuencia (hasta 4096 tokens).
- GPU recomendadas: cualquier GPU con al menos 8 GB para secuencias largas; A100/H100 no son necesarias para inferencia, solo se usó A100-SXM4-40GB para entrenamiento.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y similares; también en GPUs de 8 GB con batch pequeño.
- Opciones de despliegue: `transformers` (librería declarada), `text-embeddings-inference` (tag del repo), endpoints compatibles de Hugging Face; para CPU, exportación a ONNX o cuantización dinámica no documentada en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño y arquitectura encoder, es esperable un coste por prefijo muy inferior al de un modelo generativo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| modernbert-large-v3-legal-guidance-prefix-len4096-seed42 | 395,8 M | 4096 | Clasificación binaria de prefijos de conversación (legal guidance) | Apache 2.0 | Hugging Face, 7 descargas |
| answerdotai/ModernBERT-large (base) | ~395 M | 8192 | Encoder general purpose | Apache 2.0 | Hugging Face |
| Modelo de comparación del paper (serialización usuario-only de conversación completa) | no disponible | no disponible | Clasificación a nivel de conversación | no disponible | no disponible |

El modelo base ModernBERT-large ofrece el doble de contexto nominal (8192) pero no está especializado en la tarea; este fine-tuning sacrifica ese margen al entrenar a 4096 y gana una cabeza de clasificación específica con métricas de onset. No se dispone de cifras de rendimiento del modelo de comparación del paper en la información proporcionada, por lo que la comparación cuantitativa queda limitada a las tablas de validación y gold set de este modelo.

## Limitaciones y advertencias

- No es un sistema de asesoramiento legal: la model card prohíbe explícitamente usarlo para determinar si una persona tiene una reclamación legal válida.
- Etiquetas plateadas: las anotaciones de primer turno de orientación no fueron validadas humanamente de forma independiente; las métricas de onset no deben presentarse como evaluación gold.
- El gold set de 200 conversaciones sí está adjudicado por humanos, pero solo evalúa etiquetas a nivel de conversación, no el onset.
- Solo inglés: el dataset es monolingüe y sin jurisdicción específica; no se ha evaluado en otros idiomas ni en marcos legales concretos.
- Entrenado con una única semilla (42), por lo que no hay estimación de varianza entre ejecuciones.
- Tasa de falsa alarma del 14,10 % en conversaciones negativas y tasa de orientación no detectada del 10,45 % sobre validación plateada; en producción esto implica derivaciones innecesarias y casos perdidos.
- El dataset deriva de logs públicos de interacción con LLM y puede contener contenido sensible; su uso downstream debe considerar privacidad y anonimización.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza jurídica de la tarea exige revisión humana y avisos legales claros en cualquier producto que la integre.
- No apto para generación de texto, tool calling ni agentes: es un clasificador; integrarlo requiere un orquestador externo.
- Sesgos no documentados en la model card más allá de la limitación lingüística y jurisdiccional; no se han publicado análisis de sesgo por subgrupos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmirMohseni/modernbert-large-v3-legal-guidance-prefix-len4096-seed42
- Paper: https://arxiv.org/abs/2610.25159
- Código: https://github.com/Amir-Mohseni/Legal-Guidance-in-the-Wild
- Dataset: https://huggingface.co/datasets/AmirMohseni/WildChat-Legal-Classification-V3-Hierarchical
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Run de W&B: https://wandb.ai/rl-research-team/legal-guidance-prefix-v3/runs/u0m7x6qb
