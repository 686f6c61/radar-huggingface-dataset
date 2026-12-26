# asoba/nehanda-v4.2-27b-GGUF

## Resumen

Nehanda-v4.2-27b-GGUF es la exportacion cuantizada en formato GGUF de Nehanda-v4.3-27B, un modelo de lenguaje causal de 27.320.697.856 parametros (~27B) desarrollado por el usuario asoba y orientado a sintesis basada en evidencia (*evidence-grounded synthesis*). El modelo lee registros de fuentes ordenados por credibilidad y redacta una tesis factible que corrige premisas falsas, pondera las fuentes segun su fiabilidad, preserva conflictos sin resolver y declara explicitamente cuando las fuentes no contienen la respuesta.

El repositorio publica unicamente una exportacion de solo texto cuantizada en Q4_K_M (4 bits K-quant), generada con `save_pretrained_gguf` de Unsloth a partir del checkpoint fusionado en 16 bits. Su linaje parte de `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, sobre el que se aplico un curriculum QLoRA de cinco etapas (SFT + DPO) con el adaptador posteriormente fusionado. La base abliterada es una decision de diseno declarada: eliminar el comportamiento de rechazo heredado de los desarrolladores originales para no restringir la investigacion.

La relevancia practica del release es que empaqueta un modelo de 27B para despliegue local en una sola maquina (GPU de estacion de trabajo o equipo con memoria unificada) mediante `llama-server` de llama.cpp con API compatible con OpenAI. La model card reporta un 87,21 % (750/860) en `google/FACTS-grounding-public` medido sobre el checkpoint base en 16 bits, con una mejora de +5,00 pp frente a Nehanda v3.1 (82,21 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model (transformers, linaje Qwen3.8-27B abliterado); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (~27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento: 2.048 tokens (etapas 1, 2 y 5) y 4.096 tokens (etapas 3 y 4). En inferencia se recomienda `-c 8192` en llama-server |
| Tipos de cuantizacion | Q4_K_M (4 bits K-quant); las etiquetas del repositorio mencionan tambien Q3_K_L, aunque la card describe Q4_K_M como la cuantizacion principal |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto unicamente, sin proyector de vision). Repo: 65,8 GB |
| Longitud de secuencia en entrenamiento | 2.048 y 4.096 tokens segun etapa |
| Modelo base | asoba/nehanda-v4.3-27B (relacion: quantized) |
| Libreria | gguf (llama.cpp) |
| Descargas / likes | 772 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje causal de tipo transformer con 27B parametros, derivado de `huihui-ai/Huihui-Qwen3.8-27B-abliterated`. Sobre esa base se aplico un curriculum QLoRA de cinco etapas que combina SFT y DPO; el adaptador resultante se fusiono para producir el checkpoint de 16 bits `asoba/nehanda-v4.3-27B`, del que procede esta exportacion GGUF. La model card indica que las etapas 1, 2 y 5 se entrenaron con secuencias de 2.048 tokens y las etapas 3 y 4 con 4.096 tokens.

El modelo se entreno sobre un formato de texto plano `### Task / ### Response`, sin chat template y sin token BOS. Por ello, la card recomienda el endpoint de Completions (o `llama-server --jinja` con la plantilla de chat y `enable_thinking: false`) para reproducir el formato de entrenamiento y evaluacion. La cuantizacion se genero con la funcion `save_pretrained_gguf(..., "q4_k_m")` de Unsloth a partir del checkpoint fusionado en 16 bits. No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros de RLHF/DPO en la informacion disponible.

## Capacidades

- Sintesis de evidencia con registros de fuentes ordenados por credibilidad (*credibility-weighted RAG synthesis*), con preferencia de evidencia mas fuerte sobre priors mas debiles.
- Disciplina epistemica: separa lo conocido, lo inferido y lo desconocido; corrige premisas falsas o no soportadas antes de responder.
- Preservacion explicita de conflictos entre fuentes, indicando cual tiene mayor peso y por que, en lugar de forzar una respuesta unica.
- Citacion inline de titulos de fuentes entre corchetes.
- Capacidad declarada de responder explicitamente cuando las fuentes no contienen la respuesta.
- Generacion de texto conversacional (tag `conversational`) y soporte de razonamiento opcional mediante etiquetas think (`enable_thinking`).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`) a traves de llama.cpp.
- No incluye vision ni audio: la exportacion es de solo texto.

## Casos de uso

- Revision de literatura cientifica: dado un conjunto de articulos rankeados con fecha, extracto y credibilidad, el modelo redacta una sintesis que distingue consenso, conflictos y lagunas, citando los titulos en linea. Adecuado por su entrenamiento especifico en entrada de registros rankeados.
- Verificacion de hechos en periodismo: como arbitro de fuentes contradictorias, preserva la discrepancia y explicita el peso relativo de cada fuente en lugar de emitir una unica conclusion; su ventana efectiva de hasta ~8K tokens permite procesar bloques de documentos con respuestas de ~1.024 tokens.
- Sistemas RAG corporativos: actua como capa de sintesis sobre buscadores documentales, corrigiendo preguntas con premisas erroneas y marcando explicitamente cuando la base indexada carece de la informacion solicitada.
- Asistencia a equipos de investigacion con restricciones de confidencialidad: el despliegue local con llama-server y Q4_K_M mantiene los datos en la maquina del operador y evita dependencias de API externas.
- Evaluacion de calidad de bases documentales: al declarar cuando las fuentes no cubren la pregunta, sirve para detectar huecos y contradicciones en un corpus antes de publicarlo.
- Analisis economico y financiero: sintetiza resumenes de datos economicos y articulos de noticias ponderando credibilidad, con temperatura baja (0,1) para reducir variabilidad en cifras y fechas.

## Benchmarks y rendimiento

| Benchmark | Nehanda v4.3-27B (16 bits) | Nehanda v3.1 | Diferencia |
|---|---|---|---|
| FACTS Grounding (public), 3-jueces mayoria | 87,21 % (750/860) | 82,21 % | +5,00 pp |

Detalle del FACTS Grounding reportado: mayoria de voto de 3 jueces (`gemini-3.5-flash-lite` 95,93 %, `gpt-4o-mini` 73,60 %, `claude-sonnet-5` 63,72 %; 48,49 % unanime). La card advierte que esta puntuacion se midio sobre el checkpoint fusionado en 16 bits y que FACTS Grounding no se ha evaluado por separado sobre las cuantizaciones Q4_K_M ni Q3_K_L. No hay otros resultados de benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la card. Como referencia de tamano, el repo GGUF ocupa 65,8 GB con los archivos de cuantizacion publicados; la cifra de VRAM para un unico archivo Q4_K_M no se detalla.
- GPU recomendadas: ninguna listada explicitamente; la card indica que el export de K-quant 4 bits esta pensado para una GPU de estacion de trabajo o una maquina con memoria unificada. `llama-server` con `-ngl 99` descarga todas las capas a la GPU, con la opcion de reducir `-ngl` si falta memoria.
- Encaje en GPU de consumo: no disponible (no se especifica que RTX 4090 o similar pueda alojarlo).
- Opciones de despliegue: llama.cpp (`llama-server` con API OpenAI, `llama-cli`), Ollama (`ollama run hf.co/...`), LM Studio y Jan. El checkpoint 16 bits original admite Transformers y vLLM.
- Latencia y throughput: no disponibles.
- Contexto practico de servicio: `-c 8192` para cubrir fuentes rankeadas mas una respuesta de ~1.024 tokens; ampliable segun memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto entrenamiento | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| Nehanda-v4.2-27b-GGUF (esta ficha) | 27B | 2.048 / 4.096 tokens | Apache 2.0 | GGUF en Hub (772 descargas) | 87,21 % FACTS Grounding en base 16 bits |
| Nehanda v3.1 | no disponible | no disponible | no disponible | no disponible | 82,21 % FACTS Grounding |
| asoba/nehanda-v4.3-27B | 27B | 2.048 / 4.096 tokens | Apache 2.0 | Pesos fusionados 16 bits | 87,21 % FACTS Grounding |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | no disponible | Abliterado en Hub | no disponible |

No se dispone de la ficha de alternativas comparables de terceros dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base Qwen3.8-27B y de la abliteracion; en particular, la eliminacion del comportamiento de rechazo puede aumentar la probabilidad de generar contenido inapropiado o sensible sin filtros.
- Alucinacion: aunque el modelo esta entrenado para no inventar hechos, fechas, cifras ni citas, sigue siendo un LM causal y puede producir citas o datos incorrectos; conviene anclar las respuestas a registros de fuentes verificados.
- Contexto limitado: el entrenamiento se realizo con 2.048 y 4.096 tokens; el `-c 8192` de llama.cpp es una configuracion de servicio, no un contexto de entrenamiento. Secuencias mucho mayores pueden degradar la calidad.
- Idiomas: la lista de idiomas soportados no esta declarada; el prompt de sistema y la evaluacion estan en ingles, por lo que el rendimiento en castellano no esta verificado.
- Licencia: Apache 2.0 permite uso comercial, pero la base abliterada y el linaje Qwen implican revisar tambien las condiciones de la licencia original de Qwen3.8-27B (no disponible en la ficha).
- Produccion: la exportacion es solo texto; no se publica el rendimiento de FACTS Grounding para las cuantizaciones Q4_K_M ni Q3_K_L, y no hay datos de latencia, throughput ni requisitos de VRAM cuantificados. El modelo se entreno sin chat template ni BOS, por lo que usar Chat Completions sin la plantilla adecuada puede degradar los resultados.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/asoba/nehanda-v4.2-27b-GGUF
- Modelo base 16 bits: https://huggingface.co/asoba/nehanda-v4.3-27B
- Seccion "Design Choice - Abliterated Base": https://huggingface.co/asoba/nehanda-v4.3-27B#design-choice-abliterated-base
- Modelo abliterado de origen: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmark FACTS Grounding: `google/FACTS-grounding-public` (referenciado en la model card)
