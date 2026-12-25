# KaninHop/Verdict-Nano-A16

## Resumen

Verdict-Nano-A16 es un modelo de clasificación por elección múltiple derivado de Verdict-Nano (a su vez un fine-tune sobre el checkpoint base Mistral 5 Nano Preview), desarrollado por KaninHop. Su propósito es resolver tareas de decisión: recibe una pregunta junto con un conjunto de opciones nombradas y devuelve una distribución de probabilidad normalizada sobre ellas, eligiendo la de mayor puntuación en una sola pasada. La versión A16 amplía el número de opciones soportadas de 7 a 16 (etiquetas A a P), lo que permite resolver en una única decisión casos que antes requerían varias rondas eliminatorias.

La relevancia de esta variante reside en la eficiencia: al evaluar las 16 opciones simultáneamente, el modelo duplica el throughput respecto al original en el escenario comparado (12,59 frente a 6,22 preguntas de 16 opciones por segundo) y reduce la sensibilidad al orden de las opciones, manteniendo una precisión prácticamente idéntica en el conjunto de evaluación OpenDecisions (87,07 % frente a 87,48 %). El modelo está orientado a inglés, se distribuye en formato safetensors y su licencia es la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (checkpoint base Mistral 5 Nano Preview) con cabeza de clasificación de 16 filas sobre etiquetas A-P |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (usado en la evaluación de throughput); otros no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (other) |
| Formato de pesos | safetensors (adapter y lock incluidos) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base Mistral 5 Nano Preview con el mismo formato de prompt que el proyecto original Verdict-Nano. La modificación principal es la cabeza de respuesta, que crece de 7 a 16 filas: las filas A-G y todos los pesos intermedios del adapter se mantienen sin cambios, mientras que las filas H-P se inicializan desde los vectores de letra del modelo base y se ajustan con opciones barajadas. El prompt por defecto sigue leyendo la pregunta tres veces dentro de una única entrada.

El entrenamiento utilizó 1.900 preguntas, cada una presentada en dos órdenes con la opción correcta desplazada de posición. La función de pérdida premia las respuestas correctas y penaliza las diferencias entre las probabilidades asignadas a una misma opción en posiciones distintas, lo que reduce la varianza del modelo ante reordenamientos. Se emplearon subconjuntos del dataset kev-suites y búsquedas sintéticas. El código de predicción incluido acepta de 2 a 16 opciones nombradas o niveles ordenados, puntúa los tokens A-P y normaliza sobre las opciones suministradas; las preguntas binarias conservan su formato original. El entrenamiento y la evaluación se centraron en opciones de texto.

## Capacidades

- Clasificación por elección múltiple con hasta 16 opciones nombradas o niveles ordenados en una sola decisión.
- Puntuación probabilística normalizada por opción (tokens A-P), seleccionando la de mayor puntuación.
- Soporte de preguntas binarias en su formato original.
- Estabilidad frente al reordenamiento de opciones (5 de 256 preguntas cambiaron de ganador tras reordenar en el test de 16 opciones).
- Evaluación en tareas de intención (CLINC-OOS) y de decisión abierta (OpenDecisions).
- Capacidades de generación general, tool calling, agentes o visión: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: dado un mensaje del usuario y hasta 16 intenciones candidatas, el modelo devuelve la más probable en una sola pasada, con 96,29 % de precisión en el test CLINC-OOS de 16 opciones.
- Clasificación de tickets de soporte: asignar cada incidencia a una de hasta 16 categorías predefinidas sin necesidad de rondas eliminatorias, aprovechando la normalización sobre las opciones suministradas.
- Selección entre alternativas en pipelines de decisión: elegir entre 16 candidatos (respuestas, plantillas, rutas de ejecución) puntuándolos todos a la vez, con el doble de throughput que la versión de 7 opciones.
- Moderación o etiquetado multinivel: usar niveles ordenados (de 2 a 16) como escala de severidad o calidad, gracias al soporte de niveles ordenados en el código de predicción.
- Evaluación de preguntas de opción múltiple en benchmarks: sustituir el bucle de decisiones por una única llamada sobre las 16 opciones, reduciendo latencia y coste en entornos de evaluación.
- Sistemas de recomendación de opciones discretas: puntuar 16 ítems candidatos y devolver la distribución completa para umbrales o ranking, no solo el ganador.

## Benchmarks y rendimiento

| Evaluación | Verdict original | A16 |
|---|---:|---:|
| Precisión OpenDecisions (hasta 7 opciones) | 87,48 % | 87,07 % |
| Precisión en intención con 16 opciones (CLINC-OOS, test propio) | 95,31 % | 96,29 % |
| Preguntas de 16 opciones completadas por segundo | 6,22 | 12,59 |
| Preguntas cuyo ganador cambió tras reordenar | 6/256 | 5/256 |

Los resultados de OpenDecisions promedian dos ejecuciones sobre las 2.352 preguntas del conjunto. El test propio usa 256 consultas CLINC-OOS en dos órdenes cada una. La ganancia de throughput (2,02x) corresponde a la comparación de cuatro decisiones del original (grupos de 6, 5 y 5, más finalistas) frente a una sola decisión de A16, sobre un despliegue MXFP4 con lotes de 32. Sobre activaciones guardadas de CLINC, el entrenamiento redujo el movimiento medio de probabilidad entre barajados de 0,127 a 0,065 en distancia de variación total. La extensión de 16 filas sin entrenar obtuvo una precisión ligeramente superior (96,68 %) y cambió de ganador menos veces (1/256); el beneficio principal de A16 es resolver las 16 opciones en una única decisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es 0,0 GB y no se publican parámetros totales).
- GPU recomendadas: no disponible; la evaluación se realizó sobre un despliegue MXFP4 con lotes de 32 mediante Modal (GPU de pago, modelo no especificado).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: scripts propios de predicción y verificación (`verify.py`, `predict.py`) con el setup de Modal del proyecto original; soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: 12,59 preguntas de 16 opciones por segundo en el despliegue MXFP4 con lotes de 32.

## Comparativa con modelos similares

| Modelo | Opciones por decisión | Precisión OpenDecisions | Precisión 16 opciones (CLINC) | Throughput (16 opciones) | Licencia |
|---|---:|---:|---:|---:|---|
| Verdict-Nano (original) | 7 | 87,48 % | 95,31 % | 6,22 q/s | Mistral 5 Ecosystem Open-Weight |
| Verdict-Nano-A16 | 16 | 87,07 % | 96,29 % | 12,59 q/s | Mistral 5 Ecosystem Open-Weight |
| Extensión de 16 filas sin entrenar | 16 | no disponible | 96,68 % | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está orientado exclusivamente a inglés; el soporte multilingüe no está documentado.
- Las preguntas binarias conservan el formato original; el comportamiento fuera de 2 a 16 opciones no está garantizado.
- El entrenamiento y la evaluación se centraron en opciones de texto; el rendimiento con opciones no textuales no está documentado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables al checkpoint base Mistral 5 Nano Preview.
- La licencia Mistral 5 Ecosystem Open-Weight License impone términos y atribución; es necesario revisar `LICENSE.md` antes de uso comercial.
- El código de predicción del proyecto padre limita las entradas a 7 opciones y verifica los pesos originales; para usar 16 opciones hay que emplear los archivos de predicción y el lock incluidos en esta release.
- La extensión sin entrenar mostró mejor precisión y menor sensibilidad al orden en CLINC; el beneficio de A16 es la decisión única sobre 16 opciones, no una mejora de precisión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaninHop/Verdict-Nano-A16
- Modelo base Verdict-Nano: https://huggingface.co/theohmwo/Verdict-Nano
- Checkpoint base Mistral 5 Nano Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Dataset kev-suites: https://huggingface.co/datasets/jaredpalmer/kev-suites
- Dataset OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- Dataset CLINC-OOS: https://huggingface.co/datasets/clinc/clinc_oos
- Licencia: https://huggingface.co/KaninHop/Verdict-Nano-A16/blob/main/LICENSE.md
