# cloud19/Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-FP8 es una cuantizacion en FP8 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario cloud19. No se trata de una cuantizacion completa desde cero, sino de un injerto selectivo: parte del contenedor FP8 oficial de Qwen (Qwen/Qwen4-35B-A3B-FP8) y sustituye unicamente los 78 tensores que la edicion de desbloqueo ("abliteration") modifico en el modelo BF16 original, re-cuantizandolos con una reimplementacion exacta del esquema de Qwen. El resultado ocupa unos 60 GB en disco frente a los 114 GB del BF16 y unos 38 GiB de pesos en GPU.

El modelo es un MoE (mixture of experts) multimodal de tipo image-text-to-text, con 56.823.261.843 parametros totales segun los safetensors y aproximadamente 3.000 millones de parametros activos por token (denominacion A3B). Incorpora torre de vision, cabeza MTP para decodificacion especulativa, embeddings n-grama y modulos de atencion lineal, ademas de atencion estandar. La edicion "uncensored" elimina parte de los rechazos del alineamiento original, lo que lo hace atractivo para investigacion sobre seguridad y para aplicaciones de rol creativo, pero tambien incrementa el riesgo de contenido danino.

Es relevante ahora porque demuestra una tecnica de cuantizacion quirurgica reproducible: el autor verifica que su cuantizador reproduce bit a bit los ficheros FP8 oficiales sobre 3.758.096.384 elementos sin una sola discrepancia, lo que da garantias fuertes sobre la fidelidad numerica del checkpoint. La licencia es Apache 2.0, lo que permite uso comercial, aunque el caracter "uncensored" exige controles adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion lineal y estandar, torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM; capacidad maxima nativa no disponible) |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) con escalas de bloque 128x128 en fp32 y escalas de activacion dinamicas; tensores seleccionados en BF16 |
| Idiomas soportados | Ingles (declarado); el modelo base muestra comportamiento multilingue, incluido ruso, con mezcla de escrituras documentada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos enrutados (256 expertos por capa en las proyecciones down_proj de los expertos enrutados) y un experto compartido. Combina capas de atencion lineal con capas de atencion estandar, e incluye una torre de vision para entrada de imagenes, una tabla de embeddings n-grama que permanece en RAM del host y una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa. No se dispone del numero de tokens de entrenamiento ni de la composicion del dataset en la informacion proporcionada.

La edicion de OpenUncensored modifica 78 tensores del modelo BF16: los escritores de residuales de las capas 8 a 33. El proceso de cuantizacion de cloud19 replica el esquema oficial de Qwen, que no es el de libro de texto: el maximo por bloque y la escala se calculan en aritmetica BF16, la division se realiza en BF16 y la escala se almacena en fp32. Una implementacion ingenua en fp32 se desvia hasta un 0,33% en las escalas y aproximadamente un 3% de elementos quedan a un paso del valor correcto. La verificacion sobre 3.584 expertos no editados (3.758.096.384 elementos) arroja cero diferencias y 3.584/3.584 tensores de escala identicos, lo que valida el procedimiento. Los 52 tensores que el release oficial mantiene en BF16 (linear_attn.out_proj, self_attn.o_proj, shared_expert.down_proj) se copian byte a byte; los 26 tensores de mlp.experts.down_proj se dividen por experto y se cuantizan, generando 6.656 tensores de peso y 6.656 de escala. El checkpoint difiere del oficial en exactamente 13.364 entradas.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento ("thinking") activado por defecto; se puede desactivar por peticion con `reasoning_effort: off` o `enable_thinking: false`.
- Comprension de imagenes y texto (pipeline image-text-to-text), con torre de vision integrada.
- Generacion de codigo y matematicas, heredada del modelo base Qwen4.
- Soporte de tool calling y function calling a traves del parser de razonamiento `qwen4` en vLLM.
- Capacidades de agente y razonamiento multi-paso, con cabeza MTP para decodificacion especulativa.
- Multilingue, con ingles declarado y comportamiento en ruso documentado (con mezcla de escrituras corregible mediante `script_guard`).
- Modo "uncensored": reduce los rechazos del alineamiento original, lo que amplia el espacio de respuestas en dominios sensibles.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar como responde un modelo sin censura a prompts adversarios, comparando con el FP8 oficial para aislar el efecto de la edicion.
- Atencion al cliente automatizada: con 32.768 tokens de contexto y tool calling, puede gestionar conversaciones multi-turno con historial largo e invocar APIs de pedidos o devoluciones.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD mediante vLLM y el parser `qwen4`, con function calling para consultar repositorios o ejecutar tests.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas y formularios combinados con texto largo.
- Escritura creativa y rol: la edicion uncensored amplia el rango de respuestas en narrativa y role-play, con la advertencia de contenido sensible.
- Despliegue en una sola GPU de 96 GB: con 38,4 GiB de pesos y la tabla n-grama en RAM del host, permite servir 16 chats concurrentes con prompts de 6,5k tokens en menos de 10 s (p95) segun el autor.
- Evaluacion de tecnicas de cuantizacion: el script `build_fp8.py` y el modo `verify` sirven como referencia reproducible para validar cuantizadores FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones de inferencia en una RTX PRO 6000 (96 GB) con vLLM:

| Metrica | Valor |
|---|---|
| Pesos en GPU | 38,4 GiB |
| Memoria del proceso del motor | Aproximadamente 37 GB residentes (tabla n-grama en host) |
| Throughput en un solo stream | Aproximadamente 176 tokens/s |
| Concurrencia | 16 chats con prompts de 6,5k tokens y respuestas de ~200 tokens en menos de 10 s (p95) |
| Capacidad de KV cache (fp8 por defecto) | 1,48M tokens |
| Capacidad de KV cache (nvfp4 + indexer fp8) | 3,06M tokens |
| Mezcla de escrituras en ruso (60 prompts) | 20-22 respuestas con inserciones; 0/60 con `script_guard` |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 38,4 GiB de pesos en GPU; con cache KV y margen de trabajo, una GPU de 96 GB permite servir con holgura. Una GPU de 48 GB queda muy justa o inviable con contexto largo.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la configuracion medida por el autor; H100 80 GB y A100 80 GB son opciones razonables; GPUs de 24 GB no son viables para FP8 completo sin offload.
- Cabe en consumer GPU: no de forma nativa en RTX 4090 (24 GB); requeriria cuantizaciones adicionales (por ejemplo, GGUF de menor precision) no publicadas en este repo.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`) con `--trust-remote-code`, `--max-model-len 32768`, `--enable-prefix-caching` y `--reasoning-parser qwen4`; tambien transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 176 tokens/s en un solo stream y 16 chats concurrentes en menos de 10 s (p95) en RTX PRO 6000. La decodificacion especulativa MTP funciona pero no mejoro el rendimiento en esa configuracion.
- Caveat del build de vLLM usado (`0.1.dev26393`): una peticion con mas de 1.024 entradas en `logit_bias` o `allowed_token_ids` tumba el motor en lugar de devolver un error.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cloud19/Qwen4-35B-A3B-Uncensored-FP8 | 56,8B totales, ~3B activos | 32.768 (configurado) | Apache 2.0 | Hugging Face, vLLM |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,8B totales (BF16) | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales (FP8 oficial) | No disponible | Apache 2.0 | Hugging Face |

El modelo comparte arquitectura y pesos base con las dos alternativas; la diferencia principal es la edicion uncensored y el formato FP8 mixto. No se dispone de datos de benchmarks que permitan comparar rendimiento entre las tres variantes.

## Limitaciones y advertencias

- Al ser "uncensored" y "abliterated", reduce los rechazos ante contenido sensible; en produccion exige filtros y moderacion adicionales para cumplir politicas de uso.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad en esta variante.
- Mezcla de escrituras en ruso con thinking desactivado: entre 20 y 22 de 60 respuestas presentan inserciones de otro alfabeto; se corrige con `script_guard` (0/60), pero el problema persiste sin el.
- Idioma declarado: solo ingles; el multilingue no esta garantizado oficialmente.
- El checkpoint depende de codigo remoto (`--trust-remote-code`), lo que implica ejecutar codigo del autor del modelo base.
- La longitud de contexto nativa no esta documentada; 32.768 es solo el valor configurado en el ejemplo.
- El build de vLLM usado tiene un fallo conocido con mas de 1.024 entradas en `logit_bias` o `allowed_token_ids`.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura puede chocar con normativas locales y con las politicas de los proveedores de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cloud19/Qwen4-35B-A3B-Uncensored-FP8
- Modelo base (BF16 uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Contenedor FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Script de cuantizacion y verificacion: `build_fp8.py` incluido en el repositorio del modelo
