# alyanmemon/qwen2.5-0.5b-urdu-en

## Resumen

Qwen2.5-0.5B Urdu-English es un modelo de lenguaje bilingue urdu-ingles derivado de Qwen/Qwen2.5-0.5B, desarrollado por el usuario alyanmemon. El modelo adapta la base de 0,5B parametros al urdu mediante entrenamiento continuo (continual pre-training) sobre un tokenizador Qwen ampliado con 10.000 fusiones BPE de urdu, seguido de un ajuste supervisado (SFT) sobre un conjunto de instrucciones bilingues.

La propuesta es relevante porque demuestra un flujo de adaptacion de bajo coste (entrenamiento en una unica Nvidia T4, 8 millones de tokens de CPT y 3.675 pasos de SFT) para incorporar un idioma de bajos recursos como el urdu a un modelo compacto, manteniendo el ingles mediante un buffer de replay. El vocabulario final es de 161.665 tokens, con embeddings redimensionados desde 151.936.

Es un modelo de investigacion y experimentacion, no un asistente de produccion: sus puntuaciones absolutas en evaluacion son bajas (1,37 sobre 5 en la version CPT+SFT) y el propio autor lo atribuye al limite de capacidad de 0,5B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 502.749.952 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens durante entrenamiento; no se especifica la ventana nativa de inferencia |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica versiones cuantizadas) |
| Idiomas soportados | ur, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,0 GB |
| Tokenizador | Qwen ampliado con 10.000 fusiones BPE de urdu (vocab 161.665) |
| Modelo base | Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2.5 de 0,5B parametros (transformer decoder-only con atencion causal). El proceso tiene dos etapas. En la primera, continual pre-training (CPT) sobre urdu (Wikipedia, Wikisource y VOA) con replay de ingles (wikitext-103), mezclando cada paso con proporcion r de urdu y (1-r) de ingles; el checkpoint liberado usa r=0,5. Se entrenaron 8.000.000 tokens (unos 488 pasos de optimizador) con longitud de secuencia 1024, batch efectivo 16, learning rate 2e-4 con warmup y weight decay, precision fp16, semilla 42 y una unica Nvidia T4.

En la segunda etapa, SFT sobre 58.800 ejemplos (Traversaal Alif para urdu e instrucciones alpaca de tatsu-lab para ingles), en formato ChatML con system prompt inyectado en entrenamiento y enmascaramiento de perdida solo en la respuesta. Se inicializa desde el checkpoint CPT con 50% de urdu, con learning rate 1e-4, 1 epoca, batch efectivo 16, longitud maxima 1024 y 3.675 pasos de optimizador en ajuste completo (sin LoRA).

La innovacion principal es el injerto del tokenizador: se amplia el vocabulario de Qwen con 10.000 fusiones BPE de urdu y se redimensionan los embeddings de 151.936 a 161.665. El ablation de ratio de urdu muestra que la perplejidad en urdu baja de 83.200,23 (0% urdu) a 24,06 (50% urdu), mientras que la perplejidad en ingles solo sube un 12% (15,95 a 17,89) gracias al buffer de replay.

## Capacidades

- Generacion de texto bilingue urdu-ingles, con respuestas en el idioma de la pregunta segun el system prompt recomendado.
- Traduccion entre urdu e ingles (mejora notable frente al baseline direct-SFT: 1,39 vs 1,14 en la evaluacion).
- Respuesta a preguntas (QA) y resumen en ambos idiomas.
- Seguimiento de instrucciones basicas en formato ChatML.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada a urdu e ingles.

## Casos de uso

- Traduccion urdu-ingles en pipelines de documentos: el modelo puede traducir fragmentos cortos en ambos sentidos; su ventaja relativa frente al baseline direct-SFT se concentra precisamente en traduccion, aunque conviene limitar la longitud de salida.
- Clasificacion y etiquetado de texto en urdu: para tareas cortas (categoria, sentimiento, intencion) el modelo de 0,5B es suficiente y cabe en cualquier GPU consumer.
- Prototipado de asistentes conversacionales bilingues: util como base experimental para validar el flujo CPT+SFT antes de escalar a un modelo mayor, con demos locales via Streamlit.
- Resumen de articulos breves en urdu o ingles: el modelo obtiene 1,50/5 en resumen (igual que el baseline) y funciona mejor con entradas acotadas y salidas cortas.
- Investigacion sobre adaptacion de idiomas de bajos recursos: el modelo sirve como referencia reproducible (receta, semillas y ablation documentados) para estudiar olvido catastrofico y replay.
- Generacion de texto con restricciones de hardware: al ser de 0,5B, puede ejecutarse en CPU o en GPUs de gama baja para pruebas de concepto de NLP en urdu.
- Educacion y demostraciones: el repo incluye una demo interactiva con controles de max new tokens, temperatura, top-p y penalizacion de repeticion, adecuada para ensenar tecnicas de CPT y SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La evaluacion proporcionada es una comparacion interna con juez LLM (Qwen4-35B-A3B bajo el alias Qwen4-Coding-P2) sobre 65 prompts bilingues, con puntuacion de 1 a 5:

| Grupo | CPT+SFT (overall) | Direct SFT (overall) |
|---|---|---|
| Todos | 1,37 | 1,28 |
| Traduccion | 1,39 | 1,14 |
| Urdu | 1,20 | 1,10 |
| Ingles | 1,64 | 1,56 |
| QA | 1,16 | 1,16 |
| Resumen | 1,50 | 1,50 |
| General | 2,00 | 2,17 |

Ablation de ratio de urdu en CPT (perplejidad y bits por caracter):

| Ratio urdu | Urdu PPL | Urdu BPC | Ingles PPL | Ingles BPC |
|---|---|---|---|---|
| 0% | 83.200,23 | 5,572 | 15,95 | 0,919 |
| 10% | 50,17 | 1,926 | 16,11 | 0,922 |
| 20% | 35,00 | 1,749 | 16,37 | 0,928 |
| 30% | 29,49 | 1,664 | 16,91 | 0,939 |
| 50% | 24,06 | 1,564 | 17,89 | 0,957 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para los pesos (502,7M parametros) mas overhead de activaciones y cache KV; con cuantizacion a 8 bits o 4 bits el modelo ocuparia menos de 1 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizo en una unica Nvidia T4.
- Cabe sin problemas en GPU consumer (RTX 3060, RTX 4090, incluso integradas con suficiente memoria) y es viable en CPU para pruebas.
- Opciones de despliegue: transformers (ejemplo oficial con AutoModelForCausalLM y device_map="auto"), y presumiblemente llama.cpp/Ollama/vLLM tras conversion a GGUF u otros formatos, aunque no se documenta soporte oficial.
- Latencia y throughput: no disponibles; al ser un modelo de 0,5B se espera baja latencia en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B Urdu-English (este) | 502,7M | 1024 en entrenamiento | ur, en | Apache 2.0 | 1,37/5 en evaluacion interna con juez LLM | Hugging Face, 16 descargas |
| Qwen/Qwen2.5-0.5B (base) | 494M aprox. | 32K segun documentacion de Qwen2.5 | multilingue (sin urdu destacado) | Apache 2.0 | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Otros modelos urdu-ingles de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especificas de urdu no esta disponible en la informacion proporcionada. Frente a la base Qwen2.5-0.5B, la diferencia clave es el tokenizador ampliado con 10.000 fusiones BPE de urdu y el entrenamiento CPT+SFT bilingue.

## Limitaciones y advertencias

- En generaciones libres largas, el modelo deriva en repeticiones tras una apertura fluida; se recomienda limitar la longitud y aplicar penalizacion de repeticion.
- El olvido de ingles se reduce pero no se elimina: subida de perplejidad de aproximadamente el 12% con mezcla del 50% de urdu.
- Las perplejidades con tokenizador injertado no son comparables directamente con baselines de tokenizador original; el autor reporta bits por caracter para una vision mas justa.
- Puntuaciones absolutas bajas (1,37/5) por el limite de capacidad de 0,5B; no es apto para tareas de alta precision sin validacion humana.
- No se documenta soporte de tool calling, agentes, vision ni contexto largo; la longitud de contexto de entrenamiento es de solo 1024 tokens.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen2.5-0.5B y los datos de instruccion provienen de Traversaal Alif y alpaca; conviene revisar las condiciones de esos datasets.
- Modelo con muy poca adopcion (16 descargas, 0 likes) y sin benchmarks estandar publicados; no hay garantia de mantenimiento.
- Riesgo de alucinacion propio de un modelo de 0,5B, especialmente en QA factual en urdu (puntuacion 1,16/5).

## Enlaces

- Hugging Face: https://huggingface.co/alyanmemon/qwen2.5-0.5b-urdu-en
- Repositorio del proyecto y demo Streamlit: https://github.com/AlyanTheCodingLegend/urdu-english-llm-project
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de instrucciones en urdu (Traversaal Alif): no disponible en la informacion proporcionada
- Dataset de instrucciones en ingles (tatsu-lab/alpaca): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible
