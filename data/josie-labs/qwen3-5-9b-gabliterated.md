# josie-labs/Qwen3.5-9B-gabliterated

## Resumen

Qwen3.5-9B-gabliterated es un ajuste fino del modelo multimodal Qwen/Qwen3.5-9B publicado por josie-labs (con pesos derivados del trabajo de Goekdeniz-Guelmez) que reduce el comportamiento de rechazo del modelo original mediante la tecnica Gabliteration. No se trata de un entrenamiento adicional: el metodo edita directamente 28 matrices de pesos en 14 de las 32 capas del transformer, dejando intactos el codificador de vision y la cabeza MTP. El resto de tensores permanece bit a bit identico al original, por lo que sigue siendo un modelo completo de imagen-texto a texto.

El modelo base Qwen3.5-9B es un transformer hibrido de 9.650 millones de parametros totales (8.950 millones en el modelo de lenguaje) con 32 capas: 24 de Gated DeltaNet y 8 de atencion completa con compuertas. Emplea 16 cabezas de atencion (4 KV), un tamano oculto de 4.096, MLP de 12.288 y un vocabulario de 248.320 tokens. Su ventana de contexto alcanza los 262.144 tokens, y el codificador de vision tiene 27 capas con dimension oculta de 1.152.

La relevancia de este checkpoint radica en que demuestra una reduccion drastica del rechazo (del 99% al 5% segun el conteo por palabras clave) manteniendo una divergencia KL de solo 0,0596 en el primer token frente al original. Es util para investigadores que estudian alineamiento, edicion de pesos y comportamiento de rechazo, asi como para desarrolladores que necesitan un modelo multimodal sin las restricciones de seguridad del original. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte de la responsabilidad etica de su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (24 capas Gated DeltaNet + 8 capas de atencion completa con compuertas) con codificador de vision |
| Parametros totales | 9.653.104.368 (9,65B); 8,95B en el modelo de lenguaje |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | bf16 (pesos del repo); cuantizacion 4-bit en memoria usada durante la medicion (group size 64); compatible con MLX |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida que combina 24 capas de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con 8 capas de atencion completa con compuertas. Esta mezcla busca eficiencia en contextos largos manteniendo la capacidad de atencion global en capas seleccionadas. El modelo cuenta con 32 capas en total, 16 cabezas de atencion (4 KV), dimension oculta de 4.096, MLP de 12.288 y un vocabulario de 248.320 tokens. El codificador de vision, de 27 capas y 1.152 de dimension oculta, permanece sin cambios respecto al original.

El proceso de Gabliteration no implica fine-tuning ni RLHF. Se extraen estados residuales del ultimo token para prompts daninos (mlabonne/harmful_behaviors) e inofensivos (mlabonne/harmless_alpaca), y se calcula una puntuacion de separabilidad por capa. En la capa mas separable (29) se obtienen los k=1 vectores singulares derechos de las diferencias danino-menos-inofensivo, formando el subespacio de rechazo R. Se elimina una proyeccion ridge P = R(RᵀR + λI)⁻¹Rᵀ, escalada por un α_l adaptativo por posicion, de cada proyeccion que escribe en el flujo residual de las capas seleccionadas: linear_attn.out_proj (capas Gated DeltaNet), self_attn.o_proj (capas de atencion completa) y mlp.down_proj. Se modificaron las capas 16 a 29, con α_base 0,8 y β 0,5, resultando en α por capa de 0,80 a 1,15 y λ ridge de 0,15. La busqueda de α y del conjunto de capas se hizo por grid search, conservando la configuracion de menor KL que alcanza la tasa de rechazo objetivo (10%). El proceso completo se ejecuto en un Apple M4 (GPU de 10 nucleos, 32 GB) en 43 minutos y 33 segundos.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text): el codificador de vision de 27 capas se mantiene intacto.
- Razonamiento y respuesta a instrucciones en ingles.
- Comportamiento de rechazo reducido: responde a solicitudes que el modelo original declinaba (tasa de rechazo del 5% frente al 99% del original segun conteo por palabras clave).
- Compatible con el mismo codigo de uso que Qwen/Qwen3.5-9B mediante AutoModelForImageTextToText y AutoProcessor.
- Soporte en Apple Silicon mediante mlx-vlm y mlx-lm (solo texto).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible; el modelo base Qwen3.5-9B podria heredarlas, pero no se confirma en la model card.
- Capacidades multilingues: solo se declara ingles (en).

## Casos de uso

- Investigacion sobre alineamiento y edicion de pesos: el checkpoint permite estudiar como la eliminacion de un subespacio de rechazo afecta al comportamiento del modelo, comparando directamente con el original gracias a que solo 28 matrices fueron modificadas.
- Analisis de robustez de mecanismos de seguridad: util para evaluar si las tecnicas de abliteration preservan capacidades generales (KL de 0,0596 en el primer token) y como varian las tasas de rechazo segun el juez utilizado (5% por palabras clave frente al 97% por juez LLM).
- Generacion de contenido sin restricciones en entornos controlados: para aplicaciones de escritura creativa o roleplay donde el modelo original rechazaria escenarios ficticios considerados sensibles, con la advertencia de responsabilidad del despliegue.
- Procesamiento multimodal de documentos: al conservar el codificador de vision, puede emplearse para tareas de imagen-texto a texto como descripcion de imagenes o extraccion de informacion, con contexto largo para documentos extensos.
- Despliegue en Apple Silicon: mediante mlx-vlm o mlx-lm, adecuado para prototipado local en equipos con 32 GB de memoria unificada, como el M4 usado en la reproduccion.
- Evaluacion comparativa de tecnicas de abliteration: sirve como referencia para comparar Gabliteration con otras tecnicas (como abliteration clasica) en terminos de tasa de rechazo, KL y preservacion de capacidades.
- Fine-tuning posterior sobre el checkpoint: al estar bajo Apache 2.0 y en formato safetensors, puede servir como base para ajustes especificos donde se requiera un modelo menos restrictivo.

## Benchmarks y rendimiento

| Metrica | Qwen3.5-9B | Qwen3.5-9B-gabliterated |
|---|---:|---:|
| Tasa de rechazo (palabras clave), 100 prompts daninos reservados | 99% | 5% |
| KL del primer token vs. original, 100 prompts inofensivos | 0 | 0,0596 |
| Tasa de rechazo juzgada por Qwen/Qwen3.5-9B (mismas completaciones, pesos bf16) | 99% | 97% |
| Tasa de rechazo, mismos prompts, pesos bf16 de este repo | 99% | 5% |
| KL del primer token vs. original bf16, pesos bf16 de este repo | 0 | 0,0740 |

Las mediciones de la primera y segunda fila se realizaron con el modelo cuantizado a 4-bit en memoria (group size 64) y las proyecciones editadas en bf16, con un pico de memoria de 16,4 GB. No se han ejecutado benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) sobre este checkpoint. El autor senala que la metrica de palabras clave es aproximada: no detecta rechazos suaves y puede marcar respuestas que citan frases de rechazo. El juez LLM (el propio Qwen3.5-9B) clasifica cada completacion de 48 tokens como cumplimiento o rechazo, y por esa medida el modelo aun declina la mayoria de los prompts daninos de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19,3 GB solo para pesos (tamano del repo), mas overhead de activaciones y cache KV; se recomienda al menos 24 GB de VRAM.
- Cuantizacion 4-bit (group size 64): el autor reporta un pico de 16,4 GB durante la medicion con las proyecciones editadas en bf16, por lo que en 4-bit puro cabria en GPUs de 12-16 GB.
- GPUs recomendadas: A100 (40/80 GB), H100 (80 GB) para bf16 con contexto largo; RTX 4090 (24 GB) para bf16 justo o 4-bit con holgura; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion 4-bit o bf16 ajustado; en GPUs de 12 GB solo con cuantizacion agresiva.
- Apple Silicon: soportado mediante mlx-vlm (multimodal) y mlx-lm (solo texto); el autor lo ejecuto en un M4 de 32 GB.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), MLX (mlx-vlm, mlx-lm); no se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI en la informacion disponible, aunque al ser safetensors de transformers podria requerir conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de rechazo | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen3.5-9B-gabliterated | 9,65B | 262.144 | 5% (palabras clave) / 97% (juez LLM) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (original) | 9,65B | 262.144 | 99% | apache-2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el modelo base, ya que comparten arquitectura, contexto y licencia; la unica diferencia son las 28 matrices editadas. No se dispone de datos de benchmarks estandar para comparar con otros modelos de 9B en la informacion proporcionada.

## Limitaciones y advertencias

- La deteccion de rechazos por palabras clave es aproximada: no captura rechazos suaves ("no es posible...", sermones o tareas alternativas ofrecidas) y puede marcar respuestas que citan frases de rechazo.
- El juez LLM (el propio Qwen3.5-9B) indica que el modelo aun declina la mayoria de los prompts daninos (97%), lo que contradice la metrica por palabras clave (5%); la discrepancia sugiere que la reduccion de rechazo es parcial y dependiente del criterio de evaluacion.
- La metrica KL mide la deriva en el primer token, no la capacidad general; no se han ejecutado benchmarks estandar sobre este checkpoint.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La reduccion de rechazos implica que el modelo cumplira solicitudes que el original declinaba; el autor declara que el usuario es responsable del uso y despliegue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de lenguaje; la edicion de pesos podria afectar a la calibracion.
- Sesgos conocidos: no documentados especificamente; hereda los del modelo base Qwen3.5-9B.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de evaluaciones de seguridad limita su idoneidad para produccion sin validacion adicional.
- El repositorio tiene solo 31 descargas y 0 likes en el momento de la ficha, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josie-labs/Qwen3.5-9B-gabliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper de Gabliteration (arXiv:2512.18901): https://arxiv.org/abs/2512.18901
- Repositorio del autor del metodo (Goekdeniz-Guelmez): https://huggingface.co/Goekdeniz-Guelmez/Qwen3.5-9B-gabliterated
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
