# beileng/rewrite4-flash-in-brpo-nvfp4

## Resumen
rewrite4-flash-in-brpo-nvfp4 es un checkpoint intermedio de ajuste por refuerzo (fase online, "Wave 29") del modelo rewrite4-flash, una variante especializada en reescritura de texto en chino para eliminar el llamado "sabor a IA" (去 AI 味) en novelas, web-novel y textos de rol. Lo desarrolla el usuario beileng sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la propia model card.

El modelo no esta pensado para creacion o continuacion desde cero, sino para reescribir texto existente: recibe el original con marcas de puntuacion por frase generadas por un modelo auxiliar (jevnovel3 0.8B) y produce una version reescrita con menos cliches, mejor consistencia de persona gramatical y menos errores logicos. La model card senala que, frente al checkpoint SFT, la fase de RL reduce a mas de la mitad los errores logicos y de estilo, y mejora la eficiencia de razonamiento.

Esta publicada en formato NVFP4 de precision mixta (ModelOpt), con 33 shards safetensors de unos 43,7 GiB, e incluye una cabeza MTP nativa de decodificacion especulativa. Su relevancia actual radica en que demuestra un flujo completo de RL sobre un MoE cuantizado a 4 bits para una tarea de escritura muy especifica y en chino, con backend de despliegue propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con capa PLE (per-layer embedding) y cabeza MTP |
| Parametros totales | ~35B (segun nombre del modelo base; no verificado) |
| Parametros activos | ~3B por token (segun model card) |
| Longitud de contexto | Recomendada 14.336 tokens; 16.384 en el ejemplo de vLLM |
| Tipos de cuantizacion | NVFP4 de precision mixta (ModelOpt); tambien existen GGUF Q4_K_M y Q3_K_M en repos separados |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeta a las condiciones oficiales de Qwen) |
| Formato de pesos | safetensors (33 shards, ~43,7 GiB); GGUF en variantes alternativas |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con una tabla de embeddings PLE de unos 20.500 millones de parametros y un backbone MoE enrutado que activa aproximadamente 3.000 millones de parametros por token. La model card indica que el checkpoint incorpora una cabeza MTP nativa para decodificacion especulativa, utilizable en vLLM con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`.

El entrenamiento combina una fase SFT previa con una fase de RL online (etiquetas del autor: brpo, divpo) durante la cual el modelo se alinea con temperatura 0,85 y min_p 0,08. Segun la model card, esta fase reduce a mas de la mitad los errores logicos y de estilo respecto al checkpoint SFT, estabiliza la persona gramatical y aumenta la eliminacion de cliches. La cuantizacion se realiza con ModelOpt en precision mixta NVFP4. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades
- Reescritura de texto en chino para eliminar cliches y patrones de "sabor a IA" en novelas y web-novel.
- Diagnostico guiado por marcas de probabilidad de IA por frase (rango 0,000 a 1,000; o `【NA】` si no hay modelo de scoring).
- Mantenimiento de persona gramatical y coherencia narrativa en textos largos.
- Modo de razonamiento interno (etiquetas think) con limite recomendado de 10.240 tokens de generacion.
- Decodificacion especulativa mediante cabeza MTP integrada.
- No es un modelo de creacion desde cero ni de continuacion generativa.
- No se menciona soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso
- Limpieza editorial de novelas web: el modelo recibe capitulos de 800 a 3.000 caracteres con marcas de scoring por frase y devuelve una version reescrita con menos cliches, listo para publicacion en plataformas de web-novel.
- Integracion en SillyTavern (酒馆): mediante el backend open source bei-leng/rewrite, el modelo actua como capa de reescritura de respuestas de rol, eliminando formulas repetitivas sin cambiar el contenido.
- API de reescritura para terceros: el backend expone un puerto HTTP compatible con OpenAI, de modo que una editorial o herramienta de escritura puede llamar al modelo para procesar lotes de texto en un flujo automatizado.
- Control de calidad estilistico en pipelines editoriales: combinando el scoring de jevnovel3 0.8B con el modelo, se pueden detectar y corregir frases con alta probabilidad de "sabor a IA" antes de la revision humana.
- Servicio de alta concurrencia con vLLM: gracias a la cuantizacion NVFP4, la cabeza MTP y `--max-num-seqs 32`, se puede servir a varios usuarios simultaneamente en una GPU Blackwell de 48 GiB o mas.
- Despliegue local en hardware de consumo: las variantes GGUF Q3_K_M y Q4_K_M permiten ejecutar el modelo en GPUs de 16 o 24 GiB con llama.cpp, descargando la tabla PLE a CPU con `-ot "per_layer_token_embd=CPU"`.
- Investigacion sobre RL aplicado a estilo de escritura: el checkpoint intermedio y su technical report sirven para estudiar como la fase de RL afecta a la eliminacion de cliches y a la coherencia logica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones a doble ciego y comparativas de reescritura en el archivo EXAMPLES.md y en el TECHNICAL_REPORT.md del repositorio, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa unos 43,7 GiB en NVFP4; la model card recomienda 48 GiB o mas de VRAM para cargar el modelo completo.
- GPU recomendadas: arquitectura Blackwell, como RTX PRO 5000 o RTX PRO 6000, por soporte de NVFP4.
- Hardware de consumo: no cabe en GPUs de 16 o 24 GiB en formato NVFP4; para esos casos se ofrecen las variantes GGUF Q3_K_M y Q4_K_M en llama.cpp, con la tabla PLE descargada a RAM del sistema.
- Opciones de despliegue: vLLM con `--quantization modelopt_mixed` y `--trust-remote-code`; llama.cpp para las variantes GGUF; el backend bei-leng/rewrite para uso con SillyTavern o API.
- Configuracion recomendada en vLLM: `--max-model-len 16384`, `--max-num-seqs 32`, `--gpu-memory-utilization 0.90`, `--language-model-only` y decodificacion especulativa MTP con 2 tokens.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de rendimiento numericos para comparar con otras alternativas. A nivel de especificaciones, la comparativa mas directa es con las variantes del mismo modelo:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-flash-in-brpo-nvfp4 | ~35B totales / ~3B activos | 14.336-16.384 | NVFP4 (ModelOpt) | Apache-2.0 | Hugging Face |
| rewrite4-flash-in-brpo-q4km | ~35B totales / ~3B activos | no disponible | GGUF Q4_K_M | Apache-2.0 | Hugging Face |
| rewrite4-flash-in-brpo-q3km | ~35B totales / ~3B activos | no disponible | GGUF Q3_K_M | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | no disponible | no disponible | Apache-2.0 (Qwen) | Hugging Face |

No se identifican en la informacion disponible otros modelos comparables de reescritura en chino con los que contrastar resultados.

## Limitaciones y advertencias
- Es un checkpoint intermedio de la fase de RL ("Wave 29"), no una version final; puede contener inestabilidades propias de un modelo en entrenamiento.
- Solo soporta chino; no se declara capacidad multilingue.
- No es un modelo de creacion ni de continuacion: usarlo para generar texto nuevo desde cero queda fuera de su proposito y probablemente degrade la calidad.
- Requiere un formato de entrada muy concreto: system prompt `INSTRUCTION.txt` del repositorio, mensaje unico de usuario y marcas de scoring por frase. Omitir estas marcas o cambiar el formato puede reducir el rendimiento.
- Sensible a la temperatura: la model card advierte que temperaturas altas provocan inconsistencias de persona gramatical y reaparicion de cliches; recomienda `temperature = 0.85`, `min_p = 0.08`, `top_p = 1.0`, `top_k = -1` y `repetition_penalty = 1.0`.
- Riesgo de alucinacion: no se detalla en la informacion disponible, aunque al ser un modelo de reescritura el riesgo principal es la alteracion del contenido original, no la invencion de hechos.
- La licencia Apache-2.0 esta sujeta a las condiciones oficiales de Qwen; conviene revisar los terminos del modelo base antes de uso comercial.
- La model card indica que el modelo es solo para investigacion y pide no usarlo para generacion ilegal o inapropiada.
- El modelo base Qwen4-35B-A3B y la cuantizacion NVFP4 exigen hardware Blackwell para el despliegue completo; en GPUs anteriores hay que recurrir a las variantes GGUF.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Technical report: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4/blob/main/TECHNICAL_REPORT.md
- Ejemplos de reescritura: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4/blob/main/EXAMPLES.md
- Backend open source: https://github.com/bei-leng/rewrite
- Coleccion de checkpoints intermedios: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Variante GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Modelo de scoring jevnovel3 0.8B: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
