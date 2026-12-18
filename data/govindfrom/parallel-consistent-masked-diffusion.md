# GOVINDFROM/parallel-consistent-masked-diffusion

## Resumen

`parallel-consistent-masked-diffusion` es un modelo de investigación desarrollado por GOVINDFROM (repositorio de código en GitHub bajo el usuario GIND123) que aplica difusión enmascarada discreta de forma recurrente a la resolución de Sudoku como problema de satisfacción de restricciones. El modelo se entrena desde cero, sin pesos ni tokenizador preentrenados, y su tesis central es que la propagación de restricciones es un algoritmo iterativo, por lo que un denoiser de difusión enmascarada con profundidad fija es una mala elección: hacerlo recurrente (un único bloque con pesos compartidos aplicado muchas veces y supervisado en cada aplicación) alcanza el 99,70% de tableros resueltos con solo 212.000 parámetros, frente al 88,90% de un denoiser feed-forward de 37,9 millones de parámetros.

El modelo es relevante como evidencia empírica de que la profundidad efectiva y la compartición de pesos importan más que el número de parámetros en tareas de razonamiento iterativo, y de que una pérdida de entrenamiento baja no garantiza capacidad resolutiva (los baselines autorregresivo y de supervisión directa obtienen pérdidas menores y resuelven casi nada). El repositorio de Hugging Face ocupa 10,7 GB e incluye los pesos, los conjuntos de test y los registros de los experimentos de revisión de diciembre de 2026. No es un modelo de lenguaje general: no tiene pipeline asignado ni idiomas declarados, y su dominio es exclusivamente el Sudoku.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con pesos compartidos (bloque único aplicado R veces) sobre difusión enmascarada discreta (MDLM) |
| Parámetros totales | 212.000 (modelo principal); el baseline feed-forward comparable tiene 37,9 M |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | No aplica como contexto de texto; la entrada es un tablero de 81 celdas y la profundidad de recurrencia R es configurable (entrenado a R = 32) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en la información proporcionada (el repo incluye pesos en el directorio `revision/`) |

## Arquitectura y entrenamiento

El modelo es un denoiser de difusión enmascarada discreta (MDLM) cuya peculiaridad es la recurrencia: en lugar de apilar capas distintas, aplica un único bloque Transformer con pesos compartidos R veces sobre la misma representación del tablero, con supervisión profunda (deep supervision) en cada aplicación del bloque. El ancho del bloque es d = 128 y la profundidad de entrenamiento es R = 32, lo que da los 212.000 parámetros. Se compara contra un feed-forward de 37,9 M (d = 512, 12 capas) y contra un feed-forward más estrecho y profundo de 6,34 M (d = 128, 32 capas sin compartición).

El entrenamiento es desde cero, sin pesos ni tokenizador preentrenados, sobre Sudokus mínimos de 20 a 30 pistas (media 24,4), con unicidad verificada tras cada eliminación de celda y con conjuntos de soluciones de entrenamiento y test disjuntos incluso bajo reetiquetado de dígitos. El conjunto de evaluación son 1.000 tableros reservados y la métrica es la precisión de tablero completo (las 81 celdas correctas). Las ablaciones indican que la supervisión profunda aporta −1,95 puntos al eliminarla y el emparejamiento de schedule (schedule matching) −3,15 puntos. La inyección de entrada (input injection) se retracta como contribución: en un test emparejado con idéntica arquitectura, batch y número de pasos vale +0,05 puntos (96,85% → 96,90%), y la ganancia de +5,60 previamente reportada medía en realidad el tamaño de batch. La recurrencia extrapola más allá de la profundidad de entrenamiento: a R = 64 el modelo alcanza 99,40% sin reentrenar, aunque a R = 128 colapsa en una de las semillas (39,70%).

## Capacidades

- Resolución de Sudoku como problema de satisfacción de restricciones, con precisión de tablero completo del 99,70% en el conjunto de test propio.
- Decodificación iterativa con número variable de pasos: 97,35% con un solo paso y 99,70% en el mejor decodificado.
- Extrapolación de profundidad de recurrencia: entrenado a R = 32, mantiene 99,40% a R = 64.
- Generalización zero-shot a otros benchmarks de Sudoku: 99,91% en el benchmark RRN (18.000 puzzles, 17–34 pistas) a 61 pasos y 99,69% a un paso; 40,25% en Sudoku-Extreme (10.000 puzzles muestreados), sin entrenamiento en ese dominio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso general, visión, audio ni capacidades multilingües: es un modelo específico de dominio.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Investigación en difusión discreta: el modelo sirve como referencia reproducible para estudiar el efecto de la compartición de pesos y la supervisión profunda en denoisers de difusión enmascarada, con código y registros publicados en el repositorio de GitHub.
- Estudio de la relación entre pérdida y capacidad: los baselines incluidos (autorregresivo con pérdida 0,0486 y 0,30% de tableros; supervisión directa de todas las celdas con pérdida 0,0722 y 55%) permiten ilustrar cómo una pérdida baja no implica capacidad resolutiva en tareas de restricciones.
- Evaluación de extrapolación de profundidad: el modelo permite medir cómo un bloque recurrente entrenado a R = 32 se comporta a R = 64 y R = 128, un experimento útil para diseñar arquitecturas recurrentes en otras tareas iterativas.
- Generación de datos sintéticos de Sudoku: el modelo puede usarse para resolver o completar tableros en pipelines de aumento de datos, siempre que se valide la unicidad de la solución con un solver externo.
- Comparación de métodos de satisfacción de restricciones: sirve como punto de comparación frente a propagación de restricciones sin búsqueda (42,90%), greedy MRV (5,90%) y backtracking completo (100% con 423 nodos), para calibrar qué métodos merecen búsqueda explícita.
- Docencia y divulgación: el reducido tamaño (212.000 parámetros) y el entrenamiento desde cero lo hacen adecuado para demostraciones prácticas de difusión enmascarada y recurrencia en un entorno de laboratorio.
- Verificación de implementaciones propias: los conjuntos de test y los registros del directorio `revision/` permiten contrastar reimplementaciones de MDLM y de modelos recurrentes para Sudoku.

## Benchmarks y rendimiento

Conjunto de evaluación: 1.000 Sudokus mínimos reservados, 20–30 pistas (media 24,4), unicidad verificada tras cada eliminación de celda. Métrica: precisión de tablero (81 celdas correctas).

| Método | Parámetros | 1 paso | Mejor |
|---|---|---|---|
| Propagación de restricciones (sin búsqueda) | – | – | 42,90% |
| Greedy MRV | – | – | 5,90% |
| Prefix-LM autorregresivo | 2,4 M | – | 0,30% |
| Clasificador recurrente directo (reimplementación propia) | 212k | 10,5% | 31,00% |
| Recurrente sin inyección de entrada (batch 64) | 212k | – | 94,10% |
| Difusión feed-forward, MDLM | 37,9 M | 4,40% | 88,15% |
| Difusión feed-forward, schedule-matched | 37,9 M | 40,10% | 88,90% |
| 32 capas distintas sin compartición (n=2) | 6,34 M | 72,05% | 94,50% |
| Difusión recurrente, MDLM | 212k | 87,35% | 96,55% |
| Recurrente sin supervisión profunda | 212k | 93,35% | 97,75% |
| Difusión recurrente, método completo | 212k | 97,35% | 99,70% |
| Backtracking completo | – | – | 100% (423 nodos) |

Ablaciones a batch 256:

| Paso | Parámetros | Tablero | Ganancia |
|---|---|---|---|
| Feed-forward, d=512, 12 capas | 37,9 M | 88,90% (n=2) | – |
| Feed-forward, d=128, 32 capas | 6,34 M | 94,50% (n=2) | +5,60 |
| + compartición de pesos, d=128, 1 capa × 32 | 212k | 99,70% (n=2) | +5,20 |

Extrapolación de la recurrencia (entrenado a R = 32, sin reentrenar):

| R | 1 | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|---|
| Tablero | 0,10% | 48,40% | 82,00% | 92,40% | 98,30% | 99,40% | 99,10% / 39,70% |

Experimentos de revisión (diciembre de 2026):

| Pregunta | Resultado |
|---|---|
| NCM entrenado con nuestros datos, 50.000 actualizaciones de generador | 3,9% en nuestro test, frente a nuestro 99,70%, con 4,5× nuestro cómputo de entrenamiento |
| NCM publicado con sus propios recuentos de pistas (40 / 35 / 30) | 99,1 / 96,1 / 86,6%; el nuestro 100,0 / 99,9 / 99,9% |
| Nuestro modelo zero-shot en el benchmark RRN (18.000 puzzles, 17–34 pistas) | 99,91% a 61 pasos, 99,69% a un paso; reentrenado en RRN, 99,88%. Recurrent Transformer reporta 99,5% entrenado en RRN |
| Segunda semilla del brazo con inyección activada | La inyección vale −0,95 en el punto de operación (era +0,05 con n=1); la retractación se mantiene |
| Segunda semilla del brazo feed-forward de 32 capas | 94,50% de nuevo (n=2) |
| Nuestro modelo zero-shot en Sudoku-Extreme (10.000 puzzles muestreados) | 40,25%; los modelos entrenados en ese dominio reportan del 87,4% (TRM) al 99,90% (Drozdova et al., 2026). No se entrenó en él |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 212.000 parámetros, el modelo es muy pequeño y cabría en cualquier GPU consumer, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible. No se especifican GPU de referencia.
- Cabe en GPU consumer: sí, por tamaño de parámetros (212k), aunque no se documentan pruebas ni requisitos concretos.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores; el repositorio de código está en GitHub (`GIND123/MSML612`) y los pesos en el directorio `revision/` de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / dominio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (recurrent diffusion, método completo) | 212k | Sudoku, 20–30 pistas en entrenamiento | 99,70% en test propio; 99,91% zero-shot en RRN | Apache 2.0 | Pesos y código públicos |
| Recurrent Transformer (referencia citada en la model card) | 211k | Sudoku, 17–34 pistas | 99,5% entrenado en RRN | No disponible | No disponible |
| NCM (referencia citada en la model card) | No disponible | Sudoku, recuentos de pistas 40 / 35 / 30 | 99,1 / 96,1 / 86,6% con sus pistas; 3,9% entrenado con los datos de este trabajo | No disponible | No disponible |
| TRM (referencia citada en la model card) | No disponible | Sudoku-Extreme | 87,4% entrenado en Sudoku-Extreme | No disponible | No disponible |
| Drozdova et al. (2026) (referencia citada en la model card) | No disponible | Sudoku-Extreme | 99,90% entrenado en Sudoku-Extreme | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos sociales; el modelo opera exclusivamente sobre tableros de Sudoku y no genera lenguaje.
- Riesgo de alucinación: el modelo puede producir tableros que parecen plausibles pero no son soluciones válidas; la métrica de tablero completo exige las 81 celdas correctas y el modelo no garantiza corrección lógica por sí mismo, a diferencia de un solver con búsqueda.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje y no tiene contexto textual ni soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; no obstante, el modelo es un artefacto de investigación sobre Sudoku, no un producto listo para producción.
- Comparación entre distribuciones distintas: el 99,70% se mide en el rango de 20–30 pistas, dentro del rango 17–34 del Recurrent Transformer pero excluyendo los casos más difíciles de 17 pistas; por tanto, la comparación con el 99,5% de este último debe leerse como competitiva, no como superior. El 99,91% en RRN es una medición propia zero-shot frente a la cifra reportada por los autores del benchmark, no una reproducción de su modelo.
- Retractación de la inyección de entrada: no debe considerarse una contribución del método; en un test emparejado vale +0,05 puntos y la ganancia previa de +5,60 medía el tamaño de batch.
- Extrapolación de profundidad: fiable a 2× (R = 64), pero colapsa a 4× (R = 128) en una de las semillas (39,70%).
- Fallo de reproducción reconocido: la reimplementación propia del clasificador recurrente publicado alcanza 31% frente al 99,5% reportado; el autor lo declara un fallo de reproducción propio, no evidencia contra el método original, y no lo usa como comparación.
- Corrección de datos previos: una versión anterior de la model card daba 3,00% para la propagación de restricciones por un bug en el solver (podía colocar un dígito dos veces en una unidad); corregido, el valor es 42,90%.
- Dominio muy restringido: no sirve para generación de texto, código, matemáticas generales, visión, audio ni agentes; cualquier uso fuera del Sudoku requiere reentrenamiento.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin pipeline asignado; es un artefacto de investigación con soporte comunitario no garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/GOVINDFROM/parallel-consistent-masked-diffusion
- Directorio de revisión (pesos, test sets y logs): https://huggingface.co/GOVINDFROM/parallel-consistent-masked-diffusion/tree/main/revision
- README de revisión: https://huggingface.co/GOVINDFROM/parallel-consistent-masked-diffusion/blob/main/revision/README.md
- Código: https://github.com/GIND123/MSML612
