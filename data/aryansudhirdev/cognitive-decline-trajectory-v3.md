# AryanSudhirDev/Cognitive-Decline-Trajectory-V3

## Resumen

Mindspan V3 es un modelo estadístico tabular ligero, no una red neuronal ni un modelo de lenguaje, desarrollado por AryanSudhirDev dentro del proyecto Cognitive Decline Trajectory. Resuelve un problema muy concreto: pronosticar la puntuación futura del Mini-Mental State Examination (MMSE), una prueba de cribado cognitivo con rango de 0 a 30, a partir de evaluaciones longitudinales previas. El artefacto publicado consiste en dos modelos ajustados serializados en JSON, un cargador en Python y los resultados agregados del estudio V3.

La relevancia del modelo es metodológica más que de rendimiento bruto: el estudio V3 se evaluó sobre 694 adultos de 65 años o más, pronosticando puntuaciones con uno a tres años de antelación, y reporta aproximadamente un 27 % menos de error absoluto medio que una línea base de "no cambio" (arrastrar la última puntuación conocida). El autor es explícito al señalar que se trata de una validación de desarrollo sobre datos previamente evaluados y que los modelos seleccionados predicen mayoritariamente una puntuación alta típica, por lo que no establecen predicción individualizada de deterioro cognitivo ni detección de Alzheimer.

Es importante no confundirlo con un LLM: no hay transformer, no hay tokens de contexto y no hay pesos en safetensors ni GGUF. Es un regresor tabular con un contrato de entrada fijo y dos convenciones de puntuación de la prueba de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estadístico tabular aditivo (regresión lineal/MMSE-change), serializado en JSON; no es una red neuronal |
| Parametros totales | No disponible (coeficientes de un modelo lineal; el autor no publica recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular con contrato fijo de campos) |
| Tipos de cuantizacion | No disponible (los artefactos son JSON en coma flotante; no se documenta cuantización) |
| Idiomas soportados | en (inglés; los campos de entrada son numéricos y categóricos) |
| Licencia | GPL-2.0-or-later |
| Formato de pesos | JSON (`v3_final_S7.json`, `v3_final_AMAX.json`) más `config.json` con hashes SHA-256 |

## Arquitectura y entrenamiento

El modelo es un regresor estadístico transparente, no un transformer ni un modelo híbrido. La model card describe el proyecto como una comparación de modelos estadísticos transparentes con seguimiento de cada configuración probada, y el artefacto final es un conjunto de coeficientes aditivos serializados en JSON que el cargador `mindspan.py` evalúa directamente. Existen dos variantes según la convención de puntuación de la prueba de atención: `S7` (serial sevens) y `AMAX` (atención = máximo entre serial sevens y WORLD backwards).

Los artefactos se ajustaron únicamente sobre el conjunto VCAP; los modelos comparativos V1/V2 entrenados con PAQUID no se incluyen en el repositorio. El estudio V3 evaluó un procedimiento de selección de modelo sobre 694 adultos de 65 años o más, con horizontes de uno a tres años. El contrato de entrada incluye MMSE basal, edad, horizonte en años, sexo codificado de forma binaria, años de educación (recortados al intervalo [10, 24] por la transformación guardada), número de tests previos (limitado a 3), indicador de historial previo y desviación media previa. Algunos de estos campos tienen coeficientes ajustados iguales a cero pero se exigen para reproducir el contrato original. No se documenta uso de RLHF, DPO ni datos sintéticos de entrenamiento; el ejemplo incluido es inventado y no contiene datos de participantes.

## Capacidades

- Pronóstico puntual de la puntuación MMSE futura a uno, dos o tres años, devolviendo la puntuación recortada, el cambio predicho y los términos aditivos exactos.
- Soporte de dos convenciones de puntuación de atención (S7 y AMAX) seleccionables en la llamada.
- Predicción por lotes: el cargador acepta un objeto único o un array de objetos.
- Validación estricta de entradas: rechaza valores no finitos y entradas ausentes en lugar de imputarlas; acepta edades de 65 a 120 y horizontes de 1 a 3 años.
- Verificación de integridad: comprueba la configuración y los hashes SHA-256 de los modelos antes de cargarlos.
- Descarga explícita por HTTPS con el descargador incluido; no requiere GPU, token de Hugging Face ni deserialización ejecutable de modelos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Investigación en ciencias cognitivas: reproducir el estudio V3 y comparar el error del modelo frente a la línea base de no cambio en cohortes longitudinales con MMSE seriado.
- Análisis de sensibilidad a convenciones de puntuación: ejecutar la misma cohorte con `S7` y `AMAX` para cuantificar cuánto cambia el pronóstico según cómo se puntúe la prueba de atención.
- Docencia y formación metodológica: usar el cargador y los tests sintéticos como ejemplo de contrato de entrada reproducible, validación de hashes y evaluación agregada en un proyecto de investigación abierto.
- Auditoría de pipelines de datos longitudinales: el modelo exige campos como `prior_tests`, `has_history` y `prior_mean_dev`, lo que sirve para verificar que la extracción de características de una cohorte es coherente antes de análisis mayores.
- Prototipado de líneas base transparentes: al ser un modelo aditivo con términos exactos, permite explicar cada contribución al pronóstico y fijar una referencia interpretable frente a modelos más complejos.
- Integración en scripts de investigación sin infraestructura de GPU: el cargador usa solo la biblioteca estándar de Python 3.10+, por lo que puede ejecutarse en entornos clínicos o académicos restringidos donde no se permite instalar frameworks de deep learning.

## Benchmarks y rendimiento

| Métrica | Resultado | Contexto |
|---|---|---|
| Reducción del error absoluto medio frente a línea base de no cambio | 27,2 %–27,4 % | Validación cruzada de desarrollo, estudio V3 |
| Tamaño de la cohorte evaluada | 694 adultos de 65 años o más | Datos VCAP |
| Horizonte de pronóstico | 1 a 3 años | Configuración primaria del estudio |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo. El autor advierte que la evidencia es de desarrollo sobre datos previamente evaluados y que los modelos seleccionados predicen en su mayoría una puntuación alta típica, sin establecer utilidad clínica.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un conjunto de coeficientes JSON evaluado en CPU.
- GPU: no se requiere ninguna GPU; funciona en cualquier CPU capaz de ejecutar Python 3.10+.
- GPU de consumo: irrelevante para este artefacto; no hay inferencia acelerada por hardware.
- Despliegue: cargador propio `mindspan.py` (solo biblioteca estándar), con descarga HTTPS verificada o clonado del repositorio; no hay endpoint de inferencia alojado.
- Latencia y throughput: no disponibles; al ser una evaluación aritmética sobre un número reducido de campos, la latencia esperada es de microsegundos a milisegundos por predicción, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mindspan V3 | Regresor tabular aditivo (JSON) | No disponible | No aplica | GPL-2.0-or-later | Hugging Face, sin endpoint |
| Mindspan V1/V2 (PAQUID) | Modelos comparativos del mismo proyecto | No disponible | No aplica | No incluidos en el repositorio | No disponibles |
| Línea base de no cambio | Arrastrar la última puntuación MMSE | No aplica | No aplica | No aplica | Referencia metodológica |

No se dispone de información sobre otros modelos comparables de pronóstico de MMSE con los que establecer una comparación cuantitativa; el propio autor usa como referencia la línea base de no cambio.

## Limitaciones y advertencias

- Los resultados son de validación de desarrollo sobre datos previamente evaluados; no constituyen evidencia de predicción individualizada de deterioro cognitivo, detección de Alzheimer ni utilidad clínica.
- Los modelos seleccionados predicen mayoritariamente una puntuación alta típica; las puntuaciones bajas quedan fuera del régimen de casi techo que sostiene el resultado.
- La validación de entradas (edad 65-120, horizonte 1-3 años) no implica evidencia para todo ese rango.
- El campo `male` usa la codificación binaria del conjunto de datos original y no representa de forma general la identidad de género.
- Los coeficientes de `prior_tests`, `has_history` y `prior_mean_dev` son cero, pero los campos son obligatorios para reproducir el contrato original.
- No se publican registros de participantes ni predicciones por persona; el ejemplo incluido es inventado y no debe usarse con datos reales en repositorios públicos.
- La licencia GPL-2.0-or-later impone obligaciones de copyleft si se redistribuye o modifica el código; conviene revisar `NOTICE.md` para atribución y procedencia de datos.
- No hay endpoint de inferencia alojado; el despliegue requiere ejecutar el cargador localmente.
- El contador de descargas de Hugging Face mide solicitudes cualificadas, no personas únicas, y puede no reflejar descargas por Git o de archivos con nombres personalizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AryanSudhirDev/Cognitive-Decline-Trajectory-V3
- Repositorio del proyecto Mindspan (clonado Git): https://huggingface.co/AryanSudhirDev/Mindspan
- Descargador e inferencia: https://huggingface.co/AryanSudhirDev/Mindspan/resolve/main/mindspan.py
- Documentación de estadísticas de descargas de Hugging Face: https://huggingface.co/docs/hub/models-download-stats
