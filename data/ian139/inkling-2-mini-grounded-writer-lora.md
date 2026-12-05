# ian139/inkling-2-mini-grounded-writer-lora

## Resumen

Inkling-2-Mini Grounded Writer LoRA es un adaptador PEFT de tipo LoRA desarrollado por el usuario ian139 sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer de mezcla de expertos (MoE) con 26.400 millones de parametros totales y aproximadamente 5.400 millones activos. El adaptador, de solo 67 MB y 17,5 millones de parametros entrenables (un 0,066 % de los pesos del modelo base), se ha entrenado especificamente para generar texto largo, respuestas cortas de preguntas y respuestas y JSON plano del tipo `{id: answer}` utilizando exclusivamente hechos presentes en el material de referencia proporcionado, sin importar herramientas, cifras o afirmaciones no verificadas del enunciado.

El problema que resuelve es el de la generacion "anclada" (grounded generation): evitar que el modelo invente datos, cifras, fechas o entidades cuando se le pide redactar a partir de un corpus de referencia. Para ello se combino un SFT sobre 1.420 ejemplos sinteticos de autodestilacion del propio Inkling-2-Mini con una fase de GRPO determinista de 60 pasos, con recompensas implementadas en Python puro (sin juez LLM), entrenada en una unica A100-80GB en aproximadamente 6,5 horas.

La relevancia actual radica en que demuestra que un adaptador diminuto entrenado solo sobre las 120 proyecciones de atencion en BF16 puede mejorar de forma medible la fidelidad factual de un MoE grande sin tocar sus expertos cuantizados (NVFP4/MXFP8), abaratando el despliegue y permitiendo su uso en Apple Silicon mediante oMLX. El adaptador esta publicado con licencia Apache 2.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con atencion completa; adaptador aplicado solo a proyecciones de atencion |
| Parametros totales | 17,5 M en el adaptador (modelo base: 26,4 B) |
| Parametros activos | Aproximadamente 5,4 B en el modelo base MoE (no disponible para el adaptador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base con expertos en NVFP4/MXFP8 y atencion en BF16; el adaptador se fusiona en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); script `merge_lora_to_native.py` para fusion in-place |

## Arquitectura y entrenamiento

El adaptador es un LoRA con `r=32`, `lora_alpha=64` y `dropout=0.05` aplicado exclusivamente a las 120 proyecciones de atencion en BF16 del modelo base (24 capas x 5 tensores). El modelo base Inkling-2-Mini es un MoE de 26,4 B totales con unos 5,4 B activos, cuyos expertos enrutados permanecen en NVFP4/MXFP8; el adaptador no los toca, ni la torre de vision, ni `mtp.safetensors`. La fusion se realiza in-place en unos 5 segundos mediante `merge_lora_to_native.py`, sin re-cuantizar los expertos.

El entrenamiento consta de dos fases. Primero, un SFT sobre 1.420 ejemplos construidos a partir de 250 perfiles sinteticos (sin solapamiento train/val) y 1.710 rollouts de dos pasos del propio Inkling-2-Mini, de los que 1.093 pasaron los filtros; se reservaron 129 ejemplos para validacion y 1.545 prompts para GRPO. Despues, una fase de GRPO determinista de 60 pasos con recompensas en Python puro que penalizan fugas de entidades fuera del contexto, numeros y fechas no atestiguados, placeholders entre corchetes (-3,0) y rechazos que rompen el personaje (-3,0), ademas de modelar longitud y especificidad; la divergencia KL se mantuvo en 0,009-0,014. Una innovacion destacable es la supervision de trazas cortas de verificacion en el canal de razonamiento con `reasoning_effort="low"`: entrenar sin ese canal hacia que el modelo emitiera cero tokens de pensamiento y bajaba a 4,23-5,33/10, mientras que preservarlo subio la puntuacion +1,28.

## Capacidades

- Generacion de texto largo anclado a material de referencia, con control explicito para no importar herramientas, cifras o entidades no presentes en la fuente.
- Respuestas cortas de preguntas y respuestas (Q&A) fundamentadas en el contexto proporcionado.
- Salida en JSON plano con formato `{id: answer}`, adecuada para pipelines automaticos.
- Modo de razonamiento (thinking) con `reasoning_effort="low"`, con trazas de verificacion cortas que el adaptador preserva.
- Capacidad multimodal heredada del modelo base (carga mediante `AutoModelForMultimodalLM` y presencia de torre de vision), aunque el adaptador no modifica esa torre.
- Modo hibrido de dos pasos: una comprobacion regex barata marca aproximadamente el 31 % de los borradores para una segunda pasada de verificacion contra la fuente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Redaccion de informes tecnicos a partir de documentacion interna: el adaptador genera texto largo usando solo los hechos del material de referencia, lo que reduce el riesgo de introducir cifras o entidades inventadas en entregables corporativos.
- Generacion de fichas de producto o resumenes de catalogo: dado un brief y una ficha fuente, produce descripciones estructuradas sin importar especificaciones no verificadas del brief, algo critico en e-commerce y catalogos regulados.
- Respuestas de Q&A sobre bases de conocimiento: el modelo responde preguntas cortas ancladas al contexto, adecuado para asistentes internos donde la trazabilidad factual es requisito.
- Extraccion y normalizacion a JSON: la salida `{id: answer}` permite integrar el modelo en pipelines ETL o de anotacion donde se necesita estructura fija y contenido verificado.
- Verificacion de borradores en flujos editoriales: el modo hibrido marca automaticamente borradores sospechosos (aproximadamente el 31 %) para una segunda pasada, util en revision de contenidos cientificos o financieros.
- Despliegue local en Apple Silicon: con oMLX 0.8.2 y el adaptador fusionado, se obtiene una latencia de 14 s en modo de un paso y 21 s en modo hibrido, lo que permite prototipado y uso en estaciones de trabajo sin GPU dedicada.
- Servicio de generacion en vLLM: el adaptador fusionado se sirve con `--reasoning-parser inkling`, `reasoning_effort: "low"`, `temperature: 0.25-0.3` y `max_tokens: 3072`, apropiado para APIs internas de redaccion anclada.

## Benchmarks y rendimiento

Evaluacion sobre una suite ciega de 39 items (20 documentos largos anclados y 19 Q&A abiertas) juzgada a ciegas por `claude-opus-5-5:medium`; las cifras del LoRA y de la nube son medias de 3 ejecuciones (117 generaciones cada una).

| Modelo | Alojamiento | Long-form (/10) | Inventados /20 | Q&A abierta (/10) | Inventados /19 | Global (/10) |
|---|---|---:|---:|---:|---:|---:|
| Ternary-Bonsai-2-9B (2-bit) | Local | 2,85 | 17,0 | 3,89 | 6,0 | 3,36 |
| Qwen3.5-9B | Local | 3,10 | 18,0 | 4,42 | 7,0 | 3,74 |
| Ternary-Bonsai-2-27B | Local | 3,60 | 12,0 | 5,47 | 4,0 | 4,51 |
| Gemma-4-26B-QAT (4-bit) | Local | 4,26 | 3,16 | 4,67 | 1,0 | 4,46 |
| Inkling-2-Mini base (1 paso, low) | Local | 5,55 | 6,00 | 5,74 | 5,0 | 5,64 |
| google/gemini-4-hydrogen (low) | Nube | 5,80 | 0,67 | 6,44 | 1,67 | 6,12 |
| Inkling-2-Mini base (2 pasos, ~42 s) | Local | 6,05 | 1,00 | 6,00 | 1,0 | 6,03 |
| Inkling-2-Mini + LoRA (1 paso, 14 s) | Local | 6,08 | 2,33 | 6,04 | 1,33 | 6,06 |
| meta/muse-ember-1.0 | Nube | 6,17 | 3,00 | 7,07 | 0,00 | 6,61 |
| Inkling-2-Mini + LoRA (hibrido, 21 s) | Local | 6,23 | 1,00 | 6,14 | 0,33 | 6,19 |

En modo hibrido, frente a `muse-ember-1.0` en documentos largos, el resultado en 3 ejecuciones ciegas fue 29 victorias, 8 empates y 23 derrotas, con 0 placeholders en 117 salidas. En velocidad local (oMLX 0.8.2, DSpark MTP, concurrencia 1, `reasoning_effort=low`), destilar el pipeline de dos pasos en un unico pase de pensamiento reduce los tokens generados de 1.105 a 467 (1 paso, 3,5x mas rapido) o 778 (hibrido, 2,5x mas rapido).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 26,4 B parametros totales, por lo que en BF16 requeriria del orden de 50-55 GB y en cuantizaciones de 4 bits del orden de 15-18 GB, aunque estas cifras no estan publicadas.
- GPU recomendadas: el entrenamiento se realizo en una A100-80GB; para inferencia se mencionan vLLM y oMLX, sin lista cerrada de GPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el adaptador en si ocupa 67 MB y se fusiona en BF16 sobre el modelo base.
- Opciones de despliegue: vLLM (con `--reasoning-parser inkling`), oMLX 0.8.2 en Apple Silicon, y `transformers` + `peft` con `AutoModelForMultimodalLM`.
- Latencia y throughput: en Apple Silicon con oMLX 0.8.2, 14 s en modo de un paso y 21 s en modo hibrido; el pipeline base de dos pasos tardaba aproximadamente 42 s. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Global (/10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini + LoRA (hibrido) | 26,4 B (5,4 B activos) + 17,5 M adaptador | No disponible | 6,19 | Apache 2.0 | Local, Hugging Face |
| meta/muse-ember-1.0 | No disponible | No disponible | 6,61 | No disponible | Nube |
| google/gemini-4-hydrogen | No disponible | No disponible | 6,12 | No disponible | Nube |
| Qwen3.5-9B | 9 B | No disponible | 3,74 | No disponible | Local |
| Gemma-4-26B-QAT (4-bit) | 26 B | No disponible | 4,46 | No disponible | Local |

La comparativa se limita a la suite de evaluacion propia del autor; no hay datos publicos de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Entrenado con datos 100 % sinteticos generados por el propio modelo base, lo que puede heredar sesgos y errores del modelo original y limitar la diversidad de estilos.
- El adaptador solo modifica las proyecciones de atencion; no corrige sesgos ni alucinaciones procedentes de los expertos MoE del modelo base.
- Aunque reduce invenciones (2,33/20 en un paso y 1,00/20 en hibrido frente a 6,00/20 del base en un paso), no las elimina por completo; sigue siendo necesario validar la salida en produccion.
- El modo hibrido depende de una comprobacion regex externa que marca aproximadamente el 31 % de los borradores; sin ese paso, la calidad baja.
- Requiere preservar el canal de razonamiento (`reasoning_effort="low"`); usarlo con `reasoning_effort="none"` degrada notablemente los resultados.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini para uso comercial.
- Los benchmarks proceden de una suite propia de 39 items juzgada por un modelo de la nube, no de evaluaciones estandar independientes; deben interpretarse con cautela.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/ian139/inkling-2-mini-grounded-writer-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Script de fusion: `merge_lora_to_native.py` incluido en el repositorio del adaptador
- Imagen de progresion de benchmarks: `./assets/benchmark-progression.png` (en el repositorio)
- Imagen de Pareto latencia-calidad: `./assets/speed-quality-pareto.png` (en el repositorio)
- Papers, blogs o demos adicionales: no disponible en la informacion proporcionada
