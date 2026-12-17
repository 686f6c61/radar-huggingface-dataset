# Jidi1997/BallotGate-ModernBERT

## Resumen

BallotGate-ModernBERT es un clasificador de secuencias en inglés especializado en documentos regulatorios de la SEC de EE. UU. bajo la regla 14a-8, que regula las propuestas de accionistas en juntas corporativas. El modelo recibe paquetes de 1 a 3 páginas en PDF (texto extraído) y los clasifica en tres categorías: inclusión, exclusión u "otro" (cartas retiradas, sin decisión, resoluciones divididas, etc.).

Lo desarrolla el usuario Jidi1997 como un fine-tuning de `answerdotai/ModernBERT-base` (arquitectura ModernBERT, encoder transformer con atención de contexto largo y RoPE). El modelo cuenta con 149.607.171 parámetros, una longitud máxima de 2048 tokens y se distribuye bajo licencia Apache 2.0 en formato safetensors.

Su relevancia radica en que automatiza una tarea de clasificación documental altamente específica del ámbito legal-financiero, con métricas de validación muy altas (macro-F1 superior a 0,99 en el conjunto de test interno) y robustez frente a ruido OCR y eliminación de indicios léxicos superficiales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 149.607.171 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_length = 2048`) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | `answerdotai/ModernBERT-base` |
| Tarea | Clasificación de secuencias (3 clases) |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, fine-tuneado desde `answerdotai/ModernBERT-base` para clasificación de secuencias con tres etiquetas (`inclusion` = 0, `exclusion` = 1, `other` = 2). ModernBERT emplea atención con RoPE y ventanas de contexto largo, lo que permite procesar paquetes regulatorios de hasta 2048 tokens sin truncar las tres páginas típicas de una carta 14a-8.

El entrenamiento se realizó sobre el dataset `Jidi1997/BallotGate-Bench`, con dos técnicas destacadas: dropout probabilístico de indicios léxicos (anti-shortcut training), orientado a evitar que el modelo aprenda atajos superficiales como plantillas de texto repetidas, y calibración de temperatura en validación con `T = 1.9895`. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a un clasificador).

## Capacidades

- Clasificación de texto en tres clases: `inclusion`, `exclusion` y `other`.
- Procesamiento de documentos regulatorios SEC Rule 14a-8 de 1 a 3 páginas (hasta 2048 tokens).
- Distinción de subtipos dentro de la clase `other`: retiradas/moot, reconsideración denegada, moratoria `no_view`, resoluciones divididas, cura condicional de 7 días y ausencia de decisión SEC en las tres primeras páginas.
- Robustez frente a ruido OCR y frente a eliminación de indicios léxicos (masked-cue stress).
- Generalización temporal fuera de tiempo (entrenamiento hasta 2022, test 2023+).
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Clasificación masiva de cartas de no-action de la SEC: el modelo permite procesar lotes de paquetes 14a-8 de hasta 2048 tokens y asignar automáticamente la etiqueta de inclusión, exclusión u "otro", reduciendo la revisión manual en despachos legales.
- Monitorización regulatoria de propuestas de accionistas: integrado en un pipeline que extrae texto de PDFs de EDGAR, el clasificador permite seguir la evolución de decisiones de la SEC por empresa y año.
- Análisis histórico de gobernanza corporativa: al generalizar bien fuera de tiempo (macro-F1 0,9957 en test 2023+), sirve para construir series temporales de resultados de propuestas 14a-8.
- Detección de casos atípicos para escalado humano: la clase `other` agrupa subtipos como resoluciones divididas o cartas de cura condicional, que pueden derivarse a revisión especializada.
- Enriquecimiento de bases de datos legales-financieras: etiquetado automático de documentos ya digitalizados para alimentar índices de búsqueda o dashboards de compliance.
- Filtrado previo en sistemas de extracción de información: como primera etapa de un pipeline que descarta o prioriza documentos antes de aplicar modelos más costosos de generación o análisis.

## Benchmarks y rendimiento

Resultados publicados en la model card (macro-F1 de 3 clases):

| Modelo | ID-Test (all) | ID-Test (no plantilla <0,70) | ID-Test (post_2022) | Raw 3-Pages (all) | Raw 3-Pages (post_2022) | Masked-Cue Stress | OCR-Noise Stress |
|---|---:|---:|---:|---:|---:|---:|---:|
| Regex-Baseline | 0,9303 | 0,925 | 0,9623 | 0,9122 | 0,9266 | 0,1015 | 0,4454 |
| CaseLawModernBERT-base | 0,9981 | 0,9979 | 1 | 0,9981 | 1 | 0,9813 | 0,9884 |
| ModernBERT-base | 0,9974 | 0,9972 | 1 | 0,9963 | 1 | 0,991 | 0,9955 |
| SEC-BERT-base-512 | 0,9868 | 0,988 | 1 | 0,985 | 1 | 0,9691 | 0,9857 |

Recall por subtipo de la clase `other` (ID-Test):

| Modelo | decline_to_reconsider | moot_withdrawn | multi_decision_both_phrases | no_sec_decision_in_first_3_pages | no_view | seven_day_conditional |
|---|---:|---:|---:|---:|---:|---:|
| CaseLawModernBERT-base | 1 | 1 | 1 | 1 | 1 | 1 |
| ModernBERT-base | 0,9583 | 1 | 1 | 1 | 1 | 1 |
| SEC-BERT-base-512 | 1 | 1 | 0,75 | 1 | 1 | 1 |

Generalización temporal fuera de tiempo (train ≤ 2022, test 2023+):

| Modelo | OOT SEC Macro-F1 | OOT Raw3 Macro-F1 | OOT SEC Acc | OOT Raw3 Acc |
|---|---:|---:|---:|---:|
| ModernBERT-base | 0,9957 | 0,9978 | 0,9954 | 0,9977 |
| SEC-BERT-base-512 | 0,995 | 0,995 | 0,9954 | 0,9954 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos más activaciones; en fp16/bf16 alrededor de 0,3 GB de pesos.
- Cabe holgadamente en cualquier GPU de consumo, incluidas RTX 3060, RTX 4060, RTX 4090, así como en CPU.
- Despliegue recomendado mediante la librería `transformers` con `AutoModelForSequenceClassification` y `pipeline("text-classification")`, tal como indica la model card.
- Compatible con servidores de inferencia estándar para clasificación (por ejemplo, endpoints de Hugging Face Inference o TGI); no se publican datos de latencia ni throughput.
- Al ser un encoder de 150 M de parámetros, el coste por inferencia es bajo y apto para procesamiento por lotes en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BallotGate-ModernBERT | 149,6 M | 2048 | Clasificación 14a-8 (3 clases) | Apache 2.0 | Hugging Face |
| CaseLawModernBERT-base | no disponible | 2048 (ModernBERT) | Clasificación legal | no disponible | Hugging Face |
| SEC-BERT-base-512 | ~110 M (BERT-base) | 512 | Clasificación financiera SEC | no disponible | Hugging Face |
| ModernBERT-base (base sin fine-tune) | 149,6 M | 2048 | Representaciones generales | Apache 2.0 | Hugging Face |

En las métricas publicadas, BallotGate-ModernBERT y `CaseLawModernBERT-base` obtienen resultados muy cercanos (macro-F1 ≈ 0,998 en ID-Test), ambos por encima de `SEC-BERT-base-512` (0,9868) y del baseline por expresiones regulares (0,9303). La principal ventaja frente a `SEC-BERT-base-512` es la ventana de 2048 tokens frente a 512, que evita truncar paquetes de tres páginas.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés; no soporta otros idiomas.
- Diseñado para una tarea muy concreta (clasificación 14a-8 en tres clases); no debe usarse como modelo generalista de razonamiento legal.
- La clase `other` agrupa subtipos heterogéneos (retiradas, moratorias, resoluciones divididas, cura condicional, ausencia de decisión); el recall de `decline_to_reconsider` en el modelo base ModernBERT fue de 0,9583, lo que indica que algunos subtipos pueden confundirse.
- El rendimiento puede degradarse con documentos que no sigan el formato estándar de la SEC o con OCR muy deteriorado, aunque el modelo muestra robustez en la prueba de ruido OCR.
- No se han publicado datos sobre sesgos específicos del modelo.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en documentos ambiguos o con decisiones divididas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base `answerdotai/ModernBERT-base`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Jidi1997/BallotGate-ModernBERT
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de evaluación: https://huggingface.co/datasets/Jidi1997/BallotGate-Bench
