# Moinaknaskar/indian-contract-clause-classifier

## Resumen

El Indian contract clause classifier es un modelo BERT-base afinado para clasificar cláusulas contractuales en 14 categorías jurídicas (ley aplicable, resolución de disputas, indemnización, limitación de responsabilidad, fuerza mayor, confidencialidad, terminación, cesión, propiedad intelectual, pagos e impuestos, notificaciones, manifestaciones y garantías, seguros y cláusulas boilerplate). Lo desarrolla Moinaknaskar partiendo de InLegalBERT, un BERT-base preentrenado sobre sentencias de tribunales indios, y lo entrena con provisiones contractuales estadounidenses del dataset LEDGAR junto con cláusulas extraídas de contratos modelo públicos del Gobierno de la India.

El modelo aborda un problema concreto: la mayoría de los datasets de cláusulas contractuales (CUAD, LEDGAR) provienen de registros de la SEC estadounidense y no reflejan la redacción de los contratos indios, que incorporan arbitraje bajo la Arbitration and Conciliation Act de 1996, tribunales en ciudades indias concretas, stamp duty, GST o eventos de fuerza mayor "políticos" y "no políticos". El autor plantea un test honesto de transferencia entre jurisdicciones y publica tanto los resultados como las limitaciones, incluyendo que un baseline TF-IDF + regresión logística obtiene un rendimiento comparable.

Con 109.493.006 parámetros y un peso de repositorio de 0,4 GB, es un modelo de clasificación ligero, con licencia MIT y únicamente en inglés. Su relevancia actual es metodológica: cuantifica cuánto ayuda el preentrenamiento jurídico indio y una pequeña muestra de datos locales al transferir un clasificador de cláusulas entre sistemas legales distintos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (fine-tune de law-ai/InLegalBERT) |
| Parámetros totales | 109.493.006 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-base, típicamente 512 tokens; no confirmado en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Text classification (14 clases de cláusula) |
| Modelo base | law-ai/InLegalBERT |
| Dataset de entrenamiento | coastalcph/lex_glue (LEDGAR) + cláusulas de contratos públicos indios |
| Métricas declaradas | F1, accuracy |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder BERT-base (InLegalBERT) con una cabeza de clasificación de secuencias para 14 etiquetas. InLegalBERT se preentrenó sobre sentencias de tribunales indios, lo que aporta vocabulario y patrones del dominio jurídico indio. El fine-tune combina dos fuentes: las provisiones contractuales estadounidenses de LEDGAR (vía el dataset coastalcph/lex_glue) y 515 cláusulas adicionales extraídas de contratos modelo públicos del Gobierno de la India. Las etiquetas indias se derivan de los encabezados de las cláusulas, con reglas de encabezado refinadas que redujeron el ruido de etiqueta de aproximadamente un 16 % a cerca de un 5 %.

El diseño experimental compara cuatro configuraciones (TF-IDF + regresión logística y InLegalBERT, cada una entrenada solo con LEDGAR o con LEDGAR + India) sobre un conjunto de test indio construido a partir de familias de contratos ausentes del entrenamiento: acuerdos de compra de energía, un acuerdo de operación y mantenimiento hospitalario, un acuerdo de consultoría de autopistas, una concesión de residuos sólidos y una concesión de suministro de agua. Se eliminaron duplicados cercanos (coseno TF-IDF ≥ 0,85): 66 cláusulas respecto al entrenamiento y 62 internas al test. El ajuste de temperatura (T = 1,168) se calculó solo con la validación de LEDGAR para no tocar el test indio. No se documenta en la información disponible el uso de RLHF ni DPO, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación de una cláusula contractual individual en una de 14 categorías: governing_law, dispute_resolution, indemnity, limitation_of_liability, force_majeure, confidentiality, termination, assignment, intellectual_property, payment_and_taxes, notices, representations_warranties, insurance y boilerplate.
- Etiquetado de cláusulas en inglés con vocabulario jurídico indio (arbitraje, stamp duty, GST, fuerza mayor política y no política).
- Salida de probabilidades por clase con calibración por temperature scaling, útil para umbrales de confianza.
- Transferencia parcial desde contratos estadounidenses a indios, con mejora medible al añadir datos indios.
- No soporta tool calling, function calling, agentes, visión, audio ni modos de razonamiento extendido: es un clasificador de texto, no un modelo generativo.
- Capacidad multilingüe limitada al inglés; no se declara soporte de otros idiomas.

## Casos de uso

- Triaje de contratos en despachos jurídicos: procesar un contrato cláusula a cláusula y etiquetar automáticamente cada fragmento para que un revisor humano localice rápidamente indemnizaciones, limitaciones de responsabilidad o cláusulas de terminación, reduciendo el tiempo de primera lectura.
- Extracción de metadatos en gestores documentales: indexar contratos por tipo de cláusula para permitir búsquedas como "todos los contratos con cláusula de fuerza mayor" sobre un repositorio, usando la etiqueta predicha como campo estructurado.
- Control de cumplimiento en contratación pública india: detectar la presencia o ausencia de cláusulas obligatorias (ley aplicable, resolución de disputas, notificaciones) en plantillas de concesión y contratos modelo gubernamentales, donde el vocabulario repetitivo favorece la detección por solapamiento léxico.
- Análisis de riesgo contractual: señalar cláusulas de limitación de responsabilidad e indemnización para revisión prioritaria, con la advertencia de que limitation_of_liability obtuvo F1 0,000 en el test indio y requiere validación humana.
- Preprocesado para pipelines de IA jurídica: usar el clasificador como primer paso que segmenta y etiqueta cláusulas antes de pasarlas a un modelo generativo o a un motor de extracción de entidades, reduciendo el contexto que consume el modelo posterior.
- Investigación sobre transferencia entre jurisdicciones: servir como referencia reproducible (código y evaluación públicos) para estudiar cuánto ayuda el preentrenamiento jurídico local y una muestra pequeña de datos anotados al adaptar clasificadores entre sistemas legales.
- Filtrado de cláusulas boilerplate: identificar y separar cláusulas estándar (notices, boilerplate) del contenido sustantivo para que los revisores se centren en las disposiciones con impacto económico.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test indio (195 cláusulas, familias de contratos no vistas en entrenamiento; intervalos de confianza al 95 % por bootstrap con 1.000 remuestreos):

| Modelo | Datos de entrenamiento | Macro-F1 test indio (IC 95 %) | Accuracy test indio | Macro-F1 LEDGAR | ECE en test indio |
|---|---|---|---|---|---|
| TF-IDF + regresión logística | ledgar_only | 0,641 (0,529–0,688) | 0,713 | 0,962 | 0,128 |
| TF-IDF + regresión logística | ledgar+india | 0,810 (0,695–0,853) | 0,877 | 0,961 | 0,099 |
| law-ai/InLegalBERT | ledgar_only | 0,676 (0,569–0,716) | 0,703 | 0,972 | 0,201 |
| law-ai/InLegalBERT | ledgar+india | 0,782 (0,685–0,831) | 0,841 | 0,969 | 0,111 |

Hallazgos clave: añadir 515 cláusulas indias eleva el macro-F1 indio en 0,107 para InLegalBERT y 0,169 para TF-IDF, y la accuracy en 0,138 y 0,164 respectivamente, sin degradar LEDGAR (0,972 → 0,969). El modelo fine-tuneado no supera al baseline TF-IDF en cláusulas indias (0,782 frente a 0,810, con intervalos solapados). Puntos débiles: limitation_of_liability obtiene F1 0,000 (3 cláusulas de test, sin ejemplos en LEDGAR) y notices tiene precisión 0,400. El error más frecuente es predecir como force majeure una cláusula de Event of Default (6 casos) procedente de plantillas de PPA reemitidas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (109,5 M de parámetros × 4 bytes), más activaciones y overhead; en la práctica cabe holgadamente en cualquier GPU consumer.
- En fp16 o bf16 los pesos ocupan alrededor de 0,22 GB; la cuantización a int8 reduciría aún más el consumo, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, T4, A10, A100 o H100 funcionan sin problema, pero el modelo está sobredimensionado para el hardware típico de servidor.
- Cabe en GPU consumer (GTX 1650, RTX 3050 y superiores) e incluso puede ejecutarse en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: transformers con pipeline de text-classification, Text Embeddings Inference (el modelo declara endpoints_compatible), o exportación a ONNX para servir en CPU; no se documenta soporte nativo en vLLM, llama.cpp u Ollama, orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Macro-F1 test indio | Licencia |
|---|---|---|---|---|---|
| Indian contract clause classifier (este modelo) | 109,5 M | no disponible | Clasificación de 14 tipos de cláusula | 0,782 | MIT |
| TF-IDF + regresión logística (baseline del autor) | no aplica (bolsa de palabras) | no aplica | Clasificación de 14 tipos de cláusula | 0,810 | no disponible |
| law-ai/InLegalBERT (base sin fine-tune para esta tarea) | ~110 M (BERT-base) | no disponible | Modelo de lenguaje jurídico indio | no evaluado como clasificador directo | no disponible en la información |

La comparación con bert-base o LEGAL-BERT no se realizó en el estudio, según indica el propio autor. El baseline TF-IDF supera ligeramente al modelo en el test indio, con intervalos de confianza que se solapan, por lo que la elección entre ambos depende de otros factores (integración, calibración, robustez ante variaciones léxicas).

## Limitaciones y advertencias

- El modelo no supera a un baseline TF-IDF + regresión logística en cláusulas indias (0,782 frente a 0,810), y los intervalos de confianza se solapan ampliamente; con 195 cláusulas de test el estudio no puede separar ambos enfoques.
- La clase limitation_of_liability obtiene F1 0,000 en el test indio por falta de ejemplos en LEDGAR y solo 3 cláusulas de test; no es fiable para esa categoría.
- notices tiene precisión 0,400: produce falsos positivos frecuentes.
- Confusión sistemática entre cláusulas de Event of Default y force majeure (6 casos), agravada por plantillas de PPA reemitidas.
- Ruido de etiqueta estimado en torno al 5 % (16 % antes de refinar las reglas de encabezado); parte de los errores del test son errores de etiqueta, no del modelo.
- La calibración no transfiere bien entre jurisdicciones: el temperature scaling ajustado en validación estadounidense solo reduce el ECE indio de 0,124 a 0,111, por lo que las probabilidades en cláusulas indias siguen siendo algo sobreconfiadas.
- Entrenado solo en inglés; no cubre contratos en otros idiomas ni variantes jurídicas de otras jurisdicciones.
- La longitud de contexto no está documentada; como BERT-base, es probable que trunque secuencias largas, lo que puede romper cláusulas extensas.
- Licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y con rendimiento modesto; para producción se recomienda validación humana y evaluación sobre el dominio concreto.
- El autor advierte que todos los datos son públicos y que no se usaron contratos privados, pero el modelo no debe tratarse como asesoramiento jurídico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Moinaknaskar/indian-contract-clause-classifier
- Modelo base InLegalBERT: https://huggingface.co/law-ai/InLegalBERT
- Código y evaluación completa: https://github.com/MoinakNaskar/indian-contract-clause-classifier
- Dataset LEDGAR (LexGLUE): https://huggingface.co/datasets/coastalcph/lex_glue
