# Nacmirek/Kardelen-v0.1-135M-base

## Resumen

Kardelen-v0.1-135M-base es un modelo de lenguaje base (pretrain) de 135,3 millones de parámetros entrenado desde cero especificamente para turco por el desarrollador independiente Nacmirek. Emplea una arquitectura tipo Llama (`LlamaForCausalLM`) con SwiGLU, RMSNorm, RoPE y embeddings atados, y se distribuye unicamente como modelo base, sin ajuste por instrucciones ni formato de chat. Su proposito es servir como punto de partida para fine-tuning y experimentacion con modelos pequenos de lenguaje (SLM) en turco.

El modelo se entreno sobre 5.000 millones de tokens de texto turco procedente de FineWeb-2, un corpus turco de 100B, tesis academicas del repositorio YOK y Wikipedia, con una ventana de contexto de 2.048 tokens y un tokenizador SentencePiece Unigram de 16.384 entradas. Alcanza una perplejidad de 13,86 en un conjunto de validacion privado, lo que resulta razonable para su tamano pero insuficiente para tareas factuales fiables.

Su relevancia actual radica en que cubre un nicho poco atendido: modelos base pequenos y abiertos para turco, con licencia Apache-2.0 sobre los pesos, entrenados de forma reproducible en una sola GPU A100-80GB en aproximadamente 8,5 horas. No obstante, su tamano y su naturaleza de modelo base limitan seriamente su uso directo en produccion sin ajuste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), SwiGLU, RMSNorm, RoPE, embeddings atados |
| Parametros totales | 135.291.648 (135,3M); 122,7M sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (`rope_theta=10000.0`) |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`); compatible con cuantizacion estandar via transformers/llama.cpp, pero no se documentan variantes oficiales |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache-2.0 (solo pesos y configuracion; los datos de entrenamiento tienen sus propias licencias) |
| Formato de pesos | `safetensors` (`model.safetensors`, `bfloat16`) |
| Dimensiones | 16 capas, `hidden_size=768`, 12 cabezas de atencion, `intermediate_size=2304` |
| Tokenizador | SentencePiece Unigram, 16.384 tokens, `byte_fallback=True`, `split_digits=True` |
| Tokens de entrenamiento | 5.000 millones (19.073 pasos, 262.144 tokens/paso) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo Llama, con 16 capas, `hidden_size` de 768, 12 cabezas de atencion y `intermediate_size` de 2304, usando activacion SwiGLU, normalizacion RMSNorm y embeddings atados (tied embeddings) entre entrada y salida. El tokenizador es un SentencePiece Unigram de 16.384 entradas con `byte_fallback` y `split_digits`, entrenado sobre texto turco natural y academico; segun la model card produce una media de 1,70 tokens por palabra (excluyendo puntuacion) en texto turco general.

El entrenamiento se realizo desde cero sobre 5.000 millones de tokens, con una mezcla de FineWeb-2 (`tur_Latn`, 54,6%), el corpus turco de 100B de hasankursun (29,8%), tesis academicas (8,9%), Wikipedia turca (6,0%) y un corpus privado de lengua hablada (0,8%). Se uso AdamW con tasa de aprendizaje de 6e-4 a 6e-5 con decaimiento coseno, 5% de warmup, `weight_decay=0.1` y `grad_clip=1.0`, completandose en aproximadamente 8,5 horas en una unica A100-80GB. No se menciona RLHF, DPO ni ninguna fase de alineacion; se trata estrictamente de un modelo base de pretrain. La model card reporta una perplejidad de 13,86 en un conjunto de validacion privado (14,04 en la validacion de Hugging Face) y un BPB de 0,90.

## Capacidades

- Generacion de texto en turco mediante completado autoregresivo (no es un modelo de chat ni sigue instrucciones sin fine-tuning).
- Modelo base de pretrain: aprende representaciones y distribuciones del lenguaje turco, adecuado como punto de partida para fine-tuning supervisado.
- Capacidad de continuacion de texto con contexto de hasta 2.048 tokens.
- Tokenizacion eficiente para turco con SentencePiece Unigram y `byte_fallback` para simbolos raros.
- No incluye soporte nativo de tool calling ni function calling.
- No incluye modo de razonamiento (thinking mode), vision ni audio.
- Capacidades multilingues limitadas al turco; no se documenta rendimiento en otros idiomas.
- No dispone de soporte de agentes ni razonamiento multi-paso por si mismo.

## Casos de uso

- Fine-tuning supervisado para turco: el modelo sirve como base para ajustar tareas concretas (clasificacion de texto, extraccion de entidades, resumen) con datasets turcos propios, aprovechando su tamano reducido y su licencia Apache-2.0.
- Generacion de texto asistida en turco: completado de frases y parrafos en aplicaciones editoriales o de redaccion, siempre con supervision humana dado el riesgo de alucinacion.
- Experimentacion academica con SLM: permite reproducir y estudiar el entrenamiento de modelos pequenos desde cero en una sola GPU, util para investigacion sobre tokenizacion y mezcla de datos en turco.
- Prototipado rapido en entornos con recursos limitados: su tamano de 135M permite ejecutarlo en CPU o GPUs de consumo para pruebas de concepto de generacion de texto en turco.
- Base para modelos de dominio especifico: ajuste sobre corpus academicos o tecnicos turcos (dado que parte de los datos de entrenamiento provienen de tesis) para tareas de dominio.
- Generacion de datos sinteticos o aumentacion: uso como generador de texto turco para aumentar datasets de entrenamiento de otros modelos, con filtrado posterior.
- Componente en pipelines de NLP turco: extraccion de caracteristicas o puntuacion de perplejidad para filtrado de calidad de corpus turcos.

## Benchmarks y rendimiento

La model card solo reporta metricas de validacion del propio entrenamiento, no benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son:

| Metrica | Valor |
|---|---|
| Perplejidad (held-out privado) | 13,86 |
| Perplejidad (validacion Hugging Face) | 14,04 |
| BPB (bits per byte) | 0,90 |
| Tokens de entrenamiento | 5.000 millones |
| Tokens por palabra (turco, sin puntuacion) | 1,70 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 0,27 GB de pesos, mas overhead de activaciones y cache KV para 2.048 tokens; en la practica cabe en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna; el modelo se entreno en una A100-80GB pero para inferencia basta una RTX 3060, RTX 4090, T4 o incluso CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (referencia oficial), `text-generation-inference` (etiqueta `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no se documenta oficialmente).
- Latencia y throughput estimados: no disponibles; al ser un modelo de 135M, el throughput deberia ser alto en GPU y aceptable en CPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kardelen-v0.1-135M-base | 135,3M | 2.048 | Turco | Apache-2.0 | Base, entrenado desde cero para turco |
| SmolLM-135M | 135M | 2.048 | Ingles (principalmente) | Apache-2.0 | Base/instruct, ecosistema amplio |
| Qwen2.5-0.5B | 494M | 32.768 | Multilingue | Apache-2.0 | Mayor tamano y contexto, incluye turco parcialmente |
| TinyLlama-1.1B | 1,1B | 2.048 | Ingles (principalmente) | Apache-2.0 | Mayor tamano, no especifico de turco |

No se dispone de comparaciones de rendimiento directas entre Kardelen y estos modelos en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales. Los modelos citados son alternativas genericas de la misma categoria de SLM, no necesariamente especializadas en turco.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones sin fine-tuning previo.
- Con 135M de parametros tiende a inventar hechos, fechas y cifras; no es fiable para tareas factuales.
- Puede reproducir sesgos y errores presentes en los datos web de entrenamiento (FineWeb-2, corpus turco, Wikipedia).
- Solo soporta turco; no se documenta capacidad en otros idiomas.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- La licencia Apache-2.0 cubre solo los pesos y la configuracion; los datos de entrenamiento tienen licencias propias (ODC-By, CC-BY-4.0, CC-BY-SA-3.0/GFDL, etc.) y no se redistribuyen, lo que puede afectar a usos comerciales que requieran reproducir el entrenamiento.
- El corpus privado de lengua hablada no se redistribuye, lo que limita la reproducibilidad exacta del entrenamiento.
- No se han publicado evaluaciones de seguridad, sesgo ni toxicidad; se recomienda auditoria antes de cualquier despliegue en produccion.
- El tokenizador divide algunos simbolos ASCII raros y saltos de linea en tokens de byte, lo que puede afectar a tareas con mucho codigo o formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nacmirek/Kardelen-v0.1-135M-base
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset turkish-corpus-100b: https://huggingface.co/datasets/hasankursun/turkish-corpus-100b
- Dataset turkish-academic-theses-dataset: https://huggingface.co/datasets/umutertugrul/turkish-academic-theses-dataset
- Dataset Wikipedia (turco): https://huggingface.co/datasets/wikimedia/wikipedia
- Paper, blog o repositorio adicional: no disponible
