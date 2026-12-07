# aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-6bit

## Resumen

spoomplesmaxx-catbird-26B-A4B-mlx-6bit es una cuantizacion en 6 bits para MLX del modelo spoomplesmaxx-catbird-26B-A4B, un ajuste fino de Gemma 4 26B-A4B orientado a roleplay y escritura creativa. Lo publica el usuario aimeri bajo licencia Apache 2.0 y esta pensado especificamente para ejecutarse en Apple Silicon mediante la libreria mlx-lm. El modelo base emplea una arquitectura MoE de 128 expertos con aproximadamente 4.000 millones de parametros activos por token, lo que permite un equilibrio entre calidad y coste computacional.

La relevancia de esta ficha radica en que el autor documenta de forma inusualmente detallada el proceso de cuantizacion: divergencia KL frente a la carga bf16, comportamiento de las secuencias de parada, requisitos de memoria y ajustes de muestreo. Es una referencia util para quien quiera desplegar modelos MoE grandes en Macs de 48 GB o mas sin renunciar a calidad conversacional.

El modelo es solo texto (mlx-lm descarta la torre de vision del modelo original) e incluye plantilla ChatML embebida. Esta etiquetado como material para adultos y disenado para mantenerse en personaje, por lo que requiere moderacion externa en cualquier despliegue publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 128 expertos |
| Parametros totales | 25.233.053.440 (~25,2 B) |
| Parametros activos | ~4 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits affine, group size 64, 6,50 bits por peso; router MoE en 8 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 26B-A4B, es decir, un transformer con mezcla de expertos (MoE) de 128 expertos y unos 4.000 millones de parametros activos por token. El checkpoint original es un ajuste fino ("Says It Once", mimids 04) sobre esa base, orientado a roleplay y escritura creativa, con plantilla de chat ChatML. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino.

Esta publicacion concreta es una cuantizacion: pesos affine de 6 bits con group size 64 (6,50 bits por peso) y el router MoE mantenido a 8 bits, que es el valor por defecto de mlx-lm para Gemma 4. Fue convertida con mlx-lm 0.32.2, por lo que versiones anteriores de la libreria pueden no reconocer Gemma 4. El autor reporta una divergencia KL frente a la carga bf16 del mismo checkpoint de 0,0100 de media, 0,0032 de mediana y 0,084 en el percentil 99, con un 96,5 % de coincidencia en el token mas probable.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML embebida en `tokenizer_config.json` y `chat_template.jinja`.
- Roleplay y escritura creativa: el modelo esta ajustado para mantenerse en personaje de forma deliberada.
- Razonamiento y generacion de texto general heredados de la base Gemma 4 (no documentados especificamente en esta model card).
- Muestreo configurable con los parametros recomendados por el autor: temperature 1.0, top_k 64, top_p 0.95, min_p 0, sin penalizacion de repeticion.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Vision: no disponible en esta version (mlx-lm descarta la torre de vision).
- Tool calling, function calling y comportamiento agentico: no documentados en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo esta ajustado para mantenerse en personaje y admite conversaciones multi-turno con ChatML; encaja en aplicaciones de ficcion interactiva ejecutadas en un Mac de 48 GB o mas.
- Escritura creativa asistida: generacion de relatos, dialogos y borradores con control de estilo mediante prompts de sistema, aprovechando el ajuste especifico del checkpoint.
- Prototipado de chatbots de personaje en Apple Silicon: con mlx-lm y el servidor incluido (`mlx_lm.server`) se puede levantar una API compatible con OpenAI en local para pruebas de UX.
- Investigacion sobre cuantizacion MoE: las tablas de divergencia KL publicadas por el autor permiten comparar el impacto de 6 bits frente a Q6_K y Q5_K_M en un MoE de 128 expertos.
- Evaluacion de tecnicas de muestreo: el modelo documenta explicitamente los parametros de muestreo de Google y las secuencias de parada, lo que lo hace util para estudiar el efecto de temperature, top_k y top_p en la calidad de las respuestas.
- Generacion de contenido de ficcion para adultos en entornos controlados: con moderacion externa obligatoria, puede usarse en plataformas privadas de narrativa interactiva.
- Benchmarking de hardware en Mac: sirve como carga de referencia para medir throughput y latencia de un MoE de 25 B con 4 B activos en distintos chips Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente publica metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Divergencia KL media vs. bf16 | 0,0100 |
| Divergencia KL mediana vs. bf16 | 0,0032 |
| Divergencia KL p99 vs. bf16 | 0,084 |
| Coincidencia en el token mas probable | 96,5 % |
| KL de referencia Q6_K (GGUF) | 0,0065 |
| KL de referencia Q5_K_M (GGUF) | 0,0165 |

Las metricas se calcularon sobre 29 fragmentos de 4.096 tokens de texto de validacion reservado, con las mismas tablas de chunking que las de GGUF.

## Requisitos de hardware

- VRAM/RAM unificada: 20,5 GB de pesos; en un Mac de 48 GB es holgado, en uno de 32 GB no deja espacio para contexto salvo que se eleve el limite de memoria cableada (`sudo sysctl iogpu.wired_limit_mb=...`); en ese caso el autor recomienda la version de 5 bits.
- GPU recomendadas: Apple Silicon con 48 GB o mas de memoria unificada. No es compatible con CUDA ni con GPUs discretas convencionales, al ser un formato MLX.
- GPU de consumo: si cabe en Macs de gama alta con memoria unificada amplia; no aplica a RTX 4090 ni similares.
- Despliegue: mlx-lm (version 0.32.2 o superior), con `mlx_lm.chat` o `mlx_lm.server`. No se mencionan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| spoomplesmaxx-catbird-26B-A4B-mlx-6bit | ~25,2 B | ~4 B | no disponible | Apache 2.0 | MLX safetensors 6 bits |
| spoomplesmaxx-catbird-26B-A4B-mlx-5bit | ~25,2 B | ~4 B | no disponible | Apache 2.0 | MLX safetensors 5 bits |
| spoomplesmaxx-catbird-26B-A4B (base) | ~25,2 B | ~4 B | no disponible | Apache 2.0 | safetensors (bf16) |
| Q6_K (referencia GGUF) | ~25,2 B | ~4 B | no disponible | Apache 2.0 | GGUF |

La comparativa se limita a las variantes del mismo modelo documentadas por el autor, ya que no se dispone de datos de benchmarks frente a alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta disenado para roleplay sin filtros internos y el autor indica explicitamente "bring your own moderation"; no es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; al ser un ajuste fino orientado a ficcion, la fiabilidad en tareas factuales es incierta.
- Idioma: solo ingles segun la etiqueta de idioma; el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se especifica en la model card.
- Muestreo obligatorio: si no se pasan los parametros recomendados (temperature 1.0, top_k 64, top_p 0.95), mlx-lm decodifica de forma codiciosa y corta a 256 o 512 tokens, degradando la calidad.
- Paradas: aproximadamente 1 de cada 20 respuestas termina en `<turn|>` en lugar de `<|im_end|>`; el autor indica que esas respuestas estan completas y que ocurre tambien en precision completa.
- Compatibilidad: requiere mlx-lm 0.32.2 o superior; versiones anteriores pueden no reconocer Gemma 4. Solo funciona en Apple Silicon.
- Vision: la torre de vision del modelo original se descarta en esta conversion.
- Licencia: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y su moderacion recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-6bit
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Variante de 5 bits: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-5bit
- Libreria mlx-lm: no disponible en la informacion proporcionada (referenciada por nombre en la model card)
