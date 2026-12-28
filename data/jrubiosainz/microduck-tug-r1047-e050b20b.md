# jrubiosainz/microduck-tug-r1047-e050b20b

## Resumen

`jrubiosainz/microduck-tug-r1047-e050b20b` es una política de control para robótica, empaquetada en formato ONNX y publicada bajo la librería `microduck`, cuyo cometido es competir en la prueba de Tug of War de la Microduck Arena (entorno de simulación con MuJoCo). El modelo lo desarrolla el usuario `jrubiosainz` a partir de una fusión (merge) de veinte políticas publicadas por otros autores (`alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit` y el propio autor), sin que se documente arquitectura de red, número de parámetros ni longitud de contexto.

La relevancia de esta publicación es metodológica más que de escala: documenta de forma explícita qué "bout" de cada semilla parte de qué política previa y cuánto añade la búsqueda propia, con una ganancia de entre 0,000197 cm y 0,002754 cm por semilla y una media de 169,721891 cm en cinco semillas. Es un caso ilustrativo de fine-tuning y búsqueda de acciones sobre una política de control pequeña, reproducible en dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y se declara explícitamente que es solo de simulación y no un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de política neuronal exportada a ONNX; arquitectura interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control; opera sobre observaciones por paso, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible (los trabajos fuente declaran licencias heterogéneas; solo `alexhegit` es Apache-2.0; el resto sin licencia declarada) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna de la red (capas, número de parámetros ni función de activación). El modelo se describe como una *policy* en formato ONNX, identificada por el hash de política SHA-256 `e050b20be575bde9d321fd4427c6a5c62e827db2e16aed3c804d02984e6e22ca`. Se integra en la Microduck Arena bajo la etiqueta `microduck-policy`, y el pipeline declarado es `robotics`.

El entrenamiento no sigue un esquema de pré-entrenamiento ni de RLHF/DPO, sino de fusión de políticas y búsqueda local de acciones: cada *rating bout* parte del mejor *bout* publicado para esa semilla y la búsqueda propia modifica únicamente unas pocas acciones del tramo final (las primeras 26 acciones de cada *bout* no se tocan), reejecutando la simulación con el código original de la Arena y conservando el cambio solo si mejora la puntuación. Los *bouts* restantes, incluidos los *cup bouts*, se juegan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, un ajuste de `alinalabaz` sobre `rumezhak/tug-cup7-tug14-search-own`, que a su vez parte de `DenRakEiw/songkran-duck-tug14`. Se reporta reproducibilidad: dos procesos Linux x86_64 separados en el *runner* 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) devolvieron los mismos cinco resultados y la misma traza.

## Capacidades

- Control robótico de tracción (Tug of War) en el entorno de simulación Microduck Arena.
- Generación de secuencias de acciones de política sobre observaciones de la simulación, con la simulación ejecutada mediante MuJoCo 3.10.0.
- Búsqueda y ajuste fino de acciones en el tramo final de un *bout* (búsqueda local sobre pocas acciones por semilla).
- Reproducción determinista verificada entre procesos independientes y con el mismo result set en dos ejecuciones.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas de control en la Microduck Arena: el modelo sirve como entrada competitiva (con la media de 169,721891 cm en cinco semillas) para medir frente a otras políticas publicadas por la comunidad, usando la propia Arena como banco de pruebas.
- Estudio de metodología de fusión de políticas: la model card documenta el origen de cada *bout* y el delta aportado por la búsqueda propia (0,000197 cm en semilla 1, 0,002754 cm en semilla 4), lo que permite analizar el rendimiento marginal de la búsqueda local.
- Validación de reproducibilidad de inferencia: la diferencia entre dos procesos Linux x86_64 con versiones fijadas de numpy, MuJoCo y ONNX Runtime permite usar este repositorio como referencia de ejecución reproducible de una política ONNX.
- Reutilización como *baseline* de una política de control de pequeña dimensión en entornos de simulación, antes de trasladar técnicas de fusión a sistemas más grandes.
- Experimentos de búsqueda de acciones en el tramo final de un episodio, siguiendo el protocolo documentado (primeras 26 acciones fijas y re-evaluación con el código de la Arena).
- Evaluación en los *cup bouts* mediante `microduck-tug-cup8-a66-g66-centre`, para disponer de una política de partida en competiciones de copa.

## Benchmarks y rendimiento

Resultados de los cinco *rating bouts* publicados en la model card:

| Semilla | Puntuación (cm) | Origen del bout | Contribución de la búsqueda propia |
|---|---|---|---|
| 1 | 169.71931 | `alinalabaz/tug-rating-v123` (169.71912 cm) | 0.000197 cm |
| 2 | 169.23400 | `jrubiosainz/tug-r806-21fea38e` (169.23400 cm) | Sin cambios |
| 3 | 170.01973 | `alinalabaz/tug-rating-v159` (170.01973 cm) | Misma puntuación; 26 valores de acción ajustados |
| 4 | 170.31465 | `alinalabaz/tug-rating-v157` (170.31189 cm) | 0.002754 cm |
| 5 | 169.32176 | `alinalabaz/tug-rating-v150` (169.32176 cm) | Sin cambios |
| Media | 169.721891 cm | — | — |

Reproducibilidad: dos procesos Linux x86_64 separados en el *runner* 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) dieron los mismos cinco resultados y la misma traza; existe un `x86-replay-receipt.json` en el repositorio. No se han publicado resultados en benchmarks estándar de NLP o visión (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del modelo no se documenta; el repositorio ocupa 0,0 GB).
- GPU recomendadas: no disponibles; la evidencia de ejecución reportada corresponde a procesos Linux x86_64 con ONNX Runtime 1.24.4.
- Inferencia en GPU de consumo: no se dispone de datos suficientes para confirmarlo.
- Opciones de despliegue: ejecución mediante ONNX Runtime (versión documentada 1.24.4) sobre el entorno de la Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta únicamente la reproducibilidad de resultados entre dos procesos independientes en el *runner* 5 de la Arena.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Resultado / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1047-e050b20b` | Política de control ONNX (Arena) | no disponible | no aplica | Media de 169.721891 cm en 5 *rating bouts* | no disponible | Repositorio HF (0 descargas) |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política de control ONNX (Arena) | no disponible | no aplica | Usada para el resto de *bouts* y *cup bouts*; resultado no disponible | no disponible | Repositorio HF |
| `alinalabaz/microduck-tug-rating-v159` | Política de control ONNX (Arena) | no disponible | no aplica | 170.01973 cm en la semilla 3 | no disponible | Repositorio HF |
| `alinalabaz/microduck-tug-rating-v157` | Política de control ONNX (Arena) | no disponible | no aplica | 170.31189 cm en la semilla 4 | no disponible | Repositorio HF |

No se han encontrado comparativas publicadas ni modelos homólogos de fuera del ecosistema Microduck Arena en la información disponible.

## Limitaciones y advertencias

- Solo simulación: el propio autor indica explícitamente que no es un controlador para un robot real.
- Licencias heterogéneas y potencialmente problemáticas: la model card señala que los demás repositorios fuente no declaran licencia y que no se solicitó permiso previo a los autores; solo el trabajo de `alexhegit` es Apache-2.0 (con su texto de licencia incluido). No hay una licencia clara para el propio modelo.
- Riesgo de deriva en la fusión de más de veinte políticas: aunque se documenta el origen de cada *bout*, el `NOTICE` y las revisiones exactas, la procedencia se mantiene a través de múltiples niveles de merges (algunos documentos previos no detallan sus propias fuentes).
- No hay evaluación de generalización: las puntuaciones se refieren exclusivamente a las cinco semillas reportadas, y la búsqueda solo modifica acciones del tramo final (las primeras 26 acciones permanecen fijas), lo que limita la mejora a los tramos finales.
- La contribución de la búsqueda propia es muy pequeña en varias semillas (0,000197 cm en la semilla 1; sin cambios en las semillas 2 y 5), por lo que la mejora frente a las políticas fuente es marginal.
- No se dispone de información sobre sesgos, alucinación, capacidades lingüísticas, seguridad ni comportamiento fuera de la Arena.
- El repositorio se encuentra sin descargas ni interacciones registradas (0 descargas, 0 likes), lo que reduce la evidencia independiente de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1047-e050b20b
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base para *cup bouts*: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes citadas (selección): https://huggingface.co/alinalabaz/microduck-tug-rating-v123, https://huggingface.co/alinalabaz/microduck-tug-rating-v159, https://huggingface.co/alinalabaz/microduck-tug-rating-v157, https://huggingface.co/alinalabaz/microduck-tug-rating-v150, https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/alexhegit/microduck-tug-rocm
