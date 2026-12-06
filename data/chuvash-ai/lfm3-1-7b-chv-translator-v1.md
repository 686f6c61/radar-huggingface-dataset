# chuvash-ai/LFM3-1.7B-chv-translator-v1

## Resumen

LFM3-1.7B-chv-translator-v1 es un modelo de traduccion bidireccional ruso-chuvasio (ru ↔ cv) desarrollado por chuvash-ai mediante ajuste fino del modelo base LiquidAI/LFM3-1.7B-Base. El chuvasio es una lengua turquica minoritaria de la region del Volga, hablada por unas 700.000 personas, con escasa representacion en corpus de alta calidad y tokenizadores de modelos multilingues. Este modelo aborda ese deficit con un tokenizador extendido y un pipeline de entrenamiento especificamente disenado para el par de idiomas.

La innovacion principal es la extension del vocabulario con 258 tokens BPE adicionales (las letras ӑ, ӗ, ҫ, ӳ y 250 merges frecuentes), que mejora la compresion del texto chuvasio de 1,46 a 2,32 caracteres por token sin alterar la tokenizacion del ruso. Los nuevos embeddings se escriben en filas libres del checkpoint (ids 125033-127999), evitando `resize_token_embeddings` y manteniendo el `lm_head` atado.

Con 1.728.801.536 parametros y un tamano de repositorio de 3,5 GB, es un modelo compacto orientado a traduccion especializada. Su relevancia radica en ofrecer una calidad verificable (chrF++ 40,70 ru→cv y 38,56 cv→ru) para un idioma de bajos recursos, con cuantizaciones GGUF listas para LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer, arquitectura propietaria de LiquidAI; requiere `trust_remote_code`) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (GGUF); bfloat16 en safetensors |
| Idiomas soportados | ru, cv (chuvasio) |
| Licencia | LFM Open License v1.0 (heredada del modelo base) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base, un transformer de 1,7 mil millones de parametros con arquitectura LFM3 que requiere codigo personalizado (`trust_remote_code=True`). El pipeline de entrenamiento consta de varias fases: descarga y limpieza de 1,4 millones de pares, reserva de un conjunto de test sellado con sha256, extension del vocabulario mediante merges BPE, entrenamiento continuado (CPT) sobre un corpus monolingue chuvasio de 3,1 millones de lineas y ajuste supervisado (SFT) sobre el corpus paralelo chuvash-ai/chuvash-ru-parallel-reviewed (1,24 millones de pares revisados por LLM).

La extension del tokenizador es la innovacion tecnica mas destacable: anade 258 tokens BPE sin modificar ningun id del ruso, y los nuevos embeddings se inicializan con una estrategia "russified" en filas libres del checkpoint. Se utiliza la plantilla de chat de LFM3 con traza de pensamiento vacia (`enable_thinking=false`), de modo que el modelo nunca emite etiquetas think. La direccion de traduccion se controla mediante la instruccion en ruso del mensaje de usuario, que debe mantenerse literalmente en ruso porque es el formato exacto de entrenamiento.

## Capacidades

- Traduccion bidireccional ruso ↔ chuvasio con instruccion explicita en ruso.
- Generacion de texto condicionada por plantilla de chat LFM3.
- Manejo de conversaciones de un solo turno orientadas a traduccion (no es un modelo generalista).
- Nivel conversacional A1-A2 verificado en una bateria de 36 frases cotidianas (aproximadamente 30 sin errores, 1 error grave, 4 incidencias menores).
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso (la traza de pensamiento se desactiva por defecto).
- Capacidad multilingue limitada a ru y cv; sin vision ni audio.
- No emite etiquetas think en ninguna circunstancia.

## Casos de uso

- Traduccion de documentacion administrativa: el modelo puede traducir textos oficiales ruso-chuvasio en entornos de gobierno regional o servicios publicos, aprovechando el corpus paralelo revisado por LLM sobre el que fue entrenado.
- Localizacion de interfaces y contenidos web: integrado en un pipeline con `transformers` y `do_sample=False`, permite traducir cadenas de UI y articulos de blog al chuvasio con instruccion fija en el system prompt.
- Atencion al ciudadano en chuvasio: desplegado en LM Studio o como endpoint compatible, permite a hablantes de chuvasio formular consultas y recibir respuestas en ruso, o viceversa, con latencia baja gracias al tamano de 1,7B.
- Preservacion linguistica y digitalizacion: traduccion de materiales educativos y literarios para comunidades chuvasas, con cuantizacion Q4_K_M ejecutable en hardware modesto.
- Investigacion en lenguas de bajos recursos: sirve como referencia reproducible para estudiar el impacto de la extension de vocabulario BPE en la calidad de traduccion de idiomas turquicos minoritarios.
- Traduccion asistida en entornos sin conectividad: la version GGUF Q4_K_M cabe en equipos de consumo y puede ejecutarse en local con LM Studio 2.65.1 o superior, util en escuelas rurales o trabajo de campo.
- Generacion de subtitulos y transcripciones bilingues: combinado con un ASR ruso, permite producir subtitulos en chuvasio para contenido audiovisual regional.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| chrF++ ru → cv (greedy, repetition_penalty 1.08, word_order=2) | 40,70 |
| chrF++ cv → ru (mismo protocolo) | 38,56 |
| Bateria A1-A2 (36 frases) | ~30 impecables, 1 error grave, 4 incidencias menores |

Nota del autor: los resultados no son directamente comparables con LFM3-1.7B-chv-v2 (34,89/35,10) porque emplean un conjunto de test y protocolo distintos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 3,5 GB de pesos mas overhead de activaciones y cache KV (dependiente de la longitud de contexto, no documentada).
- VRAM estimada en Q8_0: aproximadamente 1,8-2 GB; en Q6_K: aproximadamente 1,5 GB; en Q4_K_M: aproximadamente 1,1-1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16 (RTX 3060, RTX 4060, A10); para Q4_K_M basta con 2 GB (GTX 1650, iGPU modernas).
- Cabe en GPU de consumo: si, en RTX 3060/4060/4090 y en equipos con 8 GB o mas de VRAM sin problema.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; llama.cpp / LM Studio 2.65.1+ (arquitectura `lfm3`); endpoints compatibles. vLLM y TGI no estan documentados para esta arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-chv-translator-v1 | 1,73B | no disponible | Traduccion ru ↔ cv | LFM Open License v1.0 | HF + GGUF |
| chuvash-ai/LFM3-1.7B-chv-v2 | 1,7B (aprox.) | no disponible | Traduccion ru ↔ cv (version previa) | LFM Open License v1.0 | HF |
| LiquidAI/LFM3-1.7B-Base | 1,7B (aprox.) | no disponible | Modelo base generalista | LFM Open License v1.0 | HF |
| NLLB-200 (variante cv) | 600M-54B (segun variante) | 512 tokens | Traduccion multilingue | CC-BY-NC 4.0 | HF |

La comparacion con NLLB-200 es relevante porque cubre chuvasio entre sus 200 idiomas, pero su licencia no comercial limita el uso en produccion. El modelo de chuvash-ai ofrece licencia LFM Open v1.0, que permite uso comercial bajo condiciones, y una calidad declarada superior en el par ru ↔ cv, aunque con protocolos de evaluacion no directamente comparables.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en traduccion ru ↔ cv; no es adecuado para generacion general, codigo ni matematicas.
- Sin instruccion explicita en ruso, el modelo repite la entrada en lugar de traducir.
- Las cadenas de instruccion deben permanecer literalmente en ruso («Переведи на чувашский язык.» / «Переведи на русский язык.»); traducciones o variaciones pueden degradar el comportamiento.
- Riesgo de alucinacion en frases idiomaticas o terminologia tecnica no cubierta por el corpus de entrenamiento (se documento un error grave en la bateria A1-A2: «Который час?»).
- La licencia LFM Open License v1.0 impone condiciones al uso comercial; es necesario revisar el texto completo en liquid.ai antes de desplegar en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar antes de usar en entornos sensibles.
- La longitud de contexto no esta documentada, lo que dificulta planificar traduccion de documentos largos.
- El conjunto de test es pequeno (500 pares) y el modelo tiene pocas descargas (75) y ningun like, por lo que la validacion comunitaria es practicamente nula.
- No se han publicado evaluaciones independientes ni comparaciones con sistemas comerciales de traduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chuvash-ai/LFM3-1.7B-chv-translator-v1
- Cuantizaciones GGUF: https://huggingface.co/chuvash-ai/LFM3-1.7B-chv-translator-v1-GGUF
- Version previa: https://huggingface.co/chuvash-ai/LFM3-1.7B-chv-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Dataset paralelo: https://huggingface.co/datasets/chuvash-ai/chuvash-ru-parallel-reviewed
- Licencia LFM Open v1.0: https://liquid.ai/lfm-open-license
