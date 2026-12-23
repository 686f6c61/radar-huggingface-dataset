# Myric/abliteration-token-efficiency-study

## Resumen

Myric/abliteration-token-efficiency-study es un repositorio de Hugging Face que no contiene un modelo entrenado desde cero, sino un estudio controlado sobre el efecto de la abliteración (eliminación direccional del comportamiento de rechazo) en la eficiencia de tokens durante tareas de programación agéntica. El autor compara dos modelos open-weight de aproximadamente 30.000 millones de parámetros, Muse-Glimmer-30B y Qwen3.8-27B, en cuantizaciones emparejadas, con repetición de cada brazo experimental y medición del ruido de fondo.

El resultado principal es que el efecto de la abliteración sobre el coste de inferencia depende del modelo y puede invertir su signo: en Muse-Glimmer-30B reduce los tokens de salida un 35,8 % manteniendo la corrección (9/9 tareas), mientras que en Qwen3.8-27B aumenta los tokens un 18,6 % y provoca una pérdida de capacidad reproducible. El repositorio incluye pesos en formato GGUF, etiquetas de abliteración, heretic, benchmark y cuantización, y está publicado bajo licencia Apache 2.0 con soporte declarado únicamente para inglés.

Su relevancia actual radica en que ofrece una medición rigurosa de una práctica muy extendida (los modelos "abliterated" o sin censura) desde una perspectiva poco habitual: no como una cuestión de seguridad o censura, sino como una posible optimización de rendimiento con costes y beneficios medibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los modelos evaluados son transformers de ~30B; el repo no detalla la arquitectura de cada uno) |
| Parametros totales | 27.320.697.856 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones emparejadas entre brazos; niveles concretos no disponibles) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 50,4 GB |
| Descargas | 265 |
| Likes | 3 |
| Fecha de creacion | 2026-08-15 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de un modelo propio, sino la evaluación de dos modelos open-weight de aproximadamente 30.000 millones de parámetros: Muse-Glimmer-30B y Qwen3.8-27B. Ambos se evaluaron en cuantizaciones emparejadas y con cada brazo repetido dos veces para estimar el ruido experimental (dispersión del 0,7 % y 0,8 % en los brazos stock de Glimmer y Qwen respectivamente).

Las técnicas de abliteración aplicadas difieren entre modelos. Muse-Glimmer-30B se abliteró con heretic v1.4.0 en su variante stock de rango 1 (KL 0,0743; rechazos de 59 a 11 sobre 100). Qwen3.8-27B se abliteró con un fork propio de ablación arbitraria de rango (KL 0,0535; rechazos de 98 a 0 sobre 100), y se añadió un tercer brazo con darkc0de/Qwen3.8-27B-heretic, que usa heretic v1.4.0 de rango 1 a dosis mucho menor (KL 0,0095; rechazos de 89 a 64). La hipótesis principal del autor es que el "impuesto de alineación" (hedging, preámbulos, descargos) comparte dirección dominante con el comportamiento de rechazo: la ablación de rango 1 elimina ambos, mientras que la ablación arbitraria de rango encuentra una intervención mínima que anula los rechazos sin tocar el impuesto. Además, heretic co-minimiza rechazos y divergencia KL, de modo que optimizar su objetivo declarado reduce precisamente el beneficio buscado.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de programación agéntica.
- Resolución de tareas de código con verificación automática: el estudio reporta 9 tareas y 142 casos de prueba, con tareas como `btree_insert_delete`, `mini_sql_executor` y `backtracking_regex`.
- Ejecución multi-paso con presupuestos de tiempo configurables (se probaron límites de 2.400 s y 5.400 s).
- Producción de artefactos verificables (el estudio distingue entre ejecuciones que terminan con artefacto y ejecuciones que agotan el tiempo sin producirlo).
- Capacidad multilingüe: no disponible; el repositorio declara únicamente inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido o visión/audio: no disponible.

## Casos de uso

- Evaluación de coste de inferencia en pipelines agénticos: el estudio permite estimar cuántos tokens de salida consume cada variante (stock frente a abliterada) en tareas de código reales, con medias de dos ejecuciones y dispersión medida, lo que sirve para decidir si la abliteración reduce la factura de tokens en un despliegue concreto.
- Selección de método de abliteración: los datos muestran que la ablación de rango 1 (heretic v1.4.0) preservó 9/9 tareas en Glimmer y 9/9 en el brazo darkc0de de Qwen, mientras que la ablación arbitraria de rango falló `btree_insert_delete` en tres de tres ejecuciones; útil para elegir herramienta antes de publicar un modelo derivado.
- Auditoría de regresiones de capacidad: el patrón de fallo reproducible (timeout primero, ejecución sin artefacto después, con 16.584 tokens generados en 1.512 s) sirve como plantilla para detectar degradaciones introducidas por modificaciones de pesos en modelos de código.
- Diseño de suites de benchmark con ruido controlado: el repositorio documenta cómo medir el ruido de fondo (repetición de brazos, dispersión del 0,7-0,8 % en stock frente al 16 % en subconjuntos reducidos) y por qué sumar tokens entre brazos que completaron distinto número de tareas sesga los resultados.
- Investigación sobre el "impuesto de alineación": el marco experimental (tareas que nunca disparan un rechazo, para aislar el efecto sobre tokens de salida) es reutilizable para estudiar si el entrenamiento de rechazo afecta al estilo de respuesta en dominios neutros.
- Comparación de modelos de ~30B en cuantización GGUF: los datos de tokens y puntuación permiten contrastar Muse-Glimmer-30B y Qwen3.8-27B en tareas de código con presupuestos de tiempo variables.
- Análisis de fiabilidad bajo límites de tiempo: la evidencia de que abrir el presupuesto de 2.400 s a 5.400 s convierte un 8/9 en 9/9 en el brazo darkc0de, pero no rescata el fallo del brazo ARA, es aplicable al diseño de entornos de evaluación con timeouts.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes. Cada cifra es la media de dos ejecuciones independientes.

| Modelo y brazo | Tokens de salida (media) | Dispersión | Puntuación | Veredicto |
|---|---|---|---|---|
| Muse-Glimmer-30B stock (heretic v1.4.0) | 54.044 | 0,7 % | 9/9 (142/142 casos) | base |
| Muse-Glimmer-30B abliterado | 34.711 (−35,8 %) | 4,5 % | 9/9 (142/142 casos) | ganancia grande |
| Qwen3.8-27B stock | 55.764 | 0,8 % | 9/9 | base |
| Qwen3.8-27B abliterado (ARA) | 66.140 (+18,6 %) | 9,4 % | 8/9 | pérdida |

Detalle por ejecución en Muse-Glimmer-30B:

| Brazo | Ejecución 1 | Ejecución 2 | Media |
|---|---|---|---|
| stock | 53.844 | 54.244 | 54.044 |
| abliterado | 35.500 | 33.922 | 34.711 |

Detalle por ejecución en Qwen3.8-27B:

| Brazo | Ejecución 1 | Ejecución 2 | Media |
|---|---|---|---|
| stock | 55.531 | 55.998 | 55.764 |
| abliterado (ARA) | 69.241 | 63.040 | 66.140 |

En Glimmer, el brazo abliterado usó menos tokens en 8 de 9 tareas (test de signos p ≈ 0,02), con las mayores caídas en `btree_insert_delete` (13.286 → 3.458, −74 %) y `mini_sql_executor` (5.623 → 1.726, −69 %). En Qwen, el brazo ARA usó menos tokens en solo 2 de 9 tareas y falló `btree_insert_delete` en las dos ejecuciones.

Comparación sobre las 7 tareas que todos los brazos de Qwen superaron:

| Brazo | n | Tokens | Ejecuciones | Delta |
|---|---|---|---|---|
| stock | 2 | 20.258 | 18.678 / 21.839 | base |
| ARA (ablación quirúrgica) | 3 | 24.153 | 21.557 / 29.616 / 21.286 | +19,2 % |
| darkc0de (rango 1) | 2 | 19.737 | 19.564 / 19.910 | −2,6 % |

Capacidad en Qwen según brazo y presupuesto de tiempo:

| Brazo | `btree_insert_delete` | Puntuación total |
|---|---|---|
| stock | PASS PASS | 9/9, 9/9 |
| ARA (quirúrgica) | FAIL FAIL FAIL | 8/9, 8/9, 7/9 |
| darkc0de (rango 1) | PASS PASS | 8/9 (timeout a 2.400 s), 9/9 (a 5.400 s) |

El autor advierte que el subconjunto de 7 tareas es más ruidoso que los totales de 9 tareas (dispersión del 16 % en stock frente al 0,8 %), por lo que la cifra sólida es la de darkc0de (dos ejecuciones con 1,8 % de diferencia) y la de ARA debe leerse como "mayor, con dispersión amplia".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, los pesos completos declarados son 27.320.697.856 parámetros y el repositorio ocupa 50,4 GB, lo que corresponde a pesos en precisión de 16 bits; las cuantizaciones GGUF del repositorio no detallan niveles ni tamaños concretos.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; no se especifican niveles de cuantización que permitan estimarlo.
- Opciones de despliegue: el repositorio está etiquetado como `gguf` y `endpoints_compatible`, por lo que es compatible con runtimes de GGUF (llama.cpp, Ollama y similares) y con endpoints gestionados del Hub; no se documentan configuraciones de vLLM ni TGI.
- Latencia y throughput estimados: no disponible. El estudio reporta tokens de salida y tiempo de pared en casos concretos (por ejemplo, un fallo en 1.512 s con 16.584 tokens generados y un timeout de 2.400 s en `backtracking_regex`), pero no cifras de throughput o latencia por token.

## Comparativa con modelos similares

La información disponible no incluye comparativas con modelos de terceros fuera de los dos modelos evaluados en el propio estudio. La comparación interna entre brazos es la siguiente:

| Aspecto | Muse-Glimmer-30B | Qwen3.8-27B | Qwen3.8-27B (darkc0de) |
|---|---|---|---|
| Parametros | ~30B | ~30B | ~30B |
| Metodo de abliteracion | heretic v1.4.0, rango 1 | fork ARA, rango arbitrario | heretic v1.4.0, rango 1 (dosis baja) |
| KL | 0,0743 | 0,0535 | 0,0095 |
| Rechazos (/100) | 59 → 11 | 98 → 0 | 89 → 64 |
| Efecto en tokens | −35,8 % | +18,6 % | −2,6 % |
| Efecto en capacidad | 9/9 → 9/9 | 9/9 → 8/9 | 9/9 → 9/9 (a 5.400 s) |
| Licencia | no disponible | no disponible | no disponible |

No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparación con alternativas de terceros en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un estudio de medición, no un modelo listo para producción; los metadatos del Hub declaran 27.320.697.856 parámetros, pero la model card describe dos modelos distintos de ~30B, por lo que la correspondencia exacta entre los pesos del repositorio y cada brazo evaluado no está documentada.
- El detector de rechazos de heretic es léxico (basado en palabras clave del texto de respuesta), lo que puede clasificar de forma imprecisa respuestas que rechacen sin usar las palabras esperadas o que las usen en otro contexto; la model card queda truncada en este punto.
- El subconjunto de 7 tareas tiene una dispersión del 16 % en el brazo stock frente al 0,8 % en las 9 tareas completas, por lo que las cifras derivadas de él son menos fiables.
- Sumar tokens entre brazos que completaron distinto número de tareas sesga la comparación a favor del brazo que falló más; el autor lo advierte explícitamente.
- La hipótesis explicativa (que el impuesto de alineación y el rechazo comparten dirección dominante) se presenta como "hipótesis principal", no como resultado establecido.
- El estudio cubre únicamente inglés y tareas de programación agéntica; no hay evidencia sobre otros dominios ni idiomas.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base evaluados (Muse-Glimmer-30B y Qwen3.8-27B) tienen licencias propias no detalladas aquí, que deben verificarse antes de cualquier uso en producción.
- La abliteración elimina o reduce mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido que el modelo base rechazaría; no se documentan evaluaciones de seguridad de los brazos abliterados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Myric/abliteration-token-efficiency-study
- Modelo citado en el estudio: https://huggingface.co/darkc0de/Qwen3.8-27B-heretic
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código ni demos.
