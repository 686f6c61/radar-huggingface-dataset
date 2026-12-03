# khushnuddurdana/fs-risk-scorer-bert

## Resumen

fs-risk-scorer-bert es un clasificador de texto basado en `bert-base-uncased` afinado para puntuar fragmentos de informes MD&A de la SEC (Management Discussion and Analysis) como no fraudulentos (0) o de riesgo de fraude (1). Lo desarrolla el usuario de Hugging Face khushnuddurdana como parte de un proyecto mayor denominado *AI-Based Financial Statement Integrity Checker*, que integra cuatro modelos; este cubre la primera función, el scorer de riesgo. El modelo es un detector de riesgo linguístico, no un verificador de hechos: identifica patrones de lenguaje estadísticamente asociados con fraudes pasados y no comprueba cifras contables.

La arquitectura es un transformer encoder BERT estándar con 109.483.778 parámetros totales, ventana de entrada de 512 tokens y salida de clasificación binaria. Se entrenó sobre el dataset `amitkedia/Financial-Fraud-Dataset`, compuesto por informes MD&A de 170 empresas (85 con fraude, 85 sin fraude) troceados en fragmentos de unas 200 palabras. El etiquetado es débil a nivel de empresa: cada fragmento hereda la etiqueta de la compañía de la que procede, sin anotación humana a nivel de oración.

Es relevante ahora porque demuestra un enfoque práctico de detección de fraude basada en lenguaje con recursos mínimos (0,4 GB de pesos, inferencia en CPU viable), pero también porque su model card documenta con honestidad sus limitaciones: conjuntos de verificación de solo 17 empresas, caída de rendimiento entre evaluación y verificación, y un posible confundido por longitud de documento. Es una pieza útil para prototipado e investigación, no para decisiones de auditoría en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (bert-base-uncased) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; el autor entrena en fp16) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto binaria (text-classification) |
| Etiquetas | 0 = no fraude, 1 = riesgo de fraude |
| Umbral de decisión | 0,52 (en `threshold.json`, elegido en el split de evaluación) |
| Tamaño del repo | 0,4 GB |
| Modelo base | google-bert/bert-base-uncased |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 109 millones de parámetros, y se afina como clasificador de secuencias con una cabeza de dos clases. La entrada se trunca a 512 tokens, de modo que cada fragmento de unas 200 palabras cabe holgadamente. El entrenamiento usa entropía cruzada ponderada por clase (pesos calculados a partir del recuento de fragmentos en train), dropout 0,2, learning rate 2e-5, weight decay 0,05, calentamiento de 140 pasos, batch de 16 y hasta 5 épocas con parada temprana (paciencia 2), seleccionando el mejor checkpoint por pérdida de evaluación y entrenando en fp16.

El autor documenta tres ejecuciones. La línea base (3 épocas) alcanzó 0,88 de accuracy a nivel de empresa pero con sobreajuste (la pérdida de evaluación subía cada época). Un primer ajuste (dropout 0,3, lr 1e-5, weight decay 0,1, label smoothing) bajó a 0,82 con recall de no fraude de 0,65. La versión publicada (Fix 2) recupera 0,88 con recall equilibrado gracias a los pesos de clase, el dropout 0,2 y la parada temprana. No hay innovaciones arquitectónicas: es un fine-tuning convencional de BERT con énfasis en el manejo del desbalanceo y la regularización.

## Capacidades

- Clasificación binaria de fragmentos de texto financiero (MD&A) en no fraude o riesgo de fraude, con salida de probabilidad P(fraude).
- Agregación a nivel de empresa: promediando P(fraude) sobre los fragmentos de un informe y comparando con el umbral 0,52.
- Detección de patrones linguísticos asociados a fraude contable pasado (lenguaje evasivo, tono, estructura discursiva), no verificación de cifras.
- Procesamiento de inglés financiero formal (informes SEC).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene modo thinking, visión, audio ni capacidades multimodales.
- No es un modelo generativo: no produce texto, solo puntuaciones.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Triaje de informes en auditoría: procesar los MD&A de una cartera de empresas, trocearlos en fragmentos de 200 palabras y promediar P(fraude) para priorizar qué compañías revisar manualmente. Adecuado por su bajo coste de inferencia y su salida calibrada por umbral.
- Filtro previo en pipelines de compliance: integrar el scorer como primera etapa que descarta empresas con probabilidad muy baja y deriva las de riesgo alto a analistas humanos, reduciendo el volumen de revisión manual.
- Investigación académica en detección de fraude financiero: usar el modelo como línea base reproducible (MIT, pesos abiertos, dataset público) para comparar con enfoques más recientes.
- Monitorización de cambios en informes anuales: comparar la puntuación de un mismo emisor entre ejercicios para detectar variaciones bruscas en el lenguaje de riesgo.
- Señal auxiliar en modelos de scoring crediticio o de riesgo de inversión: incorporar P(fraude) como feature adicional en un modelo tabular que combine datos financieros y textuales.
- Prototipado rápido en CPU: al pesar 0,4 GB y ser un BERT base, permite desplegar un servicio de clasificación en una máquina sin GPU para demos y pruebas de concepto.
- Análisis de literatura financiera y prensa económica: adaptando el umbral, el modelo puede aplicarse a textos con lenguaje similar para estudiar patrones discursivos de riesgo.

## Benchmarks y rendimiento

Resultados publicados en la model card (nivel empresa y nivel fragmento):

| Split | Nivel | n | Accuracy | AUC |
|---|---|---|---|---|
| Evaluación | empresa | 34 | 0,88 | 0,97 |
| Evaluación | fragmento | 1.665 | 0,71 | no disponible |
| Verificación (held out) | empresa | 17 | 0,765 | 0,86 |
| Verificación | fragmento | 841 | 0,648 | no disponible |

Matriz de confusión en verificación a nivel de empresa `[[TN, FP], [FN, TP]]`: `[[8, 1], [3, 5]]`.

Comparativa de las tres ejecuciones del autor:

| Ejecución | Cambio | Accuracy empresa (eval) |
|---|---|---|
| Línea base | ninguna (3 épocas) | 0,88 (sobreajuste) |
| Fix 1 | dropout 0,3, lr 1e-5, weight decay 0,1, label smoothing | 0,82 (recall no fraude 0,65) |
| Fix 2 (publicado) | pesos de clase, dropout 0,2, parada temprana | 0,88, recall equilibrado |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (109 M de parámetros, ~0,44 GB de pesos) y unos 0,5 GB adicionales para activaciones con batch pequeño; en fp16 ronda los 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sobradamente en RTX 3060, RTX 4090, A100 y H100, aunque no las aprovecha.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en iGPU y CPU.
- Opciones de despliegue: Hugging Face Transformers (PyTorch), ONNX Runtime, TGI, vLLM (soporte de clasificación limitado) y llama.cpp no aplica por no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un BERT base de 12 capas, el throughput en GPU moderna es del orden de miles de fragmentos por segundo, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fs-risk-scorer-bert | 109 M | 512 | Clasificación binaria de fraude en MD&A | MIT | Hugging Face |
| bert-base-uncased | 110 M | 512 | Modelo base genérico (sin fine-tuning de fraude) | Apache 2.0 | Hugging Face |
| FinBERT (ProsusAI) | ~110 M | 512 | Análisis de sentimiento financiero | Apache 2.0 | Hugging Face |
| Modelos de detección de fraude contable basados en texto (p. ej. enfoques con LSTM o transformers financieros) | variable | variable | Detección de fraude | variable | no disponible de forma unificada |

No se dispone de benchmarks comparativos directos publicados entre fs-risk-scorer-bert y estos modelos en la información proporcionada; la comparación es solo estructural y de propósito.

## Limitaciones y advertencias

- Conjuntos de prueba muy pequeños: el split de verificación tiene solo 17 empresas (9 no fraude, 8 fraude); tres falsos negativos mueven la accuracy unos 18 puntos. Todas las métricas son indicativas.
- Caída de evaluación a verificación: AUC baja de 0,97 a 0,86 y accuracy de 0,88 a 0,765, lo que indica peor generalización de la sugerida por el split de evaluación.
- Etiquetado débil: las etiquetas de fragmento se heredan de la empresa, por lo que muchos fragmentos de empresas fraudulentas contienen texto ordinario; la accuracy a nivel de fragmento (0,648 en verificación) es muy inferior a la de empresa.
- Confundido por longitud: los informes etiquetados como fraude son mucho más largos (mediana de unas 270.000 palabras frente a 10.000), por lo que el modelo puede captar señales de tipo de documento en lugar de lenguaje de fraude.
- No validado con resultados reales de auditoría; no debe usarse como única base para ninguna decisión sobre una empresa.
- Solo inglés; no cubre otros idiomas ni variantes no estadounidenses de informes.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos por el etiquetado débil y el confundido de longitud.
- Licencia MIT permite uso comercial, pero el autor advierte explícitamente contra su uso como base única de decisión; cualquier uso en producción requiere validación adicional y supervisión humana.
- El dataset de entrenamiento no tiene paper revisado por pares, solo un repositorio complementario, lo que limita la reproducibilidad científica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khushnuddurdana/fs-risk-scorer-bert
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/amitkedia/Financial-Fraud-Dataset
- Repositorio complementario del dataset: no disponible como enlace directo en la información proporcionada
- Paper o blog del proyecto: no disponible en la información proporcionada
