# GgauravJ05/resqpulse-classifier

## Resumen

ResQPulse classifier es un modelo de clasificación de texto basado en DistilBERT (66,36 millones de parámetros) desarrollado por GgauravJ05 en el contexto del hackathon GenHack v1.0. Su función es leer un informe de emergencia (transcripción de llamada, SMS o mensaje de WhatsApp) y predecir dos cosas simultáneamente: el tipo de incidente entre 8 clases (incendio, inundación, tormenta/ciclón, terremoto/derrumbe, accidente de transporte, médico, violencia/delito y no emergencia) y una puntuación de gravedad de 1 a 5.

El modelo parte de `distilbert-base-uncased` y añade dos cabezas: una de clasificación con entropía cruzada para el tipo de incidente y otra de regresión con MSE enmascarado para la gravedad. Se entrenó con 710 informes sintéticos estilo llamada más tuits reales de crisis procedentes de los conjuntos HumAID, CrisisLexT26 y Kaggle Disaster Tweets. Está pensado como componente de apoyo a la decisión dentro del sistema ResQPulse AI, donde una persona confirma cada alerta antes de actuar.

Su relevancia radica en que demuestra que un modelo compacto, ejecutable en CPU de portátil, puede alcanzar un Macro F1 de 0,77 en un conjunto de evaluación real auditado por humanos, superando claramente a una línea base TF-IDF + regresión logística (0,56). La licencia MIT y su reducido tamaño lo hacen accesible para investigación y docencia en informática de crisis.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con dos cabezas: clasificación de tipo de incidente y regresión de gravedad |
| Parámetros totales | 66.362.880 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de distilbert-base-uncased, típicamente 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), más `heads.pt` y `label_map.json` |

## Arquitectura y entrenamiento

El modelo es un encoder DistilBERT de 6 capas (versión destilada de BERT-base, con 66 millones de parámetros) sobre el que se montan dos cabezas independientes. La cabeza de tipo de incidente se entrena con entropía cruzada sobre 8 clases; la cabeza de gravedad se entrena como regresión con MSE enmascarado, produciendo un valor continuo de 1 a 5. Esta estructura multi-tarea no es cargable con `AutoModelForSequenceClassification` estándar: requiere el código de referencia del repositorio GitHub (`src/`) para aplicar ambas cabezas sobre el encoder.

Los datos de entrenamiento combinan 710 informes sintéticos con estilo de llamada de emergencia y tuits reales de crisis procedentes de HumAID, CrisisLexT26 y Kaggle Disaster Tweets (el texto de los tuits no se redistribuye). La cabeza de gravedad se entrenó únicamente con informes sintéticos estilo llamada, lo que explica su peor rendimiento sobre tuits reales. El entrenamiento se realizó en una GPU T4 gratuita de Kaggle. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación multi-clase de tipo de incidente en 8 categorías: FIRE, FLOOD, STORM_CYCLONE, EARTHQUAKE_COLLAPSE, TRANSPORT_ACCIDENT, MEDICAL, VIOLENCE_CRIME y NON_EMERGENCY.
- Regresión de gravedad en escala de 1 a 5 sobre el mismo texto de entrada.
- Procesamiento de informes cortos estilo llamada, SMS o mensajes de WhatsApp en inglés.
- Inferencia en CPU de portátil (aproximadamente 2 a 4 segundos por informe completo con el resto del pipeline).
- Detección de emergencias con alta sensibilidad: captura el 91 % de las emergencias reales del conjunto gold.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de informes de emergencia en centros de coordinación: el modelo clasifica el tipo de incidente y estima la gravedad para priorizar la cola de revisión humana, con una persona confirmando cada alerta antes de actuar.
- Investigación en informática de crisis: sirve como componente de referencia para estudiar la clasificación de tuits de desastre y comparar con líneas base TF-IDF, dado que se publican tablas completas de resultados en el repositorio.
- Docencia sobre modelos multi-tarea: su estructura de encoder compartido con dos cabezas (clasificación y regresión) es un ejemplo didáctico de arquitectura multi-task con DistilBERT.
- Monitorización de canales de mensajería ciudadana: procesa SMS y mensajes de WhatsApp en inglés para detectar emergencias y descartar no emergencias, con la advertencia de que la tasa de falsos positivos es del 37,8 % en no emergencias.
- Filtrado previo en pipelines de alerta temprana: al ejecutarse en CPU y en 2-4 segundos por informe, puede desplegarse en entornos con recursos limitados como paso previo a la revisión humana.
- Análisis retrospectivo de corpus de crisis: clasifica lotes de tuits históricos de desastres para estudiar la distribución de tipos de incidente y gravedad, con la limitación de que la gravedad sobre tuits reales tiene un RMSE de 1,33.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el conjunto gold de 144 informes reales con etiquetas auditadas por humanos, frente a la línea base TF-IDF + regresión logística:

| Conjunto de prueba | Métrica | Línea base | ResQPulse |
|---|---|---|---|
| Gold (144 informes reales) | Macro precision | 0,61 | 0,76 |
| Gold (144 informes reales) | Macro recall | 0,59 | 0,79 |
| Gold (144 informes reales) | Macro F1 | 0,56 | 0,77 |
| Estilo llamada (107 informes) | Macro F1 | 0,87 | 0,96 |
| Tuits reales (7.755) | Macro F1 | 0,63 | 0,75 |

En las 6 crisis retenidas por completo, la precisión es del 64 % frente al 48 % de la línea base. En seguridad sobre el conjunto gold, captura 90 de 99 emergencias reales (0,91 frente a 0,71 de la línea base) y solo descarta 1 de 56 informes de gravedad 4-5 como no emergencia (frente a 14 de la línea base). La tasa de falsos positivos en no emergencias es de 0,38. La gravedad tiene un RMSE de 0,75 en informes estilo llamada (87 % dentro de un punto) y de 1,33 en tuits reales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (66 millones de parámetros); ejecutable en CPU sin GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU de portátil. Para lotes grandes, cualquier GPU consumer moderna (RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: el modelo se carga con código propio del repositorio GitHub (`src/`), no con `AutoModelForSequenceClassification` estándar, debido a la doble cabeza. Compatible con la librería transformers y con text-embeddings-inference según los tags, pero requiere la lógica de cabezas personalizada.
- Latencia: aproximadamente 2 a 4 segundos por informe completo con el resto del pipeline en CPU de portátil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResQPulse classifier | 66,36 M | no disponible | Clasificación multi-tarea (8 clases + gravedad) | MIT | Hugging Face |
| distilbert-base-uncased | 66,36 M | 512 tokens | Clasificación/extracción genérica | Apache 2.0 | Hugging Face |
| BERT-base-uncased | 110 M | 512 tokens | Clasificación/extracción genérica | Apache 2.0 | Hugging Face |
| Línea base TF-IDF + regresión logística | no aplica | no aplica | Clasificación de tipo de incidente | no disponible | Referencia interna del proyecto |

La comparación directa con modelos genéricos no es totalmente equivalente, ya que ResQPulse está especializado en el dominio de emergencias y añade una cabeza de regresión de gravedad que los modelos base no tienen. Frente a la línea base TF-IDF, la mejora en Macro F1 sobre el conjunto gold es de 0,56 a 0,77.

## Limitaciones y advertencias

- Tasa de falsos positivos del 37,8 % en no emergencias del conjunto gold: el modelo lee el tema, no la intención.
- La gravedad sobre tuits reales es débil (RMSE 1,33) porque la cabeza de gravedad solo vio informes sintéticos estilo llamada.
- No se ha probado con llamadas reales a servicios de emergencia (112/911); las emergencias cotidianas se basan en informes generados.
- La clase MEDICAL no tiene tuits reales en el conjunto de datos.
- Las etiquetas gold fueron redactadas por un LLM, revisadas y auditadas por una persona en 30 filas aleatorias (30 de 30 coincidieron); no están etiquetadas manualmente en su totalidad.
- Solo inglés.
- Los mapas de atención muestran dónde miró el modelo, no prueban por qué decidió.
- Los tuits de entrenamiento proceden de conjuntos de investigación (HumAID, CrisisLexT26, Kaggle Disaster Tweets) con sus propios términos de uso; deben revisarse antes de cualquier uso más allá de la investigación.
- Uso fuera de alcance: despacho autónomo o cualquier escenario sin confirmación humana, y servicios de emergencia reales sin validación independiente sobre sus propios datos.
- El modelo no es cargable con `AutoModelForSequenceClassification` estándar; requiere el código de referencia para aplicar la cabeza de gravedad.

## Enlaces

- Hugging Face: https://huggingface.co/GgauravJ05/resqpulse-classifier
- Dataset: https://huggingface.co/datasets/GgauravJ05/resqpulse-data
- Repositorio GitHub: https://github.com/GgauravJ05/ResQPulse-AI
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
