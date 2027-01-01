# BurnyCoder/occam-rl-chain-occam-seed29

## Resumen

Chain Sum · Occam 29 es un adaptador LoRA de reinforcement learning desarrollado por BurnyCoder sobre el modelo base Qwen/Qwen3.5-0.8B. Forma parte de un estudio exploratorio ("Occam's Razor reinforcement learning") que investiga el uso de un juez LLM para premiar cadenas de razonamiento correctas y concisas en tareas aritmeticas de suma encadenada.

El adaptador se entrena con PEFT y se distribuye en formato safetensors (0,1 GB de repositorio), lo que permite cargarlo sobre el modelo base de 0,8 mil millones de parametros sin duplicar el peso completo. Su interes radica en la metodologia: documenta de forma exhaustiva el protocolo de entrenamiento (64 actualizaciones, 47,1 minutos, 192 tensores modificados) y las limitaciones del juez, incluyendo tasas de fallo y discrepancias en la asignacion de bonus.

Es una pieza de investigacion reproducible mas que un modelo listo para produccion: su utilidad principal es como referencia metodologica para estudiar recompensas basadas en LLM-as-a-judge en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre Qwen/Qwen3.5-0.8B con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA); modelo base 0,8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B, un transformer de 0,8B de parametros, mediante LoRA gestionado con la libreria PEFT. El entrenamiento es de reinforcement learning con un juez LLM que evalua las respuestas a problemas de suma encadenada ("chain sum"). El proceso de optimizacion completo consta de 64 actualizaciones en 47,1 minutos de entrenamiento, con un minimo de 4122 MiB de memoria GPU libre muestreada, lo que indica un requisito de VRAM modesto. Se modificaron 192 tensores del adaptador.

Los datos de entrenamiento proceden de un conjunto de 256 respuestas por ciclo. Segun la model card: 244/256 respuestas resultaron correctas; 216/256 recibieron bonus; la recompensa vario en 8/64 grupos y el bonus en 6/64 grupos; el gradiente fue positivo en 64/64 actualizaciones. Se registran 8/68 llamadas al juez invalidas, que afectan a 27/243 muestras candidatas elegibles tras reutilizar juicios identicos dentro de una misma pregunta. Ademas, 5 de 6 grupos con exito y fallo estricto incluian un entero etiquetado erroneo junto a uno correcto. La precision estricta en problemas de cuatro terminos fue 201/256.

El esquema de recompensa combina correccion con una bonificacion por la cadena de razonamiento mas corta o limpia ("navaja de Occam"), evaluada por el juez. El propio autor documenta que el juez "no cualifico" (did not qualify) y que su salida se parseo correctamente en solo una de cuatro variantes de pares identicos que diferian por una linea en blanco, por lo que la senal de recompensa puede fluctuar ante variaciones superficiales del formato.

## Capacidades

- Generacion de texto con cadenas de razonamiento aritmetico paso a paso (sumas encadenadas de cuatro terminos en el ejemplo publicado).
- Resolucion de operaciones aritmeticas secuenciales con formateo en LaTeX y etiqueta de respuesta final.
- Razonamiento multi-paso con estructura explicita de cadena antes del resultado.
- Uso de etiquetas de formato para delimitar la respuesta final (etiquetas answer).
- Capacidades heredadas del modelo base Qwen/Qwen3.5-0.8B: no disponibles en la informacion proporcionada.
- Tool calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada para este adaptador.

## Casos de uso

- Investigacion sobre recompensas basadas en LLM-as-a-judge: el adaptador sirve como referencia reproducible para disenar y depurar funciones de recompensa que premien cadenas de razonamiento concisas.
- Evaluacion de sesgos de juez en RL: permite analizar empiricamente como las variaciones de formato (por ejemplo, una linea en blanco) alteran la recompensa asignada.
- Prototipado de modelos de razonamiento aritmetico en entornos con poca VRAM: al ser un adaptador sobre Qwen3.5-0.8B, se puede cargar y ejecutar en GPUs de consumo con una huella reducida (minimo observado 4122 MiB durante entrenamiento).
- Estudio de la relacion entre correccion y bonificacion: los datos publicados (244/256 correctas, 216/256 con bonus) permiten analizar la discriminacion de la senal de recompensa.
- Reproduccion de experimentos academicos: el autor enlaza protocolo, comparaciones y registros que permiten replicar el entrenamiento y auditar los resultados.
- Generacion de cadenas de pasos para tareas de suma encadenada en demos y prototipos docentes, con salida formateada en LaTeX y respuesta final etiquetada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas internas del estudio de entrenamiento:

| Metrica | Valor |
|---|---|
| Respuestas correctas | 244/256 |
| Bonus pagado | 216/256 |
| Recompensa variable | 8/64 grupos |
| Bonus variable | 6/64 grupos |
| Mayor gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Precision estricta en cuatro terminos | 201/256 |
| Llamadas al juez invalidas | 8/68 |
| Respuestas con envio valido | 255/256 |
| Respuestas con ultimo entero correcto (diagnostico laxo) | 245/256 |

## Requisitos de hardware

- Memoria GPU minima observada durante el entrenamiento: 4122 MiB libres, lo que sugiere una huella del adaptador muy reducida.
- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base de 0,8B y de su cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo base cabe en GPUs de consumo con suficientes GB, pero no se especifican modelos concretos.
- Opciones de despliegue: no disponibles en la informacion proporcionada; el formato PEFT/safetensors sugiere carga con la libreria transformers y PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables del mismo tamano o tarea, ni datos de benchmarks externos para contrastar.

## Limitaciones y advertencias

- El propio autor indica que el juez de entrenamiento "no cualifico" (did not qualify), lo que afecta a la fiabilidad de la senal de recompensa.
- El parseo de salida del juez solo fue correcto en 1 de 4 pares identicos que diferian por una linea en blanco, por lo que la recompensa puede cambiar ante variaciones superficiales de formato.
- Se registraron 8/68 llamadas al juez invalidas, que afectan a 27/243 muestras candidatas elegibles.
- En 5 de 6 grupos con exito y fallo estricto aparecia un entero etiquetado erroneo junto a uno correcto, lo que indica ruido en la senal de etiquetado.
- La elegibilidad para el bonus diferia entre respuestas correctas en 2/64 grupos, y entre respuestas elegibles los scores pagados diferian en 0/64 grupos.
- En 4/30 pares emparejados el juez solo parseo una version, pudiendo cambiar el credito de entrenamiento para aritmetica identica.
- El autor senala que aceptar dos formas adicionales exactas de escribir los pasos reduce la ventaja de Occam sobre el entrenamiento solo por correccion de 18,21 a 10,60 puntos porcentuales.
- Licencia Apache 2.0: permite uso comercial, pero al ser un adaptador experimental de investigacion no hay garantia de rendimiento en produccion.
- Capacidades multilingues y de contexto no estan documentadas en la informacion proporcionada.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- [Hugging Face](https://huggingface.co/BurnyCoder/occam-rl-chain-occam-seed29)
- [Protocolo](https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md)
- [Comparaciones](https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md)
- [Registros del adaptador](https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/occam_29)
- [Revision extensa 2026-12-27](https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md)
- [Revision extensa 2026-12-29](https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md)
- [Modelo base: Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
