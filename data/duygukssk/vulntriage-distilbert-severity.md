# duygukssk/vulntriage-distilbert-severity

## Resumen

vulntriage-distilbert-severity es un modelo de clasificación de texto basado en la arquitectura DistilBERT, publicado por el usuario duygukssk en Hugging Face. Por su nombre y su pipeline (`text-classification`), está orientado a la triaje de vulnerabilidades de seguridad, concretamente a la asignación de niveles de severidad a partir de descripciones textuales de vulnerabilidades (por ejemplo, avisos CVE o informes de fallos). El modelo cuenta con 66.956.548 parámetros totales según los pesos en safetensors, lo que es coherente con la arquitectura DistilBERT (66 millones de parámetros en su versión base).

La relevancia del modelo radica en su enfoque de dominio específico: aplicar un transformer compacto y eficiente a una tarea de clasificación acotada, lo que permite desplegarlo en entornos con recursos limitados y con baja latencia. Sin embargo, la model card está generada automáticamente y no contiene información sustantiva sobre datos de entrenamiento, licencia, idiomas, métricas de evaluación ni uso previsto, por lo que la mayor parte de las especificaciones técnicas no están disponibles.

El repositorio tiene un tamaño de 0,3 GB, no registra descargas ni likes en el momento de la consulta y fue creado en diciembre de 2026. Se trata, por tanto, de un artefacto reciente y sin validación comunitaria documentada, lo que debe tenerse en cuenta antes de considerarlo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parámetros totales | 66.956.548 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no documentado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a DistilBERT, un transformer encoder de tipo BERT destilado mediante knowledge distillation, con 6 capas y 66 millones de parámetros en su configuración base. El modelo se distribuye como un checkpoint de `transformers` para la tarea de clasificación de texto, con una cabeza de clasificación sobre el token `[CLS]`. El tag `arxiv:1910.09700` hace referencia al artículo de DistilBERT (Sanh et al., 2019), que describe el procedimiento de destilación, pero no aporta información sobre el entrenamiento específico de este checkpoint.

No hay información disponible sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del corpus, el número de clases de severidad, si se aplicó ajuste fino supervisado, RLHF/DPO ni ninguna innovación técnica adicional. La model card no documenta hiperparámetros, régimen de precisión ni procedimiento de preprocesado. Tampoco se especifica de qué checkpoint base de DistilBERT se partió ni si el ajuste se realizó sobre datos de vulnerabilidades (CVE, NVD, avisos de proveedores) u otro corpus.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, orientado a asignar una etiqueta de severidad a un texto de entrada.
- Triaje de vulnerabilidades: por el nombre del modelo, se espera que clasifique descripciones de vulnerabilidades en niveles de severidad, aunque las clases concretas no están documentadas.
- Inferencia eficiente: al ser un DistilBERT de 66 millones de parámetros, es adecuado para procesamiento de alto volumen con baja latencia.
- Compatibilidad con text-embeddings-inference y endpoints: los tags indican compatibilidad con infraestructura de despliegue de Hugging Face.
- Generación de texto: no disponible (es un modelo encoder de clasificación, no generativo).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Triaje automatizado de avisos de seguridad: clasificar descripciones de CVE o informes de fallos en niveles de severidad para priorizar la cola de remediación de un equipo de seguridad, aprovechando el bajo coste computacional del modelo.
- Enrutamiento de tickets de seguridad: etiquetar automáticamente incidencias entrantes en un sistema de gestión (por ejemplo, Jira o ServiceNow) según su severidad estimada, para dirigirlas al equipo adecuado.
- Filtrado previo en pipelines de análisis de dependencias: integrar el modelo en un escáner de composición de software (SCA) que, tras detectar una vulnerabilidad, asigne una severidad textual y reduzca el volumen de alertas que llegan a revisión humana.
- Clasificación por lotes de bases de datos de vulnerabilidades: procesar grandes volúmenes de descripciones históricas para enriquecer un inventario interno con etiquetas de severidad normalizadas.
- Priorización en gestión de parches: dado un listado de vulnerabilidades que afectan a un parque de software, ordenar las remediaciones por severidad inferida para planificar ventanas de mantenimiento.
- Señal auxiliar en modelos de riesgo: usar la salida del clasificador como una característica adicional en un sistema de puntuación de riesgo que combine CVSS, explotabilidad conocida y contexto del activo.
- Prototipado rápido en investigación: servir como línea base ligera para experimentos de clasificación de severidad antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación (accuracy, F1, precisión/recall por clase), ni datos de testing, ni comparaciones con otras aproximaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (66,9 millones de parámetros × 4 bytes), en torno a 0,15 GB en fp16 y menos de 0,1 GB en cuantización int8. Cifras estimadas a partir del número de parámetros; no confirmadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, RTX 4090). También puede ejecutarse en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline de clasificación), text-embeddings-inference (según tags), endpoints de Hugging Face, y potencialmente ONNX Runtime o llama.cpp no aplica (no es un modelo generativo). vLLM y TGI están orientados a modelos generativos, por lo que su idoneidad no está documentada para este checkpoint.
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo, se espera un throughput alto en GPU y una latencia de milisegundos por muestra, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duygukssk/vulntriage-distilbert-severity | 66,9 M | no disponible | Clasificación de severidad | no disponible | Hugging Face |
| distilbert-base-uncased | 66 M | 512 tokens | Clasificación general (base para ajuste) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Clasificación general (base para ajuste) | Apache 2.0 | Hugging Face |
| Modelos específicos de triaje de vulnerabilidades | no disponible | no disponible | Clasificación de severidad | no disponible | no disponible |

La comparación con `distilbert-base-uncased` y `bert-base-uncased` es pertinente porque este checkpoint parece derivar de la familia DistilBERT, pero no se dispone de métricas que permitan comparar rendimiento en la tarea. No se han identificado en la información proporcionada otros modelos públicos comparables específicos de triaje de severidad de vulnerabilidades.

## Limitaciones y advertencias

- Model card vacía: la documentación es una plantilla autogenerada sin información sobre uso previsto, datos, evaluación ni limitaciones; no hay garantías sobre el comportamiento del modelo.
- Licencia no especificada: la ausencia de licencia impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue en producción.
- Idiomas no documentados: se desconoce si el modelo funciona en castellano u otros idiomas distintos del inglés, lo que limita su aplicabilidad en entornos multilingües.
- Clases de salida desconocidas: no se documenta el conjunto de etiquetas de severidad ni su correspondencia con escalas estándar (CVSS, etc.), lo que dificulta la integración.
- Riesgo de alucinación y error de clasificación: al ser un clasificador, puede asignar severidades incorrectas; no debe usarse como única fuente para decisiones de seguridad críticas.
- Sesgos desconocidos: no hay información sobre la distribución del corpus de entrenamiento ni sobre posibles sesgos por tipo de vulnerabilidad, proveedor o redacción.
- Sin validación comunitaria: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso o revisión por terceros.
- Fecha de creación futura: el repositorio figura creado en diciembre de 2026, lo que puede indicar metadatos inconsistentes o un artefacto muy reciente; conviene verificar su procedencia.
- Contexto limitado: si se confirma la ventana de 512 tokens típica de DistilBERT, las descripciones largas de vulnerabilidades deberán truncarse, con posible pérdida de información.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duygukssk/vulntriage-distilbert-severity
- Artículo de DistilBERT (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
