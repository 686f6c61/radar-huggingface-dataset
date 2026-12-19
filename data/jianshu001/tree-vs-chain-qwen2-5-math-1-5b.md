# Jianshu001/tree-vs-chain-qwen2.5-math-1.5b

## Resumen

`Jianshu001/tree-vs-chain-qwen2.5-math-1.5b` es un repositorio experimental publicado por el usuario Jianshu001 que agrupa checkpoints emparejados de Qwen2.5-Math-1.5B-Instruct obtenidos mediante aprendizaje por refuerzo, diferenciandose unicamente en como se generan los rollouts de entrenamiento: de forma arbolada (EPTree, TreeRL) o en cadena (rollouts independientes). El modelo subyacente es un transformer decoder-only de 1.500 millones de parametros desarrollado originalmente por Qwen (Alibaba) y especializado en razonamiento matematico.

El objetivo del repositorio no es ofrecer un modelo de produccion, sino servir como evidencia reproducible para estudiar si el entrenamiento con busqueda en arbol mejora la resolucion de problemas matematicos frente al entrenamiento en cadena. Incluye varios checkpoints por semilla (44, 45 y 46) y paso de actualizacion (de 10 a 50), con evaluaciones en MATH500 y OlympiadBench (473 preguntas). El autor concluye explicitamente que las diferencias observadas no son estadisticamente significativas y que el efecto medio es proximo a cero.

Es relevante ahora porque documenta un fenomeno metodologico interesante en RL para razonamiento: inversiones de ranking entre checkpoints de una misma ejecucion, donde el checkpoint posterior rinde peor con decodificacion greedy pero mejor con votacion arbolada. El repositorio ocupa 27,8 GB y contiene multiples subcarpetas de checkpoints, no un unico modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen2.5-Math-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 27,8 GB (multiples checkpoints) |
| Modelo base | Qwen/Qwen2.5-Math-1.5B-Instruct |
| Pipeline | reinforcement-learning |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen2.5-Math-1.5B-Instruct: un transformer decoder-only de 1.5B parametros con atencion causal estandar y tokenizador de Qwen. El repositorio no introduce cambios arquitectonicos; su interes esta en el procedimiento de entrenamiento por refuerzo.

Los checkpoints se obtienen partiendo de `Qwen/Qwen2.5-Math-1.5B-Instruct` y aplicando RL con dos esquemas de generacion de rollouts: "tree" (EPTree/TreeRL, con exploracion en arbol) y "chain" (rollouts independientes). Se reportan tres semillas (44, 45, 46) y varios pasos de actualizacion. El autor indica que estos dos pares (seed 44 update 40 y seed 45 update 50) fueron seleccionados entre 19 pares semilla/actualizacion tras evaluacion, y que la diferencia media greedy entre checkpoints tree y chain es de -0,12 puntos porcentuales, es decir, practicamente nula. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset de RL ni si hubo DPO u otras tecnicas adicionales.

## Capacidades

- Generacion de texto y razonamiento matematico especializado (heredado de Qwen2.5-Math-1.5B-Instruct).
- Resolucion de problemas de matematicas de competicion (MATH500, OlympiadBench).
- Soporte de decodificacion greedy y votacion por mayoria con arbol (EPTree-30).
- Capacidad de comparar experimentalmente checkpoints tree vs chain bajo el mismo prompt.
- Soporte de carga mediante `transformers` con `subfolder` para seleccionar checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el base Qwen2.5 soporta varios idiomas, pero no se documenta aqui).
- Tool calling, function calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en RL para razonamiento: el repositorio permite reproducir y auditar la comparacion entre entrenamiento arbolado y en cadena sobre un modelo de 1.5B, con codigo y configuracion en el repositorio GitHub asociado.
- Estudio de inversiones de ranking: analizar por que un checkpoint posterior puede empeorar en greedy pero mejorar en votacion arbolada, util para disenar criterios de seleccion de checkpoints en pipelines de RL.
- Evaluacion de metodos de agregacion de respuestas: comparar decodificacion greedy frente a votacion por mayoria (EPTree-30) sobre MATH500 y OlympiadBench usando los checkpoints publicados.
- Benchmarking de tecnicas de busqueda en arbol: usar los checkpoints tree-trained como linea base para nuevos metodos de MCTS o TreeRL en matematicas.
- Docencia y formacion: material reproducible para explicar diferencias entre rollouts en cadena y en arbol en cursos de RL aplicado a LLM.
- Analisis de significancia estadistica: el repositorio incluye pruebas como McNemar para evaluar si las diferencias entre checkpoints son reales, util como caso practico de metodologia experimental.
- Seleccion de checkpoints en produccion: entender el riesgo de elegir un checkpoint solo por su rendimiento greedy cuando el despliegue usara votacion o muestreo.

## Benchmarks y rendimiento

Resultados reportados por el autor en MATH500 (aciertos sobre 500 preguntas, greedy / votacion EPTree-30):

| Par | Tree-trained | Chain-trained | Diferencia |
|---|---|---|---|
| seed 44, update 40 | 352 / 389 | 360 / 379 | -8 / +10 |
| seed 45, update 50 | 351 / 386 | 357 / 377 | -6 / +9 |

Evaluacion en OlympiadBench (473 preguntas, fuera de la seleccion):

| Par | Tree-trained | Chain-trained | Diferencia | Resultado held-out |
|---|---|---|---|---|
| seed 45, update 50 | 179 / 212 | 182 / 206 | -3 / +6 | pasa |
| seed 44, update 40 | 175 / 205 | 180 / 209 | -5 / -4 | falla |

Inversiones de ranking dentro de una misma ejecucion (greedy / voto arbol, posterior menos anterior):

| Ejecucion | Updates | MATH500 | olympiad473 |
|---|---|---|---|
| seed 44, tree-trained | 20 -> 40 | -7 / +11 | -10 / +8 |
| seed 45, tree-trained | 20 -> 50 | -7 / +12 | -3 / +10 |
| seed 45, tree-trained | 30 -> 50 | -3 / +11 | -6 / +14 |
| seed 45, tree-trained | base -> 50 | -5 / +10 | -5 / +13 |
| seed 46, chain-trained | 10 -> 30 | -5 / +8 | -3 / +5 |

El autor senala que ninguna diferencia greedy es estadisticamente significativa y que, de 14 candidatos, 5 pasaron la regla predefinida, cuando por azar se esperarian 2-3; la mayor diferencia individual (seed 44 olympiad greedy -10) tiene McNemar p = 0,04. No se reportan MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3 GB de pesos mas overhead de activaciones y cache KV; en la practica unos 4-6 GB.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 2 GB; en 4 bits: aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para un checkpoint individual; para cargar varios checkpoints simultaneamente o entrenar se recomienda A100/H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 8 GB o mas en cuantizacion; en fp16 con 6 GB o mas.
- Opciones de despliegue: `transformers` (metodo documentado en la model card con `subfolder`), vLLM, TGI, llama.cpp/Ollama tras conversion a GGUF. No se documenta compatibilidad explicita con estas herramientas en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el repositorio completo ocupa 27,8 GB por contener multiples checkpoints; para inferencia solo se descarga la subcarpeta deseada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jianshu001/tree-vs-chain-qwen2.5-math-1.5b | 1.5B | no disponible | RL tree vs chain para matematicas | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-Math-1.5B-Instruct | 1.5B | no disponible | Instruct matematico base | apache-2.0 | Hugging Face (oficial) |
| Qwen/Qwen2.5-Math-7B-Instruct | 7B | no disponible | Instruct matematico de mayor tamano | apache-2.0 | Hugging Face (oficial) |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible | Destilado de razonamiento | MIT (segun el modelo original) | Hugging Face |

La comparativa mas directa es con el modelo base Qwen2.5-Math-1.5B-Instruct, del que parten todos los checkpoints. Frente a el, los checkpoints tree/chain muestran diferencias pequenas y no significativas en MATH500 (alrededor de 350-360 aciertos sobre 500 en greedy). El repositorio no supera al base de forma clara; su valor es metodologico.

## Limitaciones y advertencias

- El propio autor advierte que las diferencias entre tree y chain no son estadisticamente significativas y que el efecto medio greedy es de -0,12 pp.
- Los dos pares destacados se seleccionaron entre 19 tras evaluacion, lo que introduce sesgo de seleccion; solo uno de los dos paso la evaluacion held-out.
- El repositorio contiene checkpoints experimentales de investigacion, no un modelo pulido para produccion.
- Riesgo de alucinacion en problemas matematicos: no se documentan tasas de error ni filtros.
- No se documentan sesgos conocidos ni composicion del dataset de RL.
- No se documenta la longitud de contexto efectiva ni el soporte multilingue en esta ficha.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen2.5-Math-1.5B-Instruct y de los datos de entrenamiento.
- El tamano del repositorio (27,8 GB) puede complicar la descarga si no se usa `subfolder`.
- No hay descargas ni likes registrados; el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jianshu001/tree-vs-chain-qwen2.5-math-1.5b
- Repositorio GitHub con codigo, configuracion y evaluacion: https://github.com/Jianshu-She/MCTS_icml
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
