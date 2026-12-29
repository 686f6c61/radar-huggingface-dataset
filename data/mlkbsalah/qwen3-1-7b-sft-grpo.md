# mlkbsalah/qwen3-1.7b-sft-grpo

## Resumen

`mlkbsalah/qwen3-1.7b-sft-grpo` es un ajuste fino conversacional de la familia Qwen3, publicado por el usuario mlkbsalah en Hugging Face. Se trata de la segunda etapa de un pipeline de alineamiento: parte de `mlkbsalah/qwen3-1.7b-sft`, un modelo ya sometido a ajuste supervisado (SFT), y lo somete a un entrenamiento con GRPO (Group Relative Policy Optimization), el metodo de aprendizaje por refuerzo introducido en DeepSeekMath y disponible en la libreria TRL. El modelo tiene 1.720.574.976 parametros (aproximadamente 1,7 mil millones), lo que lo situa en la gama pequena de modelos de lenguaje.

La relevancia de esta ficha es de caracter metodologico e investigador: el repositorio se etiqueta con `training-agents-course`, `hf_jobs` y `trl`, lo que indica que forma parte de un ejercicio formativo sobre entrenamiento de agentes y alineamiento con RL. El modelo se publico el 28 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni "likes" en el Hub. No hay informacion publicada sobre la longitud de contexto, los idiomas soportados ni la licencia, por lo que esos datos se marcan como no disponibles a lo largo de la ficha.

Al estar construido sobre Qwen3, hereda la arquitectura transformer de esa familia, pero el autor no detalla en la model card si el ajuste modifica el contexto nativo o el vocabulario respecto al modelo original. Las cifras de parametros provienen de los metadatos del Hub (1.720.574.976 pesos) y el tamano del repositorio es de 6,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun los tags del repositorio); detalles internos no disponibles |
| Parametros totales | 1.720.574.976 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en safetensors, lo que permite cuantizacion posterior |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card incluye un campo `licence: license` sin valor concreto) |
| Formato de pesos | safetensors (library: transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer de la familia Qwen3, segun los tags `qwen3`, `transformers` y `text-generation` del repositorio. No se dispone de informacion sobre el numero de capas, cabezas de atencion, dimension del embedding ni otras especificaciones de la arquitectura interna. La longitud de contexto nativa y cualquier modificacion hecha por el autor no se especifican en la model card.

El entrenamiento se realizo en dos fases. La primera, ya completada en el checkpoint base `mlkbsalah/qwen3-1.7b-sft`, corresponde a un ajuste supervisado (SFT) sobre el modelo Qwen3-1.7B; no se detallan ni el dataset ni el numero de tokens de esa fase. La segunda fase, que es la que produce este checkpoint, aplica GRPO (Group Relative Policy Optimization), el algoritmo de aprendizaje por refuerzo introducido en el paper DeepSeekMath (arXiv:2402.03300). El entrenamiento se ejecuto con Hugging Face Jobs sobre hardware `a100-large` y con las siguientes versiones de librerias: TRL 1.20.0, Transformers 5.25.1, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3. No se especifican los datos de entrenamiento, la funcion de recompensa ni hiperparametros. La model card menciona que el modelo se ha entrenado con "etiquetas think" de razonamiento (no se reproducen literales), lo que es coherente con el formato de razonamiento de la familia Qwen3. No consta el uso de DPO ni de RLHF con modelos de recompensa externos.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tipo de chat con roles `user`).
- Razonamiento en etiquetas think, segun el formato habitual de Qwen3; no se documenta de forma explicita el comportamiento del modo de razonamiento.
- Ajuste con refuerzo (GRPO) orientado previsiblemente a tareas con recompensa verificable, como matematicas o razonamiento paso a paso, aunque el autor no detalla la tarea concreta.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible (solo aparece la etiqueta `training-agents-course`).
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles (los tags no mencionan modalidad no textual).
- Compatibilidad con text-generation-inference y endpoints, segun los tags `text-generation-inference` y `endpoints_compatible`.

## Casos de uso

- Evaluacion de tecnicas de alineamiento con RL: el modelo sirve para reproducir el pipeline SFT seguido de GRPO con TRL, usando el checkpoint como punto de partida o como referencia de entrenamiento. Es adecuado porque se publica junto con las versiones exactas de las librerias empleadas y el hardware utilizado (A100-large).
- Prototipado de asistentes conversacionales ligeros: con 1,7 mil millones de parametros y pesos safetensors, se puede desplegar mediante `transformers` pipeline o text-generation-inference en una unica GPU consumer para experimentos de chat.
- Investigacion sobre recompensas y sesgos de GRPO: al ser un ajuste de un modelo base conocido (Qwen3-1.7B), permite aislar el efecto del RL frente al modelo SFT y el base original en evaluaciones controladas.
- Generacion de codigo y matematicas en entornos de laboratorio: la familia Qwen3 rinde bien en tareas de razonamiento y codigo, por lo que el modelo puede usarse en pruebas de generacion de codigo asistida, siempre bajo evaluacion humana y sin garantias de produccion.
- Integracion en pipelines de evaluacion automatizada: el repositorio es compatible con endpoints, de modo que se puede servir el modelo y someterlo a baterias de prompts para medir capacidad de razonamiento y coherencia conversacional.
- Proyectos de formacion y docencia: las etiquetas `training-agents-course` y `hf_jobs` sugieren que el modelo forma parte de un curso sobre entrenamiento de agentes, por lo que puede emplearse como ejemplo practico de publicacion de checkpoints y evaluacion de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,5 GB solo para los pesos (1.720.574.976 parametros a 2 bytes), mas el espacio de activaciones y la cache de contexto; en la practica, alrededor de 4 a 6 GB para secuencias moderadas.
- Cuantizacion int8: aproximadamente 1,8 GB de pesos; cuantizacion de 4 bits (GGUF Q4): en torno a 1 GB de pesos.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 es mas que suficiente; tambien cabe en GPUs de 8-12 GB con cuantizacion y en GPUs de datacenter como A100 o H100 para entrenamiento y inferencia de alto throughput. La propia model card indica que el entrenamiento se realizo en `a100-large`.
- Si cabe en GPU consumer: si, con holgura en RTX 4090/3090 y con cuantizacion en tarjetas de 8-12 GB.
- Opciones de despliegue: `transformers` (pipeline `text-generation`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; el uso de vLLM, llama.cpp u Ollama no esta documentado, aunque al publicarse pesos safetensors seria necesario convertir a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mlkbsalah/qwen3-1.7b-sft-grpo | 1.720.574.976 | No disponible | No disponible | Hugging Face, 0 descargas |
| mlkbsalah/qwen3-1.7b-sft (modelo base) | No disponible en metadatos | No disponible | No disponible | Hugging Face |
| Qwen3-1.7B (original de Alibaba) | ~1,7 mil millones | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (familia Qwen) |

La comparativa de rendimiento con alternativas no esta disponible porque no se han publicado resultados de benchmarks para este checkpoint.

## Limitaciones y advertencias

- Licencia no especificada: la model card solo incluye el campo `licence: license` sin un identificador valido, por lo que no se puede asumir uso comercial libre sin consultar al autor y al modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el ajuste GRPO mejore o empeore el rendimiento frente al checkpoint SFT o al Qwen3-1.7B original.
- Riesgo de alucinacion: como todo modelo de 1,7 mil millones de parametros, la tasa de errores factuales es mayor que en modelos de mayor tamano; no hay evaluaciones de fidelidad publicadas.
- Idiomas no documentados: aunque la familia Qwen3 tiene soporte multilingue, el ajuste GRPO podria haber sesgado el comportamiento hacia el idioma de los datos de entrenamiento, que no se especifican.
- Contexto no documentado: no se conoce la ventana de contexto efectiva tras el ajuste, lo que limita su uso en tareas de contexto largo sin validacion previa.
- Sin informacion sobre la funcion de recompensa de GRPO: sin conocer la recompensa, no se pueden predecir sesgos adquiridos durante el RL (por ejemplo, sobre-representacion de formatos o respuestas largas).
- Repositorio sin traccion: 0 descargas y 0 "likes" en el momento de la ficha; se recomienda validar el modelo con evaluaciones propias antes de considerarlo en produccion.
- Modelo de caracter formativo: las etiquetas indican que proviene de un curso de entrenamiento de agentes, lo que sugiere que no esta pensado como version estable para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mlkbsalah/qwen3-1.7b-sft-grpo
- Checkpoint base (SFT): https://huggingface.co/mlkbsalah/qwen3-1.7b-sft
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300 y arXiv:2402.03300
- Repositorio de TRL: https://github.com/huggingface/trl
- Hugging Face Jobs (hardware `a100-large`): https://huggingface.co/docs/hub/jobs (referencia mencionada en la model card)
