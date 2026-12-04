# keunha/rag-assignment-qwen2.5-1.5b-prompt

## Resumen

Este repositorio contiene dos adaptadores PEFT entrenados sobre Qwen/Qwen2.5-1.5B-Instruct para una tarea muy concreta: eliminar el prompt fijo de un pipeline RAG de respuesta corta sobre NQ-open. En lugar de enviar al generador un system prompt extenso, instrucciones, etiquetas de pasaje y plantilla de chat, el modelo recibe unicamente lineas `title: text` con los pasajes comprimidos y la pregunta, y ha aprendido el comportamiento de respuesta corta directamente en los pesos. Es un experimento de investigacion academica (asignatura de RAG) publicado por el usuario keunha, no un modelo de proposito general.

Se ofrecen dos variantes: un adaptador LoRA con rango 16 y alpha 32 aplicado a todas las capas lineales (18,5 M de parametros entrenables, fusionable en inferencia), y un soft prompt de 16 vectores de dimension 1536 (24,6 K parametros) con el modelo base congelado. Ambos se entrenaron sobre 20.000 preguntas del conjunto `train_qa.jsonl` con contextos comprimidos, una epoca, batch 16 y AdamW.

La relevancia es limitada pero instructiva: demuestra que es posible desplazar la ingenieria de prompt hacia el ajuste fino en tareas RAG de dominio acotado, reduciendo el numero de tokens de entrada (322 para LoRA frente a un prompt fijo que se eliminaria) a costa de especializar el modelo y perder generalidad. El checkpoint base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre transformer decoder-only Qwen2.5-1.5B-Instruct; variante soft prompt de 16 vectores |
| Parametros totales | 1.500 millones (modelo base) + 18,5 M entrenables (LoRA) o 24,6 K (soft prompt) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene pesos PEFT en safetensors y `soft.pt`) |
| Idiomas soportados | no disponibles (heredados del modelo base, no declarados por el autor) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y `soft.pt` (soft prompt); requiere el modelo base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parametros. Sobre el se aplican dos tecnicas PEFT: LoRA con rango 16, alpha 32 y adaptadores en todas las capas lineales, fusionable en el momento de la inferencia; y un soft prompt de 16 vectores de dimension 1536 con el modelo completamente congelado. En ambos casos el objetivo es sustituir el prompt fijo del pipeline RAG (system prompt, instruccion, etiquetas de pasaje y plantilla de chat) por comportamiento aprendido en los pesos.

El entrenamiento usa 20.000 preguntas del fichero `train_qa.jsonl` con contextos comprimidos del repositorio `rag-assignment-artifacts` (`train/train.jsonl`), tomando como objetivo la primera respuesta dorada. Se realizo una sola epoca con batch 16, optimizador AdamW, learning rate 2e-4 para LoRA y 3e-3 para el soft prompt, con un 3% de warm-up y decaimiento lineal. El pipeline RAG de referencia combina recuperacion densa con e5-large-v2 (top-5) y compresion de frases con BM25, limitando cada pasaje a 5 fragmentos de 40 palabras. No se documenta RLHF, DPO ni datos adicionales.

## Capacidades

- Generacion de respuestas cortas extractivas sobre contextos RAG comprimidos, sin necesidad de prompt de sistema.
- Procesamiento de entradas en formato `title: text` seguidas de la pregunta, aprendido durante el ajuste.
- Dos modos de despliegue: adaptador LoRA fusionable o soft prompt con modelo base congelado.
- Razonamiento y codigo: no evaluados ni documentados en este checkpoint; las capacidades heredadas del modelo base no se han validado tras el ajuste.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el ajuste se realizo sobre NQ-open, en ingles.
- Capacidades especiales: ninguna declarada (sin vision, audio ni modo de pensamiento explicito).

## Casos de uso

- Respuesta corta sobre un corpus propio en un pipeline RAG: el adaptador LoRA se fusiona en Qwen2.5-1.5B-Instruct y responde directamente a partir de pasajes `title: text`, eliminando el coste de tokens del prompt fijo (322 tokens de entrada en el conjunto de desarrollo).
- Prototipado de sistemas de preguntas y respuestas extractivas: util como referencia para medir cuanto se gana al mover la ingenieria de prompt a los pesos, con metricas span-EM y F1 ya reportadas.
- Investigacion academica sobre PEFT: comparativa directa entre LoRA (18,5 M parametros, EM .541) y soft prompt (24,6 K parametros, EM .519) sobre la misma tarea, con hiperparametros documentados.
- Despliegue de bajo coste en CPU o GPU modesta: el modelo base de 1,5 B y el adaptador de 0,1 GB permiten servir el pipeline en hardware limitado, aunque la latencia no esta documentada.
- Baseline para experimentos de compresion de contexto: el pipeline de referencia (e5-large-v2 top-5 + BM25, 5 x 40 palabras) sirve como punto de partida reproducible para probar variantes de recuperacion.
- Docencia y replicacion: el codigo de entrenamiento esta en la carpeta `training/` del repositorio de la asignatura, lo que facilita reproducir el ajuste con los mismos datos y semillas.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de desarrollo (span-EM / F1 sobre NQ-open):

| Variante | Metodo | Parametros entrenables | Span-EM | F1 | Tokens de entrada |
|---|---|---|---|---|---|
| `lora/` | LoRA r=16, alpha=32, todas las lineales | 18,5 M | 0,541 | 0,602 | 322 |
| `soft_prompt/soft.pt` | 16 soft-prompt vectors [16, 1536], modelo congelado | 24,6 K | 0,519 | 0,582 | 338 |

No se han publicado resultados comparativos frente a otros modelos ni metricas en conjuntos de test en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 1,5 B en fp16 se situa en torno a 3-4 GB, y en cuantizacion de 4 bits alrededor de 1-2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no documentadas. Por tamano, cualquier GPU con al menos 8 GB de VRAM deberia poder ejecutar el modelo base en precision reducida.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060, 4060, 4090 y similares), aunque no hay validacion publicada.
- Opciones de despliegue: el adaptador LoRA puede fusionarse y servirse con vLLM, TGI o llama.cpp tras conversion a GGUF; el soft prompt requiere cargar `soft.pt` junto al modelo base con la libreria PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keunha/rag-assignment-qwen2.5-1.5b-prompt | 1,5 B + 18,5 M (LoRA) o 24,6 K (soft) | no disponible | Ajuste PEFT para RAG de respuesta corta sobre NQ-open | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (segun model card del base, no verificado aqui) | Modelo instructivo generalista | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3 B | 32.768 tokens (segun model card del base, no verificado aqui) | Modelo instructivo generalista de mayor tamano | apache-2.0 | Hugging Face |

La comparativa directa con otros adaptadores RAG no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta hecho para NQ-open con un pipeline RAG concreto (e5-large-v2 top-5 + BM25, 5 x 40 palabras); fuera de ese formato de entrada el rendimiento puede degradarse.
- Idiomas: el entrenamiento se realizo en ingles; no hay evaluacion multilingue y el autor no declara idiomas soportados.
- Sesgos: no documentados; al heredar el modelo base, puede reproducir sesgos presentes en Qwen2.5-1.5B-Instruct.
- Alucinacion: el ajuste busca respuestas cortas extractivas, pero no se ha evaluado la tasa de respuestas incorrectas fuera del conjunto de desarrollo.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene sus propios terminos que deben respetarse.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia; sin mantenimiento ni issues documentados.
- Sin cuantizaciones publicadas: no hay GGUF ni AWQ en el repositorio, por lo que el despliegue en CPU requiere conversion manual.
- Sin datos de contexto maximo ni de latencia: no apto para planificacion de produccion sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/keunha/rag-assignment-qwen2.5-1.5b-prompt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de artefactos del dataset: `rag-assignment-artifacts` (referenciado en la model card, sin URL directa disponible)
- Codigo de entrenamiento: carpeta `training/` del repositorio de la asignatura (sin URL directa disponible)
