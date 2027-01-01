# Geraldine/nanochat-fr-d6-cpt-sft-rag

## Resumen

`nanochat-fr-d6-cpt-sft-rag` es un modelo de lenguaje en frances de 73,5 millones de parametros, entrenado desde cero con el框架 nanochat de Andrej Karpathy. Lo publica el usuario Geraldine como material pedagogico para ilustrar el pipeline completo de preentrenamiento continuo, ajuste supervisado (SFT) y generacion aumentada por recuperacion (RAG) mediante la tecnica RAFT (Retrieval-Augmented Fine-Tuning). El modelo actua como asistente de dominio para responder preguntas sobre tramites y servicios publicos franceses a partir de extractos de fichas que se le inyectan en el prompt.

Su relevancia es fundamentalmente didactica: demuestra como entrenar un asistente RAG de bajo coste con una arquitectura GPT modificada que incorpora ingredientes recientes (value embeddings, smear, ventanas de atencion variables, softcap de logits). No pretende ser un modelo de produccion, sino una referencia reproducible con notebooks y scripts abiertos.

Al tener 73,5 M de parametros y una ventana de contexto de 1024 tokens, esta pensado para ejecutarse en hardware muy modesto (incluso CPU) y para servir como ejemplo practico de como construir un asistente especializado sin depender de modelos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT tipo nanochat: 6 capas, 6 cabezas de query, 6 cabezas key/value, dimension 384 |
| Parametros totales | 73.531.646 (73,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el script permite `--dtype bf16` en GPU) |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), con codigo propio en `run_nanochat.py`; tokenizer en `tokenizer.tiktoken` (tiktoken) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT de nanochat (commit `92d63d4`), una variante moderna del transformer autoregresivo que anade cuatro ingredientes sobre el GPT clasico: *value embeddings* (un segundo embedding inyectado en la atencion), mezcla *smear* con el token anterior, ventanas de atencion de distintos tamanos segun la capa (patron `L` que fija el contexto efectivo en 1024 tokens) y *softcap* sobre los logits. El vocabulario es un BPE de 32.768 tokens entrenado por nanochat sobre texto en frances.

El entrenamiento se realizo desde cero con el framework nanochat: preentrenamiento continuo (CPT) sobre datos en frances, seguido de SFT y de fine-tuning RAG con la tecnica RAFT sobre extractos de fichas de Service-Public.fr. Los datos proceden de `AgentPublic/sp_questions_corpus` (licencia MIT) y de extractos del dataset `AgentPublic/service-public` (Licence Ouverte Etalab 2.0). El checkpoint publicado corresponde al step 1020, con una bits-por-byte de validacion de 0,383. La publicacion se verifico frente al codigo original de nanochat, obteniendo logits identicos (diferencia maxima de 0.0e+00).

## Capacidades

- Generacion de texto autoregresiva en frances; modo `--prompt` para continuacion y `--chat` para dialogo.
- Respuesta aumentada por recuperacion (RAG) en modo `--passage`: acepta uno o varios extractos en contexto junto a la pregunta.
- Fine-tuning mediante RAFT, orientado a que el modelo aprenda a extraer y reformular informacion de los pasajes proporcionados.
- Especializacion en tramites y servicios publicos franceses (preguntas frecuentes y fichas de Service-Public.fr).
- No tiene soporte de tool calling ni function calling.
- No es multimodal (sin vision ni audio).
- Sin modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Demostracion pedagogica de pipeline RAG extremo a extremo: el modelo sirve para que estudiantes y desarrolladores reproduzcan en un notebook como se pasa de preentrenamiento continuo a SFT y a fine-tuning aumentado por recuperacion, con pesos, tokenizer y codigo de inferencia en un mismo repositorio.
- Prototipado de asistentes de dominio con documentos propios: al aceptar multiples pasajes, se puede usar como caja de pruebas para validar la calidad de un indice de recuperacion antes de invertir en un modelo mayor.
- Docencia en universidades y bootcamps sobre arquitecturas transformer: el codigo de `run_nanochat.py` expone value embeddings, smear, ventanas variables y softcap en menos de un archivo, lo que permite estudiar cada componente aisladamente.
- Entorno de desarrollo sin GPU: con 73,5 M de parametros y ventana de 1024 tokens, el modelo cabe en CPU y permite iterar sobre prompt engineering y estrategias de recuperacion en un portatil.
- Banco de pruebas para evaluar la tecnica RAFT frente a SFT clasico: comparando el mismo checkpoint antes y despues del fine-tuning RAG se pueden medir tasas de fidelidad a las fuentes y de alucinacion.
- Generacion de respuestas cortas con citas implicitamente ancladas en los pasajes: en un ejemplo educativo de QA sobre tramites franceses, el prompt RAG evita que el modelo invente normativa al obligarlo a apoyarse en el contexto proporcionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado en la model card es la bits-por-byte de validacion en el step 1020, con valor 0,383.

## Requisitos de hardware

- VRAM estimada: pesos en bf16 de aproximadamente 0,15 GB; en fp32, alrededor de 0,3 GB. El modelo completo ocupa menos de 1 GB en cualquier precision habitual, con el estado de la cache KV para 1024 tokens siendo despreciable.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer sirve (RTX 3090, RTX 4090, RTX 4060 Ti, incluso GTX 1080). Con `--device cuda --dtype bf16` funciona en GPU modernas (Ampere o posterior).
- Cabe ampliamente en GPU consumer y en CPU. La ejecucion en CPU es viable para desarrollo e iteracion.
- Opciones de despliegue: no es compatible con `transformers` (la arquitectura no coincide con ninguna clase del framework). Se usa el script `run_nanochat.py` mediante `uv run`. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanochat-fr-d6-cpt-sft-rag | 73,5 M | 1024 | fr | Apache-2.0 | Hugging Face, peso + codigo propio |
| Modelos de la familia nanochat de Karpathy | no disponible | no disponible | multiples | MIT | repositorios de Karpathy |
| Phi-1 / Phi-1.5 (Microsoft) | 1,3 B | 2048 | en | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 | en | Apache-2.0 | Hugging Face |

La comparativa con alternativas del mismo orden de magnitud en parametros es limitada: el modelo es poco mas de una decima parte de TinyLlama o Phi-1,5, y su arquitectura no es compatible con `transformers`. La diferencia clave frente a otros pequenos modelos es su enfoque pedagogico y su fine-tuning RAFT sobre datos de Service-Public.fr. No se dispone de benchmarks publicos para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- El modelo es pequeno y ha aprendido poco: segun el autor, se equivoca, inventa hechos y se repite.
- Las respuestas sobre Service-Public pueden contener importes, plazos o condiciones falsos. El propio autor advierte que siempre se verifique en service-public.fr.
- No es un modelo para uso real en produccion; se trata de material pedagogico.
- El modelo solo cubre frances; no se ha entrenado para otros idiomas.
- La ventana de 1024 tokens limita la cantidad de pasajes RAG que se pueden inyectar y el largo de las respuestas.
- Licencia Apache-2.0 permite uso comercial del modelo y del codigo. Los datos de Service-Public.fr estan bajo Licence Ouverte Etalab 2.0, con condiciones de atribucion; los corpus de preguntas estan bajo MIT.
- No hay integracion directa con herramientas como `transformers`, vLLM, llama.cpp u Ollama; hay que ejecutar el script incluido.
- Riesgo elevado de alucinacion en dominio legal y administrativo, donde la exactitud de cifras y plazos es critica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geraldine/nanochat-fr-d6-cpt-sft-rag
- Repositorio nanochat de referencia: https://github.com/karpathy/nanochat
- Repositorio pedagogico del autor: https://github.com/gegedenice/AI-models-training
- Notebook que produce el modelo: https://github.com/gegedenice/AI-models-training/blob/main/decoder-finetuning/03-nanochat-sft-rag-service-public.ipynb
- Script de publicacion: https://github.com/gegedenice/AI-models-training/blob/main/hub/publish_pytorch.py
- Dataset de preguntas: https://huggingface.co/datasets/AgentPublic/sp_questions_corpus
- Dataset de fichas de Service-Public: https://huggingface.co/datasets/AgentPublic/service-public
- Sitio oficial de referencia: https://www.service-public.fr
