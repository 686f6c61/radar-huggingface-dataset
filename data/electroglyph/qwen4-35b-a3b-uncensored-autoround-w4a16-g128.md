# electroglyph/Qwen4-35B-A3B-uncensored-AutoRound-W4A16-G128

## Resumen

Qwen4-35B-A3B-uncensored-AutoRound-W4A16-G128 es una cuantizacion de 4 bits del modelo electroglyph/Qwen4-35B-A3B-uncensored, una variante "uncensored" (con los filtros de rechazo relajados) de la familia Qwen4 MoE. La cuantizacion la ha realizado el propio autor del modelo base mediante Intel AutoRound, con esquema W4A16 (pesos de 4 bits, activaciones de 16 bits), group_size 128 y cuantizacion simetrica. El resultado es un checkpoint multimodal image-text-to-text que conserva la arquitectura MoE original de Qwen4 y que puede servirse con vLLM o cargarse con Transformers.

El modelo tiene 26.939.158.675 parametros totales segun los safetensors del repo (pese al "35B" del nombre, que probablemente hace referencia al tamano nominal de la familia), con un esquema MoE del que no se detalla el numero de parametros activos. El autor indica que la variante "uncensored" es "apenas uncensored" y que la usa principalmente para generar datos de entrenamiento para un clasificador de rechazo ("heretic refusal classifier") mejor. Es, por tanto, un checkpoint de trabajo personal mas que un modelo listo para produccion.

La relevancia de esta ficha es doble: por un lado documenta una tecnica concreta de cuantizacion (AutoRound SignRound con calibracion mixta de chat e instrucciones de codigo) aplicada a un MoE multimodal; por otro, ilustra el tipo de artefactos que circulan en Hugging Face con licencias y garantias poco claras. El repo ocupa 62,8 GB y acumula 81 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (multimodal image-text-to-text), variante uncensored |
| Parametros totales | 26.939.158.675 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `max_model_len auto`) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), group_size 128, simetrica; vision y tensores PLE/engram en precision original |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato auto_round de Intel AutoRound) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4, con soporte de vision (pipeline image-text-to-text) y una tabla de "engrams" (PLE, probablemente positional/lookup embeddings o similar) que en BF16 ocupa unos 38,15 GiB de RAM de host segun la model card. La cuantizacion AutoRound aplica SignRound con calibracion real (no RTN) sobre 128 muestras de `HuggingFaceH4/ultrachat_200k` (96 muestras) y `nvidia/OpenCodeInstruct` (32 muestras), con seqlen 1024, 1000 iteraciones, batch 4 y acumulacion de gradiente 4, semilla 42. Los tensores de vision y los engrams se mantienen en su precision y valores originales.

El autor no documenta el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO) ni el proceso de "uncensoring". La model card solo indica que el resultado "apenas esta uncensored" y que se usa para generar datos de entrenamiento de un clasificador de rechazo. No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, attention linear, etc.) mas alla de la propia cuantizacion AutoRound y del soporte de offload de engrams (CPU o disco) en vLLM.

## Capacidades

- Generacion de texto y razonamiento multirramo, heredadas del modelo base Qwen4 MoE.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el checkpoint conserva los tensores de vision en precision original.
- Generacion de codigo, dado que la calibracion incluye OpenCodeInstruct y el modelo base se orienta a tareas de instrucciones.
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.
- Capacidades multilingues: no disponibles.
- Modo "uncensored": filtros de rechazo relajados respecto al modelo base, aunque el autor advierte que el efecto es limitado.
- Servicio con vLLM con offload de engrams a CPU o disco, lo que permite ejecutarlo en GPUs con VRAM limitada.

## Casos de uso

- Generacion de datos de entrenamiento para clasificadores de rechazo: el autor declara este uso como principal; el modelo sirve para producir respuestas que alimenten un clasificador "heretic" mejor entrenado.
- Investigacion sobre alineamiento y seguridad: permite estudiar el comportamiento de un modelo con filtros relajados frente a su version original y medir la eficacia del "uncensoring".
- Evaluacion de tecnicas de cuantizacion: sirve como caso practico de AutoRound W4A16 sobre un MoE multimodal, comparando calidad frente al BF16 original.
- Prototipado de pipelines multimodales en una sola GPU: con offload de engrams a disco o CPU, cabe en una RTX 3090 (24 GB) segun el ejemplo de la model card.
- Pruebas de serving con vLLM en entornos Linux: el repo incluye un wheel concreto de vLLM (0.35.0rc1.dev306) que soporta la arquitectura Qwen4 MoE y lee los pesos AutoRound directamente.
- Experimentos de generacion de codigo asistida: la calibracion con OpenCodeInstruct sugiere un sesgo hacia tareas de programacion, util para prototipos de autocompletado o generacion de tests.
- Analisis de robustez multimodal: al conservar la vision en BF16, permite probar entradas imagen-texto sin la perdida de precision que sufren otras cuantizaciones agresivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones numericas con el modelo base o con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El ejemplo de vLLM usa `--max-model-len auto` y `--max-num-seqs 1` para ajustar el contexto a la VRAM disponible, lo que sugiere que el checkpoint completo no cabe holgadamente en GPUs consumer sin offload.
- La tabla de engrams en BF16 ocupa unos 38,15 GiB de RAM de host si se hace offload a CPU; con `disk_offload` se evita esa RAM pero se anade latencia de disco.
- GPU recomendadas: el autor demuestra el serving en una RTX 3090 (24 GB) con offload de engrams a disco. Para evitar offload harian falta GPUs con mucha mas VRAM (A100 80 GB, H100 80 GB), aunque no se especifica la VRAM exacta necesaria.
- Cabe en consumer GPU: si, al menos en RTX 3090 con offload; en GPUs de 16 GB o menos no hay garantia.
- Opciones de despliegue: vLLM (con el wheel especifico indicado en la model card, `--trust-remote-code --language-model-only --engram-config`), Transformers >= 5.26.0 con `auto-round >= 0.17.0`, `tiktoken` y `xgrammar`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo usa `max_num_seqs 1` y `max_num_batched_tokens 512`, lo que indica un regimen de baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-AutoRound-W4A16-G128 (este) | 26,94 B totales | no disponible | W4A16 AutoRound | no disponible | Hugging Face, 81 descargas |
| electroglyph/Qwen4-35B-A3B-uncensored (base) | no disponible | no disponible | BF16 | no disponible | Hugging Face |
| Qwen4-35B-A3B (familia original) | no disponible | no disponible | BF16 | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- El autor reconoce que el "uncensoring" es deficiente ("barely uncensored") y que el modelo es de uso personal; no debe tratarse como un modelo listo para produccion.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles (o de los idiomas del dataset de calibracion).
- Riesgo de alucinacion y de degradacion por cuantizacion: aunque AutoRound usa SignRound con calibracion real, no se han publicado evaluaciones de calidad frente al BF16.
- La cuantizacion se calibro con solo 128 muestras (96 de chat y 32 de codigo), lo que puede sesgar el comportamiento hacia esos dominios.
- Requiere `trust_remote_code=True` y un wheel concreto de vLLM, lo que anade riesgo de seguridad y de mantenimiento.
- El offload de engrams a disco o CPU introduce latencia adicional y dependencia de la RAM/almacenamiento del host.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades sin validacion.
- El modelo base es una variante "uncensored" de Qwen4: puede generar contenido no filtrado y requiere supervision en cualquier uso con usuarios finales.
- El nombre "35B" no coincide con los 26,94 B parametros reales de los safetensors; conviene verificar el conteo antes de dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored-AutoRound-W4A16-G128
- Modelo base (uncensored): https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Wheel de vLLM usado en la model card: https://wheels.vllm.ai/943e6dd49315e5d4329ef7e8df555a1f57af3633/vllm-0.35.0rc1.dev306%2Bg943e6dd49-cp38-abi3-manylinux_2_28_x86_64.whl
- Dataset de calibracion de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibracion de codigo: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
