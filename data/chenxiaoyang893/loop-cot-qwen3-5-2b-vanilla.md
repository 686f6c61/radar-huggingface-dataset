# chenxiaoyang893/Loop-CoT-Qwen3.5-2B-Vanilla

## Resumen
Loop-CoT-Qwen3.5-2B-Vanilla es un checkpoint de razonamiento de 1.880 millones de parametros derivado de Qwen3.5-2B-Base, publicado por Xiaoyang Chen y colaboradores como parte del estudio "Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?". El modelo aplica un ajuste supervisado (SFT) sobre cadenas de razonamiento largas (long-CoT) para el subconjunto de matematicas del dataset SII-GAIR-NLP/801, manteniendo la espina dorsal original de 24 capas sin bucles.

Se trata de la variante "Vanilla" del protocolo experimental Metodo 2 (Non-Looped Backbone, Single-Pass Vanilla SFT), es decir, el control frente a los modelos con bucle interno evaluados en el paper. Es relevante porque sirve como linea base reproducible para medir si arquitecturas con "looping" reducen realmente la longitud del razonamiento sin degradar precision, y porque todas las recetas (datos, hiperparametros, semilla) estan documentadas.

El modelo se distribuye en safetensors con precision bfloat16 (repositorio de 3,8 GB) bajo licencia Apache 2.0 y solo esta orientado a ingles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 24 capas, sin bucles (text backbone Qwen3.5, tipo qwen3_5_text); lineage looped-transformer como objeto de estudio del paper |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible como limite declarado de arquitectura; entrenamiento sobre razonamientos con L <= 32.768 tokens y evaluacion con max_tokens=32.768 |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bfloat16, por lo que en la practica es convertible a formatos estandar (bfloat16/fp16, GGUF/INT8-INT4) mediante herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El backbone es el Qwen3.5-2B-Base estandar de 24 capas, sin ninguna capa repetida ni bucle iterativo en inferencia: el modelo ejecuta una unica pasada ("1x core pass"). El tag `looped-transformer` procede del marco del estudio, no de una modificacion arquitectonica en esta variante concreta.

El ajuste se realizo con SFT sobre el subconjunto de matematicas de `SII-GAIR-NLP/801` filtrado a respuestas con longitud L <= 32.768 tokens, con una particion disjunta por problema (13.324 de entrenamiento / 656 de validacion / 1.304 de test). Se entrenaron 5 epocas con batch global de 128, AdamW y scheduling coseno de LR 4e-5 a 4e-6, con 10 pasos de warmup y semilla 42. No se documenta en la informacion disponible el uso de RLHF, DPO ni RL con verificacion; el proceso es exclusivamente SFT.

## Capacidades
- Generacion de cadenas de razonamiento largas (long-CoT) orientadas a problemas de matematicas, con respuestas de varias decenas de miles de tokens en la evaluacion.
- Razonamiento matematico competitivo: resuelve problemas tipo AIME, HMMT e IMO-Ans bajo evaluacion con verificacion simbolica (`math-verify==0.8.0`).
- Razonamiento cientifico de opcion multiple (evaluado en GPQA-D).
- Activacion implicita de modo de razonamiento por prompt: el modelo produce trazas de pensamiento extensas segun el formato de instruccion recibido; la model card no describe etiquetas think ni un modo de control explicito.
- Generacion de texto en ingles y seguimiento de instrucciones basicas heredadas del backbone Qwen3.5-2B-Base.
- Tool calling / function calling: no disponible (no documentado en la informacion proporcionada).
- Uso como agente y razonamiento multi-paso con herramientas: no disponible (no documentado).
- Capacidades multilingues: limitadas a ingles (idioma declarado: en).
- Capacidades especiales (vision, audio, decodificacion especulativa): no disponibles.

## Casos de uso
- Linea base de investigacion en razonamiento: el modelo es el control sin bucles de 16 checkpoints del paper; se usa para comparar precision y longitud media de cadena de pensamiento contra variantes con loop, bajo receta identica.
- Generacion de datos sinteticos de razonamiento matematico: su salida long-CoT verificable con math-verify permite curar trayectorias de solucion largas (hasta 32.768 tokens) para destilar o reetiquetar datasets de matematicas.
- Clasificacion y resolucion de problemas de concurso en entornos de evaluacion: encaja en pipelines de benchmark tipo AIME/HMMT con avg@k y comprobacion simbolica, donde su coste de 1,88B parametros permite ejecutar muchas muestras en paralelo.
- Servicio local de tutorizacion matematica en ingles: al ser un modelo denso de 1,88B en bfloat16 (unos 3,8 GB en disco) cabe en GPU de consumo y puede desplegarse para resolver y explicar problemas paso a paso en entornos educativos.
- Estudio de degradacion por longitud de contexto: con trazas que promedian 25.815 tokens, sirve para medir coste de atencion, KV-cache y latencia en inferencia de razonamiento largo en motores como vLLM o llama.cpp.
- Investigacion sobre sobre-razonamiento (overthinking): permite cuantificar cuantos tokens se gastan de mas en problemas faciles frente a la ganancia real de precision, comparando su longitud media con la de las variantes con bucle.
- Prototipado docente/CI de pipeline de evaluacion: integrable via `transformers` (AutoModelForCausalLM + AutoTokenizer) y evaluado con `math-verify`, como ejemplo reproducible de reproduccion de tablas del paper.

## Benchmarks y rendimiento
Evaluado con `temperature=1.0`, `top_p=0.7`, `max_tokens=32.768`, 8.720 trayectorias en 6 benchmarks, correccion con `math-verify==0.8.0` (tablas 1 y 2 del paper).

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6 benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precision (%) | 31,77 | 19,90 | 22,08 | 21,97 | 15,12 | 41,29 | 25,36 % |
| Longitud media (tokens) | 24.267 | 27.254 | 27.358 | 26.714 | 29.375 | 19.922 | 25.815 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la model card; las tablas del paper completas (con las variantes con bucle) no estan incluidas en los datos proporcionados.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: ~3,8 GB solo para pesos; con KV-cache para contextos de 32.000 tokens el consumo crece de forma notable segun la longitud del razonamiento generado.
- GPU recomendadas: H100/A100 para evaluacion masiva con contexto completo de 32.768 tokens; cualquier GPU con >=16 GB (RTX 4090, L40S) para ejecucion interactiva con un unico prompt.
- GPU de consumo: cabe en tarjetas con >=8-12 GB en el caso de cuantizacion INT8/INT4 via llama.cpp/GGUF; en bfloat16 con contextos de 30.000 tokens es ajustado en 8 GB y comodo a partir de 16 GB.
- Opciones de despliegue: `transformers` (receta oficial de la model card), vLLM y TGI para servir con batching, llama.cpp/Ollama para cuantizacion GGUF (conversion no publicada por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada; por dimension (1,88B) y longitudes medias de 25.815 tokens, el coste dominante sera el prefill/decode del razonamiento, no los pesos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-CoT-Qwen3.5-2B-Vanilla | 1,88 B (denso) | Entrenado/evaluado hasta 32.768 tokens; limite arquitectonico no disponible | Macro 6 benchmarks 25,36 %; AIME26 31,77 %; GPQA-D 41,29 % | Apache 2.0 | Hugging Face (autor chenxiaoyang893) |
| Qwen3.5-2B-Base | 2 B (backbone base) | no disponible | no disponible (modelo base sin ajuste CoT) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| Otras variantes Loop-CoT publicadas en el mismo paper | no disponible individualmente | no disponible | no disponible (tablas 1 y 2 del paper no incluidas) | Apache 2.0 segun el mismo release | No disponible en la informacion proporcionada |

## Limitaciones y advertencias
- Sesgos: heredados del backbone Qwen3.5-2B-Base y de un dataset de matematicas; riesgo de sesgo estadistico y de sobrerrepresentacion de estilo/solucion de problemas de concurso.
- Alucinacion: el modelo genera cadenas de hasta ~32.000 tokens; la verificacion simbolica es imprescindible porque puede producir pasos plausibles pero incorrectos, especialmente en GPQA-D (41,29 %) y problemas no matematicos.
- Cobertura de idioma: solo ingles declarado; no hay evaluacion ni garantia en castellano u otros idiomas.
- Limitaciones de contexto: el entrenamiento filtra respuestas a L <= 32.768 tokens; no hay documentacion sobre la longitud de contexto nativa del backbone ni como se extrapola mas alla.
- Licencia: Apache 2.0, permite uso comercial sin restricciones adicionales conocidas; conviene verificar los terminos del dataset `SII-GAIR-NLP/801` si se reentrena o redistribuye con datos derivados.
- Enfoque experimental: es una variante "Vanilla" sin bucles dentro de un benchmark de investigacion; su volumen de uso (0 descargas, 0 likes) y su fecha de publicacion (2026-12-31) implican ausencia de validacion comunitaria y de pruebas de produccion.
- Riesgo de sobre-razonamiento: la longitud media de 25.815 tokens implica coste computacional alto y latencia elevada, incluso en problemas donde la respuesta es corta.
- No dispone de capacidades de tool calling, vision ni agente documentadas, por lo que no es adecuado como modelo de proposito general en agentes.
- Cuidado con la identificacion de la arquitectura: pese al tag `looped-transformer`, este checkpoint no aplica bucles; no asumir su comportamiento como el de los modelos recurrentes/looped del paper.

## Enlaces
- Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Qwen3.5-2B-Vanilla
- Paper (arXiv): https://arxiv.org/abs/2612.45939
- Codigo: https://github.com/Lankshdj/Loop
- Dataset: SII-GAIR-NLP/801 (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
