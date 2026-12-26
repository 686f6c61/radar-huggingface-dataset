# aapnakaamkar/veriguard-3b-grpo

## Resumen

VeriGuard-3B es un modelo derivado de Qwen2.5-3B-Instruct, afinado por el usuario aapnakaamkar mediante un calentamiento SFT seguido de aprendizaje por refuerzo con GRPO (usando PatchFastRL y TRL de TRL/Unsloth), con el objetivo de actuar como juez estricto de alucinaciones en formato JSON y guardarraíl en tiempo de ejecucion. El modelo resuelve el problema de verificar si una respuesta generada por otro LLM esta fundamentada en un contexto dado, devolviendo un veredicto estructurado en JSON.

El punto de partida es Qwen2.5-3B-Instruct cuantizado a 4 bits en BNB, con 3.085.938.688 parametros totales y un repositorio de 6,2 GB en formato safetensors. El entrenamiento emplea el dataset PatronusAI/HaluBench, complementado segun la model card con particiones sin fuga de HaluEval, RAGTruth y DROP (1000 muestras), y una retencion fuera de dominio con FinanceBench, PubmedQA y CovidQA (150 muestras sin exposicion durante el entrenamiento).

Su relevancia radica en que ofrece un evaluador de alucinaciones ligero (3B) desplegable en hardware modesto, con un compromiso explicito entre tasa de falsos positivos y recall de fallos, y con salida JSON valida al 100 % en la evaluacion fuera de dominio reportada. La licencia y los idiomas no estan declarados en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base cuantizado a 4 bits BNB; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.085.938.688 parametros. Sobre esa base, el autor aplica primero un calentamiento supervisado (SFT) y despues GRPO (Group Relative Policy Optimization) mediante PatchFastRL y TRL de Unsloth, un esquema de RLHF sin modelo de recompensa critic en el que la recompensa se calcula por grupo de completions. El objetivo del post-entrenamiento es hacer que el modelo emita siempre un veredicto JSON valido sobre si una respuesta es fiel al contexto, penalizando tanto los fallos no detectados como los falsos positivos.

Los datos de entrenamiento provienen del dataset PatronusAI/HaluBench y, segun la model card, de particiones sin fuga agrupadas por pasaje de HaluEval, RAGTruth y DROP (1000 muestras). La evaluacion de generalizacion fuera de dominio se realiza sobre 150 muestras de FinanceBench, PubmedQA y CovidQA sin exposicion previa durante el entrenamiento. No se reporta el numero total de tokens de entrenamiento, la composicion exacta del dataset mas alla de las fuentes citadas, ni detalles de hiperparametros, recompensa o duracion del entrenamiento.

## Capacidades

- Generacion de veredictos en JSON estricto sobre si una respuesta esta respaldada por un contexto (campo de deteccion de alucinaciones).
- Actuar como juez de evaluacion (eval-judge) en pipelines de evaluacion de LLM.
- Funcionar como guardarraíl en tiempo de ejecucion sobre salidas de otros modelos.
- Capacidades de razonamiento y generacion heredadas de Qwen2.5-3B-Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modos especiales (thinking, vision, audio): no disponibles; la model card no los menciona.

## Casos de uso

- Guardarraíl en tiempo de ejecucion para chatbots RAG: antes de entregar una respuesta al usuario, se pide a VeriGuard-3B que verifique si los pasajes recuperados respaldan la afirmacion y que devuelva JSON con un veredicto, permitiendo bloquear o marcar respuestas no fundamentadas.
- Evaluacion automatizada de sistemas RAG: usarlo como juez en pipelines de evaluacion continua para medir la tasa de alucinacion de un sistema de preguntas y respuestas sobre corpus propios.
- Filtrado en generacion aumentada por recuperacion en dominios sensibles (finanzas, salud): su entrenamiento con particiones de dominio general y evaluacion fuera de dominio en FinanceBench y PubmedQA lo hace adecuado para pruebas de generalizacion a dominios no vistos.
- Auditoria de conjuntos de datos: puntuar pares (contexto, respuesta) de forma masiva para detectar etiquetas inconsistentes o respuestas no fieles al contexto antes de reentrenar otro modelo.
- Moderacion en produccion de texto generado: como modelo de 3B puede desplegarse como un segundo paso de verificacion junto a un LLM mas grande, reduciendo el coste de revision humana en casos de alta incertidumbre.
- Juez de recompensa auxiliar en RLHF: emitir puntuaciones JSON como parte de un pipeline de post-entrenamiento de otro LLM, empleando la salida estructurada para calcular recompensas.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son los de generalizacion fuera de dominio (150 muestras de FinanceBench, PubmedQA y CovidQA):

| Metric | Base Qwen2.5-3B | SFT Baseline | VeriGuard-3B (SFT+GRPO) |
|---|---|---|---|
| JSON Valid Rate | 0.9733 | 1.0 | 1.0 |
| Accuracy | 0.6067 | 0.56 | 0.5733 |
| Macro F1 | 0.6065 | 0.5484 | 0.5696 |
| FAIL Recall | 0.6267 | 0.72 | 0.48 |
| False Positive Rate | 0.4133 | 0.6 | 0.3333 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.085.938.688 parametros, en FP16/BF16 se requieren aproximadamente 6,2 GB solo para los pesos, mas KV cache y overhead (estimacion tipica en torno a 7-8 GB); en cuantizacion 4 bits, alrededor de 2 GB para los pesos.
- GPU recomendadas: A100, H100, L40S y RTX 4090 para inferencia en precision de 16 bits; en cuantizacion 4 bits cabe en GPUs consumer de gama media con 6-8 GB VRAM.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en cuantizacion 4 bits, y en tarjetas de 8-12 GB en 16 bits con margen suficiente para el contexto.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles con arquitecturas Qwen2 en safetensors o GGUF; la model card cita el uso de Unsloth/TRL para entrenamiento, no para despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (OOD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriGuard-3B (SFT+GRPO) | 3.085.938.688 | no disponible | Accuracy 0.5733, Macro F1 0.5696, FAIL Recall 0.48, FPR 0.3333 | no disponible | Hub (0 descargas) |
| Qwen2.5-3B-Instruct (base) | 3.085.938.688 | no disponible | Accuracy 0.6067, Macro F1 0.6065, FAIL Recall 0.6267, FPR 0.4133 | no disponible en esta ficha | Amplia (modelo upstream) |
| SFT Baseline (mismo autor) | 3.085.938.688 | no disponible | Accuracy 0.56, Macro F1 0.5484, FAIL Recall 0.72, FPR 0.6 | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos de deteccion de alucinaciones en la informacion proporcionada para una comparativa adicional.

## Limitaciones y advertencias

- Riesgo de alucinacion y de veredictos erroneos: el propio juez puede fallar; el recall de fallos en la evaluacion fuera de dominio es solo 0.48 (48 % de los casos FAIL detectados), lo que implica que mas de la mitad de las respuestas no fundamentadas no se detectan.
- La tasa de falsos positivos (0.3333) indica que aproximadamente uno de cada tres casos correctos se clasifica como fallo, con el consiguiente riesgo de bloquear respuestas validas.
- El rendimiento fuera de dominio (accuracy 0.5733) esta muy cerca del azar para una tarea binaria, por lo que no deberia usarse como juez unico en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto soportada no esta declarada en los metadatos; al tratarse de Qwen2.5-3B-Instruct, se hereda su ventana, pero no se confirma en la informacion.
- Idiomas: no declarados; el entrenamiento se basa en datasets en ingles (HaluBench, HaluEval, RAGTruth, DROP, FinanceBench, PubmedQA, CovidQA), lo que limita su fiabilidad en castellano.
- Restricciones de licencia: la licencia no esta declarada; debe verificarse la licencia de Qwen2.5-3B-Instruct antes de cualquier uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion externa ni de ecosistema de usuarios.
- El modelo fue entrenado sobre una base cuantizada a 4 bits (unsloth/Qwen2.5-3B-Instruct-bnb-4bit); no se indica si los pesos publicados conservan esa cuantizacion o estan en 16 bits, a pesar de que el repo ocupa 6,2 GB.

## Enlaces

- Hugging Face: https://huggingface.co/aapnakaamkar/veriguard-3b-grpo
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Dataset PatronusAI/HaluBench: https://huggingface.co/datasets/PatronusAI/HaluBench
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
