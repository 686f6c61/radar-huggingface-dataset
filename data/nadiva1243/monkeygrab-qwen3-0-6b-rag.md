# nadiva1243/MonkeyGrab-Qwen3-0.6B-RAG

## Resumen

MonkeyGrab-Qwen3-0.6B-RAG es un modelo de generacion de texto de 0,6 mil millones de parametros especializado en respuesta extractiva sobre documentos recuperados (RAG) en formato PDF. Lo desarrolla nadiva1243 como parte del proyecto MonkeyGrab, una aplicacion local de RAG para PDFs que combina recuperacion hibrida BM25 mas embeddings y generacion con Ollama. El modelo parte de Qwen/Qwen3-0.6B y se ha afinado mediante LoRA y destilacion de conocimiento desde el modelo profesor `qwen3:4b-instruct-2507`, entrenado sobre los prompts exactos que usa la aplicacion.

Su relevancia practica esta en el objetivo de diseno: sustituir a un modelo de 4B en GPUs con solo 4 GB de VRAM, manteniendo una calidad de respuesta cercana. En la puerta de evaluacion propia del proyecto (136 preguntas verificadas sobre 17 documentos en ingles, castellano y catalan), el modelo responde correctamente entre 126 y 127 casos, frente a 104-105 del Qwen3-0.6B original y 135 del profesor de 4B, con un consumo de 1,52 GB en Ollama y 2,68 GB incluyendo el reranker BGE.

Es, por tanto, un modelo de nicho: no es un asistente generalista, sino un componente de respuesta para un pipeline RAG concreto, con un formato de prompt especifico y una fuerte orientacion hacia respuestas cortas y extractivas (numeros, nombres, fechas) leidas del contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), afinado con LoRA r32 y destilacion de logits |
| Parametros totales | 596.049.920 (0,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrenado con secuencias de hasta 14.336 tokens; evaluado en la puerta con 16k de contexto (8k en el perfil `rag-lite`) |
| Tipos de cuantizacion | GGUF (Q4_K_M como referencia principal; tambien Q5_K_M y Q8_0 evaluados); pesos bf16 en safetensors en este repositorio |
| Idiomas soportados | Ingles, castellano y catalan |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, LoRA fusionado); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de Qwen3 con 0,6B de parametros, afinado mediante LoRA de rango 32 (alpha 64) aplicado a todas las proyecciones de atencion y MLP, con la perdida calculada unicamente sobre los tokens de respuesta y secuencias de hasta 14.336 tokens. Sobre el ajuste supervisado se anadio destilacion de logits: el profesor `qwen3:4b-instruct-2507` aporta sus top-32 log-probabilidades en cada posicion de respuesta, con una perdida combinada `0,5 * CE + 0,5 * KL(profesor || alumno)`. El entrenamiento completo se ejecuto en 4 h 37 min sobre una unica RTX 4060 Laptop, con un pico de 5,9 GB de VRAM, en bf16 y con batch efectivo de 8 durante 2 epocas.

Los datos de entrenamiento son 3.364 filas sobre 65 documentos (articulos de arXiv y articulos de Wikipedia en ingles, castellano y catalan), disjuntos del corpus de evaluacion. Se construyeron en varias fases: preguntas extractivas generadas por el profesor sobre fragmentos indexados y respondidas a traves del pipeline real de MonkeyGrab, conservadas solo si pasaban el corrector de la puerta; respuestas revisadas por Claude Haiku contra una rubrica y reescritas por Claude Sonnet cuando eran corregibles, con auditoria por muestreo de Claude Opus; pares pregunta-respuesta centrados en tablas y numeros, verificados uno a uno; y artefactos de estudio del profesor (resumen, esquema, cuestionario) para cada documento e idioma, para evitar que los datos de respuesta corta los erosionaran. El LoRA se fusiono al final del entrenamiento y los pesos se convirtieron con llama.cpp b11669. El dataset no se publica porque contiene pasajes literales de articulos de arXiv que no permiten redistribucion; los scripts lo reconstruyen desde las fuentes.

## Capacidades

- Generacion de texto y respuesta extractiva: responde preguntas factuales (numeros, nombres, fechas) leyendo el contexto proporcionado.
- RAG sobre documentos: disenado para el formato de prompt y contexto de MonkeyGrab (`SYSTEM_PROMPT_RAG` y `Answer.build_user_message`).
- Modos de estudio: genera resumenes, esquemas y cuestionarios sobre el documento, con estructura y fuentes.
- Conversacion multi-turno dentro del pipeline de la aplicacion.
- Descomposicion de consultas (query decomposition) en el perfil `rag-lite`.
- Multilingue en ingles, castellano y catalan, con el mismo formato de contexto.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.
- El modo thinking de Qwen3 se desactiva en el ejemplo de uso (`enable_thinking=False`); no se documenta entrenamiento especifico para modo razonamiento.

## Casos de uso

- Respuesta sobre PDFs en equipos con 4 GB de VRAM: el modelo actua como generador de respuestas en el perfil `rag-lite` de MonkeyGrab junto al reranker BGE, con 2,68 GB en total, lo que permite desplegar un RAG local completo en portatiles modestos.
- Extraccion de datos de tablas y cifras: preguntas del tipo "que valor tiene X en la tabla Y" sobre articulos cientificos, aprovechando el entrenamiento especifico en pares centrados en tablas y numeros.
- Resumenes y esquemas de documentos: generacion de artefactos de estudio (resumen, esquema, cuestionario) sobre articulos de arXiv o Wikipedia en los tres idiomas soportados.
- Asistente de estudio multilingue: consulta de apuntes y articulos en castellano, catalan o ingles manteniendo el mismo formato de contexto y prompt.
- Sustitucion de un modelo de 4B en produccion local: cuando el profesor `qwen3:4b-instruct-2507` no cabe en la GPU, este modelo ofrece 126-127 respuestas correctas frente a 135 del profesor, con un consumo de VRAM un 61 % menor (1,52 GB frente a 3,90 GB en Ollama).
- Despliegue en Ollama o llama.cpp en entornos de escritorio: el GGUF Q4_K_M permite integrarlo en flujos locales sin GPU dedicada de gama alta, con una latencia mediana de 6,2 s por caso en una RTX 4060 Laptop.
- Pipeline de atencion documental interna: respuesta a preguntas sobre normativa, manuales o informes en PDF con recuperacion hibrida BM25 mas embeddings y reranker previo.

## Benchmarks y rendimiento

Evaluacion propia del proyecto (puerta de MonkeyGrab): 136 preguntas verificadas manualmente sobre 17 articulos y documentos de Wikipedia por idioma (ingles, castellano y catalan), de las cuales 124 son factuales y 12 son modos de estudio. Todos los modelos de una fila se compararon en la misma ejecucion y con la misma recuperacion. Hardware: RTX 4060 Laptop (8 GB), Ollama 0.40, contexto de 16k, cache KV q8_0.

| Modelo | Respondidas /136 | Estudio /12 | Mediana s/caso | VRAM en Ollama |
|---|---|---|---|---|
| `qwen3:0.6b` original | 104-105 | 10 | 6,5 | no disponible |
| **Este modelo, Q4_K_M** | **126-127** (seis ejecuciones) | **12** | 6,2 | **1,52 GB** |
| `qwen3:4b-instruct-2507` (profesor) | 135 | 12 | 9,6 | 3,90 GB |

En el perfil `rag-lite` (contexto de 8k), el modelo responde 126 de 136 y 143 de 156 en la puerta global, con 1.058 MiB para el modelo y 2.676 MiB con el reranker. Sin reranker y con contexto de 8k baja a 115 de 136. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,52 GB en Ollama con Q4_K_M; 1.058 MiB para el modelo en el perfil `rag-lite`; 2.676 MiB incluyendo el reranker BGE.
- Pesos bf16 en safetensors: aproximadamente 1,2 GB de repositorio, inferencia comoda en GPUs de 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 3060, etc.); en el proyecto se uso una RTX 4060 Laptop de 8 GB. Para mayor throughput, A100 o H100 no son necesarias dado el tamano, pero son compatibles.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas con 4 GB o mas.
- Opciones de despliegue: Ollama (GGUF Q4_K_M), llama.cpp, transformers con `AutoModelForCausalLM`, text-generation-inference (segun tags) y endpoints compatibles.
- Latencia y throughput: mediana de 6,2 s por caso en la puerta con RTX 4060 Laptop, Ollama 0.40 y contexto de 16k; el profesor de 4B tarda 9,6 s por caso en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puerta MonkeyGrab (/136) | VRAM Ollama | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MonkeyGrab-Qwen3-0.6B-RAG | 0,6B | 16k (entrenado hasta 14.336) | 126-127 | 1,52 GB | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3-0.6B original | 0,6B | 32k (Qwen3) | 104-105 | no disponible | Apache 2.0 | Hugging Face |
| qwen3:4b-instruct-2507 (profesor) | 4B | 256k (Qwen3) | 135 | 3,90 GB | Apache 2.0 | Ollama / Hugging Face |

La comparacion se limita a la puerta propia del proyecto; no hay datos de benchmarks estandar para establecer comparaciones mas amplias.

## Limitaciones y advertencias

- Entrenado y medido con el system prompt y el formato de contexto de MonkeyGrab. Con otros prompts RAG se comporta como un Qwen3-0.6B con sesgo hacia respuestas cortas y extractivas, sin las ventajas del ajuste.
- Entrenado sobre evidencia rerankeada: sin reranker y con contexto de 8k baja a 115 de 136 en la puerta. Se recomienda mantener un reranker delante del modelo.
- Sus errores restantes son mayoritariamente numeros leidos incorrectamente de una tabla.
- Con contexto vacio inventa respuestas (la model card se interrumpe en ese punto; no se detalla el alcance de la alucinacion).
- El dataset de entrenamiento no se publica por restricciones de redistribucion de los articulos de arXiv utilizados.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- El modelo es de nicho y con pocas descargas (154) y ningun like en el momento de la consulta; no hay validacion externa independiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los documentos fuente en cada despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nadiva1243/MonkeyGrab-Qwen3-0.6B-RAG
- GGUF para Ollama y llama.cpp: https://huggingface.co/nadiva1243/MonkeyGrab-Qwen3-0.6B-RAG-GGUF
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio MonkeyGrab: https://github.com/iDiagoValeta/localOllamaRAG
- Codigo y registro de experimentos de entrenamiento: https://github.com/iDiagoValeta/localOllamaRAG/tree/develop/training
