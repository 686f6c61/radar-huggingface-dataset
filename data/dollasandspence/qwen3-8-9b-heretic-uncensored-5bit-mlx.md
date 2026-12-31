# DollasAndSpence/Qwen3.8-9B-heretic-uncensored-5bit-MLX

## Resumen

Qwen3.8-9B-heretic-uncensored-5bit-MLX es una conversion a formato MLX de 5 bits del modelo rohit267/Qwen3.8-9B-heretic-uncensored, publicada por el usuario DollasAndSpence. Se trata de un modelo de generacion de texto de la familia Qwen 3.5/3.8, en su variante de 9B parametros y con ajuste "uncensored" (eliminacion de alineamiento de rechazo), orientado a inferencia local en hardware Apple Silicon mediante la libreria MLX LM.

La relevancia de esta ficha es practica: el repositorio ofrece pesos cuantizados a 5 bits con group size 32 y modo affine, generados desde los safetensors originales en BF16 para evitar una doble cuantizacion (descuantizar GGUF y recuantizar a MLX). El resultado ronda los 6.001 bits por peso efectivos, con un peso de repositorio de 6,7 GB, lo que permite ejecutar el modelo en Macs con memoria unificada de 16 GB o superior.

El modelo conserva la licencia Apache 2.0 del modelo base y esta etiquetado unicamente para ingles. No se han publicado resultados de benchmarks ni detalles de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5/3.8 (detalles internos no disponibles) |
| Parametros totales | 9B segun el nombre del modelo; recuento no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits, group size 32, modo affine; ~6.001 bits por peso efectivos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx-lm 0.31.3 / MLX 0.32.1 |
| Modelo base | rohit267/Qwen3.8-9B-heretic-uncensored |
| Tamano del repositorio | 6,7 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste. Por los tags (qwen3_5, qwen3.5, qwen3.8) se infiere que deriva de un modelo Qwen de la generacion 3.5/3.8, pero no se especifican numero de capas, dimensiones, tipo de atencion ni si emplea atencion lineal o MoE. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica documentada es exclusivamente la conversion de formato: el autor indica que MLX LM no puede convertir pesos GGUF directamente, por lo que partio de los safetensors BF16 originales en lugar de la referencia GGUF Q5_0, evitando una etapa extra de descuantizacion y recuantizacion. La cuantizacion se realizo con 5 bits de peso, group size 32 y modo affine, con un coste efectivo de 6.001 bits por peso tras incluir escalas, sesgos y parametros sin cuantizar. El modelo fue validado cargando y generando una respuesta correcta a "2 + 2" en Apple silicon, con un pico de memoria de 6.859 GB durante la prueba.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion de codigo y matematicas basicas (validado con una operacion aritmetica simple).
- Modo conversacional con etiquetas de chat propias de la familia Qwen (no detallado en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidad especial: ajuste "uncensored" orientado a reducir rechazos en respuestas sensibles.
- Modo de razonamiento (thinking): no disponible en la informacion.

## Casos de uso

- Inferencia local en Mac: el modelo esta pensado para ejecutarse con mlx-lm en Apple silicon; su pico de memoria de 6.859 GB permite cargarlo en equipos con 16 GB de memoria unificada, ofreciendo una alternativa privada sin depender de APIs externas.
- Prototipado conversacional en escritorio: con los ajustes de muestreo recomendados (temperature=0.6, top_p=0.95, top_k=20) se puede usar como asistente de chat local para tareas de generacion de texto en ingles.
- Generacion de codigo asistida sin conexion: al ser un modelo de 9B con capacidades de codigo, resulta adecuado para autocompletado y explicacion de fragmentos en entornos de desarrollo sin acceso a internet.
- Evaluacion de seguridad y robustez: el ajuste uncensored permite estudiar el comportamiento del modelo ante prompts que normalmente serian rechazados, util para investigacion sobre alineamiento y red-teaming.
- Banco de pruebas de cuantizacion: la conversion a 5 bits con MLX sirve para medir la perdida de calidad frente a BF16 en tareas de generacion, comparando perplejidad y coherencia antes y despues de la cuantizacion.
- Base para fine-tuning local: los pesos MLX pueden servir de punto de partida para LoRA o fine-tuning con loras sobre datos propios en hardware Apple, aprovechando la licencia Apache 2.0.
- Integracion en pipelines de texto en servidor: mediante mlx-lm se puede exponer una API de generacion para tareas de resumen, extraccion o redaccion en ingles en entornos con hardware Apple o con expertos en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion documentada es el pico de memoria de 6.859 GB durante la prueba de humo con la respuesta a "2 + 2".

## Requisitos de hardware

- VRAM/memoria: el repositorio pesa 6,7 GB y la prueba de humo registro un pico de 6.859 GB de memoria unificada; se recomienda al menos 8 GB libres y 16 GB totales para margen con contexto largo.
- GPU recomendadas: Apple silicon (M1/M2/M3/M4 en adelante) con memoria unificada de 16 GB o superior; las GPU NVIDIA no son el objetivo de este formato MLX.
- Cabe en GPU de consumo: si, en Macs con 16 GB o mas de memoria unificada; no aplica a GPUs dedicadas NVIDIA sin conversion previa.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), con soporte de servidor local de mlx-lm; vLLM, llama.cpp, Ollama y TGI no consumen pesos MLX directamente y requeririan otra conversion de formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-9B-heretic-uncensored-5bit-MLX | 9B (no verificado) | no disponible | sin benchmarks publicados | Apache 2.0 | MLX 5 bits |
| rohit267/Qwen3.8-9B-heretic-uncensored (base) | 9B (no verificado) | no disponible | sin benchmarks publicados | Apache 2.0 | safetensors BF16 |
| saga404/Qwen3.8-9B-heretic-uncensored-Q5_0-GGUF | 9B (no verificado) | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF Q5_0 |

La comparativa se limita a las variantes del mismo modelo en distintos formatos, ya que no hay modelos alternativos documentados con suficientes datos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion sobre sesgos del modelo; el ajuste uncensored puede incrementar comportamientos no seguros o contenido sensible.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles y no se documenta la longitud de contexto, lo que impide garantizar ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el ajuste uncensored puede incumplir politicas de aceptacion de uso en determinados servicios y plataformas, que debe revisar quien lo despliegue.
- Advertencia de produccion: el modelo es una cuantizacion de 5 bits sin evaluacion de perdida de calidad publicada; conviene validar la salida frente al modelo BF16 antes de usarlo en produccion.
- Restriccion de plataforma: los pesos MLX solo son consumibles directamente en el ecosistema MLX/Apple silicon; portar a otras plataformas requiere otra conversion.
- Advertencia de parametros: el recuento de 9B proviene del nombre y no esta verificado; el autor indica que no se debe inferir tamano de pesos ni VRAM a partir de ese dato.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/DollasAndSpence/Qwen3.8-9B-heretic-uncensored-5bit-MLX
- Modelo base: https://huggingface.co/rohit267/Qwen3.8-9B-heretic-uncensored
- Referencia GGUF Q5_0: https://huggingface.co/saga404/Qwen3.8-9B-heretic-uncensored-Q5_0-GGUF
