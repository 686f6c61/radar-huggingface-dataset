# duythduong/ccopd-ministral3-3b-v3

## Resumen

CC-OPD offline GRPO LoRA for Ministral-3-3B es un adaptador LoRA (r16, alpha 32) desarrollado por el usuario duythduong (equipo Golden Phoenix) sobre el modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16. El adaptador se entrena especificamente para mejorar el cumplimiento de instrucciones con multiples restricciones verificables, un problema conocido como multi-constraint instruction following, y se presenta como la participacion del equipo en la White Circle Halo Competition (pista ft-mistral).

El entrenamiento emplea una variante offline de GRPO implementada en el framework Halo 1.3.0, con un profesor Ministral-3-14B que puntua las respuestas del alumno mediante una version offline de CC-OPD (Zheng et al., EMNLP 2026). El adaptador ajusta las proyecciones de atencion y MLP del modelo de lenguaje y mantiene el resto de los pesos congelados, por lo que el resultado es un adaptador de aproximadamente 0,1 GB que debe combinarse con el modelo base de 3.000 millones de parametros.

La relevancia de esta ficha es doble: por un lado documenta una tecnica concreta de alineamiento (GRPO offline con recompensas compuestas) aplicada a un modelo pequeno; por otro, ofrece cifras verificables de mejora en IFEval y de degradacion controlada en GSM8K y MMLU, lo que permite evaluar el compromiso entre adherencia a restricciones y capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16, alpha 32) sobre transformer decoder-only Ministral-3-3B-Instruct |
| Parametros totales | no disponible (adaptador sobre base de 3.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-3B-Instruct-2512-BF16, un transformer decoder-only de 3.000 millones de parametros. El LoRA tiene rango 16 y alpha 32, y se inserta en las proyecciones de atencion y MLP del modelo de lenguaje; el resto de los pesos permanece congelado. El entrenamiento se realizo con Halo 1.3.0 (script scripts/training/grpo/offline.py, receta projects/cc_opd/cc_opd_offline_grpo_ministral3.yaml) durante 1.400 pasos, con loss_type dapo, ventajas normalizadas por grupo (z-normalized), kl_beta 0.05, learning rate 5e-5 con decaimiento coseno, batch 2 x 8 acumulaciones, 1 epoca y semilla 42. El coste computacional fue de una GPU H200 durante aproximadamente 110 minutos, mas unas 4 horas para construir los datos con el profesor de 14B.

Los datos de entrenamiento proceden de sastpg/HIR-16K: 2.988 prompts, cada uno con entre 5 y 13 restricciones verificables. La recompensa combina tres senales: una puntuacion offline de CC-OPD en la que Ministral-3-14B evalua cada respuesta dejando fuera una restriccion cada vez, comprobaciones programaticas de las restricciones y un termino de log-probabilidad profesor menos alumno. Es un esquema de aprendizaje por refuerzo con recompensas compuestas y verificables, no un RLHF clasico con preferencias humanas.

## Capacidades

- Generacion de texto en ingles con instrucciones de multiples restricciones verificables (formato, longitud, inclusion/exclusion de terminos, estructura).
- Razonamiento y matematicas basicas heredadas del modelo base (GSM8K 88,43 tras el ajuste).
- Conocimiento general y respuesta a preguntas de opcion multiple (MMLU 61,02 tras el ajuste).
- Cumplimiento de instrucciones a nivel de prompt e instruccion (IFEval strict 54,65; instruction-level 65,37).
- Soporte de tool calling: no medido en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el entrenamiento se centra en restricciones verificables, no en planificacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: modo de instrucciones con restricciones compuestas, que es el objetivo principal del ajuste.

## Casos de uso

- Generacion de respuestas con formato estricto: el adaptador mejora la adherencia a restricciones como "incluye exactamente tres vinetas", "no uses la palabra X" o "responde en JSON con estas claves", util para pipelines que validan la salida programaticamente.
- Evaluacion automatizada de asistentes: sirve como modelo de referencia para comparar el cumplimiento de restricciones en sistemas de QA, ya que su mejora en IFEval es medible y reproducible con las semillas 0, 1 y 2.
- Generacion de contenido con plantillas: en tareas donde el prompt impone numero de parrafos, longitud maxima o palabras prohibidas, el ajuste reduce las violaciones respecto al base.
- Prototipado de agentes con restricciones: aunque el tool calling no se ha medido, el modelo puede usarse en flujos donde la salida debe respetar un esquema fijo antes de invocar herramientas.
- Investigacion en RL para alineamiento: el adaptador y su dataset de evaluacion (duythduong/ccopd-ministral3-3b-evals) permiten reproducir el esquema GRPO offline con recompensas compuestas en un modelo pequeno y una sola GPU.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 3B, puede servirse en GPUs de consumo con cuantizacion del base, manteniendo la mejora en cumplimiento de instrucciones.
- Filtrado y validacion de prompts: util para comprobar si una instruccion compleja se ha seguido correctamente en sistemas de moderacion o generacion controlada.

## Benchmarks y rendimiento

Temperatura 0,6, top-p 1,0, hasta 1.024 tokens nuevos, media ± desviacion tipica sobre semillas de evaluacion 0, 1 y 2, una H200.

| Benchmark | Base | Este adaptador |
|---|---|---|
| IFEval prompt-level strict (541) | 51,76 ± 1,16 | 54,65 ± 1,51 |
| IFEval instruction-level | 62,73 | 65,37 |
| GSM8K (1.319) | 89,38 | 88,43 |
| MMLU (subconjunto fijo de 1.003 preguntas) | 61,85 | 61,02 |

Con decodificacion greedy, IFEval strict pasa de 51,20 a 57,67, y de 70,0 a 82,5 en 40 prompts reservados de HIR-16K. Una segunda ejecucion de entrenamiento con el mismo comando y semilla alcanzo la misma media de IFEval strict, 54,65 ± 1,11. IFEval se puntua con una reimplementacion propia en Python puro de los checkers; 18 de las 834 instancias de instruccion no son soportadas y cuentan como aprobadas para ambos modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador sobre un modelo de 3B, la VRAM depende de la cuantizacion del base (tipicamente entre 2 y 8 GB en funcion del formato).
- GPU recomendadas: el entrenamiento se realizo en una H200; para inferencia es suficiente una GPU de consumo con el base cuantizado.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 3B con adaptador LoRA; el base puede cargarse en bf16 o cuantizado.
- Opciones de despliegue: transformers con peft (carga del adaptador sobre el base), y previsiblemente llama.cpp, Ollama o vLLM si se fusiona el adaptador con el base y se convierte a GGUF o se sirve el modelo fusionado; no se documentan recetas especificas en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento consumio aproximadamente 110 minutos en una H200 para 1.400 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval strict | GSM8K | MMLU | Licencia |
|---|---|---|---|---|---|---|
| Ministral-3-3B-Instruct (base) | 3.000 M | no disponible | 51,76 | 89,38 | 61,85 | Apache-2.0 |
| Este adaptador (CC-OPD GRPO LoRA) | 3.000 M + LoRA | no disponible | 54,65 | 88,43 | 61,02 | Apache-2.0 |
| Ministral-3-14B (profesor, referencia) | 14.000 M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y al profesor, ya que la informacion proporcionada no incluye resultados de otros adaptadores o modelos de la misma categoria. No se dispone de datos de contexto, tool calling ni latencia para ninguno de los tres.

## Limitaciones y advertencias

- El entrenamiento es offline y de una sola ronda: las rollouts se muestrearon una vez del modelo base, lo que limita la diversidad de experiencias respecto al entrenamiento online del paper.
- Solo se realizo una epoca de LoRA, muy inferior a la ejecucion online descrita en el articulo de CC-OPD.
- GSM8K y MMLU caen aproximadamente una desviacion tipica de semilla (0,95 y 0,83 puntos respectivamente), por lo que la mejora en instrucciones tiene un coste en capacidades generales.
- Aproximadamente el 11 % de las rollouts superan el limite de 768 tokens de entrenamiento y se truncan, lo que puede afectar a la calidad en respuestas largas.
- El uso de herramientas (tool calling) no se midio, por lo que no hay garantias sobre su comportamiento en flujos con funciones.
- El modelo solo declara soporte de ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion inherente al modelo base de 3B, no evaluado especificamente en la informacion proporcionada.
- La licencia del adaptador sigue la del modelo base (Apache-2.0); los prompts de entrenamiento provienen de sastpg/HIR-16K, tambien Apache-2.0.
- La evaluacion IFEval usa una reimplementacion propia de los checkers, no la oficial, lo que puede introducir diferencias respecto a otras cifras publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duythduong/ccopd-ministral3-3b-v3
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/duythduong/ccopd-ministral3-3b-v3-train
- Dataset de evaluacion: https://huggingface.co/datasets/duythduong/ccopd-ministral3-3b-evals
- Dataset de prompts HIR-16K: https://huggingface.co/datasets/sastpg/HIR-16K
- Framework Halo: https://github.com/whitecircle/halo
- Paper CC-OPD (Zheng et al., EMNLP 2026): no disponible en la informacion proporcionada
