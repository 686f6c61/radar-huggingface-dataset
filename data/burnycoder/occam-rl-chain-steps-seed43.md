# BurnyCoder/occam-rl-chain-steps-seed43

## Resumen

Occam RL chain steps seed 43 es un adaptador LoRA de aprendizaje por refuerzo entrenado sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el autor BurnyCoder en Hugging Face. Se trata de un experimento de investigacion reproducible orientado a un unico objetivo: evaluar si una senal de recompensa que prima la concision del razonamiento (estilo navaja de Occam) mejora la calidad de las cadenas de pasos en tareas aritmeticas de suma encadenada respecto al entrenamiento guiado solo por correccion.

El adaptador se obtuvo en 64 actualizaciones de RL ejecutadas en 4,8 minutos de entrenamiento, con un pico de memoria GPU libre minimo muestreado de 5615 MiB. Pertenece a una familia de semillas exploratorias ("seed 43") dentro de un estudio mas amplio documentado publicamente en un repositorio de GitHub, con informes de protocolo, comparativas y revisiones independientes. Su relevancia actual es metodologica: sirve como pieza reproducible para investigar recompensas basadas en LLM-as-a-judge, variabilidad de recompensa y sobreajuste a formatos de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible para el adaptador; el modelo base tiene ~0,8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; cuantificable via el modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, libreria peft) |

## Arquitectura y entrenamiento

El elemento publicado es un adaptador LoRA con 192 tensores modificados, aplicado sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parametros. El adaptador se entreno con aprendizaje por refuerzo (pipeline `reinforcement-learning`) durante 64 actualizaciones, en 4,8 minutos de tiempo de entrenamiento, con un minimo muestreado de 5615 MiB de memoria GPU libre. No se detallan hiperparametros de LoRA (rango, alpha), optimizador ni composicion de datos mas alla de la tarea de suma encadenada.

La innovacion tecnica del estudio es la senal de recompensa: un juez LLM otorga credito adicional cuando la respuesta final es correcta y ademas el razonamiento intermedio es conciso. En este adaptador concreto ("step bonus 43"), 245 de 256 respuestas fueron correctas y recibieron el bonus en la misma proporcion, mientras que la recompensa variable se activo en 8 de 64 grupos y el gradiente fue no nulo en 64 de 64 actualizaciones. La precision estricta en problemas de cuatro terminos fue de 255/256, y 248/256 respuestas terminaron con el entero final correcto segun el diagnostico laxo. El ejemplo retenido documentado muestra el formato de salida esperado: pasos aritmeticos en LaTeX y respuesta final en etiquetas `answer`.

## Capacidades

- Generacion de texto y razonamiento aritmetico paso a paso en tareas de suma encadenada de cuatro terminos.
- Produccion de cadenas de pasos formateadas con LaTeX (`$a + b = c$`) y respuesta final delimitada con etiquetas `answer`.
- Seguimiento de instrucciones de formato estricto: 252/256 respuestas incluyeron un envio valido y 248/256 cerraron con el entero final correcto bajo el diagnostico laxo.
- Razonamiento de corta longitud inducido por la recompensa de concision ("navaja de Occam").
- Herencia de las capacidades generales del modelo base Qwen/Qwen3.5-0.8B (no documentadas en esta ficha).
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible / no documentado en la informacion proporcionada.

## Casos de uso

- Investigacion en RL para LLM: usar el adaptador como semilla reproducible ("seed 43") para comparar politicas de recompensa basadas en concision frente a recompensa solo por correccion.
- Validacion de pipelines de LLM-as-a-judge: reproducir las 64 actualizaciones y comprobar la variabilidad de recompensa observada (8/64 grupos) y la sensibilidad del juez a cambios de formato.
- Evaluacion de robustez a formatos de respuesta: analizar por que 4 de 30 pares coincidentes difirieron solo por una linea en blanco y como eso afecta al credito de entrenamiento.
- Prototipado de tutores aritmeticos de bajo coste: el modelo base de 0,8B cabe en GPU de consumo y produce cadenas de suma con formato `answer` listo para parsear.
- Estudio de sobreajuste a formato: examinar la diferencia entre precision estricta (255/256) y diagnostico laxo (248/256) como indicador de calidad de las cadenas intermedias.
- Base para destilacion o ablacion: comparar este adaptador con otras semillas del mismo estudio para medir la contribucion del bonus por paso.
- Benchmark de memoria y tiempo de entrenamiento en entornos limitados: 4,8 minutos y 5615 MiB minimos de GPU libre sirven de referencia de coste para experimentos RL pequenos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Correctas | 245/256 |
| Bonus pagado | 245/256 |
| Recompensa variable | 8/64 grupos |
| Bonus varia | 8/64 grupos |
| Entre correctas (bonus) | 0/64 |
| Gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Precision estricta (cuatro terminos) | 255/256 |
| Envio valido | 252/256 |
| Entero final correcto (diagnostico laxo) | 248/256 |
| Tiempo de entrenamiento | 4,8 minutos |
| Memoria GPU libre minima muestreada | 5615 MiB |

Del estudio se extrae ademas que el margen de Occam frente al entrenamiento solo por correccion pasa de 18,21 a 10,60 puntos porcentuales cuando se aceptan dos formas adicionales exactas de escribir los pasos, en un panel muestreado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa ~0,1 GB y se carga sobre un modelo base de ~0,8B, que en fp16 ocupa del orden de 1,6 GB y en cuantizacion de 4 bits del orden de 0,5-0,8 GB (estimacion, no dato publicado).
- GPU recomendadas: no disponible en la informacion; por tamano, cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4090 24 GB) es sobrada, y tambien GPU integradas o Apple Silicon.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano del modelo base.
- Entrenamiento: el adaptador se entreno con un minimo muestreado de 5615 MiB de memoria GPU libre, lo que indica que cabe en GPU de consumo con 8-12 GB.
- Opciones de despliegue: peft + transformers (carga del adaptador sobre Qwen/Qwen3.5-0.8B); fusible a un modelo completo y exportable a GGUF, vLLM, TGI o Ollama mediante el modelo base, aunque no se documentan recetas concretas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| occam-rl-chain-steps-seed43 | Adaptador LoRA sobre base 0,8B | No disponible | 245/256 en suma encadenada; 255/256 precision estricta | Apache 2.0 | Hugging Face (54 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Otras semillas del mismo estudio Occam RL | Adaptadores LoRA equivalentes | No disponible | No disponible | Apache 2.0 | Repositorio del estudio en GitHub |

No se dispone de datos de modelos comparables de la misma categoria fuera del estudio.

## Limitaciones y advertencias

- Es un adaptador exploratorio de investigacion, no un modelo listo para produccion: 64 actualizaciones en 4,8 minutos y una unica semilla.
- Sesgos conocidos: no documentados, pero el entrenamiento se limita a tareas de suma encadenada de cuatro terminos, con riesgo de sobreajuste a esa distribucion y formato.
- Riesgo de alucinacion: no evaluado; "No samples were judged" en la informacion original, por lo que la calidad de las cadenas intermedias no fue auditada por jueces.
- Sensibilidad al formato: el juez solo parseo correctamente una de las dos versiones en 4 de 30 pares coincidentes que diferian por una linea en blanco, lo que puede alterar el credito de entrenamiento para aritmetica identica.
- Discrepancia entre metricas: 255/256 de precision estricta frente a 248/256 de entero final correcto bajo diagnostico laxo; y en 6 de 8 grupos con exito y fallo estricto coexistian un entero etiquetado erroneo y uno correcto.
- Restricciones de licencia: Apache 2.0 permite uso comercial del adaptador, siempre que se respete la licencia y terminos del modelo base Qwen/Qwen3.5-0.8B, no verificados aqui.
- Idiomas soportados no disponibles; el entrenamiento y los ejemplos estan en ingles.
- Las comprobaciones post hoc (aceptar dos formas adicionales de escribir los pasos) no modifican las puntuaciones registradas pero reducen el margen atribuido a la recompensa de concision.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-steps-seed43
- Protocolo del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/steps_43
- Comprobaciones independientes y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Revision de comprobaciones y limites: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
