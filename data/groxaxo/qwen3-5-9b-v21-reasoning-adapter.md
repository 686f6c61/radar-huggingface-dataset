# groxaxo/Qwen3.5-9B-V21-Reasoning-Adapter

## Resumen

Qwen3.5-9B V21 Reasoning Adapter es un adaptador de razonamiento desarrollado por el usuario groxaxo sobre el modelo base Qwen/Qwen3.5-9B. Se trata de la continuacion del adaptador V20, y su objetivo es mejorar la precision en tareas de razonamiento matematico y de planificacion (scheduling) manteniendo intactas las capacidades del modelo base, incluida su ruta de generacion de codigo. El adaptador es de tipo residual, se aplica mediante hooks personalizados sobre el modelo congelado y anade solo 2.097.152 parametros en precision FP32.

El problema que aborda es la mejora de la fiabilidad en respuestas finales exactas en problemas de razonamiento y matematicas, con un enfasis especial en tareas de planificacion temporal. En su conjunto de evaluacion fresco resolvio 98 de 128 tareas frente a las 94 de V20, con una mejora pareada de +3,1 puntos porcentuales. El adaptador es extremadamente ligero en comparacion con el modelo base de 9.000 millones de parametros, y no requiere reentrenar ni modificar los pesos del modelo original.

La relevancia actual radica en que demuestra una via de bajo coste computacional para especializar un modelo grande en razonamiento verificado por solver, usando una sola RTX 3090 y secuencias de entrenamiento de como maximo 237 tokens. La licencia es Apache 2.0, lo que facilita su uso comercial y su reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual sobre transformer (Qwen3.5-9B) con hooks personalizados; 64 canales de cuello de botella en capas MLP 15, 19, 20 y 29 |
| Parametros totales | 2.097.152 (adaptador); modelo base Qwen3.5-9B no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3.5-9B no se detalla; las secuencias de entrenamiento maximo fueron de 237 tokens) |
| Tipos de cuantizacion | no disponible (adaptador en FP32; modelo base referenciado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (v21_solver_steps.safetensors) |

## Arquitectura y entrenamiento

El adaptador es de tipo residual y se inyecta en las capas MLP 15, 19, 20 y 29 del modelo base Qwen3.5-9B, que permanece congelado en BF16. Cada capa usa 64 canales de cuello de botella y el adaptador completo tiene 2.097.152 parametros en FP32. Se conserva el limite de RMS residual del 8% introducido en V20, junto con el objetivo de KL ancla y la verificacion por solver tanto de los pasos intermedios como de las respuestas finales. La carga se realiza mediante hooks personalizados incluidos en el repositorio.

El entrenamiento consistio en 512 actualizaciones durante dos epocas sobre 192 problemas originales, 256 problemas de scheduling mas dificiles y 64 problemas de transferencia mas dificiles. Se uso una RTX 3090 con PyTorch 2.13.0+cu130 y la secuencia supervisada mas larga fue de 237 tokens. La evaluacion se hizo con un limite de salida de 2.048 tokens. Tras separar V21, la ruta ordinaria reprodujo las 84 respuestas archivadas y la perplejidad, y la ruta de codigo reprodujo los 100 veredictos con 66 aprobados.

## Capacidades

- Razonamiento matematico con verificacion de pasos intermedios y respuesta final exacta.
- Razonamiento de planificacion (scheduling) con enfasis especifico en tareas temporales.
- Transferencia de razonamiento a problemas no vistos (44/48 en tareas frescas de transferencia).
- Generacion de texto general a traves del modelo base Qwen3.5-9B.
- Generacion de codigo preservada: la ruta de codigo reprodujo 100 veredictos con 66 aprobados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a pasos verificados por solver.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de razonamiento con pasos verificados y limite de RMS residual; no se mencionan vision ni audio.

## Casos de uso

- Resolucion de problemas matematicos verificables: el adaptador genera pasos intermedios y respuesta final que pueden validarse con un solver, adecuado para entornos educativos o de evaluacion automatica.
- Planificacion de tareas y scheduling: mejora especifica en tareas de scheduling (26/48 frescas frente a 22/48 de V20), util para asignacion de recursos y calendarios.
- Generacion de codigo en produccion: la ruta de codigo se preserva intacta (66 aprobados de 100 veredictos), por lo que puede integrarse en pipelines donde ya se use Qwen3.5-9B.
- Investigacion en adaptadores ligeros: con solo 2 millones de parametros y entrenamiento en una RTX 3090, sirve como base reproducible para estudiar especializacion de modelos grandes.
- Evaluacion comparativa de razonamiento: los conjuntos de tareas frescas y archivadas permiten medir mejoras pareadas con intervalos bootstrap.
- Despliegue en entornos con recursos limitados: al no modificar los pesos del modelo base, el adaptador puede cargarse y descargarse dinamicamente segun la tarea.
- Reproduccion de experimentos: el repositorio incluye driver de entrenamiento, evaluador de respuesta exacta, manifiestos de datos y sumas SHA256 para verificar la integridad.

## Benchmarks y rendimiento

| Respuestas finales exactas | V20 | V21 |
|---|---:|---:|
| Todas las tareas frescas | 94/128 | 98/128 |
| Razonamiento mas dificil fresco | 67/96 | 70/96 |
| Scheduling fresco | 22/48 | 26/48 |
| Transferencias frescas | 45/48 | 44/48 |
| Matematicas frescas | 27/32 | 28/32 |
| Razonamiento mas dificil archivado | 68/96 | 69/96 |

La mejora pareada fue de +3,1 puntos porcentuales, con un intervalo bootstrap del 95% de −3,1 a +9,4. Ambos modelos alcanzaron el limite de 2.048 tokens en ocho respuestas frescas, todas de scheduling. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador anade solo 2.097.152 parametros en FP32 (unos 8 MB), por lo que el requisito dominante es el del modelo base Qwen3.5-9B en BF16.
- GPU recomendadas: RTX 3090 fue usada para el entrenamiento; para inferencia se requiere una GPU compatible con CUDA y suficiente memoria para el modelo base de 9B.
- Cabe en GPU de consumo: si, el entrenamiento se realizo en una RTX 3090.
- Opciones de despliegue: carga mediante el loader incluido con hooks personalizados y PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el limite de salida de 2.048 tokens se alcanzo en ocho respuestas de scheduling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B V21 Reasoning Adapter | 2.097.152 (adaptador) + 9B base | no disponible | 98/128 tareas frescas | Apache 2.0 | Hugging Face |
| Qwen3.5-9B V20 Reasoning Adapter | 2.097.152 (adaptador) + 9B base | no disponible | 94/128 tareas frescas | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en razonamiento matematico y scheduling; su rendimiento en otras tareas depende del modelo base.
- La mejora pareada tiene un intervalo bootstrap que incluye el cero (−3,1 a +9,4), por lo que la significancia estadistica no esta garantizada.
- En transferencias frescas V21 obtuvo 44/48 frente a 45/48 de V20, lo que indica una ligera perdida en esa categoria.
- Ocho respuestas frescas de scheduling alcanzaron el limite de 2.048 tokens, lo que puede truncar razonamientos largos.
- Las secuencias de entrenamiento fueron muy cortas (maximo 237 tokens), lo que puede limitar la generalizacion a contextos largos.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica.
- La licencia Apache 2.0 permite uso comercial, pero las fixtures de preservacion conservan su atribucion y terminos originales.
- Los resultados de reentrenamiento pueden variar segun kernels de GPU y versiones de librerias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/groxaxo/Qwen3.5-9B-V21-Reasoning-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador V20: https://huggingface.co/groxaxo/Qwen3.5-9B-V20-Reasoning-Adapter
- Pesos safetensors V21: https://huggingface.co/groxaxo/Qwen3.5-9B-V21-Reasoning-Adapter/resolve/main/reasoning_v2/v21/run/solver_steps/v21_solver_steps.safetensors
- Resumen de resultados: reasoning_v2/v21/run/summary.json
- Generaciones por tarea: reasoning_v2/v21/run/v21/fresh_holdout_compact.json
- Recibo de preservacion: reasoning_v2/v21/run/preservation.json
- Configuracion de entrenamiento: reasoning_v2/v21/run/solver_steps/train_config.json
- Recibo de checkpoint: reasoning_v2/v21/run/solver_steps/train_receipt.json
- Loader de inferencia: reasoning_v2/v20/infer_v20.py
- Verificacion de hashes: SHA256SUMS
- Driver del experimento: reasoning_v2/v21/run_v21.py
- Entrenador compartido: reasoning_v2/v20/train.py
- Evaluador de respuesta exacta: reasoning_v2/v20/evaluate_v20.py
- Manifiestos de datos: reasoning_v2/v21/run/data/manifest.json
- Licencia: LICENSE
- Atribucion y terminos de datos: experiments/qwen35-9b-adapter-study/DATA_LICENSE.md
