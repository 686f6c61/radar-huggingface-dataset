# mhseo2/Qwen3-8B-Base-OT3Math-SFT-step500

## Resumen

Qwen3-8B-Base-OT3Math-SFT-step500 es un checkpoint intermedio de ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3-8B-Base, desarrollado por el usuario mhseo2. El ajuste se ha realizado sobre el conjunto de datos knowledge-distillation/openthoughts3_math, compuesto por 103.760 conversaciones de dos turnos orientadas a matematicas y razonamiento. El checkpoint corresponde al paso 500 de un plan de 2000 pasos, lo que equivale aproximadamente a 1,23 epocas sobre el dataset.

El modelo mantiene la arquitectura y el tamano del Qwen3-8B-Base original (8.190.735.360 parametros) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en que ilustra un caso de ajuste fino especializado en razonamiento matematico con trazas de pensamiento, entrenado con una plantilla ChatML plana que preserva las etiquetas think como texto ordinario en lugar de eliminarlas. El autor advierte explicitamente de que el checkpoint no ha sido evaluado todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B-Base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base y conserva su arquitectura transformer de 8,19 mil millones de parametros. El ajuste fino supervisado se realizo con el framework verl, en precision bf16 y con FSDP sobre 3 GPU. Se entrenaron 500 pasos de los 2000 planificados, con batch global de 255, optimizador AdamW, tasa de aprendizaje 5e-6 con schedule coseno, 3 % de warmup, weight decay 0,01 y grad clip 1,0. La longitud de secuencia fue de 32768 tokens, suficiente para no truncar las muestras del dataset (longitud media de 13,8k tokens, percentil 99 y maximo de 16,8k).

Cada mensaje del asistente en los datos de entrenamiento contiene una traza de razonamiento delimitada por etiquetas think y terminada en una expresion dentro de \boxed{}. El modelo se entrena para reproducir ese formato. Un detalle tecnico destacable es que se emplea una plantilla ChatML plana sin logica de pensamiento: la plantilla estandar de Qwen3 elimina el bloque de razonamiento de todos los turnos del asistente salvo el ultimo, lo que habria borrado los objetivos de entrenamiento; la plantilla plana pasa el contenido del asistente tal cual, de modo que el bloque think se aprende como texto ordinario. No se necesita ni se acepta el flag enable_thinking. El token de fin de turno es `<|im_end|>` (151645), configurado tanto en config.json como en generation_config.json; el autor advierte de que el generation_config.json original de Qwen3-8B-Base lista el eos 151643 (`<|endoftext|>`), valor con el que el checkpoint nunca terminaria bajo vLLM.

## Capacidades

- Generacion de texto orientada a matematicas y razonamiento paso a paso mediante trazas de pensamiento.
- Produccion de respuestas con formato de razonamiento estructurado (etiquetas think) y resultado final en \boxed{}.
- Razonamiento multi-turno en conversaciones de dos turnos, segun el formato del dataset de entrenamiento.
- Generacion de trazas largas: el autor recomienda max_new_tokens en torno a 16384.
- Soporte de plantilla de chat ChatML con add_generation_prompt.
- Compatibilidad con text-generation-inference y endpoints compatibles (segun tags del Hub).
- Tool calling, function calling, agentes, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo genera una traza de razonamiento completa y entrega el resultado en \boxed{}, lo que facilita la extraccion automatica de la respuesta final en pipelines de evaluacion.
- Generacion de datos sinteticos de razonamiento: al reproducir el formato de las trazas del dataset OpenThoughts3 Math, puede usarse para ampliar corpus de entrenamiento con soluciones paso a paso.
- Prototipado de asistentes de estudio de matematicas: la ventana de 32768 tokens permite mantener contexto de problemas largos y conversaciones de dos turnos con enunciados extensos.
- Investigacion sobre SFT y formatos de pensamiento: el checkpoint documenta el efecto de una plantilla ChatML plana frente a la plantilla con logica de pensamiento de Qwen3, util para estudiar como se aprende el formato de razonamiento.
- Evaluacion comparativa de checkpoints intermedios: al ser el paso 500 de 2000, sirve para analizar la evolucion del rendimiento durante el ajuste fino y decidir si continuar el entrenamiento.
- Despliegue experimental con transformers o vLLM: el autor documenta el ajuste necesario de eos (151645) para que la generacion termine correctamente bajo vLLM, lo que lo hace util como referencia de configuracion en produccion.
- Integracion en entornos de text-generation-inference: los tags del Hub indican compatibilidad con endpoints, adecuado para pruebas de servicio de generacion con respuestas largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint no ha sido evaluado todavia.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB de pesos (tamano del repo), mas memoria para el contexto; con 32768 tokens de contexto y trazas de hasta 16384 tokens generados, se recomienda margen adicional.
- GPU recomendadas: A100 o H100 para inferencia en bf16 con contexto completo; el entrenamiento se realizo con FSDP sobre 3 GPU.
- GPU de consumo: no se dispone de datos de cuantizacion en la informacion proporcionada; en bf16 los pesos superan la VRAM de la mayoria de GPU de consumo.
- Opciones de despliegue: transformers (ejemplo oficial con AutoModelForCausalLM y torch_dtype bfloat16), vLLM (con eos corregido a 151645), text-generation-inference segun tags del Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3-8B-Base-OT3Math-SFT-step500 | 8,19B | 32768 | SFT matematicas, checkpoint paso 500/2000 | Apache 2.0 | Sin evaluar |
| Qwen/Qwen3-8B-Base | 8,19B | no disponible | Modelo base sin ajuste | Apache 2.0 | Publicado |
| Qwen3-8B (Instruct) | 8,19B | no disponible | Modelo instruido con plantilla de pensamiento | Apache 2.0 | Publicado |

Los datos de rendimiento comparativo no estan disponibles porque el checkpoint no ha sido evaluado.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 500 de 2000) y sin evaluar: su calidad no esta verificada.
- Entrenado con una plantilla ChatML plana sin logica de pensamiento; no acepta ni necesita el flag enable_thinking, lo que puede provocar incompatibilidades con flujos que esperan la plantilla estandar de Qwen3.
- El generation_config.json original del modelo base lista eos 151643, con el que el checkpoint nunca terminaria bajo vLLM; es necesario usar 151645.
- Las respuestas son trazas de razonamiento largas; con max_new_tokens insuficiente la generacion puede truncarse antes del resultado final.
- Especializado en matematicas y razonamiento segun el dataset de entrenamiento; el rendimiento en otras tareas no esta documentado.
- Idiomas soportados no disponibles; el dataset de entrenamiento es en ingles segun la informacion del Hub.
- Riesgo de alucinacion en pasos de razonamiento no evaluado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset pueden tener sus propias condiciones que conviene revisar.
- El ejemplo de uso de la model card referencia un nombre de repositorio distinto (seomh/Qwen3-8B-Base-OpenThoughts3Math-SFT-step500-lr5e-6); debe sustituirse por el ID real del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/mhseo2/Qwen3-8B-Base-OT3Math-SFT-step500
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset: https://huggingface.co/datasets/knowledge-distillation/openthoughts3_math
- Framework de entrenamiento: https://github.com/volcengine/verl
