# IN5640-spark/spark-2b-base

## Resumen

spark-2b-base es un modelo de lenguaje base a escala de 2.000 millones de parametros entrenado desde cero para noruego bokmal por el equipo Spark, en el marco de la asignatura IN5640 de la Universidad de Oslo. Se construye sobre la arquitectura Qwen3ForCausalLM (40 capas transformer, hidden size 2048, FFN 6144, GQA con 16 cabezas de query y 4 de KV) y se entrena sobre texto web filtrado del corpus HPLT 4.0, con un vocabulario de 51.200 tokens heredado del tokenizador de NorMistral-11B.

El modelo resuelve un problema concreto: la escasez de modelos base abiertos y de tamano contenido especificamente dedicados al noruego, un idioma con pocos recursos en comparacion con el ingles. Al publicarse con licencia Apache 2.0 y pesos en safetensors compatibles con Transformers, sirve como punto de partida para ajuste fino, investigacion academica y experimentacion con modelos nordicos en hardware asequible.

Es relevante ahora porque demuestra que un equipo universitario puede entrenar desde cero un modelo de 2B con Megatron-LM sobre datos abiertos (HPLT 4.0) y publicarlo en formato estandar. No es un modelo de chat ni esta alineado con instrucciones: es una base para continuar el preentrenamiento o para ajuste supervisado. Su ventana de contexto es de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 2.034.413.568 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | noruego bokmal (nb), noruego (no) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

Otros parametros de arquitectura: 40 capas transformer, hidden size 2.048, FFN size 6.144, 16 cabezas de query, 4 cabezas KV, dimension de cabeza 128, RoPE base 500.000, vocabulario de 51.200 tokens, embeddings atados (tied). Tamano del repositorio: 8,1 GB.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo Qwen3, con atencion por grupos de consultas (GQA: 16 cabezas de query frente a 4 de clave/valor), RoPE con base 500.000 y embeddings atados entre entrada y salida. El tokenizador es el de NorMistral-11B, lo que facilita la compatibilidad con otros modelos nordicos de ese ecosistema.

El preentrenamiento se realizo con Megatron-LM sobre texto web filtrado en noruego bokmal procedente del corpus HPLT 4.0. Los pesos se convirtieron posteriormente al formato de Hugging Face Transformers mediante Megatron-Bridge. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO; al tratarse de un modelo base, no se espera alineacion por preferencias. El checkpoint final corresponde a la revision `iter_0107194`, y la revision `iter_0084960` se documenta como punto de partida para el mid-training del modelo derivado `spark-2b-base-10k`.

## Capacidades

- Generacion de texto en noruego bokmal mediante continuacion de prompt (modelo base, no instruido).
- Razonamiento y generacion de lenguaje general heredados del preentrenamiento sobre texto web.
- Capacidad multilingue limitada: el entrenamiento se centra en noruego; no se documenta rendimiento en otros idiomas.
- Punto de partida para ajuste fino supervisado (SFT) y para continuar el preentrenamiento.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso alineado.
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode).
- No es un modelo de chat: no incluye plantilla de instrucciones ni dialogo multi-turno.

## Casos de uso

- Investigacion academica en procesamiento del lenguaje natural para noruego: sirve como linea base reproducible para experimentos de preentrenamiento, tokenizacion y evaluacion en un idioma de recursos medios, con un coste de computo manejable.
- Continuacion de preentrenamiento (mid-training): el propio autor documenta un modelo derivado (`spark-2b-base-10k`) que parte de una revision intermedia, lo que demuestra el uso previsto de la base como punto de partida.
- Ajuste fino supervisado para tareas concretas de noruego: clasificacion de texto, resumen, extraccion de informacion o generacion de respuestas, anadiendo un cabezal o un dataset de instrucciones propio.
- Generacion y autocompletado de texto en bokmal: el modelo puede continuar fragmentos de texto administrativo, periodistico o literario, util para prototipos de escritura asistida en noruego.
- Experimentacion con cuantizacion y despliegue en hardware modesto: con 2B parametros y pesos en bfloat16 (unos 4 GB), cabe en GPU de consumo para pruebas de inferencia y pipelines de evaluacion.
- Base para modelos especializados en dominios nordicos: ajuste con corpus legales, medicos o gubernamentales en bokmal, aprovechando el tokenizador de NorMistral y la licencia permisiva.
- Comparacion de arquitecturas y recetas de entrenamiento: al publicarse los checkpoints intermedios, permite estudiar el efecto del mid-training y de distintas fases de entrenamiento en un modelo de 2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en bfloat16 (2.034 millones de parametros), mas memoria para el contexto y el estado de activaciones; en cuantizacion de 8 bits rondaria los 2 GB y en 4 bits alrededor de 1 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 con contexto completo; A100, H100, L40S o RTX 4090 son holgadas. En consumer, cabe en RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM en bfloat16; en cuantizacion de 4 bits cabria en GPUs de 4-6 GB.
- Opciones de despliegue: Transformers (referencia oficial), text-generation-inference (el modelo declara compatibilidad con endpoints), y previsiblemente vLLM y llama.cpp/Ollama si se generan conversiones GGUF, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spark-2b-base | 2,03 B | 4.096 | noruego (nb, no) | Apache 2.0 | Hugging Face |
| NorMistral-11B | 11 B (no confirmado en la informacion) | no disponible | noruego | no disponible | Hugging Face (tokenizador reutilizado) |
| Qwen3 (familia base) | variable (la arquitectura es Qwen3) | no disponible | multilingue | no disponible | Hugging Face |

La comparacion cuantitativa con alternativas nordicas de tamano similar no esta disponible en la informacion proporcionada. El modelo se posiciona en la franja de 2B, mas pequeno que NorMistral-11B y que la mayoria de los modelos nordicos publicados, lo que reduce los requisitos de hardware a costa de capacidad.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat ni alineado con instrucciones: no debe usarse directamente como asistente conversacional sin ajuste previo.
- Riesgo de alucinacion y de generar contenido factualmente incorrecto, especialmente en tareas de conocimiento y en contextos largos.
- Entrenado exclusivamente sobre texto web filtrado de HPLT 4.0: puede reproducir sesgos presentes en la web y en el corpus, y su cobertura tematica depende de la calidad del filtrado.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones prolongadas.
- Cobertura idiomatica restringida al noruego bokmal; el rendimiento en otros idiomas no esta documentado y probablemente sea bajo.
- No se documentan fases de RLHF, DPO ni evaluaciones de seguridad; no hay garantias de comportamiento alineado en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre los datos de entrenamiento y sobre el cumplimiento de las condiciones de HPLT 4.0.
- Proyecto academico con 13 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion externa ni de mantenimiento a largo plazo.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), por lo que el despliegue eficiente requiere conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IN5640-spark/spark-2b-base
- Modelo derivado (continuacion del entrenamiento): https://huggingface.co/IN5640-spark/spark-2b-base-10k
- Corpus HPLT 4.0 (fuente de datos): no se incluye enlace explicito en la informacion disponible
- Tokenizador NorMistral-11B: no se incluye enlace explicito en la informacion disponible
- Repositorio Megatron-LM: no se incluye enlace explicito en la informacion disponible
- Repositorio Megatron-Bridge: no se incluye enlace explicito en la informacion disponible
