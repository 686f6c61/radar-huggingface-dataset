# arbora-anon/arbora-qwen3.8-27b-path-scorer-v2

## Resumen

Arbora Qwen3.8-27B path scorer v2 es un componente auxiliar de decodificacion especulativa desarrollado por el autor anonimo `arbora-anon`, publicado como parte de la liberacion de codigo del articulo "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters" (en revision anonima). No es un modelo generativo autonomo, sino un conjunto de tres tensores (`candidate_selector.*`) que forman el selector de caminos del drafter `arbora-qwen3.8-27b-drafter`, entrenado con la funcion de perdida de arbol del selector de caminos del drafter en el paso 4.000.

El modelo deriva del modelo base `z-lab/Qwen3.8-27B-DFlash2`, un modelo de 27.000 millones de parametros orientado a drafting por difusion de bloques. Su funcion es puntuar candidatos dentro del mecanismo de decodificacion especulativa, permitiendo al drafter seleccionar las continuaciones mas probables antes de la verificacion por el modelo objetivo. El repositorio ocupa 0,3 GB, lo que confirma que unicamente contiene los tensores del selector, no los pesos completos del modelo base.

Su relevancia radica en que la decodificacion especulativa con drafters de difusion de bloques es una tecnica activa para reducir la latencia de inferencia en modelos grandes, y este componente representa la variante "Arbora sin expertos" (Arbora w/o experts) del sistema de seleccion de caminos. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Componente auxiliar de decodificacion especulativa (selector de caminos) sobre drafter de difusion de bloques; modelo base Qwen3.8-27B-DFlash2 |
| Parametros totales | No disponible (el repositorio contiene solo tres tensores `candidate_selector.*`, 0,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`qwen3.8-27b-path-scorer.safetensors`) |

## Arquitectura y entrenamiento

El path scorer es un modulo de puntuacion de candidatos integrado en el drafter de decodificacion especulativa. Concretamente, almacena los tres tensores del selector de candidatos (`candidate_selector.*`) que, junto con el drafter `arbora-qwen3.8-27b-drafter`, implementan el mecanismo de seleccion de caminos descrito en el articulo Arbora. El drafter subyacente es un modelo de difusion de bloques (block diffusion drafter) de 27.000 millones de parametros derivado de Qwen3.8-27B-DFlash2, que genera bloques de tokens candidatos que luego se verifican contra el modelo objetivo.

El entrenamiento se realizo con la funcion de perdida de arbol (tree loss) del selector de caminos del drafter, en el paso 4.000, sobre respuestas generadas por el propio modelo objetivo. La liberacion de codigo asociada describe la receta completa y los scripts que construyen los datos de entrenamiento a partir de un fichero de prompts. La integracion en SGLang se realiza mediante el script `arbora/path_scorer/build_scorer_export.py`, que inyecta los tensores en el directorio del drafter y produce una variante con nombre local `qwen3.8-27b-drafter-path-scorer`, correspondiente a la fila "Arbora w/o experts" del sistema.

## Capacidades

- Puntuacion de candidatos en decodificacion especulativa: selecciona que caminos de tokens propone el drafter de difusion de bloques antes de la verificacion.
- Integracion con el drafter `arbora-qwen3.8-27b-drafter` mediante exportacion a layout SGLang.
- Variante "sin expertos" (Arbora w/o experts) del selector de caminos, util como linea base frente a la variante con mezcla de especuladores.
- No es un modelo generativo: no produce texto, codigo, matematicas, vision ni soporte de tool calling por si mismo.
- No dispone de capacidades multilingues propias declaradas.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Aceleracion de inferencia con SGLang: el selector se inyecta en el drafter para reducir la latencia de generacion de un modelo objetivo de 27.000 millones de parametros, al puntuar y filtrar candidatos antes de la verificacion.
- Linea base en experimentos de decodificacion especulativa: la variante "Arbora w/o experts" permite medir la contribucion de la mezcla de especuladores frente al selector de caminos puro en condiciones controladas.
- Reproduccion de resultados del articulo Arbora: combinado con el drafter y los scripts de la liberacion de codigo, permite reproducir la fila correspondiente de la evaluacion del paper.
- Investigacion en drafters de difusion de bloques: sirve para estudiar como afecta la seleccion de caminos a la tasa de aceptacion de tokens especulativos.
- Desarrollo de nuevos selectores: los tres tensores `candidate_selector.*` pueden sustituirse o compararse con selectores alternativos entrenados con la misma receta.
- Experimentos de ajuste de la funcion de perdida de arbol: el checkpoint del paso 4.000 permite analizar la evolucion del entrenamiento del selector a lo largo de los pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el selector aislado; depende del drafter y del modelo objetivo con los que se combine.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base de 27.000 millones de parametros requiere GPU de datacenter (A100, H100) o configuraciones multi-GPU para inferencia en precision completa.
- Cabe en GPU consumer: no disponible; el componente aislado ocupa 0,3 GB, pero el drafter y el modelo objetivo asociados no caben en GPU consumer en precision completa.
- Opciones de despliegue: SGLang, mediante el script `arbora/path_scorer/build_scorer_export.py` que exporta los tensores al layout del drafter.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arbora-qwen3.8-27b-path-scorer-v2 | Selector de caminos para drafter de difusion de bloques | No disponible (0,3 GB en safetensors) | No disponible | Apache 2.0 | Hugging Face, autor anonimo |
| arbora-qwen3.8-27b-drafter | Drafter de decodificacion especulativa | No disponible | No disponible | No disponible | Referenciado en la model card |
| z-lab/Qwen3.8-27B-DFlash2 | Modelo base de 27B para drafting por difusion de bloques | 27.000 millones | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones completas de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el drafter y el modelo objetivo asociados no puede utilizarse para generar texto.
- Entrenado exclusivamente sobre respuestas del modelo objetivo, lo que puede limitar su generalizacion a otros modelos objetivo.
- Publicado bajo revision anonima: no hay autoria verificable ni soporte garantizado.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero las notas de terceros en `NOTICE` deben revisarse.
- No se declaran idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion: no aplica directamente al ser un selector de candidatos, pero los errores de puntuacion pueden reducir la tasa de aceptacion de la decodificacion especulativa.
- El checkpoint corresponde al paso 4.000; no se indica si es el mejor checkpoint ni su curva de convergencia.

## Enlaces

- Hugging Face: https://huggingface.co/arbora-anon/arbora-qwen3.8-27b-path-scorer-v2
- Modelo base: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Codigo del articulo Arbora: https://anonymous.4open.science/r/arbora-7ABE
