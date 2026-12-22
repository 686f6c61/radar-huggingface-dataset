# kantesti/insight-decision-12b

## Resumen

Kantesti Insight Decision 12B es un modelo de decisión especializado en informes de análisis de sangre, desarrollado por Kantesti sobre el modelo base `google/gemma-4-12B-it`. Su función es recibir un informe de laboratorio junto con una pregunta de tipo sí/no y devolver una probabilidad calibrada de "sí" en un único pase hacia delante, mediante la diferencia entre los logits de los tokens "Yes" y "No" en la posición de respuesta.

El modelo se ha afinado con LoRA (r=16, alpha=32) sobre las capas de atención y MLP del modelo de lenguaje, usando el conjunto de datos sintético `kantesti/insight-decision-50k` (45.675 preguntas de entrenamiento en 50 idiomas, con hebreo como idioma destacado). La calibración se realiza mediante escalado de Platt ajustado sobre el split de validación, con parámetros `a` y `b` almacenados en `calibration.json`.

Es relevante porque aborda una tarea muy concreta —la lectura de informes analíticos y la respuesta calibrada a preguntas clínicas de sí/no— con métricas muy altas en su conjunto de evaluación: AUROC 1.000, exactitud 0.998 y error de calibración (ECE) de 0.003 en el conjunto de test de 2.155 preguntas. No obstante, el propio autor advierte de que los datos son sintéticos y las etiquetas se basan en reglas, por lo que las cifras miden la capacidad de leer informes de ese tipo, no la precisión clínica real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base `google/gemma-4-12B-it`, afinado con LoRA) |
| Parámetros totales | 12B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; repo de 24,0 GB) |
| Idiomas soportados | 50 idiomas en entrenamiento; 20 declarados en metadatos: en, he, de, fr, es, it, tr, pt, nl, ar, ru, uk, pl, cs, hu, ja, zh, ko, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer de 12.000 millones de parámetros, y se afina mediante LoRA con rango 16 y alpha 32 aplicado a las capas de atención y MLP del modelo de lenguaje. El entrenamiento se realizó durante 1 época, con tasa de aprendizaje 0,0001 y tamaño de lote efectivo de 16, sobre el conjunto `kantesti/insight-decision-50k`, que contiene 45.675 preguntas de entrenamiento en 50 idiomas (hebreo destacado).

La función de pérdida es entropía cruzada binaria aplicada a la diferencia entre los logits de los tokens "Yes" y "No" en la posición de respuesta. Posteriormente se aplica escalado de Platt sobre el split de validación para obtener la probabilidad calibrada `sigmoid(a * (logit_Yes - logit_No) + b)`, con `a` y `b` en `calibration.json`. El entrenamiento se llevó a cabo en una única instancia de Google Colab G4 (NVIDIA RTX PRO 6000 Blackwell Server Edition) durante aproximadamente 135 minutos. El modelo se publicó el 21 de diciembre de 2026.

## Capacidades

- Clasificación binaria calibrada de preguntas sí/no sobre informes de análisis de sangre, con salida de probabilidad.
- Lectura de informes de laboratorio con múltiples analitos y valores de referencia (hemoglobina, potasio, etc.).
- Detección de valores urgentes del mismo día, valores altos, bajos, anormales y rangos normales.
- Preguntas específicas por condición: anemia, diabetes, tiroides, hígado, riñón, inflamación, LDL alto, potasio peligroso, déficit de vitamina D, hierro bajo, plaquetas bajas.
- Capacidad multilingüe: 50 idiomas en entrenamiento, con evaluación en más de 50 idiomas en el conjunto de test (hebreo destacado con 270 preguntas).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Triaje de informes de laboratorio en atención primaria: el modelo recibe el informe y una pregunta como "¿contiene este informe algún valor que requiera atención médica hoy?" y devuelve una probabilidad calibrada que permite priorizar la revisión humana.
- Detección de valores críticos en urgencias: con preguntas del tipo "¿está el potasio en nivel peligroso (por debajo de 2,8 o por encima de 6,2 mmol/L)?", el modelo puede marcar informes que requieren revisión inmediata, con una tasa de falsas alarmas de 0,000 en el conjunto de test.
- Sistemas de alerta en laboratorios clínicos: integración en el pipeline de recepción de resultados para clasificar automáticamente informes con valores anormales y enrutarlos a revisión médica.
- Asistencia multilingüe en informes internacionales: al soportar más de 50 idiomas, permite formular la pregunta en el idioma del informe y obtener una probabilidad consistente (exactitud 1.000 en la mayoría de idiomas evaluados).
- Investigación y evaluación de modelos de decisión clínica: el modelo sirve como referencia para estudiar calibración (ECE 0.003) y comparar con modelos base sin entrenamiento (AUROC 0.962 → 1.000).
- Clasificación de paneles analíticos por condición: preguntas específicas como anemia, diabetes, tiroides, hígado o riñón permiten construir un clasificador multi-etiqueta a partir de varias consultas al modelo.
- Monitorización de pacientes crónicos: seguimiento de informes periódicos con preguntas sobre evolución de valores (LDL, vitamina D, hierro) para generar alertas tempranas.

## Benchmarks y rendimiento

Conjunto de test de 2.155 preguntas sobre informes no vistos en entrenamiento (datos sintéticos, etiquetas basadas en reglas):

| Métrica | Modelo base, sin entrenamiento | Este modelo |
|---|---|---|
| AUROC | 0.962 | 1.000 |
| Exactitud (umbral 0.5) | 0.931 | 0.998 |
| Brier score (menor es mejor) | 0.068 | 0.002 |
| ECE, error de calibración (menor es mejor) | 0.068 | 0.003 |
| Recall de valores urgentes del mismo día | 0.973 | 0.960 |
| Falsas alarmas urgentes | 0.568 | 0.000 |

Resultados por tipo de pregunta (test): exactitud 1.000 y AUROC 1.000 en la mayoría de categorías (`high`, `measured`, `low`, `any_abnormal`, `all_normal`, `anemia`, `diabetes`, `plt_low`, `liver`, `kidney`, `inflam`, `ldl_high`, `k_danger`, `vitd_def`, `iron_low`); `urgent_today` con exactitud 0.990 y AUROC 1.000; `thyroid` con exactitud 0.982 y AUROC 1.000.

Resultados por idioma (test): hebreo (n=270) exactitud 0.996 y AUROC 1.000; inglés (n=155) exactitud 1.000; español (n=110) exactitud 1.000; neerlandés (n=90) 1.000; turco (n=90) 1.000; alemán (n=80) 1.000; italiano (n=70) 0.986; portugués (n=70) 1.000; francés (n=65) 1.000; el resto de idiomas con exactitud 1.000 salvo polaco (0.975, n=40) y húngaro (0.971, n=35). El autor advierte de que algunos idiomas tienen pocas preguntas y sus cifras son aproximadas.

LabReportBench v1, track de decisión (2026-12-21): 500 informes del conjunto de test congelado en 6 idiomas, dos preguntas sí/no por informe, formuladas en el idioma del informe. La tabla comparativa de este benchmark aparece truncada en la información disponible, por lo que no se pueden presentar los resultados completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 24,0 GB en safetensors, lo que da una orientación del orden de magnitud de los pesos en precisión completa o media.
- GPU recomendadas: no disponible de forma explícita. El entrenamiento se realizó en una NVIDIA RTX PRO 6000 Blackwell Server Edition (Google Colab G4).
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repositorio (24 GB) sugiere que en precisión nativa no cabe en GPU de consumo de 24 GB sin cuantización.
- Opciones de despliegue: `transformers` con la librería `kantesti_decision` incluida en el repositorio (`load`, `p_yes`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoría en la información proporcionada. El único punto de comparación documentado es el modelo base `google/gemma-4-12B-it` sin entrenamiento, cuyas métricas aparecen en la tabla de benchmarks (AUROC 0.962 frente a 1.000; exactitud 0.931 frente a 0.998; ECE 0.068 frente a 0.003).

| Modelo | Parámetros | Contexto | AUROC (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kantesti Insight Decision 12B | 12B | No disponible | 1.000 | Apache 2.0 | Hugging Face |
| google/gemma-4-12B-it (base) | 12B | No disponible | 0.962 | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluación son sintéticos y las etiquetas se basan en reglas; las métricas miden la capacidad de leer informes de ese tipo, no la precisión clínica real.
- El modelo no está validado clínicamente y no debe usarse como sustituto del criterio médico.
- Riesgo de alucinación: no se documenta de forma específica, pero al ser un modelo de lenguaje afinado para clasificación binaria, la salida se limita a la probabilidad de "sí"; aun así, no se garantiza el comportamiento fuera de la distribución de informes sintéticos.
- Algunos idiomas tienen muy pocas preguntas de test (por ejemplo, 10 en hindi, macedonio y georgiano), por lo que sus cifras son aproximadas.
- El recall de valores urgentes del mismo día baja ligeramente respecto al modelo base (0.960 frente a 0.973), aunque las falsas alarmas se reducen a 0.000.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/gemma-4-12B-it` puede tener sus propias condiciones que deben verificarse.
- El pipeline declarado es `text-classification`, aunque los tags incluyen `image-text-to-text`; no se documenta soporte real de visión.
- La longitud de contexto no está disponible, lo que limita la planificación de despliegues con informes muy extensos.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-decision-12b
- Conjunto de datos: https://huggingface.co/datasets/kantesti/insight-decision-50k
- Benchmark LabReportBench: https://huggingface.co/datasets/kantesti/LabReportBench
- DOI (Zenodo): https://doi.org/10.5281/zenodo.25507108
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
