# litert-community/MNN-Pocket-0.3B-Dec-LiteRT

## Resumen

MNN-Pocket-0.3B-Dec-LiteRT es la conversion a LiteRT del modelo taobao-mnn/MNN-Pocket-0.3B-Dec, un modelo de decision de 0,3B parametros construido sobre taobao-mnn/MNN-Pocket-0.3B. No es un modelo de chat ni genera texto: recibe un `state` (contexto) y un conjunto de `questions` tipadas (`choice`, `noul`, `score`) y devuelve en una sola pasada forward la probabilidad de cada opcion candidata. La tarea declarada es clasificacion de texto.

La relevancia de esta version radica en su orientacion a inferencia en dispositivo (on-device): los pesos se distribuyen como grafos TFLite (LiteRT 2.3.0) con pesos lineales en float16, el adaptador LoRA plegado en los pesos, y variantes compiladas especificamente para las NPU de Qualcomm SM8850 (Galaxy S26) y Google Tensor G6 (Pixel 11 Pro). Segun la model card, la ejecucion en NPU de Galaxy S26 en modo Burst arroja una mediana de 11,3 ms para el ejemplo de referencia.

El repositorio ocupa 14,0 GB e incluye ocho grafos para longitudes de hasta 64, 96, 128, 256, 512, 768, 1.024 y 2.048 tokens, mas un host en Python que construye la peticion, selecciona el grafo mas pequeno que la contiene y lee las respuestas con la cabeza y la temperatura del modelo original. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3, segun tag de la model card), adaptador LoRA plegado en los pesos |
| Parametros totales | 0,3B (segun el identificador del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en esta conversion (grafos de 64 a 2.048); el modelo original soporta 32.768 tokens |
| Tipos de cuantizacion | Pesos lineales en float16; ejecucion en float32 recomendada en GPU; variantes NPU compiladas |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`), con variantes `_npu_SM8850`, `_npu` y `_tensor` |

## Arquitectura y entrenamiento

El modelo se construye sobre taobao-mnn/MNN-Pocket-0.3B y se especializa como modelo de decision: en lugar de generar texto token a token, procesa un estado y una serie de preguntas tipadas (`choice`, `noul`, `score`) y emite probabilidades sobre las opciones candidatas en un unico forward pass. La model card menciona el tag `qwen3`, lo que indica que la arquitectura base es un transformer de la familia Qwen3, con un adaptador LoRA que en esta conversion se ha plegado en los pesos.

La conversion se realizo con litert-torch 0.10.0 para LiteRT 2.3.0. Los pesos de las capas lineales se almacenan en float16. Cada grafo recibe los embeddings de los tokens de la peticion, las tablas rotatorias y la mascara de atencion, y devuelve los hidden states tras la normalizacion final. El host en Python replica el comportamiento de `inference.py` del modelo fuente: construye la peticion, elige el grafo mas pequeno que la contiene y lee las respuestas con la cabeza y temperatura originales. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Clasificacion de texto mediante preguntas tipadas: `choice` (seleccion entre opciones), `noul` y `score` (puntuacion).
- Devuelve la probabilidad de cada opcion candidata en una sola pasada forward, sin generacion autoregresiva.
- No es un modelo de chat: nunca genera texto.
- Soporte de contexto de hasta 2.048 tokens por peticion en esta conversion (32.768 en el modelo original); las peticiones mas largas lanzan `ValueError` y el host no las recorta.
- Ejecucion en CPU, GPU (Metal en macOS, GPU en Android) y NPU (Qualcomm SM8850 y Google Tensor G6).
- Multilingue limitado a ingles y chino.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Enrutado de tickets de soporte: el ejemplo de la model card clasifica una reclamacion de cliente entre los departamentos `returns` y `billing` con probabilidades (0,86379 frente a 0,13621 en CPU), lo que permite asignar automaticamente la cola correcta en un sistema de atencion al cliente.
- Clasificacion de intenciones en asistentes moviles: al ejecutarse en NPU con una mediana de 11,3 ms en Galaxy S26, es adecuado para decidir la accion siguiente en interfaces conversacionales on-device sin enviar datos a la nube.
- Moderacion o etiquetado de contenido en dispositivo: las preguntas de tipo `choice` permiten mapear un texto a categorias predefinidas localmente, preservando la privacidad del usuario.
- Puntuacion de relevancia o calidad: el tipo de pregunta `score` sirve para asignar una puntuacion a candidatos en tareas de ranking ligero (por ejemplo, ordenar respuestas o resultados) en el propio terminal.
- Filtrado previo en pipelines de datos: al procesar hasta 2.048 tokens por peticion y ejecutarse en CPU o GPU, puede usarse para preclasificar grandes volumenes de texto antes de un modelo mayor.
- Decisiones de bajo consumo en Android: las variantes `_npu` y `_tensor` permiten integrar la clasificacion en aplicaciones Android que aprovechan la NPU del dispositivo, con pesos en float16 y grafo seleccionado segun la longitud de la peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si aporta datos de fidelidad frente al modelo fuente y de latencia:

| Metrica | Valor |
|---|---|
| Latencia en NPU Galaxy S26 (Burst, ejemplo de referencia) | 11,3 ms de mediana |
| Probabilidad `returns` (ejemplo, 60 tokens) | 0,86392 (fuente, float32 CPU) / 0,86379 (esta conversion, CPU y Metal float32) |
| Probabilidad `billing` (ejemplo, 60 tokens) | 0,13608 (fuente) / 0,13621 (esta conversion) |
| Conjunto de evaluacion en Mac | 2.409 preguntas (2.000 de typed-decisions test, 402 de Kev-0.8B-LiteRT, 7 de ejemplos) |
| Preguntas ejecutadas en telefonos | 71, 278, 322, 61, 142, 124, 127 y 16 en los grafos de 64 a 2.048 tokens |
| Cambios de ganador en FP16 (preguntas con top-2 separados >0,02) | Hasta 5 de 305 en Galaxy S26, 1 de 305 en Pixel 11 Pro, 9 de 2.314 en Apple Metal |
| Desviacion maxima de probabilidad en FP16 | 0,068 (Galaxy S26), 0,029 (Pixel 11 Pro), 0,058 (Apple Metal) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el modelo tiene 0,3B parametros con pesos lineales en float16, por lo que la huella en memoria es reducida, pero el repositorio completo ocupa 14,0 GB por incluir todos los grafos y las variantes NPU (10,0 GB).
- GPU recomendadas: no se especifican modelos de GPU de escritorio; la model card cita ejecucion en Metal (Mac), GPU de Android y NPU de Galaxy S26 (Qualcomm SM8850) y Pixel 11 Pro (Google Tensor G6).
- Cabe en GPU de consumo: si, al tratarse de un modelo de 0,3B parametros en float16; no se detallan modelos concretos.
- Opciones de despliegue: runtime LiteRT 2.3.0 con host Python (`PocketDecisionLiteRT`, backends `cpu` y `gpu`), y compilacion en el telefono para NPU Qualcomm y Google Tensor.
- Latencia y throughput: 11,3 ms de mediana en NPU Galaxy S26 en modo Burst para el ejemplo de la model card; no se publican cifras de throughput.
- Requisitos del host: Python 3.12 a 3.14 (los paquetes fijados no instalan en versiones anteriores).
- Precision en GPU: es obligatorio usar float32 (`GpuOptions(enforce_f32=True)` en el host, `CompiledModel.GpuOptions.Precision.FP32` en Kotlin o `kLiteRtDelegatePrecisionFp32` en la API C); con FP16 cambian las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B-Dec-LiteRT | 0,3B | 2.048 tokens (32.768 en el original) | Clasificacion / decision | Apache 2.0 | LiteRT / TFLite, NPU Android |
| taobao-mnn/MNN-Pocket-0.3B-Dec (modelo fuente) | 0,3B | 32.768 tokens | Clasificacion / decision | Apache 2.0 | Pesos originales con `inference.py` |
| litert-community/Kev-0.8B-LiteRT | 0,8B | No disponible | No disponible | No disponible | LiteRT |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, redaccion ni generacion de codigo; solo devuelve probabilidades sobre opciones candidatas.
- La longitud de contexto en esta conversion esta limitada a 2.048 tokens, frente a los 32.768 del modelo original; las peticiones mas largas lanzan `ValueError` y no se recortan.
- En GPU es imprescindible fijar precision float32: con FP16 el ganador cambia en hasta 9 de 2.314 preguntas en Apple Metal y la probabilidad se desvia hasta 0,068 en Galaxy S26.
- Las variantes NPU estan probadas solo en Qualcomm SM8850 (Galaxy S26) y Google Tensor G6 (Pixel 11 Pro, limitado a 64-256 tokens); el resto de chips no esta validado.
- Idiomas limitados a ingles y chino; no se documenta soporte para castellano.
- No se han publicado datos sobre sesgos, tasa de alucinacion (aplicable solo en la medida en que las probabilidades puedan estar mal calibradas) ni evaluaciones de robustez.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base.
- El repositorio completo ocupa 14,0 GB; para el host Python deben excluirse los ficheros NPU (10,0 GB) con los patrones `*_npu*` y `*_tensor*`.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/MNN-Pocket-0.3B-Dec-LiteRT
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-Dec
- Modelo subyacente: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Dataset de evaluacion typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Modelo relacionado: https://huggingface.co/litert-community/Kev-0.8B-LiteRT
