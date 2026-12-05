# chuckb10/qwen3.5-0.8b-rag-sft

## Resumen

qwen3.5-0.8b-rag-sft es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario chuckb10 para la tarea final del curso LLM講座2 2026, consistente en un concurso de RAG sobre QA multi-salto en japones. El modelo resuelve un problema muy concreto: dado un conjunto de documentos recuperados (hasta 8 fragmentos, 6.000 caracteres en total) y una pregunta, genera un JSON con la respuesta y el identificador del fragmento que la respalda.

Se trata de un modelo pequeno (873 millones de parametros) especializado en una unica tarea de extraccion y respuesta anclada a evidencia. No es un modelo de proposito general: su prompt de entrada es fijo, incluye siete reglas de comportamiento y el esquema JSON de salida, y no incorpora ejemplos few-shot. La generacion se realiza con decodificacion greedy.

Su relevancia radica en que demuestra que un modelo sub-1000M, ajustado con LoRA en varias etapas sobre datos japoneses de QA (JEMHopQA, auto-wiki-qa, JSQuAD y fragmentos de Wikipedia japonesa), puede alcanzar una puntuacion competitiva de 0,7309 en el concurso cuando se combina con un segundo modelo especializado en la seleccion de fragmentos (qwen3.5-0.8b-rag-hop2). Es, por tanto, un ejemplo practico de pipeline RAG en dos etapas con modelos muy ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion lineal (arquitectura qwen3_5, segun tags y capas LoRA sobre in_proj_qkv/in_proj_z/out_proj) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa maximo 7.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor entreno en float16 con T4) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17), un transformer decoder-only de la familia Qwen3.5 con atencion lineal en parte de sus capas, segun se deduce de las capas LoRA aplicadas (q/k/v/o_proj de atencion estandar, in_proj_qkv/in_proj_z/out_proj de atencion lineal y gate/up/down_proj del MLP). El ajuste se realizo con LoRA (PEFT) de r=16, alpha=32 y dropout 0,05, con AdamW (weight decay 0), warmup del 10 % de los pasos (maximo 10), recorte de norma de gradiente a 1,0, batch efectivo de 16 (una pregunta por paso con acumulacion de 16), maximo 7.000 tokens, semilla 42 y una epoca por etapa. En Colab T4 se uso float16 con escalado de perdida y gradient checkpointing.

El entrenamiento fue por etapas encadenadas: en cada fase se sumaba el LoRA a los pesos y se continuaba desde ahi. La secuencia fue sft02 (3.565 ejemplos, lr 1e-4) → sft04 (1.470, 5e-5) → sft06 (1.519, 5e-5) → sft07 (1.224, 5e-5) y sft08 (3.345, 5e-5); despues se hizo un model soup promediando sft06-sft08, seguido de sft09rep (800, 3e-5), sft11prod (714, 3e-5) y sft12prod2 (730, 3e-5). La perdida se calculo solo sobre los tokens del JSON correcto. Los datos de entrenamiento provienen de JEMHopQA, cl-nagoya/auto-wiki-qa, JSQuAD/JGLUE v1.3 y el conjunto de fragmentos del concurso (todos CC BY-SA 4.0), filtrados y reformateados; las preguntas y respuestas se generaron de forma mecanica con expresiones regulares, plantillas fijas y semillas, sin sintesis mediante LLM. Los contextos de entrada se obtuvieron pasando las preguntas de entrenamiento por el mismo sistema de recuperacion y seleccion usado en produccion, conservando solo los casos en que el fragmento correcto estaba presente.

## Capacidades

- Generacion de respuestas extractivas ancladas a evidencia: devuelve la respuesta copiada literalmente de los fragmentos proporcionados y el chunk_id de respaldo.
- Salida estructurada en JSON con el esquema {"answer": "...", "chunk_id": ...}.
- QA multi-salto en japones sobre documentos recuperados (hasta 8 fragmentos y 6.000 caracteres de contexto).
- Seguimiento de instrucciones fijas: respeta un prompt con siete reglas (uso exclusivo de hechos de los documentos, copia literal de la respuesta, formato JSON).
- Capacidad multimodal declarada por el pipeline image-text-to-text del modelo base, aunque el ajuste se centra en texto.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Segunda etapa de un pipeline RAG en japones: tras recuperar y seleccionar fragmentos con un modelo como qwen3.5-0.8b-rag-hop2, este modelo genera la respuesta final y el identificador de evidencia, tal como se uso en el concurso.
- QA documental con trazabilidad: en sistemas internos de documentacion japonesa, permite devolver la respuesta junto con el fragmento exacto que la respalda, lo que facilita la verificacion humana.
- Asistentes de consulta sobre Wikipedia japonesa u otras bases de conocimiento: el modelo esta entrenado con fragmentos derivados de Wikipedia y preguntas multi-salto, por lo que encaja en buscadores semanticos sobre ese corpus.
- Extraccion de respuestas en pipelines de evaluacion: util para generar respuestas anotadas con evidencia en conjuntos de test de QA japones, con salida JSON facil de procesar.
- Prototipado de bajo coste: al tener menos de 1.000 millones de parametros, puede desplegarse en hardware modesto (incluso T4) para validar flujos RAG antes de escalar a modelos mayores.
- Moderacion o verificacion de respuestas: dado un conjunto de documentos y una afirmacion, el modelo puede localizar el fragmento que la sustenta o indicar la respuesta correcta segun las fuentes.
- Investigacion sobre ajuste fino eficiente: sirve como referencia reproducible de entrenamiento LoRA por etapas con model soup en un dominio y idioma concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la puntuacion final del concurso: 0,7309, obtenida combinando este modelo con chuckb10/qwen3.5-0.8b-rag-hop2. No se detalla la metrica exacta ni los resultados por componente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en float16 para los 873 millones de parametros, mas el espacio de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF, no disponibles en el repo) cabria en menos de 1 GB.
- GPU recomendadas: T4 (16 GB) es suficiente, como demuestra el propio entrenamiento; tambien A100, H100, L4 o RTX 4090 sin problema.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM en float16, y en GPUs integradas o CPU con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), y previsiblemente vLLM, TGI o llama.cpp/Ollama si se convierten los pesos; el repo solo incluye safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-sft | 873 M | no disponible (entreno a 7.000 tokens) | QA RAG japones con evidencia | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B aprox. | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| chuckb10/qwen3.5-0.8b-rag-hop2 | no disponible | no disponible | Seleccion de fragmentos (primera etapa) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo espera un prompt fijo con siete reglas y el esquema JSON; fuera de ese formato su comportamiento no esta garantizado.
- Solo japones: el unico idioma declarado es ja; no se ha validado su uso en castellano ni en otros idiomas.
- Riesgo de alucinacion: aunque las reglas exigen copiar literalmente de los documentos, un modelo de 873 M puede generar respuestas no presentes en el contexto o identificar un chunk_id incorrecto.
- Dependencia del recuperador: el entrenamiento uso el mismo sistema de recuperacion y seleccion que en produccion; un recuperador distinto puede degradar el rendimiento.
- Contexto limitado en entrenamiento: maximo de 8 fragmentos y 6.000 caracteres; entradas mas largas no estan cubiertas.
- Sin datos de benchmarks publicos: no hay evaluaciones independientes de MMLU, HumanEval, GSM8K ni similares.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento son CC BY-SA 4.0 (JEMHopQA, auto-wiki-qa, JSQuAD, fragmentos del concurso); conviene revisar las obligaciones de atribucion y compartir igual si se redistribuyen derivados de esos datos.
- Proyecto de curso con pocas descargas (126) y sin likes: no hay evidencia de uso en produccion ni mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chuckb10/qwen3.5-0.8b-rag-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo complementario (seleccion de fragmentos): https://huggingface.co/chuckb10/qwen3.5-0.8b-rag-hop2
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
