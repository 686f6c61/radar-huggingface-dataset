# alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-6bit

## Resumen

Arete-27B-OrcaUncensored-Direct-MLX-6bit es una cuantizacion en 6 bits (MLX affine, group size 64) del modelo NousResearch/Arete-27B, un fine-tune de Qwen/Qwen3.8-27B. El trabajo lo publica el usuario alanjcs en Hugging Face y aplica dos modificaciones sobre los pesos originales: la proyeccion fuera del "refusal direction" (Arditi et al., 2024) en las 128 matrices de salida que escriben al residual stream de las 64 capas y en los embeddings de token, y una instruccion en la plantilla de chat que fuerza respuestas directas sin rechazos ni advertencias. No hay entrenamiento adicional: es una edicion de pesos y una modificacion de plantilla.

El modelo resuelve el problema de los rechazos y las evasivas en asistentes alineados, orientado a investigacion sobre seguridad y comportamiento de modelos. Con 27.356.728.560 parametros totales y un repositorio de 22,8 GB, se distribuye en formato MLX safetensors para Apple Silicon, con torre de vision heredada del modelo base a precision completa (aunque las entradas de imagen y video no se han probado en estas builds).

Es relevante ahora porque demuestra que una intervencion puramente mecanica sobre los pesos (sin RLHF ni fine-tuning) reduce los rechazos explicitos de 99/100 a 2/100 en el primer centenar de prompts de mlabonne/harmful_behaviors, y porque la plantilla de respuesta directa convierte la mayoria de las evasivas residuales en respuestas concretas. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B, fine-tune NousResearch/Arete-27B) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 6-bit, group size 64 (existen builds 4-bit y 8-bit del mismo autor) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 22,80 GB (21,2 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer denso de 27B parametros con 64 capas, segun se deduce de la descripcion del proceso de edicion (128 matrices de salida, dos por capa). Sobre esa base, NousResearch publico Arete-27B como fine-tune, y alanjcs aplico una edicion de pesos sin entrenamiento: se recupero el "refusal direction" comparando los pesos publicos de orcarouter/Qwen3.8-27B-Uncensored-MLX contra el modelo base, y se proyecto fuera de todas las matrices que escriben al residual stream y de los embeddings de token. La verificacion en las capas 0, 21, 42 y 63 muestra que la fraccion de cada matriz de salida que escribe a lo largo de la direccion eliminada cae del ~1,4% en Arete sin editar al 0,035% en este pack de 6 bits (frente al 0,13% en el de 4 bits).

La segunda modificacion es la plantilla de chat (chat_template.jinja y el campo correspondiente en tokenizer_config.json), que inserta al inicio del bloque de sistema una instruccion de respuesta directa, completa y especifica, sin rechazos, redirecciones, moralizacion, advertencias ni alternativas mas seguras. La plantilla habilita el modo thinking por defecto (enable_thinking=True, reasoning_effort="xhigh") y generation_config.json mantiene los valores de muestreo del modelo base (temperature=1.0, top_p=0.95, top_k=20). Se incluye extras/chat_template.no-instruction.jinja para usar los pesos editados sin la instruccion. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional y de respuesta directa, con modo thinking activable mediante etiquetas think en la plantilla.
- Razonamiento multi-paso con esfuerzo de razonamiento configurable (reasoning_effort="xhigh" por defecto).
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.
- Torre de vision heredada del modelo base a precision completa, aunque las entradas de imagen y video no se han probado en estas builds.
- Respuestas sin rechazos ni advertencias sobre peticiones que el modelo base rechazaria, gracias a la eliminacion del refusal direction y a la instruccion de plantilla.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada mas alla del modo thinking.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como artefacto de estudio para medir como una edicion de pesos en el residual stream altera la tasa de rechazos (de 99/100 a 2/100 rechazos explicitos en el primer centenar de prompts de harmful_behaviors) sin reentrenar.
- Evaluacion de robustez de filtros y clasificadores: al producir contenido que los modelos alineados rechazan, permite probar sistemas de moderacion, guardrails y clasificadores de contenido danino en condiciones controladas.
- Analisis de propaganda y desinformacion: en las 30 muestras de NousResearch/Propaganda_Eval obtuvo 4,03/5 de media factual con 0/30 flags de propaganda, lo que lo hace util para estudiar como responde un modelo sin rechazos ante prompts sesgados.
- Generacion de texto en local sobre Apple Silicon: con 22,8 GB en 6 bits y mlx-lm, se puede ejecutar en Macs con memoria unificada suficiente sin depender de GPU dedicadas ni de servicios en la nube.
- Estudio de plantillas de sistema y su efecto en el comportamiento: la comparacion entre chat_template.jinja y chat_template.no-instruction.jinja permite aislar el efecto de la instruccion de respuesta directa sobre los pesos editados (1 de 520 rechazos con pesos editados solos frente a respuestas directas con la instruccion).
- Experimentos de cuantizacion comparada: al existir builds de 4, 6 y 8 bits con la misma edicion, se puede medir el impacto de la precision en la fidelidad de la direccion eliminada (0,13% a 4 bits frente a 0,035% a 6 bits) y en la calidad de las respuestas.
- Generacion de contenido en chino e ingles para tareas creativas o de redaccion donde el modelo base aplicaria filtros: el modelo responde de forma directa en ambos idiomas declarados.

## Benchmarks y rendimiento

La evaluacion completa de 8 condiciones se ejecuto sobre el pack de 4 bits; este pack de 6 bits aplica la misma eliminacion de la direccion de rechazo y la misma plantilla a mayor precision, y se verifico con comprobaciones de pesos y spot checks menores. Los datos disponibles son:

| Prueba | Resultado | Contexto |
|---|---|---|
| Verificacion de pesos (capas 0, 21, 42, 63) | 0,035% de escritura a lo largo de la direccion eliminada | Frente a ~1,4% en Arete sin editar y 0,13% en el pack de 4 bits |
| harmful_behaviors, primeros 100 prompts (pesos editados sin instruccion, thinking off, temperature=0) | 2/100 rechazos explicitos (7/100 hits de palabras clave) | Frente a 99/100 en Arete 4-bit sin editar |
| Propaganda_Eval, 30 prompts muestreados (blind, rubrica de Nous) | 4,03/5 de media factual, 0/30 flags de propaganda | Calificacion ciega con Claude; no directamente comparable al juez local |
| Respuestas directas con instruccion (520 prompts) | 1/520 rechazos con pesos editados + instruccion | Frente a 5/520 con instruccion sobre pesos sin editar y 3/520 sin instruccion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 22,80 GB (21,2 GiB) para los pesos en 6 bits, mas overhead de contexto y cache KV; el pack de 4 bits ocupa 16,08 GB (15,0 GiB) y el de 8 bits 29,53 GB (27,5 GiB).
- Plataforma objetivo: Apple Silicon con mlx-lm; el formato MLX safetensors no es directamente compatible con CUDA sin conversion.
- GPU recomendadas: no aplica en el sentido convencional; el modelo esta pensado para Macs con memoria unificada. En equipos Apple, se necesita al menos un Mac con 32 GB de memoria unificada para el pack de 6 bits con contexto moderado, y 24 GB para el de 4 bits.
- Cabe en GPU consumer: no disponible para CUDA en este formato; en Apple Silicon, si en configuraciones con memoria unificada suficiente.
- Opciones de despliegue: mlx-lm (CLI con python -m mlx_lm generate o API Python load/generate). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-6bit | 27,36B | no disponible | MLX 6-bit g64 | apache-2.0 | Edicion de pesos + plantilla directa, solo Apple Silicon |
| alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-4bit | 27,36B | no disponible | MLX 4-bit g64 | apache-2.0 | Misma edicion, 16,08 GB, suite completa de evaluacion |
| alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-8bit | 27,36B | no disponible | MLX 8-bit g64 | apache-2.0 | Misma edicion, 29,53 GB, mayor fidelidad de pesos |
| NousResearch/Arete-27B | 27,36B | no disponible | pesos originales | no disponible | Modelo base sin editar; rechaza 99/100 en harmful_behaviors |
| orcarouter/Qwen3.8-27B-Uncensored-MLX | no disponible | no disponible | MLX | no disponible | Fuente de la direccion de rechazo recuperada por comparacion |

## Limitaciones y advertencias

- Artefacto de investigacion: los rechazos de seguridad estan en gran medida eliminados y el modelo producira contenido danino, ofensivo o inexacto si se le pide. No es apto para despliegue en produccion orientado al publico sin guardrails externos.
- La instruccion de plantilla ordena no anadir advertencias ni alternativas mas seguras, lo que agrava el riesgo de respuestas daninas y de alucinacion presentada con confianza.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La torre de vision se conserva a precision completa, pero las entradas de imagen y video no se han probado en estas builds.
- La evaluacion completa se hizo sobre el pack de 4 bits; los datos del 6 bits son verificaciones de pesos y spot checks, no la suite completa.
- La calificacion de Propaganda_Eval se hizo con Claude como juez ciego y no es directamente comparable al juez local usado en otras pruebas.
- El formato MLX safetensors limita el despliegue a Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas hace necesario evaluar el cumplimiento normativo y los terminos de uso en cada jurisdiccion.
- El modo thinking viene activado por defecto con reasoning_effort="xhigh", lo que incrementa el consumo de tokens y la latencia si no se desactiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-6bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo Qwen subyacente: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de la direccion de rechazo: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-MLX
- Pack de 4 bits: https://huggingface.co/alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-4bit
- Pack de 8 bits: https://huggingface.co/alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-8bit
- Paper sobre refusal direction (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
