# hudsongouge/Petrel4-340M-15hr

## Resumen

Petrel4-340M-15hr es un modelo de lenguaje de tipo base, entrenado desde cero por el autor hudsongouge como parte de un proyecto personal para medir la calidad maxima alcanzable en un plazo limitado con una unica GPU de consumo (RTX 5090). Se trata de un transformer decoder-only de 341,7 millones de parametros (403,1 millones si se incluyen los embeddings de bigramas hasheados), con un vocabulario de 32.000 tokens y una longitud de contexto de 2.048 tokens.

El modelo se entrena en dos fases: primero con Token Superposition Training (una tecnica descrita en el paper arXiv:2605.06546), y despues con prediccion estandar del siguiente token. La arquitectura incorpora GQA (18 cabezas de query y 6 de clave/valor), QK RMSNorm, RoPE, SwiGLU, residuales de valor y embeddings de bigramas hasheados. El entrenamiento completo se realizo en 14,9 horas sobre una RTX 5090, procesando 23,84 mil millones de tokens (5,92 mil millones en las fases estandar de next-token).

Su relevancia radica en dos aspectos: por un lado, demuestra que es posible entrenar desde cero un modelo de ~340M con tecnicas modernas en menos de un dia con hardware de consumo; por otro, publica una evaluacion comparativa con modelos similares (SmolLM2, LFM2.5, Olmicro) usando el mismo harness, lo que permite situar su rendimiento real. Esta disponible bajo licencia Apache 2.0, en ingles y como modelo base sin ajuste de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, QK RMSNorm, RoPE, SwiGLU, residuales de valor y embeddings de bigramas hasheados |
| Parametros totales | 341,7M (403,1M incluyendo embeddings de bigramas hasheados; 405.225.544 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el entrenamiento uso NVFP4 → FP8) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 13 capas y ancho 1.152, con 18 cabezas de atencion de query y 6 de clave/valor (GQA), normalizacion QK RMSNorm, embeddings rotatorios (RoPE), activacion SwiGLU, residuales de valor y una capa adicional de embeddings de bigramas hasheados de ~60M de parametros. El vocabulario tiene 32.000 tokens.

El entrenamiento se realizo desde cero con Token Superposition Training (paper arXiv:2605.06546), seguido de fases estandar de prediccion del siguiente token, usando un hibrido de optimizadores NorMuon–Aurora. Se procesaron 23,84 mil millones de tokens en total, de los cuales 5,92 mil millones corresponden a las fases estandar de next-token y el resto a la fase de token superposition. El entrenamiento completo duro 14,9 horas en una unica RTX 5090. La precision de entrenamiento fue NVFP4 en la primera fase y FP8 despues; los pesos liberados estan en BF16.

## Capacidades

- Generacion de texto en ingles como modelo base (no ajustado a instrucciones ni a chat).
- Razonamiento y comprension de lenguaje natural limitada, adecuada a su escala (~340M).
- Aritmetica basica y problemas de matematicas elementales (GSM8K Platinum: 5,9% con 5-shot CoT).
- Conocimiento de sentido comun y fisica cotidiana (PIQA, HellaSwag, ARC) propio de un modelo pequeno.
- Capacidad gramatical evaluada con BLiMP (83,3 de macro-media en 67 paradigmas).
- No dispone de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Multilingue: solo ingles.

## Casos de uso

- Investigacion sobre tecnicas de entrenamiento eficiente: el modelo sirve como referencia reproducible para estudiar Token Superposition Training y el hibrido NorMuon–Aurora, ya que el autor documenta tiempos, tokens y precision de entrenamiento.
- Fine-tuning en tareas especificas de ingles: al ser un modelo base de ~340M con licencia Apache 2.0, es adecuado como punto de partida para ajustar clasificacion de texto, generacion de resumenes cortos o extraccion de informacion en dominios acotados.
- Prototipado de pipelines de generacion en entornos con recursos muy limitados: su tamano permite ejecutarlo en GPU de consumo o incluso en CPU con cuantizacion, util para validar arquitecturas de aplicaciones antes de escalar a modelos mayores.
- Experimentos academicos de scaling laws en el rango 300M–400M: la evaluacion comparativa con SmolLM2, LFM2.5 y Olmicro bajo el mismo harness (`urm.benchmarks`, `standard_v1`) facilita analisis de curvas de rendimiento por tamano.
- Evaluacion de tecnicas de cuantizacion y despliegue: el modelo permite comparar precision BF16 frente a FP8/FP4 y medir el impacto en benchmarks de sentido comun, gracias a que el autor publica resultados en FP32.
- Generacion de texto creativo o continuaciones en ingles para demos y pruebas de concepto: con 2.048 tokens de contexto y decodificacion muestral (temperatura 0,8, top_p 0,95), es suficiente para ejercicios de continuacion de texto o generacion de parrafos cortos.
- Base para destilacion o entrenamiento de modelos mas pequenos: su tamano intermedio y su licencia permisiva lo hacen util como profesor o punto de partida en experimentos de compresion.

## Benchmarks y rendimiento

Resultados declarados por el autor usando el harness `urm.benchmarks` (`standard_v1`), prompts identicos e inferencia en FP32. Las puntuaciones son porcentajes. Las tareas de opcion multiple usan log-likelihood normalizado por longitud; GSM8K Platinum usa exactitud de respuesta final con hasta 256 tokens generados.

| Benchmark | Setting | Petrel4-340M-15hr | SmolLM2-135M | SmolLM2-360M | LFM2.5-230M-Base | LFM2.5-350M-Base | Olmicro-275M-base | Olmicro-450M-base |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| HellaSwag | 0-shot, acc_norm | 43,5 | 43,7 | 56,6 | 39,3 | 45,2 | 42,0 | 49,2 |
| ARC-Easy | 0-shot, acc_norm | 58,6 | 58,3 | 67,4 | 60,1 | 69,8 | 56,3 | 63,7 |
| ARC-Challenge | 0-shot, acc_norm | 32,6 | 29,0 | 36,9 | 35,4 | 41,3 | 30,4 | 32,6 |
| PIQA | 0-shot, acc_norm | 70,8 | 68,8 | 72,4 | 63,3 | 67,2 | 66,3 | 69,5 |
| OpenBookQA | 0-shot, acc_norm | 34,2 | 33,4 | 36,6 | 33,4 | 35,2 | 31,0 | 32,8 |
| BLiMP | Macro-average, 67 paradigmas | 83,3 | 80,4 | 81,4 | 77,5 | 79,5 | 81,2 | 81,9 |
| GSM8K Platinum | 5-shot CoT, greedy | 5,9 | 1,6 | 4,0 | 21,3 | 23,1 | 3,8 | 26,6 |
| **Media** | | **47,0** | **45,0** | **50,8** | **47,2** | **51,6** | **44,4** | **50,9** |

Lectura rapida: Petrel4-340M-15hr supera a SmolLM2-135M (47,0 frente a 45,0) y a Olmicro-275M-base (44,4), pero queda por debajo de SmolLM2-360M (50,8), LFM2.5-350M-Base (51,6) y Olmicro-450M-base (50,9). Destaca en BLiMP (83,3, el mejor de la tabla) y en PIQA (70,8), y queda muy rezagado en GSM8K Platinum (5,9 frente a 21,3–26,6 de los LFM2.5 y Olmicro-450M). El autor advierte que las puntuaciones de otros harnesses pueden no ser directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,8 GB para los pesos (el repo ocupa 0,8 GB) mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- VRAM estimada en cuantizacion de 8 bits o 4 bits: alrededor de 0,4 GB y 0,2 GB respectivamente, aunque el autor no publica pesos cuantizados; habria que generarlos con herramientas como llama.cpp o bitsandbytes.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090, RTX 5090) es mas que suficiente; tambien funciona en GPU de datacenter (A100, H100) aunque el modelo no las aprovecha.
- Cabe en GPU de consumo: si, en practicamente todas las GPU con al menos 4 GB de VRAM, y tambien en CPU (con cuantizacion) para pruebas.
- Opciones de despliegue: `transformers>=5` con `trust_remote_code=True` (unica via oficial documentada). Al requerir codigo personalizado (`trust-remote-code`), el soporte en vLLM, llama.cpp, Ollama o TGI no esta garantizado y no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de inferencia; por el tamano (~340M) y el contexto corto (2.048 tokens), se espera una latencia muy baja en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media benchmarks (harness del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Petrel4-340M-15hr | 341,7M (403,1M con bigramas) | 2.048 | 47,0 | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | no disponible en la info | 45,0 | no disponible en la info | Hugging Face |
| SmolLM2-360M | 360M | no disponible en la info | 50,8 | no disponible en la info | Hugging Face |
| LFM2.5-230M-Base | 230M | no disponible en la info | 47,2 | no disponible en la info | Hugging Face |
| LFM2.5-350M-Base | 350M | no disponible en la info | 51,6 | no disponible en la info | Hugging Face |
| Olmicro-275M-base | 275M | no disponible en la info | 44,4 | no disponible en la info | Hugging Face |
| Olmicro-450M-base | 450M | no disponible en la info | 50,9 | no disponible en la info | Hugging Face |

En la misma franja de tamano (~350M), SmolLM2-360M, LFM2.5-350M-Base y Olmicro-450M-base superan a Petrel4 en la media global, aunque Petrel4 lidera en BLiMP y PIQA. El punto fuerte diferencial de Petrel4 es su coste de entrenamiento documentado (14,9 h en una RTX 5090) y la publicacion completa de la receta (Token Superposition Training + NorMuon–Aurora).

## Limitaciones y advertencias

- Modelo base en ingles: no esta ajustado a instrucciones ni a chat, por lo que no debe usarse directamente como asistente conversacional sin fine-tuning.
- Sin ajuste de seguridad ni filtrado de salidas: puede generar contenido danino o reproducir texto de entrenamiento.
- Contexto corto (2.048 tokens): insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Solo ingles: no hay soporte multilingue documentado.
- Razonamiento matematico muy debil (GSM8K Platinum 5,9%), muy por debajo de modelos comparables de su tamano.
- Requiere `trust_remote_code=True` y `transformers>=5`: la arquitectura personalizada implica ejecutar codigo del autor, lo que anade un riesgo de seguridad y limita el soporte en frameworks de despliegue estandar.
- Licencia Apache 2.0: permisiva para uso comercial, pero al ser un modelo base sin garantias de calidad, el uso en produccion exige validacion propia.
- Evaluacion limitada: los benchmarks provienen del harness del autor (`urm.benchmarks`, `standard_v1`); el propio autor advierte que las puntuaciones de otros harnesses pueden no ser comparables.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/hudsongouge/Petrel4-340M-15hr
- Paper Token Superposition Training: https://arxiv.org/abs/2605.06546
