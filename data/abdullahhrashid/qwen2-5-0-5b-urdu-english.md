# abdullahhrashid/qwen2.5-0.5b-urdu-english

## Resumen

`abdullahhrashid/qwen2.5-0.5b-urdu-english` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen2.5-0.5B`, desarrollado por el usuario abdullahhrashid, orientado a generacion de texto conversacional bilingue urdu-ingles. El objetivo es mejorar las capacidades de instruccion y traduccion en urdu de un modelo base muy pequeno (0,5B parametros), un idioma con escasa representacion en modelos abiertos.

El entrenamiento combina un preentrenamiento continuado con una mezcla del 80 % urdu y 20 % ingles, seguido de un ajuste supervisado (SFT) sobre 9.344 instrucciones que incluyen pares de traduccion bidireccional, preguntas y respuestas en urdu, razonamiento e instrucciones generales en ingles. El adaptador usa rango 32 e incorpora embeddings aprendidos para los tokens ChatML.

Es relevante porque demuestra que con un adaptador LoRA ligero (el repositorio ocupa 0,2 GB) se pueden obtener mejoras medibles en urdu sobre un modelo de 0,5B, tanto en evaluacion por juez LLM como en perplexity y en metricas de traduccion chrF2. Su uso declarado es la experimentacion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA de rango 32 sobre un base de 0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 montado sobre `Qwen/Qwen2.5-0.5B`, un transformer decoder-only de 0,5B parametros. El adaptador incluye embeddings aprendidos para los tokens ChatML, lo que permite al modelo manejar correctamente la plantilla de chat del base en el contexto bilingue.

El proceso de entrenamiento tiene dos fases: primero un preentrenamiento continuado (continual pretraining) con una mezcla del 80 % urdu y 20 % ingles, y despues un ajuste supervisado sobre 9.344 instrucciones. Los datasets declarados son `Salesforce/wikitext`, `Almanships/Urdu-Training-for-NLP`, `saillab/alpaca-urdu-cleaned`, `databricks/databricks-dolly-15k`, `sentence-transformers/parallel-sentences-tatoeba` y `large-traversaal/urdu-instruct`. El conjunto de instrucciones incluye pares de traduccion bidireccional, QA en urdu, razonamiento e instrucciones generales en ingles. No se indica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en urdu e ingles con plantilla ChatML.
- Instrucciones bilingues: el adaptador se entreno sobre instrucciones en ambos idiomas.
- Traduccion bidireccional urdu-ingles (evaluada con FLORES+ en ambos sentidos).
- Preguntas y respuestas en urdu.
- Razonamiento basico e instrucciones generales en ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion urdu-ingles en entornos de bajo recurso: el adaptador mejora el chrF2 del base en ambos sentidos (15,61 En→Ur y 21,12 Ur→En frente a 3,15 y 1,13 del base), por lo que es util para prototipos de traduccion asistida donde no se dispone de modelos grandes.
- Atencion al cliente en urdu: puede gestionar conversaciones multi-turno con la plantilla ChatML del base; su tamano de 0,5B permite desplegarlo en CPU o GPU de gama baja para respuestas basicas.
- Asistente educativo en urdu: el SFT incluye QA en urdu y pares de instruccion, adecuado para responder preguntas sencillas en un chatbot academico.
- Generacion de texto bilingue para experimentacion: util como banco de pruebas para estudiar el efecto de LoRA y preentrenamiento continuado en idiomas de bajos recursos.
- Clasificacion o etiquetado asistido en urdu: el modelo puede usarse como base para tareas de generacion condicionada en pipelines de NLP en urdu.
- Evaluacion de tecnicas de adaptacion: el repositorio incluye resultados y scripts (`project/results`, `project/benchmark`) que sirven para reproducir comparativas entre SFT directo, CPT-SFT y small-data CPT-SFT.

## Benchmarks y rendimiento

Resultados publicados en la model card (juez de referencia: Gemma 4 12B Instruct; 60 prompts bilingues; traduccion con 40 pares FLORES+ en ambos sentidos):

| Modelo | Urdu judge | English judge | Translation judge | Overall /5 | chrF2 En→Ur | chrF2 Ur→En |
|---|---:|---:|---:|---:|---:|---:|
| Base | 1,00 | 2,33 | 1,00 | 1,67 | 3,15 | 1,13 |
| Official Instruct | 1,07 | 2,67 | 1,00 | 1,87 | 13,88 | 23,00 |
| Small-data CPT-SFT | 1,83 | 2,43 | 1,00 | 2,13 | 11,65 | 20,22 |
| Direct SFT | 1,90 | 2,80 | 1,00 | 2,35 | 16,34 | 19,98 |
| CPT-SFT | 1,90 | 2,63 | 1,00 | 2,27 | 15,61 | 21,12 |

El adaptador final obtuvo perplexity de 12,60 en test de urdu y 25,96 en test de ingles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre un base de 0,5B, los pesos en bfloat16 ocupan aproximadamente 1 GB; con cuantizacion de 4 bits el base puede bajar a unos 0,3-0,5 GB (estimacion, no confirmada en la informacion).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en portatiles.
- Opciones de despliegue: el ejemplo usa `peft.AutoPeftModelForCausalLM` y `transformers`; el repositorio incluye `app.py` con interfaz Gradio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen2.5-0.5b-urdu-english | 0,5B (adaptador LoRA) | No disponible | No disponible | Hugging Face (52 descargas) | Enfoque bilingue urdu-ingles |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible | No disponible | Hugging Face | Base sin adaptacion a urdu; chrF2 muy inferior |
| Qwen2.5-0.5B Instruct (oficial) | 0,5B | No disponible | No disponible | Hugging Face | Mejor en ingles, peor en urdu segun la tabla del autor |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica que el modelo es para experimentacion academica y que las respuestas y traducciones pueden contener errores factuales o semanticos.
- Riesgo de alucinacion: al ser un modelo de 0,5B, la fiabilidad factual es limitada, especialmente en razonamiento y conocimiento del mundo.
- Limitaciones de idioma: solo urdu e ingles; no se documenta soporte de otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de produccion.
- El modelo es un adaptador LoRA, no un modelo completo: requiere cargar el base `Qwen/Qwen2.5-0.5B` junto con el adaptador.
- Los resultados de evaluacion usan un juez LLM (Gemma 4 12B Instruct) y conjuntos pequenos (60 prompts, 40 pares FLORES+), por lo que la significancia estadistica es limitada.
- No se documenta soporte de tool calling, agentes ni contexto largo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/abdullahhrashid/qwen2.5-0.5b-urdu-english
- Resultados del proyecto: https://huggingface.co/abdullahhrashid/qwen2.5-0.5b-urdu-english/tree/main/project/results
- Benchmark del proyecto: https://huggingface.co/abdullahhrashid/qwen2.5-0.5b-urdu-english/tree/main/project/benchmark
- Codigo del proyecto: https://huggingface.co/abdullahhrashid/qwen2.5-0.5b-urdu-english/tree/main/project
- Instrucciones y fuentes de datos: https://huggingface.co/abdullahhrashid/qwen2.5-0.5b-urdu-english/blob/main/project/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
