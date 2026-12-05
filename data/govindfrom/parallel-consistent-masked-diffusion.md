# GOVINDFROM/parallel-consistent-masked-diffusion

## Resumen

Recurrent Masked Diffusion for Constraint Satisfaction es un modelo de difusión discreta enmascarada (masked diffusion) desarrollado por el usuario GOVINDFROM, orientado a la resolución de problemas de satisfacción de restricciones, con el Sudoku como banco de pruebas principal. El modelo se entrena desde cero, sin pesos preentrenados ni tokenizador preentrenado, y su contribución central es sustituir el desruidor (denoiser) de profundidad fija habitual en los modelos de difusión enmascarada por un desruidor recurrente: un único bloque con pesos compartidos aplicado repetidamente y supervisado en cada aplicación.

La tesis del autor es que la propagación de restricciones es un algoritmo iterativo, mientras que los modelos de difusión enmascarada se entrenan como desruidores de profundidad fija, lo que genera un desajuste estructural. Con solo 212 000 parámetros, el método completo alcanza un 99,70% de tableros correctos (las 81 celdas) en 1000 sudokus minimalistas retenidos de 20 a 30 pistas, frente al 88,90% de un desruidor feed-forward de 37,9 millones de parámetros. La relevancia actual es doble: por un lado, demuestra que la recurrencia con pesos compartidos y supervisión profunda puede superar en eficiencia paramétrica a arquitecturas mucho mayores en tareas de restricciones; por otro, la model card documenta correcciones, resultados negativos y limitaciones con un nivel de honestidad poco habitual.

El repositorio ocupa 0,6 GB y se distribuye bajo licencia Apache 2.0. No hay información sobre pipeline, idiomas soportados ni formato de pesos más allá de lo que se deduce del tamaño del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con pesos compartidos (un bloque aplicado R veces), difusión discreta enmascarada |
| Parametros totales | 212 000 (modelo principal); 37,9 M y 6,34 M en las variantes de comparación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es un tablero de Sudoku de 81 celdas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo no es de lenguaje natural; opera sobre tableros de Sudoku) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0,6 GB; se menciona código en GitHub, no formatos de pesos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente de dimensión d=128 con un único bloque de pesos compartidos aplicado R=32 veces durante el entrenamiento. Sobre esta base se aplica un esquema de difusión discreta enmascarada (MDLM) con correspondencia de horario (schedule matching) y supervisión profunda: el modelo recibe supervisión en cada aplicación del bloque, no solo en la salida final. La ablación principal muestra que, a tamaño de lote 256, pasar de un feed-forward de 12 capas y d=512 (37,9 M de parámetros, 88,90%) a un feed-forward más profundo y estrecho de 32 capas y d=128 (6,34 M, 94,50%) aporta +5,60 puntos, y añadir el compartido de pesos (212k, 99,70%) aporta otros +5,20 puntos. Los parámetros caen monótonamente mientras la precisión sube monótonamente.

El entrenamiento es desde cero, sin pesos ni tokenizador preentrenados. La eliminación de la supervisión profunda cuesta −1,95 puntos y la de la correspondencia de horario −3,15 puntos. La recurrencia extrapola más allá de la profundidad de entrenamiento: entrenado con R=32, rinde al 98,30% en R=32, 99,40% en R=64 y 99,10% en R=128 (con un colapso al 39,70% en una semilla a 4× extrapolación). La inyección de entrada, que en una versión anterior de la model card se presentaba como una contribución de +5,60 puntos, queda retirada: en una prueba emparejada (misma arquitectura, lote y número de pasos, con el embedding de paso de R-MDM en ambos lados) solo aporta +0,05 puntos (96,85% → 96,90%). El autor reconoce que la cifra anterior medía el tamaño de lote, no la inyección.

## Capacidades

- Resolución de Sudoku: completa tableros de 81 celdas con 20–30 pistas, alcanzando el 99,70% de tableros totalmente correctos en el conjunto de prueba retenido.
- Difusión discreta enmascarada: genera soluciones mediante un proceso iterativo de desenmascarado, no mediante decodificación autorregresiva.
- Recurrencia con extrapolación de profundidad: puede evaluarse con un número de aplicaciones del bloque distinto al de entrenamiento (R=1 a 128) sin reentrenar.
- Decodificación con presupuesto fijo de pasos (fixed-K) y decodificación con presupuesto de entropía (esta última con resultados mixtos).
- Razonamiento sobre restricciones: el modelo aprende propagación de restricciones de forma implícita, sin búsqueda con retroceso (backtracking).
- No se documentan capacidades de tool calling, function calling, agentes, multilingüismo, visión, audio ni modo de razonamiento extendido.
- No se documenta soporte de generación de texto libre ni de código.

## Casos de uso

- Resolución de Sudoku en producción: el modelo puede integrarse como solucionador de tableros de 20–30 pistas con un 99,70% de acierto en tableros completos, adecuado para aplicaciones de entretenimiento o generación de puzles verificados.
- Investigación en difusión discreta: sirve como referencia reproducible para estudiar el efecto del compartido de pesos y la supervisión profunda en desruidores de difusión enmascarada, con código y auditoría disponibles.
- Prototipado de solucionadores de restricciones: el enfoque recurrente puede adaptarse a otros problemas de satisfacción de restricciones con estructura iterativa similar (grafos, coloración, planificación), aunque el autor solo reporta resultados negativos o mixtos fuera del Sudoku.
- Docencia y divulgación: el tamaño de 212k parámetros y el entrenamiento desde cero permiten reproducir el experimento en hardware modesto, lo que lo hace útil para cursos de aprendizaje profundo y difusión generativa.
- Evaluación de eficiencia paramétrica: como caso de estudio de que un modelo 179 veces menor (212k frente a 37,9 M) supera en precisión a un desruidor feed-forward, útil para justificar decisiones de arquitectura en equipos de I+D.
- Auditoría de metodología: la model card documenta correcciones, resultados negativos y una auditoría con 46 aserciones en 11 secciones sin fallos, lo que lo convierte en un ejemplo práctico de reporte honesto de resultados para equipos de investigación.
- Generación de datos sintéticos de Sudoku: combinado con un verificador de unicidad, puede emplearse para validar o filtrar tableros generados por otros métodos.

## Benchmarks y rendimiento

Evaluación sobre 1000 sudokus minimalistas retenidos, 20–30 pistas (media 24,4), unicidad verificada tras cada eliminación de celda y soluciones de entrenamiento y prueba disjuntas incluso bajo reetiquetado de dígitos. Métrica: precisión de tablero (las 81 celdas correctas).

| Metodo | Parametros | 1 pasada | Mejor |
|---|---|---|---|
| Propagación de restricciones (sin búsqueda) | – | – | 3,00% |
| MRV voraz | – | – | 5,90% |
| Prefix-LM autorregresivo | 2,4 M | – | 0,30% |
| Clasificador recurrente directo (reimplementación) | 212k | 10,5% | 31,00% |
| Recurrente sin inyección de entrada (lote 64) | 212k | – | 94,10% |
| Difusión feed-forward, MDLM | 37,9 M | 4,40% | 88,15% |
| Difusión feed-forward, schedule-matched | 37,9 M | 40,10% | 88,90% |
| 32 capas distintas, sin compartido de pesos | 6,34 M | 70,20% | 94,50% |
| Difusión recurrente, MDLM | 212k | 87,35% | 96,55% |
| Recurrente sin supervisión profunda | 212k | 93,35% | 97,75% |
| Difusión recurrente, método completo | 212k | 97,35% | 99,70% |
| Búsqueda con retroceso completa | – | – | 100% (423 nodos) |

Ablaciones a lote 256:

| Paso | Parametros | Tablero | Ganancia |
|---|---|---|---|
| Feed-forward, d=512, 12 capas | 37,9 M | 88,90% (n=2) | – |
| Feed-forward, d=128, 32 capas | 6,34 M | 94,50% (n=1) | +5,60 |
| + compartido de pesos, d=128, 1 capa × 32 | 212k | 99,70% (n=2) | +5,20 |

Extrapolación de la recurrencia (entrenado con R=32):

| R | 1 | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|---|
| Tablero | 0,10% | 48,40% | 82,00% | 92,40% | 98,30% | 99,40% | 99,10% / 39,70% |

El autor advierte que la comparación publicada con el Recurrent Transformer se hace sobre distribuciones de puzles distintas: el rango de 20–30 pistas excluye las instancias más difíciles de 17 pistas, por lo que el 99,70% con 212k debe leerse como competitivo con el 99,5% con 211k de aquel trabajo, no como superior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 212k parámetros, el modelo en precisión completa ocupa menos de 1 MB de pesos, por lo que la VRAM vendrá determinada por el tamaño de lote y las activaciones, no por los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el cuello de botella no es la memoria sino el número de aplicaciones del bloque (R) y el tamaño de lote.
- Cabe en GPU consumer: sí, con amplio margen, incluidas GPUs de gama baja.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el autor referencia código propio en GitHub (repositorio MSML612), lo que sugiere inferencia mediante scripts de PyTorch.
- Latencia y throughput estimados: no disponibles. La model card indica que los brazos de ablación se detuvieron en el paso 80k de 110k por límite de tiempo de reloj, con 3030 minutos de facturación restantes frente a unos 3600 necesarios para una ejecución, lo que da una idea del coste de entrenamiento pero no de la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Sudoku | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recurrent Masked Diffusion (este modelo) | 212k | No disponible | 99,70% (20–30 pistas) | Apache 2.0 | Hugging Face + GitHub |
| Recurrent Transformer (referencia citada por el autor) | 211k | No disponible | 99,5% (17–34 pistas) | No disponible | No disponible |
| Feed-forward diffusion MDLM (línea base del propio trabajo) | 37,9 M | No disponible | 88,90% | No disponible | No disponible |
| Prefix-LM autorregresivo (línea base del propio trabajo) | 2,4 M | No disponible | 0,30% | No disponible | No disponible |
| Búsqueda con retroceso completa (algoritmo clásico) | – | – | 100% (423 nodos) | – | – |

La comparación con el Recurrent Transformer es la única externa y el propio autor la matiza por la diferencia de distribución de puzles. No se dispone de datos de benchmarks de modelos comparables fuera de los reportados en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos de género, raza o idioma porque el modelo no procesa lenguaje natural; su dominio es exclusivamente el Sudoku y, en menor medida, otros problemas de restricciones.
- Riesgo de alucinación: el modelo puede producir tableros inválidos; el 99,70% de acierto implica un 0,30% de fallos en el conjunto de prueba, por lo que en producción es necesario un verificador de validez.
- Limitaciones de contexto o idioma: no hay información sobre contexto ni idiomas; el modelo no es multilingüe ni genera texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías; no se documentan restricciones adicionales.
- Caveats para producción: el rendimiento se ha medido en una distribución concreta (20–30 pistas, unicidad verificada); no hay evidencia de generalización a tableros de 17 pistas ni a otros dominios. La extrapolación de la recurrencia es fiable a 2× pero colapsa en una semilla a 4×. La inyección de entrada se retira como contribución. Los resultados negativos en acondicionamiento por presupuesto, presupuesto de entropía, QM9 y suma de 16 dígitos indican que el método no se transfiere trivialmente a otras tareas. La comparación con el Recurrent Transformer no es estrictamente equivalente por diferencia de distribución. La reproducción del clasificador recurrente publicado falló en el lado del autor (31% frente al 99,5% reportado), lo que él mismo atribuye a un fallo de reproducción y no a evidencia contra el método original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GOVINDFROM/parallel-consistent-masked-diffusion
- Código: https://github.com/GIND123/MSML612
