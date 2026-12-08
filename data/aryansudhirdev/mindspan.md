# AryanSudhirDev/Mindspan

## Resumen

Mindspan V3 es un artefacto de investigación publicado en Hugging Face por AryanSudhirDev dentro del proyecto Cognitive Decline Trajectory. No es un modelo de lenguaje ni una red neuronal: se trata de dos modelos estadísticos lineales serializados en JSON que predicen la puntuación futura del Mini-Mental State Examination (MMSE), una prueba de cribado cognitivo con rango de 0 a 30, a partir de datos tabulares longitudinales de adultos mayores de 65 años.

El modelo se ajustó sobre la cohorte VCAP y se evaluó con validación cruzada externa repetida sobre 694 participantes, pronosticando la puntuación MMSE con un horizonte de uno a tres años. Según la model card, el procedimiento de selección de V3 reduce el error absoluto medio (MAE) aproximadamente un 27 % respecto a la línea base de "mantener la última puntuación observada", bajo dos convenciones de puntuación de la prueba de atención (serial-sevens y attention-max).

Su relevancia es metodológica y de reproducibilidad: el autor publica los modelos originales, un cargador portable en Python sin dependencias externas, los resultados agregados y un manifiesto de hashes. El propio autor advierte que la evidencia corresponde a pruebas de desarrollo sobre datos previamente evaluados, que los modelos seleccionados predicen mayoritariamente una puntuación alta típica y que los resultados no establecen predicción individualizada de deterioro cognitivo ni utilidad clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estadístico lineal (regresión con selección de variables), serializado en JSON; no es una red neuronal ni un transformer |
| Parametros totales | no disponible (coeficientes de un modelo lineal; el número exacto de coeficientes no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular con 8 campos: MMSE, age, horizon_years, male, educ_years, prior_tests, has_history, prior_mean_dev) |
| Tipos de cuantizacion | no aplica (coeficientes en coma flotante dentro de JSON) |
| Idiomas soportados | en (inglés; los campos de texto no forman parte de la entrada) |
| Licencia | GPL-2.0-or-later |
| Formato de pesos | JSON plano (`v3_final_S7.json`, `v3_final_AMAX.json`) con cargador Python 3.10+ de biblioteca estándar |

## Arquitectura y entrenamiento

Mindspan V3 no emplea una arquitectura de deep learning. El proyecto compara modelos estadísticos transparentes y el artefacto publicado corresponde a un procedimiento de selección de modelo sobre regresión lineal (se menciona Ridge entrenado sobre VCAP como referencia intermedia). Se publican dos variantes fijas según la convención de puntuación de la prueba de atención: `v3_final_S7.json` para serial-sevens y `v3_final_AMAX.json` para attention = max(serial sevens, WORLD backwards).

El ajuste se realizó exclusivamente sobre la cohorte VCAP; los modelos comparativos V1/V2 entrenados sobre PAQUID no se incluyen en el repositorio. La evaluación usa validación cruzada con cinco repeticiones externas sobre 694 adultos de 65 años o más, con horizontes de uno a tres años. La entrada incluye variables demográficas (edad, sexo codificado de forma binaria, años de educación con recorte a [10, 24]) e historial de pruebas previas (`prior_tests` limitado a 3, `has_history`, `prior_mean_dev`). Algunos de estos campos tienen coeficientes ajustados a cero pero se exigen para reproducir el contrato de características original; las entradas faltantes se rechazan en lugar de imputarse. No se documenta uso de RLHF, DPO ni datos sintéticos en el entrenamiento.

## Capacidades

- Predicción tabular de la puntuación MMSE futura a 1-3 años mediante regresión, con salida de puntuación recortada, cambio predicho y términos aditivos exactos.
- Soporte de dos convenciones de puntuación de atención (serial-sevens y attention-max) mediante dos artefactos separados.
- Inferencia por lotes: el cargador acepta un objeto JSON o un array de objetos.
- Verificación de integridad: el cargador comprueba el hash del modelo antes de cargarlo.
- Ejecución sin GPU, sin token de Hugging Face y sin deserialización de código ejecutable; solo biblioteca estándar de Python.
- Validación de rangos de entrada: edades 65-120 y horizontes 1-3 años.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Investigación metodológica en ciencias cognitivas: replicar el procedimiento de selección de modelo y comparar MAE frente a líneas base de no-cambio en cohortes longitudinales propias.
- Docencia y formación en estadística aplicada: usar los artefactos y el código como ejemplo reproducible de contrato de características, validación de entradas y verificación de hashes en un pipeline de investigación.
- Auditoría de reproducibilidad: el manifiesto `release_manifest.json` y las pruebas sintéticas permiten verificar que una copia local produce predicciones idénticas a las del cargador original (256 comparaciones sintéticas documentadas).
- Prototipado de pipelines tabulares: integrar `mindspan.py` en scripts de análisis por lotes que procesen registros de estudio con las ocho variables requeridas.
- Evaluación de convenciones de puntuación: comparar el impacto de serial-sevens frente a attention-max en las predicciones sobre un mismo conjunto de datos.
- Análisis de sensibilidad de variables: los términos aditivos exactos de la salida permiten inspeccionar la contribución de cada característica a la predicción.
- No es adecuado para cribado clínico, diagnóstico, triaje ni comunicación de riesgo a pacientes, según las advertencias del propio autor.

## Benchmarks y rendimiento

Resultados de la evaluación de desarrollo V3 sobre 694 participantes (MAE, menor es mejor; media de cinco repeticiones externas):

| Modelo o procedimiento | MAE serial-sevens | MAE attention-max |
|---|---:|---:|
| Línea base sin cambio | 1.598 | 1.215 |
| Cambio de la mediana de entrenamiento | 1.598 | 1.215 |
| Ridge entrenado en VCAP | 1.252 | 0.893 |
| Modelo V2 congelado entrenado en PAQUID | 1.582 | 1.364 |
| Procedimiento de selección V3 | 1.163 | 0.882 |

Ambas convenciones se evalúan sobre la misma cohorte; no son dos benchmarks independientes. La reducción de error del 27,2 %-27,4 % respecto a la línea base no equivale a un aumento de precisión en puntos porcentuales. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es CPU pura con la biblioteca estándar de Python 3.10+.
- GPU recomendadas: ninguna; cualquier CPU convencional es suficiente.
- Cabe en cualquier equipo consumer, incluidos Raspberry Pi y entornos sin aceleración.
- Despliegue: ejecución directa con `python3 mindspan.py` o importación de `predict` desde `mindspan.py`; no hay endpoint alojado ni soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma explícita; al tratarse de una evaluación lineal sobre ocho variables, la latencia por predicción es del orden de microsegundos a milisegundos y el throughput está limitado por el intérprete de Python, no por cómputo matricial.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | MAE (serial-sevens) | MAE (attention-max) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Mindspan V3 | Regresión lineal seleccionada | Tabular, 8 campos | 1.163 | 0.882 | GPL-2.0-or-later | Pesos JSON públicos |
| Ridge VCAP | Regresión Ridge | Tabular | 1.252 | 0.893 | no disponible | Referencia interna del estudio |
| V2 PAQUID | Modelo congelado V2 | Tabular | 1.582 | 1.364 | no disponible | No incluido en el repositorio |
| Línea base sin cambio | Persistencia | Última puntuación | 1.598 | 1.215 | no aplica | Trivial |

Los modelos comparables son los del propio estudio; no se dispone de comparación con otros artefactos publicados de predicción de MMSE en la información proporcionada.

## Limitaciones y advertencias

- Evidencia de desarrollo sobre datos previamente evaluados; no es validación prospectiva ni externa en poblaciones nuevas.
- Los modelos seleccionados predicen mayoritariamente una puntuación alta típica; el rendimiento en puntuaciones bajas queda fuera del régimen de "cerca del techo" que sostiene el resultado.
- No establecen predicción individualizada de deterioro cognitivo, detección de Alzheimer ni utilidad clínica; la salida no constituye diagnóstico ni estimación de riesgo validada.
- El cargador portable no devuelve intervalos de predicción porque la cobertura de intervalos del estudio es descriptiva y no garantiza cobertura individual en nuevas poblaciones.
- La codificación de sexo es binaria según el dataset original y no representa la identidad de género de forma general.
- La educación se recorta a [10, 24] años y las entradas faltantes se rechazan; no hay imputación.
- El ajuste se hizo solo sobre VCAP; los modelos V1/V2 entrenados en PAQUID no se incluyen, lo que limita la replicación completa del estudio.
- Licencia GPL-2.0-or-later: el uso comercial exige cumplir las obligaciones de copyleft de la GPL; revisar `NOTICE.md` para atribución y procedencia de datos.
- No se publican registros de participantes ni predicciones por persona; no debe introducirse datos reales de participantes en repositorios públicos.
- Las pruebas de paridad sintética verifican empaquetado e inferencia, no rendimiento clínico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AryanSudhirDev/Mindspan
- Cargador e inferencia: `mindspan.py` en el repositorio del modelo
- Pruebas sintéticas: `test_mindspan.py` en el repositorio del modelo
- Resultados agregados: `aggregate_results_v3.json` en el repositorio del modelo
- Manifiesto de release: `release_manifest.json` en el repositorio del modelo
- Licencia y atribución: `LICENSE` y `NOTICE.md` en el repositorio del modelo
