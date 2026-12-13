# hi-todayis-jh/ouro-1.4b-thinking-grpo-math-154711-20261007-2100

## Resumen

Ouro-1.4B-Thinking-GRPO-MATH es un ajuste fino por aprendizaje por refuerzo (GRPO) del modelo ByteDance/Ouro-1.4B-Thinking, un transformer de 1.400 millones de parametros con arquitectura de bucles recurrentes (recurrent depth) disenado para razonamiento. El autor del ajuste es el usuario hi-todayis-jh, que ha publicado los checkpoints de entrenamiento resultantes de un pipeline de RL sobre el dataset MATH-lighteval, usando la libreria verl para el entrenamiento distribuido con FSDP.

El modelo base Ouro-1.4B-Thinking, desarrollado por ByteDance, emplea una arquitectura que repite capas del transformer en varios bucles recurrentes y expone estados por bucle y probabilidades de salida, lo que permite un razonamiento de profundidad adaptativa. Este ajuste concreto aplica GRPO (Group Relative Policy Optimization) sobre problemas matematicos de MATH-lighteval para reforzar la capacidad de resolucion de problemas matematicos del modelo base.

La relevancia de esta publicacion es principalmente metodologica: documenta un experimento reproducible de RL con verl sobre un modelo pequeno de razonamiento, incluyendo hiperparametros completos (4 bucles recurrentes, 256 prompts por rollout, 8 generaciones por prompt, 5 epocas, 145 pasos de rollout). El repositorio contiene checkpoints de entrenamiento (shards FSDP con estado del optimizador), no pesos listos para inferencia, lo que limita su uso directo sin un paso previo de fusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles recurrentes (recurrent depth), base Ouro-1.4B-Thinking |
| Parametros totales | 1.400 millones (1.4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompts limitados a 1024 tokens y completions a 2048 tokens durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards FSDP de verl (checkpoints de entrenamiento); requiere fusion con `verl.model_merger` para inferencia |

## Arquitectura y entrenamiento

El modelo base Ouro-1.4B-Thinking es un transformer de 1.4B parametros con una arquitectura de profundidad recurrente: las capas se ejecutan en varios bucles (4 bucles en este ajuste) y el modelo expone estados nativos por bucle y probabilidades de salida por bucle, lo que permite un mecanismo de parada adaptativa del razonamiento. El ajuste se realiza con entrenamiento de parametros completos (full-parameter) mediante GRPO, un algoritmo de RL sin critico que estima ventajas relativas dentro de un grupo de generaciones por prompt.

Los detalles del entrenamiento son: 256 prompts por batch de rollout, 8 generaciones por prompt, 5 epocas (145 pasos de rollout), semilla 42, prompts limitados a 1024 tokens y completions a 2048 tokens. El dataset es DigitalLearningGmbH/MATH-lighteval, un subconjunto de problemas matematicos de competicion. El pipeline usa verl con backend FSDP y un adaptador local que expone los estados por bucle y las probabilidades de salida del modelo oficial. Se guardan checkpoints cada 30 pasos de rollout y en el paso final, cada uno con shards del modelo, estado del optimizador, estado RNG y estado del dataloader. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de MATH-lighteval.

## Capacidades

- Razonamiento matematico: el ajuste GRPO sobre MATH-lighteval refuerza la resolucion de problemas matematicos de competicion.
- Razonamiento multi-paso con profundidad recurrente: el modelo base expone estados por bucle y probabilidades de salida, lo que permite razonamiento adaptativo con parada temprana.
- Generacion de texto y razonamiento general: heredado del modelo base Ouro-1.4B-Thinking.
- Etiquetas think: el modelo base emplea modo de razonamiento explicito con etiquetas think.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el modelo base es solo texto.

## Casos de uso

- Investigacion en RL para razonamiento: el repositorio documenta un experimento reproducible de GRPO con verl sobre un modelo pequeno, util para estudiar la dinamica de entrenamiento y la estabilidad del RL en modelos de 1.4B.
- Reproduccion de experimentos: los checkpoints intermedios cada 30 pasos permiten analizar la evolucion del modelo durante el entrenamiento y comparar curvas de recompensa.
- Evaluacion de profundidad recurrente: el adaptador que expone estados por bucle y probabilidades de salida permite estudiar como el modelo decide cuando detener el razonamiento en funcion del problema matematico.
- Fine-tuning posterior: los shards FSDP fusionados pueden servir como punto de partida para ajustes adicionales con SFT o DPO sobre dominios especificos.
- Benchmarking de modelos pequenos de matematicas: sirve como referencia para comparar el efecto de GRPO frente a SFT en tareas de MATH-lighteval con modelos de 1.4B.
- Docencia y formacion: el pipeline completo (verl, FSDP, GRPO, W&B) es un ejemplo didactico de entrenamiento RL a escala pequena con recursos limitados.
- Generacion de soluciones matematicas en entornos educativos: tras fusionar los shards, el modelo puede resolver problemas de nivel de competicion, aunque con las limitaciones de un modelo de 1.4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia una ejecucion de W&B con la curva de entrenamiento, sin metricas de evaluacion final (accuracy en MATH, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 1.4B en FP16 se estiman aproximadamente 3 GB de pesos; en cuantizacion de 8 bits unos 1.5 GB y en 4 bits unos 0.8 GB, aunque estas cifras no estan confirmadas para esta arquitectura recurrente.
- GPU recomendadas: no disponible en la informacion proporcionada. Para el entrenamiento con FSDP y 256 prompts por rollout se requiere probablemente una GPU con memoria suficiente para shards y estado del optimizador (A100 o similar).
- Cabe en GPU de consumo: probablemente si tras fusion y cuantizacion, dado el tamano de 1.4B, pero no confirmado.
- Opciones de despliegue: el repositorio solo incluye checkpoints FSDP de verl; para inferencia es necesario fusionar con `python -m verl.model_merger merge --backend fsdp --local_dir global_step_N/actor --target_dir merged`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ouro-1.4B-Thinking-GRPO-MATH (este) | 1.4B | no disponible | Apache 2.0 | Checkpoints FSDP en HF | Ajuste GRPO sobre MATH-lighteval |
| ByteDance/Ouro-1.4B-Thinking | 1.4B | no disponible | Apache 2.0 (segun modelo base) | Pesos en HF | Modelo base sin ajuste RL |
| Qwen2.5-Math-1.5B | 1.5B | 32K (tipico) | Apache 2.0 | Pesos en HF | Especializado en matematicas, sin profundidad recurrente |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 32K (tipico) | MIT | Pesos en HF | Destilado de razonamiento, sin RL propio |

## Limitaciones y advertencias

- Los checkpoints publicados son de entrenamiento (shards FSDP con estado del optimizador y RNG), no pesos listos para inferencia; es obligatorio fusionarlos antes de usar el modelo.
- El adaptador local que expone los estados por bucle y las probabilidades de salida referencia un modelo modificado del autor que no esta incluido en el repositorio upstream; la reproducibilidad completa no esta garantizada.
- El ajuste se limita a MATH-lighteval; el rendimiento en otros dominios (codigo, lenguaje general, matematicas fuera de competicion) no esta evaluado.
- No hay benchmarks publicados; no se puede afirmar que el ajuste mejore al modelo base sin datos de evaluacion.
- Riesgo de alucinacion y de sobreajuste a problemas de competicion: el modelo puede fallar en problemas matematicos de otro estilo o en razonamiento no matematico.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los sesgos del modelo base.
- Idiomas soportados: no disponibles; el entrenamiento se realizo sobre problemas en el dataset MATH-lighteval, predominantemente en ingles.
- Licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base ByteDance/Ouro-1.4B-Thinking conviene verificar los terminos del modelo base.
- Con 0 descargas y 0 likes, el modelo no tiene validacion comunitaria; su calidad no esta contrastada por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/hi-todayis-jh/ouro-1.4b-thinking-grpo-math-154711-20261007-2100
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Dataset: https://huggingface.co/datasets/DigitalLearningGmbH/MATH-lighteval
- Ejecucion W&B: https://wandb.ai/jiahaozhangg-carnegie-mellon-university/ouro-1.4b-grpo-rltt-math/runs/grpo-154711-20261007-2100
- Libreria verl: https://github.com/volcengine/verl
