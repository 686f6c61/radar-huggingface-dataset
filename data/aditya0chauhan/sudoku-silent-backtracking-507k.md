# aditya0chauhan/sudoku-silent-backtracking-507k

## Resumen

El modelo `aditya0chauhan/sudoku-silent-backtracking-507k` es un transformer de bucle (looped transformer) de 507.241 parametros entrenado especificamente para resolver Sudoku mediante razonamiento latente silencioso. Lo desarrolla el investigador independiente aditya0chauhan y se publica bajo licencia MIT. Su particularidad es que no emite tokens de salida: el modelo opera de forma totalmente interna, iterando un unico bloque de 2 capas sobre un estado oculto hasta 256 veces para resolver el tablero.

El problema que aborda es el de la resolucion de Sudoku fuera de distribucion, concretamente tableros que requieren retroceso (backtracking) real, es decir, que un solucionador logico solo puede completar tras tres o mas conjeturas erroneas. En esa categoria, el modelo alcanza un 53,0 ± 3,0 % de resolución exacta a 256 bucles, mientras que un transformer desenrollado de 8 capas con 3,1 veces mas parametros obtiene un 0,0 %. La relevancia actual reside en su enfoque de interpretabilidad mecanistica: el autor decodifica el estado oculto tras cada bucle y observa como el modelo se compromete con digitos erroneos, detecta conflictos de fila, columna o caja, y revierte la decision.

Se trata de un modelo de investigacion en miniatura (tiny model), con 144 dimensiones de modelo, 4 cabezas de atencion y un unico bloque de 2 capas reutilizado en bucle. No esta pensado para produccion general, sino como banco de pruebas para estudiar razonamiento latente, backtracking implicito y mecanismos de correccion en redes recurrentes de pesos compartidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (bloque unico de 2 capas con pesos compartidos, atencion con mascara dura por celda) |
| Parametros totales | 507.241 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 81 celdas del tablero de Sudoku (entrada fija); numero de bucles de inferencia configurable hasta 256 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Ingles (etiqueta de idioma del repositorio; el modelo no genera texto) |
| Licencia | MIT |
| Formato de pesos | safetensors en shards de menos de 640 KB con indice `weights.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo se compone de un unico bloque transformer de 2 capas con dimension d = 144 y 4 cabezas de atencion, ejecutado en bucle segun la recurrencia h_t = Block(h_{t-1} + x0), donde x0 es la incrustacion de las pistas del tablero que se reinyecta en cada iteracion. La atencion utiliza una mascara dura: cada celda solo atiende a si misma y a sus 20 pares de fila, columna y caja. Existe una variante alternativa (`full_attn_relbias`) sin mascara dura que atiende a las 81 celdas con un sesgo aprendido por cabeza para 8 tipos de relacion. Los modelos se entrenaron con entre 4 y 16 bucles como maximo, aunque en inferencia se evaluan hasta 256 bucles, lo que constituye una extrapolacion del regimen de entrenamiento.

El entrenamiento se realizo sobre el dataset `aditya0chauhan/sudoku-zero-leakage-tiers`, disenado sin fugas de informacion entre niveles de dificultad. Se entrenaron multiples semillas y variantes: `looped_inj` (con reinyeccion de pistas), `looped_no_inj` (sin reinyeccion), `unrolled_3x` (8 capas desenrolladas, 1.588.489 parametros) y `unrolled_matched` (6 capas, 516.801 parametros). La innovacion tecnica principal es la lectura bucle a bucle del estado oculto, que permite observar el proceso de backtracking latente: el modelo se compromete con un digito, detecta el conflicto con sus pares y lo revierte. El autor documenta tambien direccion causal mediante steering con controles de direccion, aunque los detalles completos estan en el informe `code/REPORT.md`.

## Capacidades

- Resolucion de tableros de Sudoku mediante razonamiento latente silencioso, sin emision de tokens intermedios.
- Backtracking implicito: el estado oculto revisa digitos comprometidos tras detectar conflictos de fila, columna o caja.
- Generalizacion fuera de distribucion a tableros que requieren tres o mas conjeturas erroneas (tier T3-brutal), con un 53,0 % de resolución exacta a 256 bucles.
- Mejora monotona con el numero de bucles de inferencia en el rango evaluado (de 8 a 256), lo que permite ajustar el coste computacional a la dificultad del tablero.
- Interpretabilidad mecanistica: el estado oculto es decodificable tras cada bucle, lo que facilita el analisis del proceso de razonamiento.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni generacion de texto libre. Su dominio esta acotado al Sudoku.

## Casos de uso

- Investigacion en razonamiento latente: el modelo sirve como banco de pruebas controlado para estudiar como una red recurrente de pesos compartidos desarrolla backtracking implicito sin supervision explicita de ese comportamiento.
- Interpretabilidad mecanistica: la decodificacion bucle a bucle del estado oculto permite analizar el momento exacto en que el modelo comete un error, detecta el conflicto y revierte, util para estudiar circuitos internos en modelos pequenos.
- Estudio de extrapolacion en bucles: comparar el rendimiento a 8, 32, 128 y 256 bucles permite investigar como los transformers en bucle generalizan mas alla del regimen de entrenamiento (entrenado hasta 12-16 bucles, evaluado hasta 256).
- Benchmark de eficiencia parametro-rendimiento: con 507.241 parametros supera a un transformer desenrollado de 1.588.489 parametros en tableros dificiles, lo que lo convierte en referencia para comparar arquitecturas con y sin comparticion de pesos.
- Educacion y divulgacion: el Space interactivo de replay permite visualizar el proceso de backtracking latente paso a paso, adecuado para explicar mecanismos de atencion y recurrencia.
- Prueba de concepto para razonamiento iterativo en dominios restringidos: la recurrencia con reinyeccion de entrada (h_t = Block(h_{t-1} + x0)) puede transferirse a otros problemas de satisfaccion de restricciones con representacion fija.

## Benchmarks y rendimiento

Los resultados se expresan como tasa de resolucion exacta 81/81 en porcentaje, media ± desviacion estandar sobre semillas, con 500 tableros retenidos por nivel. El nivel T3-brutal requiere tres o mas callejones sin salida en un solucionador logico (media 5,25, maximo 40) y constituye el conjunto fuera de distribucion, ya que ningun tablero de entrenamiento supera un callejon sin salida.

| Modelo (parametros) | Bucles | T0 | T1 | T2 | T3-light | T3-brutal |
|---|---|---|---|---|---|---|
| `looped_inj` (507.241) | 8 | 99,5 ± 0,1 | 68,7 ± 1,6 | 34,4 ± 1,9 | 22,3 ± 0,8 | 10,5 ± 0,9 |
| `looped_inj` (507.241) | 32 | 99,9 ± 0,1 | 95,6 ± 1,1 | 79,8 ± 3,5 | 66,3 ± 1,8 | 45,1 ± 1,1 |
| `looped_inj` (507.241) | 128 | 100,0 ± 0,0 | 96,4 ± 1,0 | 81,9 ± 3,5 | 68,9 ± 1,8 | 49,3 ± 1,3 |
| `looped_inj` (507.241) | 256 | 100,0 ± 0,0 | 96,4 ± 1,0 | 82,1 ± 3,4 | 69,5 ± 1,7 | 50,1 ± 1,6 |
| `looped_no_inj` (507.241) | 256 | 99,8 ± 0,3 | 94,2 ± 2,2 | 78,5 ± 4,1 | 66,1 ± 1,9 | 43,4 ± 2,7 |
| `unrolled_matched`, 6 capas (516.801) | una pasada | 69,5 ± 4,4 | 1,4 ± 0,6 | 0,1 ± 0,1 | 0,0 ± 0,0 | 0,0 ± 0,0 |
| `unrolled_3x`, 8 capas (1.588.489) | una pasada | 87,3 ± 1,8 | 5,7 ± 1,3 | 0,2 ± 0,0 | 0,1 ± 0,2 | 0,0 ± 0,0 |

Resultados de la version v2 (sin mascara dura y entrenamiento hasta 16 bucles, dos semillas):

| Modelo @ bucles | T0 | T1 | T2 | T3-light | T3-brutal | Global 2.500 |
|---|---|---|---|---|---|---|
| `looped_inj_L16` @ 256 | 100,0 ± 0,0 | 97,8 ± 0,6 | 86,8 ± 4,2 | 76,5 ± 2,9 | 53,0 ± 3,0 | 82,8 ± 2,1 |
| `full_attn_relbias` @ 32 (pico) | 99,9 ± 0,1 | 98,2 ± 0,2 | 89,8 ± 0,2 | 72,3 ± 0,9 | 46,6 ± 1,2 | 81,4 ± 0,4 |
| `full_attn_relbias` @ 256 | 96,4 ± 3,4 | 73,0 ± 23,4 | 56,8 ± 29,2 | 44,2 ± 22,6 | 26,0 ± 16,4 | 59,3 ± 1 (dato truncado en la model card) |

El checkpoint destacado es `looped_inj_L16` semilla 0, con 56,0 % en T3-brutal y 85,0 % global a 256 bucles. El autor no reclama estado del arte en Sudoku: las Recurrent Relational Networks (2018), HRM y TRM ya resuelven Sudoku con redes recurrentes pequenas. La contribucion es la lectura bucle a bucle, el precursor de conflicto y el steering causal con controles de direccion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos en safetensors (507.241 parametros en precision nativa), mas el estado oculto y las activaciones del bucle, que son despreciables.
- GPU recomendadas: cualquier GPU con soporte MLX (Apple Silicon). El modelo esta publicado con `library_name: mlx`, por lo que el entorno natural de ejecucion es macOS con chip M1 o superior. No se documenta soporte CUDA ni ROCm.
- Cabe en cualquier GPU de consumo e incluso en CPU, dado el tamano en miniatura.
- Opciones de despliegue: MLX (libreria declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no habria pesos GGUF publicados.
- Latencia y throughput: no disponibles. El coste dominante es el numero de bucles (hasta 256 pasadas por un bloque de 2 capas), no el tamano del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | T3-brutal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `looped_inj_L16` (este modelo) | 507.241 | Transformer en bucle con reinyeccion de pistas | 53,0 % @ 256 bucles | MIT | Hugging Face |
| `unrolled_3x` | 1.588.489 | Transformer desenrollado de 8 capas | 0,0 % | MIT | Hugging Face (mismo repo) |
| `full_attn_relbias` | 507.241 | Transformer en bucle con atencion completa y sesgos por relacion | 46,6 % @ 32 bucles (pico); 26,0 % @ 256 | MIT | Hugging Face (mismo repo) |
| Recurrent Relational Networks (2018) | No disponible | Red relacional recurrente | No disponible en la informacion | No disponible | Paper academico |
| HRM / TRM | No disponible | Redes recurrentes para razonamiento | No disponible en la informacion | No disponible | No disponible |

La comparacion directa mas informativa es interna al repositorio: el modelo en bucle con reinyeccion supera ampliamente a su equivalente desenrollado con el triple de parametros en tableros dificiles, y la reinyeccion de pistas aporta una mejora de aproximadamente 7 puntos en T3-brutal frente a `looped_no_inj` a 256 bucles.

## Limitaciones y advertencias

- Dominio extremadamente acotado: el modelo solo resuelve Sudoku de 81 celdas y no genera texto, codigo ni respuestas en lenguaje natural.
- No es estado del arte en Sudoku: el propio autor lo indica y remite a Recurrent Relational Networks, HRM y TRM como trabajos previos con redes recurrentes pequenas.
- Entrenado con un maximo de 12-16 bucles pero evaluado hasta 256: el rendimiento en el regimen de extrapolacion depende de la variante, y `full_attn_relbias` se degrada drasticamente a 256 bucles (del 46,6 % al 26,0 % en T3-brutal, con alta varianza entre semillas).
- El dato global de `full_attn_relbias` @ 256 aparece truncado en la model card (59,3 ± 1), por lo que no puede citarse con precision.
- Riesgo de alucinacion en el sentido de comprometerse con digitos erroneos: es precisamente el fenomeno que el autor estudia, y el modelo no siempre los revierte, de ahi la tasa de exito del 53,0 % en el nivel mas dificil.
- Sesgos conocidos: no documentados. El dataset esta disenado sin fugas de informacion entre niveles, pero no se detallan sesgos de otro tipo.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales documentadas.
- Caveat para produccion: es un artefacto de investigacion con cero descargas y cero likes en el momento de la ficha; no hay garantias de mantenimiento, soporte ni estabilidad de la API.
- Dependencia de MLX: la libreria declarada limita la portabilidad a entornos Apple Silicon; no hay pesos en formatos alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aditya0chauhan/sudoku-silent-backtracking-507k
- Space interactivo de replay: https://huggingface.co/spaces/aditya0chauhan/silent-latent-backtracking
- Dataset: https://huggingface.co/datasets/aditya0chauhan/sudoku-zero-leakage-tiers
- Write-up del experimento: https://research.adityac.tech/exp-05/
- Informe completo con metodos: `code/REPORT.md` (dentro del repositorio)
- Pre-registro: `code/PREREGISTRATION.md` (dentro del repositorio)
