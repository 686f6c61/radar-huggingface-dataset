# jacob-valdez/tensorcode-investigator-cognitive-experimental-001

## Resumen

TensorCode investigator cognitive experimental 001 es un componente de un sistema de respuesta a preguntas condicionada por evidencia (evidence-conditioned question answering), desarrollado por el usuario jacob-valdez y publicado bajo la libreria propietaria TensorCode. No es un modelo de lenguaje generalista, sino una pieza extraida del chatbot experimental `tensorcode-chatbot-cognitive-experimental-001`: contiene el generador de hipotesis, el verificador de fuentes, las operaciones de ranking, el espacio de trabajo (workspace) y el codificador de recuperacion. El modelo real de realizacion de respuestas (el realizer) no esta incluido; pertenece al Chatbot.

El checkpoint suma 259.627.940 parametros (647 tensores) y se distribuye en safetensors con un tamano de repositorio de 2,1 GB. La revision `main` usa una actualizacion de workspace acotada (`memory_update="relative_rms_bounded"`) y solo carga con TensorCode 0.4.0a4 (commit fuente `090ebc4`); la revision anterior `a5ee35f6...` requiere el commit `6607a8b`. La evidencia debe proporcionarla explicitamente el llamador y las afirmaciones generadas son hipotesis, no hechos verificados.

Su relevancia es acotada y experimental: sirve como referencia para arquitecturas de QA con verificacion por NLI y abstencion, pero no dispone de benchmark independiente propio ni de licencia declarada. El unico idioma indicado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de componentes: generador flan-t5-small adaptado, verificador NLI DeBERTa-v3-small, ranker Electra y codificador de recuperacion MiniLM; workspace con actualizacion acotada (`relative_rms_bounded`) |
| Parametros totales | 259.627.940 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible (las licencias de los modelos base y datasets siguen aplicando: SQuAD CC-BY-SA-4.0, espejo QA2D MIT) |
| Formato de pesos | safetensors (647 tensores; sha256 `dce1d1b77d7eb2a0004cda91d7cedf64645e1ea727af65e55524a1367e18c697`) |

## Arquitectura y entrenamiento

El modelo no es un transformer unico, sino un conjunto de componentes acoplados. El generador de propuestas parte de `google/flan-t5-small` (revision `0fc9ddf7...`) y se adapto sobre 1024 declaraciones humanas QA2D enlazadas a contextos originales de SQuAD, con una tasa de aprendizaje base de 5e-5 (la revision anterior usaba 3e-5). El verificador es `cross-encoder/nli-deberta-v3-small` (revision `fa2804...`) con adaptacion a SNLI y calibracion de temperatura sobre datos retenidos; el ranker es `jacob-valdez/tensorcode-investigator-hotpot-001` y el codificador de recuperacion es `sentence-transformers/all-MiniLM-L6-v2` con pooling de media enmascarada y normalizacion L2, ambos reutilizados sin cambios byte a byte.

La innovacion principal es el workspace acotado con actualizacion `relative_rms_bounded`, que sustituye la actualizacion no acotada de la revision previa. El checkpoint se genero con `bot.investigator.save_pretrained(...)` sobre el Chatbot de reemplazo congelado, sin entrenamiento separado. La verificacion es por NLI fuente a fuente, con umbrales definidos por el autor; la calibracion SNLI no establece probabilidades de verdad calibradas para QA sobre evidencia. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generacion de hipotesis de respuesta a partir de una pregunta y un conjunto de evidencias aportadas por el llamador.
- Verificacion de soporte por fuente mediante NLI (puntuaciones source-wise).
- Ranking de candidatos con el ranker Electra incluido.
- Recuperacion sobre un corpus de evidencias mediante el codificador MiniLM (pooling de media enmascarada, normalizacion L2).
- Espacio de trabajo (workspace) con memoria de actualizacion acotada entre pasos.
- Capacidad de abstencion: el sistema puede no responder cuando la evidencia no soporta una conclusion.
- Interfaz programatica `investigate(...)` que devuelve propuestas y puntuaciones NLI por fuente.
- No incluye realizacion de respuestas finales (el realizer pertenece al Chatbot).
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No se documentan capacidades de vision, audio ni modo thinking.
- Multilingue: solo ingles.

## Casos de uso

- Verificacion de afirmaciones contra fuentes documentales: se pasa una pregunta y un conjunto de pasajes con `source_id` y el modelo devuelve propuestas con puntuaciones NLI por fuente, util para auditar respuestas generadas por otro sistema antes de publicarlas.
- QA con evidencia cerrada en dominios regulados: en entornos donde cada respuesta debe estar respaldada por un documento concreto, el componente permite registrar que fuente soporta cada hipotesis y descartar las no soportadas.
- Deteccion de omisiones y sustituciones de fuente: los controles de omision y reemplazo de fuente del autor abstenian en los 16 casos, lo que sugiere su uso como filtro de integridad documental en pipelines de extraccion.
- Recuperacion de pasajes relevantes: el codificador MiniLM incluido alcanzo 100 % top-1 y top-5 sobre 64 pasajes oracle, adecuado para prefiltrar evidencia en un sistema de busqueda documental interno.
- Generacion de declaraciones a partir de contextos: el generador rinde 36/128 declaraciones exactas y F1 de tokens 0,8414 en QA2D/SQuAD, util para convertir pares pregunta-respuesta en afirmaciones verificables en tareas de curacion de datos.
- Investigacion reproducible en arquitecturas cognitivas: al fijar el hash de commit y usar `local_files_only`, sirve como banco de pruebas para estudiar abstencion, calibracion NLI y actualizacion de memoria acotada sin depender de proveedores de inferencia alojados.
- Filtro previo en pipelines RAG: integrado antes de un modelo generativo mayor, puede rechazar respuestas sin soporte documental y reducir alucinaciones en atencion al cliente o soporte tecnico, siempre que la evidencia se aporte de forma explicita.

## Benchmarks y rendimiento

El autor declara explicitamente que no existe un benchmark independiente del Investigator; la evaluacion de pipeline corresponde al Chatbot contenedor.

| Prueba | Resultado |
|---|---|
| Igualdad del state dict con el componente del Chatbot | Bit a bit igual (647 tensores) |
| Receipts de `investigate()` frente al componente del Chatbot | Iguales en los 32 casos de evaluacion |
| Round-trip `save_pretrained` / `from_pretrained` | State dict bit a bit igual, configuracion y receipts identicos |
| Chatbot contenedor, 32 preguntas HotpotQA distractor-validation con pasajes oracle | 3 respondidas, 29 abstenidas; 2 correctas, 1 incorrecta |
| Controles de omision de fuente (8) y reemplazo de fuente (8) | 16/16 abstenidos |
| Recuperacion MiniLM sobre 64 pasajes oracle | 100 % top-1 y top-5 |
| Generador en QA2D/SQuAD document-disjoint | 36/128 declaraciones exactas, F1 de tokens 0,8414 (revision previa: 30/128, 0,8292) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 259,6 M de parametros, en fp32 el peso ronda 1,0 GB y en fp16 unos 0,5 GB, a lo que hay que sumar los modelos base (flan-t5-small, DeBERTa-v3-small, MiniLM y el ranker).
- GPU recomendadas: el autor valido el componente en una NVIDIA GB10; por tamano, cualquier GPU consumer con 8 GB o mas deberia ser suficiente, aunque no se documentan pruebas en RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, segun el recuento de parametros, aunque la informacion no lo confirma con medidas.
- Opciones de despliegue: exclusivamente mediante la libreria TensorCode (`Investigator.from_pretrained(...)`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el modelo no llama a un proveedor de inferencia alojado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorcode-investigator-cognitive-experimental-001 | 259,6 M (componente) | no disponible | QA con evidencia, NLI y abstencion | no disponible | Hugging Face, requiere TensorCode 0.4.0a4 |
| tensorcode-chatbot-cognitive-experimental-001 | no disponible | no disponible | Chatbot completo que incluye realizer y politica de seleccion | no disponible | Hugging Face |
| flan-t5-small (base del generador) | ~77 M | 512 tokens (tipico en T5) | Seq2seq generalista | Apache 2.0 | Hugging Face, transformers |
| cross-encoder/nli-deberta-v3-small (base del verificador) | ~184 M | 512 tokens (tipico) | Clasificacion NLI | no verificada en esta ficha | Hugging Face |

No se dispone de comparativas de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No establece cognicion general, razonamiento multi-hop fiable ni garantias factuales, segun el propio autor.
- El NLI fuente a fuente puede rechazar conclusiones validas que cruzan varias fuentes y aceptar afirmaciones erroneas o irrelevantes; en la evaluacion acepto una respuesta incorrecta sobre EgyptAir 990.
- Las puntuaciones y el cribado definido por el autor no son verdad de referencia.
- Las evaluaciones de QA con evidencia y de recuperacion episodica usan corpus oracle pequenos; las revisiones las hicieron asistentes, no anotadores humanos independientes.
- No hay benchmark independiente del Investigator; los resultados de pipeline pertenecen al Chatbot contenedor.
- Solo soporta ingles.
- La licencia no esta declarada; antes de uso comercial deben revisarse las licencias de los modelos base y de los datasets (SQuAD CC-BY-SA-4.0, espejo QA2D MIT).
- Dependencia estricta de la version de TensorCode: `main` solo carga con 0.4.0a4 (commit `090ebc4`) y la revision previa solo con el commit `6607a8b`; conviene fijar el hash de commit para reproducibilidad.
- No incluye el realizer, por lo que no produce respuestas finales por si mismo.
- Las afirmaciones generadas son hipotesis y requieren verificacion externa antes de usarse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jacob-valdez/tensorcode-investigator-cognitive-experimental-001
- Chatbot contenedor: https://huggingface.co/jacob-valdez/tensorcode-chatbot-cognitive-experimental-001
- Ranker: https://huggingface.co/jacob-valdez/tensorcode-investigator-hotpot-001
- Generador base: https://huggingface.co/google/flan-t5-small
- Verificador base: https://huggingface.co/cross-encoder/nli-deberta-v3-small
- Codificador de recuperacion: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
