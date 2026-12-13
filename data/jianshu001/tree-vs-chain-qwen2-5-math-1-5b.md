# Jianshu001/tree-vs-chain-qwen2.5-math-1.5b

## Resumen

El repositorio `Jianshu001/tree-vs-chain-qwen2.5-math-1.5b` contiene checkpoints emparejados de experimentos de aprendizaje por refuerzo (RL) que parten del modelo base `Qwen/Qwen2.5-Math-1.5B-Instruct`. La unica variable que diferencia cada par es el metodo de generacion de rollouts durante el entrenamiento: generacion en arbol (EPTree, TreeRL) frente a generacion en cadena (rollouts independientes). El autor publica los pesos resultantes para permitir la reproducibilidad de los experimentos, no como un modelo listo para produccion.

El interes del artefacto es metodologico: sirve para estudiar si entrenar con rollouts estructurados en arbol produce diferencias medibles frente a entrenar con cadenas independientes cuando se evalua con decodificacion greedy o con voto mayoritario, y si existe un desajuste entre el regimen de entrenamiento (arbol) y el de despliegue (greedy plano). Los resultados publicados en la model card son mixtos y el propio autor los describe como candidatos a ilustrar ese desajuste, no como evidencia confirmada.

Se trata de un modelo denso de 1.500 millones de parametros derivado de la familia Qwen2.5-Math, con licencia Apache 2.0, publicado en formato safetensors y compatible con la libreria Transformers. El repositorio ocupa 12,4 GB e incluye cuatro subcarpetas de checkpoints (dos pares semilla/actualizacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-Math-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; pesos publicados en safetensors (se puede cuantizar externamente a GGUF/AWQ/GPTQ, no verificado por el autor) |
| Idiomas soportados | No disponible; el modelo base esta orientado a matematicas y probablemente multilingue, pero no se documenta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Math-1.5B-Instruct: un transformer decoder-only denso de 1.500 millones de parametros especializado en razonamiento matematico. Sobre ese checkpoint se aplican dos variantes de RL que solo difieren en la generacion de rollouts: EPTree/TreeRL, que expande un arbol de razonamiento y recompensa nodos intermedios, y la variante en cadena, con rollouts independientes convencionales. El resto de hiperparametros, codigo y ajustes de evaluacion son identicos entre pares, segun declara el autor.

Se publican dos pares seleccionados de un total de 19 pares semilla/actualizacion: `seed44/tree_step40` frente a `seed44/chain_step40`, y `seed45/tree_step50` frente a `seed45/chain_step50`. La seleccion de estos dos pares se hizo tras evaluar los 19, y el autor advierte que la diferencia media en greedy sobre el conjunto completo es de -0,12 puntos porcentuales, por lo que los pares elegidos no son representativos. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset de RL ni detalles de RLHF/DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, heredados del modelo base Qwen2.5-Math-1.5B-Instruct.
- Resolucion de problemas de matematicas competitivas (el conjunto de evaluacion usado es MATH500).
- Generacion de cadenas de razonamiento largas, con soporte para voto mayoritario sobre multiples muestras.
- Soporte de decodificacion greedy y de muestreo multiple (necesario para el voto mayoritario EPTree-30).
- Capacidad de servir como checkpoint de investigacion para comparar regimenes de entrenamiento (arbol frente a cadena).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada (el modelo base es de texto y matematicas).
- Capacidades multilingues: no documentadas; el modelo base Qwen2.5 tiene cobertura multilingue, pero no se detalla para estos checkpoints.

## Casos de uso

- Investigacion en RL para razonamiento: comparar directamente dos checkpoints entrenados con el mismo presupuesto y distinto regimen de rollouts para aislar el efecto del arbol frente a la cadena en el rendimiento final.
- Reproduccion de experimentos academicos: el par `seed44/tree_step40` y `seed44/chain_step40` permite replicar la tabla de MATH500 publicada sin reentrenar, usando el codigo del repositorio del autor.
- Estudio del desajuste entrenamiento/despliegue: evaluar si un modelo entrenado con rollouts en arbol pierde rendimiento cuando se despliega con decodificacion greedy plana, que es el escenario habitual en produccion.
- Analisis de sensibilidad a la semilla: los pares en semillas 44 y 45 permiten medir la varianza entre semillas frente a la varianza entre metodos.
- Generacion de cadenas de razonamiento matematico para conjuntos de datos sinteticos: usar el modelo con muestreo multiple y voto mayoritario para producir soluciones verificables a problemas de MATH.
- Docencia y divulgacion: ilustrar como pequenas decisiones de diseno en la generacion de rollouts (arbol frente a cadena) afectan de forma marginal al rendimiento final, con numeros concretos sobre 500 preguntas.
- Baseline para metodos de busqueda en inferencia: comparar el checkpoint entrenado en arbol con tecnicas de busqueda en tiempo de inferencia (EPTree-30) sobre el mismo modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 preguntas de MATH500 (aciertos sobre 500; formato greedy / voto mayoritario EPTree-30):

| Par | Entrenado en arbol | Entrenado en cadena | Diferencia |
|---|---|---|---|
| Semilla 44, actualizacion 40 | 352 / 389 | 360 / 379 | -8 / +10 |
| Semilla 45, actualizacion 50 | 351 / 386 | 357 / 377 | -6 / +9 |

El autor indica que, sobre los 19 pares evaluados, la diferencia media en greedy es de -0,12 puntos porcentuales. No se han publicado otros benchmarks (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 3 GB solo para pesos, mas memoria para el contexto y el cache KV; con contexto largo puede superar los 6-8 GB.
- Cuantizacion a 8 bits: aproximadamente 1,5-2 GB de pesos; a 4 bits: en torno a 1 GB, aunque la cuantizacion no esta documentada por el autor y debe validarse.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4080, 4090) es suficiente para inferencia en fp16 con contexto moderado; para evaluacion por lotes o contexto largo, A100 o H100 aportan mayor throughput.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: Transformers (soporte nativo via `subfolder`), vLLM y TGI para serving; llama.cpp/Ollama requeririan conversion a GGUF no incluida en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tree-vs-chain-qwen2.5-math-1.5b (este) | 1,5B | no disponible | RL con rollouts en arbol frente a cadena sobre Qwen2.5-Math | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | no disponible en esta ficha | Modelo base matematico con instrucciones | Apache 2.0 | Hugging Face, ampliamente usado |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | Destilacion de razonamiento de R1 sobre Qwen2.5 | MIT | Hugging Face, muy popular |
| Qwen2.5-Math-7B-Instruct | 7B | no disponible en esta ficha | Version mayor del mismo modelo base | Apache 2.0 | Hugging Face |

La comparativa de rendimiento directo no es posible porque solo se publican resultados de MATH500 para este artefacto y no se aportan cifras de los modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- El autor advierte explicitamente que los dos pares publicados fueron seleccionados entre 19 y que la diferencia media en greedy es de -0,12 puntos porcentuales; no deben interpretarse como evidencia de superioridad de un metodo sobre otro.
- La evaluacion sobre preguntas no usadas para la seleccion de pares estaba en curso en el momento de publicar la model card.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa conocida.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma para estos checkpoints concretos; hereda los del modelo base Qwen2.5-Math-1.5B-Instruct.
- El modelo esta especializado en matematicas; su uso como asistente general no esta validado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El tamano del repositorio (12,4 GB) incluye cuatro checkpoints completos; descargar solo una subcarpeta requiere usar el parametro `subfolder` de Transformers.
- No se han publicado resultados de benchmarks fuera de MATH500 en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jianshu001/tree-vs-chain-qwen2.5-math-1.5b
- Codigo, ajustes de entrenamiento y evaluacion: https://github.com/Jianshu-She/MCTS_icml
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
