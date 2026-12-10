# dheeyantra/dhee-pravega-atom-it-v2

## Resumen

Dhee-Pravega-Atom-IT v2 es un modelo de lenguaje de 708 millones de parametros desarrollado por dheeyantra, construido integramente desde cero (arquitectura, tokenizer, corpus de preentrenamiento y pesos propios, sin reutilizar pesos preentrenados de terceros). Se trata de un transformer decoder-only de tipo denso, no MoE, con 28 capas, hidden size 1.280 y un vocabulario de 176.739 piezas SentencePiece. Su principal diferenciador es el enfoque multilingue en lenguas indias: cubre 13 idiomas indios (asames, bengali, gujarati, hindi, kannada, malayo, marathi, odia, punyabi, sanscrito, sindhi, tamil y telugu) junto con ingles, arabe, espanol, frances, aleman, ruso y, como novedad en v2, malayo, tailandes, indonesio, vietnamita y chino, hasta 23 idiomas.

La version v2 amplia el tokenizer de 128.006 a 176.739 piezas, anade 27,5B tokens adicionales de preentrenamiento sobre las cinco lenguas nuevas (unos 2,5B por idioma) y amplia el conjunto de instrucciones a 1,37M conversaciones (614M tokens). El modelo esta afinado especificamente para function calling y tool use, con soporte de dialogos multi-turno y llamadas a herramientas en 13 lenguas indias.

Es relevante ahora porque demuestra que un modelo de menos de 1.000 millones de parametros, entrenado desde cero y orientado a dispositivos (on-device), puede cubrir un espacio linguistico tradicionalmente desatendido y ademas ofrecer capacidades de agente con llamadas a funciones. No obstante, el autor lo etiqueta explicitamente como research preview, no apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (DheeForCausalLM), con reordered sublayer norms, per-head QK-norm y plumbing de atencion local:global |
| Parametros totales | 707.995.648 (embeddings 226,2M, 32%) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repo ocupa 2,8 GB) |
| Idiomas soportados | 23: as, bn, gu, hi, kn, ml, mr, or, pa, sa, sd, ta, te, en, ar, es, fr, de, ru, ms, th, id, vi, zh |
| Licencia | dhee-research-only-v1.0 (research only; ver LICENSE) |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 28 capas, hidden size 1.280, atencion con grouped-query attention (10 cabezas de query y 2 de KV, head dim 128), MLP SwiGLU de 3.456, RoPE con theta 1.000.000, RMSNorm y embeddings de entrada/salida atados. Incorpora tres tecnicas de estabilizacion y eficiencia tomadas de trabajos publicados con licencia permisiva: reordered sublayer norms (norma aplicada a la salida de cada subcapa dentro del residual, al estilo OLMo-2), per-head QK-norm (normalizacion RMS independiente de queries y keys por cabeza, al estilo Qwen3, que mantuvo el logit maximo de atencion en torno a 14 durante el preentrenamiento) y el intercalado de atencion local:global al estilo Gemma-3 (5:1), aunque en esta release todas las capas ejecutan atencion completa. El tokenizer es SentencePiece de 176.733 piezas mas 6 tokens de control (sys, user, assistant, tool_call, tool_result, end), con IDs que difieren de v1 y deben leerse de specials.json.

El preentrenamiento se realizo en dos fases. Las etapas 0 y 1 (compartidas con dhee-pravega-og-atom) supusieron 93.231 pasos y 48,9B tokens sobre un corpus de 30,0B tokens en 18 idiomas, con inicializacion aleatoria, optimizadores Muon + AdamW y schedules Warmup-Stable-Decay. Despues se amplio el tokenizer de 128.000 a 176.733 piezas conservando las filas de embedding existentes e inicializando las nuevas, y se continuo el preentrenamiento durante 52.452 pasos de 524.288 tokens (27,5B tokens) sobre una mezcla de 23 idiomas con estado del optimizador reiniciado; cada lengua nueva recibio 3x el peso de muestreo de una establecida (~2,5B tokens por idioma), con pico de LR 3e-4 decaido a 3e-5. El afinado de instrucciones y tool calling uso 1,37M conversaciones multi-turno (614M tokens, 297M supervisados en turnos del asistente), incluyendo dialogos de function calling en 13 lenguas indias, el dataset ToolACE (16.134 esquemas de herramientas distintos) en ingles y otros 17 idiomas, un corpus agentico en ingles y conjuntos correctivos verificados (cambio de idioma a mitad de conversacion, no repetir turnos previos y llamadas a herramientas consecutivas). La perdida se calculo solo sobre turnos del asistente, con Muon + AdamW a 1/6 del LR pico del preentrenamiento, 3% de warmup, decaimiento coseno a 1e-5 y z-loss 1e-4, durante 3 epocas (14.109 pasos de 131.072 tokens, 1,85B tokens). Este checkpoint corresponde al paso 9.200 (final de la epoca 2), el de menor perdida en held-out (0,322).

## Capacidades

- Generacion de texto multilingue en 23 idiomas, con enfasis en 13 lenguas indias.
- Razonamiento y respuesta conversacional multi-turno.
- Function calling y tool use: emite listas JSON de llamadas a funciones delimitadas por los tokens tool_call y tool_result, con esquemas definidos en el system prompt.
- Soporte de agentes y razonamiento multi-paso con llamadas a herramientas consecutivas (back-to-back tool calls) y consumo de resultados de herramienta.
- Manejo de cambio de idioma a mitad de conversacion en ambos sentidos (corpus correctivo sobre 11 idiomas).
- Capacidad de no repetir turnos previos (correccion explicita en el conjunto de instrucciones).
- Capacidades multilingues ampliadas en v2: malayo, tailandes, indonesio, vietnamita y chino.
- Orientacion a despliegue on-device por su tamano (708M).
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Asistente de atencion al cliente en lenguas indias: el modelo puede gestionar conversaciones multi-turno en hindi, tamil, bengali u otras lenguas indias y cambiar de idioma si el usuario lo hace, gracias al corpus correctivo de cambio de idioma; adecuado para mercados regionales donde los modelos grandes no cubren bien estas lenguas.
- Agente de consulta a APIs con function calling: permite definir esquemas de herramientas en el system prompt y obtener listas JSON de llamadas, integrable en flujos de automatizacion de back-office (consultas de pedidos, reservas, soporte interno).
- Despliegue on-device en moviles o dispositivos embebidos: con 708M de parametros y ~1,4 GB en bf16, es viable en hardware con recursos limitados para tareas de asistente local sin conexion.
- Prototipado de investigacion en PLN para lenguas de bajos recursos: sirve como base para estudiar tokenizacion, multilingue y tool use en idiomas como sanscrito, odia o sindhi, donde escasean modelos abiertos.
- Traduccion y parafraseo asistido entre lenguas indias e ingles: util para preprocesar o enriquecer contenidos multilingues en pipelines de datos.
- Evaluacion de agentes en entornos simulados: su soporte de llamadas consecutivas y de resultados de herramienta permite construir bancos de prueba de razonamiento multi-paso en 23 idiomas.
- Generacion de dialogos de soporte tecnico con contexto de hasta 8.192 tokens: suficiente para historiales de conversacion e instrucciones de sistema con varios esquemas de herramientas.

## Benchmarks y rendimiento

La model card unicamente reporta una metrica de tool calling sobre herramientas desconocidas (media de 18 idiomas): acierto de herramienta correcta 0,71 y argumentos exactos 0,47 en v2, frente a 0,65 y 0,39 en v1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | v1 (atom-it-rp) | v2 (este modelo) |
|---|---|---|
| Herramienta correcta (herramientas desconocidas, media 18 idiomas) | 0,65 | 0,71 |
| Argumentos exactos (herramientas desconocidas, media 18 idiomas) | 0,39 | 0,47 |
| Perdida en held-out (paso 9.200) | no disponible | 0,322 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,4 GB en bf16 (pesos); en cuantizacion de 8 bits en torno a 0,8-1 GB y en 4 bits en torno a 0,5-0,7 GB, mas overhead de activaciones y cache KV (no publicado por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con 4-8 GB de VRAM es suficiente en bf16 o cuantizado; para mayor throughput, A100 o H100 no son necesarias por tamano, pero aceleran el serving por lotes.
- Cabe en GPU consumer: si, incluidas RTX 3060/4060 (8 GB), RTX 4090 y GPUs integradas con suficiente memoria compartida; tambien en CPU.
- Opciones de despliegue: transformers (libreria nativa, requiere custom_code), y por tamano es candidato a llama.cpp, Ollama o vLLM, aunque el autor no documenta conversion a GGUF ni soporte verificado en esos runtimes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Dhee-Pravega-Atom-IT v2 | 708M | 8.192 | 23 (13 indias) | research only | Tool calling, entrenado desde cero |
| Dhee-Pravega-Atom-IT v1 | 645,6M | no disponible | 18 | research only | Predecesor directo, sin las 5 lenguas nuevas |
| Qwen3 (variante pequena) | no disponible | no disponible | multilingue | licencia permisiva | Referencia arquitectonica (per-head QK-norm); datos concretos no disponibles en esta ficha |
| Gemma-3 (variante pequena) | no disponible | no disponible | multilingue | licencia permisiva | Referencia arquitectonica (atencion local:global); datos concretos no disponibles en esta ficha |

No se dispone de comparativas de rendimiento publicadas frente a modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Research preview: el autor indica explicitamente que no esta pensado para produccion.
- Licencia dhee-research-only-v1.0: uso restringido a investigacion; no se autoriza uso comercial segun la denominacion de la licencia (consultar LICENSE para el detalle legal).
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de robustez frente a alucinaciones.
- Sesgos conocidos: no documentados; el corpus multilingue y el conjunto de instrucciones pueden introducir sesgos linguisticos y culturales no medidos.
- Limitaciones de contexto: ventana de 8.192 tokens; conversaciones o documentos mas largos requieren truncado o troceado.
- Cobertura desigual entre idiomas: las cinco lenguas nuevas recibieron ~2,5B tokens cada una, frente a las 18 originales con mas volumen; el rendimiento puede ser inferior en esas lenguas.
- Dependencia de custom_code: requiere cargar el modelo con codigo propio (DheeForCausalLM) y leer los IDs de tokens de control de specials.json, ya que difieren de v1.
- Sin benchmarks estandar publicados: no hay evidencia publica de rendimiento en MMLU, HumanEval o GSM8K que permita comparar con alternativas.
- No se documentan capacidades de vision, audio ni modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dheeyantra/dhee-pravega-atom-it-v2
- Modelo base (pravega-atom-v2): https://huggingface.co/dheeyantra/pravega-atom-v2
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Licencia (LICENSE en el repo): https://huggingface.co/dheeyantra/dhee-pravega-atom-it-v2/blob/main/LICENSE
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
