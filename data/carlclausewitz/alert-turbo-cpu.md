# carlclausewitz/alert-turbo-cpu

## Resumen

Alert-Turbo CPU es un modelo de clasificación de texto médico desarrollado por el usuario independiente carlclausewitz, diseñado como sistema de alerta temprana de deterioro clínico en entornos hospitalarios. Se construye sobre el modelo base StrandsAgents/strands-decider-2B-qwen3.5-v1-2610 (2B parámetros, familia Qwen 3.5) mediante un adaptador LoRA y un proceso de poda y cuantización que reduce el paquete de despliegue de 3,6 GB a 902 MB, permitiendo inferencia exclusivamente en CPU sin GPU ni conexión a internet. El modelo combina señales numéricas de constantes vitales (ventana de 30 minutos) con notas de enfermería en formato de tarjeta por cama, respondiendo con cinco cabezas de clasificación que emiten probabilidades calibradas en lugar de texto generado.

La propuesta diferencial es la detección de deterioro basada en tendencia y contexto textual, no en umbrales fijos de monitor. Según la model card, el sistema reduce un 73 % las falsas alarmas frente a MEOWS a sensibilidad igual o superior, adelanta la detección 5,0 minutos de media respecto a la tendencia del Shock Index y alcanza un AUROC de 0,809 a 15 minutos en el conjunto sellado de 618 cirugías. Está orientado a despliegue on-device en hardware de consumo (1,66 s por cama en un MacBook M2 de 8 GB, pico de RAM de 1,2 GB).

La relevancia actual reside en su enfoque de calibración rigurosa (escalado de Platt que reduce el error de calibración de 0,302 a 0,0007 sobre 56.958 minutos reales), su evaluación pre-registrada sobre un conjunto sellado abierto una única vez, y su coste de desarrollo declarado de 16,6 dólares en cómputo. El modelo está etiquetado para los idiomas coreano e inglés y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen 3.5) con adaptador LoRA, poda de capas y de anchura MLP, y cinco cabezas de clasificación sobre el último estado oculto |
| Parametros totales | 2B (modelo base); paquete de despliegue de 902 MB tras poda y cuantización int4 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de vitales de 30 minutos más tarjeta estática por cama con caché KV de prefijo) |
| Tipos de cuantizacion | int4 (paquete de despliegue); el modelo base original ocupa 3,6 GB |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 0,9 GB; no se especifica safetensors ni GGUF en la información proporcionada) |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder de 2B parámetros de la familia Qwen 3.5 y se adapta mediante LoRA sobre 41.358 tarjetas de cama: 38.870 estados quirúrgicos reales procedentes de VitalDB más pares mínimos solo-texto etiquetados por un profesor de 27B. Posteriormente se aplica poda de capas y poda de anchura MLP con una ejecución de "healing" de cinco minutos, seguida de cuantización int4, lo que reduce el tamaño de 3,6 GB a 902 MB preservando la capacidad de lectura de notas clínicas.

La innovación principal es la sustitución de la generación de texto por cinco cabezas de clasificación que leen el último estado oculto y emiten probabilidades: `urgent_5m`, `urgent_15m`, `urgent_30m`, `caution_6h` (presión sistólica > 160 en 6 h, para vigilancia de preeclampsia) e `is_baseline_or_artifact` (distingue valor anómalo basal de ruido de medición). La calibración se realiza mediante escalado de Platt sobre 56.958 minutos reales, reduciendo el error de calibración de 0,302 a 0,0007. El sistema híbrido combina los logits del modelo lingüístico con un HistGBDT numérico de 52 características y 1 MB mediante la fórmula `logit p = 0,07·L5 + 2,14·L15 − 2,02·L30 + 0,71·G15 + 0,71`, con pesos ajustados solo sobre el conjunto de desarrollo. La parte estática de la tarjeta se cachea por cama mediante caché KV de prefijo (1,82× más rápido), de modo que cada minuto solo se computan las filas nuevas.

## Capacidades

- Clasificación de riesgo de deterioro clínico a 5, 15 y 30 minutos mediante probabilidades calibradas.
- Predicción de hipertensión sistólica (> 160) a 6 horas para vigilancia de preeclampsia.
- Distinción entre valor anómalo basal del paciente y artefacto o ruido de medición.
- Lectura e interpretación de notas de enfermería en coreano e inglés combinadas con series temporales de constantes vitales.
- Limpieza de errores de sensor y precomputación de deltas de 5 y 15 minutos sobre la ventana de vitales.
- Generación de alarmas con explicación textual del motivo en pantalla de sala (ward screen).
- No genera texto libre: la salida son cinco probabilidades por cabeza, no secuencias de tokens.
- Inferencia exclusiva en CPU, sin GPU ni conexión a internet.

## Casos de uso

- **Alarma de deterioro en plantas de cirugía**: cada cama se convierte en una tarjeta con vitales de los últimos 30 minutos y nota de enfermería; el modelo emite `urgent_15m` cada minuto y dispara la alarma de subida cuando la probabilidad crece ≥ 0,055 en 5 minutos o alcanza ≥ 0,85, capturando hemorragias que los umbrales fijos no detectan (por ejemplo, bajo betabloqueante con frecuencia cardiaca contenida).
- **Reducción de fatiga de alarmas en UCI o planta quirúrgica**: la alarma híbrida (probabilidad ≥ 0,20) reduce a 25 las falsas alarmas por turno nocturno de 10 camas frente a 93 de MEOWS, a sensibilidad igual o superior, lo que disminuye la desensibilización del personal.
- **Vigilancia de preeclampsia**: la cabeza `caution_6h` detecta riesgo de presión sistólica > 160 en 6 horas, permitiendo intervención anticipada en plantas de obstetricia.
- **Triaje y priorización en salas con ratio enfermera-paciente alto**: el modelo procesa 10 camas en 17,5 s en un MacBook M2 de 8 GB, lo que permite priorizar rondas hacia las camas con mayor probabilidad de deterioro en cada ciclo.
- **Despliegue en hospitales con infraestructura limitada**: al funcionar solo en CPU con 1,2 GB de RAM pico y sin internet, puede instalarse en portátiles o equipos de sobremesa convencionales de planta, sin necesidad de GPU ni conectividad cloud.
- **Explicación clínica en pantalla de sala**: la cabeza `is_baseline_or_artifact` permite mostrar por qué se dispara una alarma (valor basal del paciente frente a ruido de medición), facilitando la confianza del personal en el sistema.
- **Investigación clínica retrospectiva**: el paquete permite replicar la evaluación sobre registros de VitalDB u otros conjuntos con tarjetas de cama equivalentes, dado su bajo coste computacional y su licencia permisiva.

## Benchmarks y rendimiento

Resultados sobre el conjunto sellado de 618 cirugías, evaluado una única vez:

| Método | Sensibilidad | Tiempo de adelanto | Falsas alarmas/h |
|---|---|---|---|
| Tendencia de Shock Index (referencia) | 40,8 % | 11,0 min | 0,49 |
| Alarma de subida (rising alarm) | 51,5 % | 16,0 min | 0,50 |
| Alarma híbrida (hybrid alarm) | 41,6 % | 11,0 min | 0,31 |

| Métrica | Valor |
|---|---|
| AUROC a 15 min (modelo híbrido) | 0,809 |
| AUROC a 15 min (modelo numérico solo, HistGBDT) | 0,789 |
| AUROC a 15 min (modelo lingüístico solo) | 0,757 |
| Mejora del híbrido sobre su modelo numérico | +0,020 (IC 95 % por encima de cero) |
| Mejora sobre modelo numérico con todos los campos en especialidad no vista | +0,065 AUROC |
| Pares solo-nota leídos correctamente | 99,3 % (modelo solo-numérico: 50 %) |
| Pacientes con sangrado detectados | 64 % (17 min de adelanto medio) |
| Falsas alarmas por turno de 10 camas, 8 h | 25 frente a 93 de MEOWS |
| Error de calibración (antes → después de Platt) | 0,302 → 0,0007 |
| Latencia por cama | 1,66 s (MacBook M2, 8 GB CPU) |
| RAM pico | 1,2 GB |
| 10 camas | 17,5 s |
| Coste total de cómputo de desarrollo | 16,6 USD |

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere GPU.
- RAM pico de 1,2 GB durante la inferencia por cama.
- Paquete de despliegue de 902 MB en int4.
- Funciona en MacBook M2 de 8 GB; latencia de 1,66 s por cama y 17,5 s para 10 camas.
- No requiere conexión a internet.
- Opciones de despliegue: el repositorio se presenta como paquete de despliegue autónomo; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Throughput estimado: aproximadamente 0,6 camas por segundo en el hardware de referencia citado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alert-Turbo CPU | 2B (base) + LoRA, podado a 902 MB | Ventana de 30 min de vitales + tarjeta | Clasificación de riesgo clínico con 5 cabezas calibradas | Apache 2.0 | Hugging Face |
| MEOWS | No aplica (sistema de puntuación) | No aplica | Puntuación de alerta temprana obstétrica por umbrales fijos | No disponible | Estándar clínico |
| Tendencia de Shock Index | No aplica (regla numérica) | No aplica | Tendencia de índice de shock | No disponible | Referencia clínica |
| HistGBDT numérico (componente del híbrido) | 52 características, 1 MB | No aplica | Clasificación numérica de deterioro | No disponible | Componente interno del sistema |

No se dispone de datos de comparación con otros modelos de lenguaje médico de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado sobre datos de VitalDB (estados quirúrgicos) y pares solo-nota etiquetados por un profesor de 27B; su generalización a otras poblaciones, especialidades o sistemas de registro no está validada más allá de la prueba en una especialidad no vista (+0,065 AUROC).
- Solo soporta coreano e inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No genera texto: es un clasificador de cinco cabezas; no puede usarse para resumen, diálogo ni otras tareas generativas.
- La evaluación se realizó sobre un conjunto sellado de 618 cirugías abierto una única vez; no hay validación externa independiente publicada en la información disponible.
- El sistema híbrido depende de un componente numérico HistGBDT adicional (1 MB) cuyos pesos y código no se detallan en la información proporcionada.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en pacientes con patrones no representados en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una herramienta de apoyo a la decisión clínica y no sustituye el juicio médico; no se declara certificación regulatoria como dispositivo médico.
- El rendimiento depende de la calidad de las notas de enfermería y de la limpieza de errores de sensor; entradas mal formadas pueden degradar las probabilidades.
- No se especifican sesgos demográficos evaluados (edad, sexo, etnia) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carlclausewitz/alert-turbo-cpu
- Modelo base: https://huggingface.co/StrandsAgents/strands-decider-2B-qwen3.5-v1-2610
- VitalDB (conjunto de datos): no disponible enlace directo en la información proporcionada
