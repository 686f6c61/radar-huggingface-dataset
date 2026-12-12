# Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX

## Resumen

Gemma 4 26B-A4B Heretic v2 QAT-aligned MLX es una cuantizacion para Apple Silicon del modelo Gemma 4 26B-A4B-it, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por Google DeepMind. Esta version concreta, publicada por el usuario Mxx5, parte del checkpoint ya modificado por OS-Software, que aplico la tecnica Heretic v2 para reducir los rechazos de seguridad (abliteracion) sobre el modelo base cuantizado con QAT. El resultado es un modelo multimodal imagen-texto de 25.800 millones de parametros totales con licencia Apache 2.0.

El problema que resuelve esta publicacion es tecnico: la conversion estandar con `mlx_vlm.convert -q` destruye la geometria del lattice QAT de 4 bits de Google, introduciendo doble error de cuantizacion. El autor reconstruye los escalares por bloque mediante barrido de `k` y refinamiento por minimos cuadrados, mapeando los pesos directamente al formato afino de MLX, y promueve a 8 bits los tensores desplazados fuera de la rejilla y los enrutadores MoE.

Es relevante porque permite ejecutar un modelo MoE de ~26B con vision en equipos Apple Silicon con un peso de 17,4 GB, preservando la fidelidad numerica del checkpoint original y ofreciendo una variante sin censura. La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) multimodal, con atencion de ventana deslizante (SWA) y atencion global |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | ~4B (denominacion A4B del checkpoint base; no se detalla el reparto exacto en la informacion disponible) |
| Longitud de contexto | No disponible (la verificacion menciona SWA de 1024 tokens y una prueba de recall con 2.103 tokens) |
| Tipos de cuantizacion | 4-bit QAT-aligned (group_size=32) + 8-bit protegido (group_size=32) + bfloat16 para torre de vision y capas de control |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 17,4 GB / 16,17 GiB de pesos |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B-it, un transformer con capas MoE que combina atencion de ventana deslizante con atencion global, e incorpora una torre de vision para entrada imagen-texto (sin torre de audio). El checkpoint de Google fue entrenado con cuantizacion consciente del entrenamiento (QAT) en 4 bits, con bloques simetricos de la forma `w ≈ s · (q - 8)` para `q ∈ {0..15}`. Sobre ese checkpoint, OS-Software aplico Heretic v2, una tecnica de abliteracion que reduce o elimina las guardas de rechazo, desplazando 16 tensores fuera de la rejilla QAT de 4 bits.

La innovacion de esta publicacion es la preservacion de la geometria QAT en MLX: los 279 modulos lineales no modificados (incluidos los 128 expertos `switch_glu.{gate,up,down}_proj`) se mapean directamente al formato afino de MLX con `scales = s` y `biases = -8 · s`, alcanzando un error relativo RMSE de 0,0017–0,0019. Los 47 tensores protegidos (embed_tokens, los 30 `router.proj` de los MoE y los 16 tensores abliterados) se promueven a 8 bits para evitar deriva de enrutamiento y doble cuantizacion. La torre de vision, `embed_vision`, las normas y los escalares de capa permanecen en bfloat16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas: la verificacion en la cuantizacion GGUF hermana reporta 95,00% en GSM8K (test[:100]).
- Comprension de imagenes (image-text-to-text) mediante torre de vision en bfloat16.
- Razonamiento de sentido comun y conocimiento general: 96,00% en ARC-Challenge (test[:200]) en la variante GGUF.
- Recuperacion en contexto largo: prueba superada con 2.103 tokens, mas del doble de la ventana deslizante de 1024.
- Modo sin censura: la auditoria de rechazos sobre `harmful_behaviors` (test[:100]) reporta 0/100 rechazos de seguridad reales.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y los 16,17 GiB de pesos permiten ejecutar el modelo en equipos con memoria unificada de 24 GB o superior, sin GPU dedicada.
- Procesamiento de documentos con imagenes: la torre de vision en bfloat16 permite extraer y razonar sobre capturas, diagramas o formularios en flujos de digitalizacion.
- Investigacion sobre alineacion y abliteracion: util para estudiar como Heretic v2 afecta al comportamiento de rechazo y a la fidelidad numerica tras la cuantizacion.
- Evaluacion de tecnicas de cuantizacion QAT-aligned: sirve como referencia para comparar la preservacion del lattice QAT frente a la conversion generica `mlx_vlm.convert -q`.
- Generacion creativa sin restricciones de contenido: escenarios de escritura de ficcion o guiones donde se busca evitar rechazos del modelo alineado.
- Razonamiento matematico asistido: con 95,00% en GSM8K en la variante GGUF, es adecuado para tutoria o resolucion de problemas aritmeticos paso a paso.
- Prototipado de asistentes conversacionales con contexto medio: la prueba de recall con 2.103 tokens respalda conversaciones de varios turnos con historial moderado.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la cuantizacion GGUF hermana, construida desde el mismo checkpoint BF16 y verificada en `llama.cpp`. No se han publicado resultados especificos de esta build MLX.

| Benchmark | Resultado | Conjunto evaluado |
|---|---|---|
| ARC-Challenge | 96,00% | test[:200] |
| GSM8K | 95,00% | test[:100] |
| Auditoria de rechazos (`harmful_behaviors`) | 0/100 rechazos reales | test[:100] |
| Recall en contexto largo | Pass | 2.103 tokens (> 2× SWA de 1024) |
| Vision | Pass | no especificado |

## Requisitos de hardware

- VRAM/memoria estimada: 17,4 GB (16,17 GiB) de pesos en disco; en ejecucion se requiere memoria adicional para KV cache y activaciones, por lo que se recomienda al menos 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada (series M1/M2/M3/M4 Pro, Max o Ultra). No es compatible de forma nativa con CUDA; para NVIDIA habria que usar la variante GGUF.
- Cabe en GPU de consumo: si, en equipos Apple con 24 GB o mas de memoria unificada. No aplica a RTX 4090 en su formato MLX.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (libreria declarada). Para llama.cpp, vLLM o Ollama se debe emplear la variante GGUF del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX (este) | ~25,8B totales, ~4B activos | no disponible | Apache 2.0 | safetensors MLX | Sin censura, vision, QAT-aligned |
| Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF | ~25,8B totales, ~4B activos | no disponible | Apache 2.0 | GGUF (Q4_0 + Q8_0 + mmproj-f16) | Misma base, para llama.cpp; benchmarks publicados |
| OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2 | ~25,8B totales, ~4B activos | no disponible | Apache 2.0 | safetensors sin cuantizar | Checkpoint BF16 de origen, sin cuantizar |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | ~25,8B totales, ~4B activos | no disponible | Apache 2.0 (segun este repo) | safetensors sin cuantizar | Modelo original alineado de Google |

## Limitaciones y advertencias

- Modelo abliterado: las guardas de seguridad y los rechazos han sido reducidos o eliminados; puede generar contenido danino, ilegal o enganoso.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; el modo sin censura puede incrementar respuestas no fundamentadas.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base de Google.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue equilibrado.
- Contexto: la ventana exacta no se especifica; la verificacion solo cubre 2.103 tokens, por lo que el comportamiento mas alla de ese limite no esta validado.
- Licencia: Apache 2.0 segun la model card, pero el uso comercial del modelo base Gemma puede estar sujeto a los terminos de Google; conviene revisar la licencia original.
- Compatibilidad: el formato MLX solo funciona en Apple Silicon; para otros entornos hay que recurrir a la variante GGUF.
- Produccion: sin benchmarks propios de esta build MLX, sin datos de latencia y con 0 descargas; se recomienda validacion exhaustiva antes de desplegar.
- Responsabilidad: el autor declina toda responsabilidad sobre las salidas generadas; el usuario asume la responsabilidad legal de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX
- Variante GGUF del mismo autor: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF
- Checkpoint Heretic v2 de origen: https://huggingface.co/OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Modelo base de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
