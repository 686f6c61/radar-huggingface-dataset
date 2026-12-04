# knss12/Aphelion-Judge-3.8B

## Resumen

Aphelion-Judge-3.8B es un modelo especializado en la verificacion de groundedness y deteccion de alucinaciones en sistemas RAG (Retrieval-Augmented Generation). Lo desarrolla el autor independiente knss12 y se construye como un fine-tuning de microsoft/Phi-3.5-mini-instruct mediante QLoRA de 4 bits, con pesos fusionados a FP16. Su funcion concreta es auditar respuestas generadas por IA contra documentos de contexto recuperados, emitiendo un veredicto JSON deterministico con un campo de razon y un booleano de groundedness.

La propuesta tecnica se apoya en una supervision de Micro-Chain-of-Thought: el modelo genera una unica frase de auditoria atomica antes de emitir el veredicto booleano, lo que segun el autor eleva el F1 fuera de distribucion en 20,5 puntos frente a una linea base de JSON directo. Con 3.821 millones de parametros y contexto nativo de 131.072 tokens via LongRoPE, esta disenado para desplegarse en GPU de consumo o incluso en CPU y navegador mediante cuantizacion GGUF Q4_K_M.

Es relevante ahora porque ofrece una alternativa compacta y de baja latencia a los grandes modelos juez (7B-70B), orientada especificamente a tareas de entailment contextual cerrado en pipelines RAG de produccion, con licencia MIT y un benchmark de evaluacion congelado y auditable publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only denso (base Phi-3.5-mini-instruct) |
| Parametros totales | 3.821.079.552 (~3,82B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (LongRoPE) |
| Tipos de cuantizacion | FP16 (safetensors) y Q4_K_M (GGUF); entrenamiento en QLoRA 4-bit NF4 |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El backbone es un transformer causal denso de 32 bloques, dimension oculta d_model = 3072, MLP SwiGLU con dimension intermedia 8192, 32 cabezas de atencion, normalizacion RMSNorm y codificacion posicional LongRoPE con max_position_embeddings de 131.072 tokens. La adaptacion se realizo mediante QLoRA de 4 bits NF4 con rank 16, lora_alpha 32 y dropout 0,05, aplicado sobre qkv_proj, o_proj, gate_up_proj y down_proj; los adaptadores se fusionaron matematicamente a FP16 mediante W_merged = W_0 + (alpha / r) * B @ A.

El entrenamiento emplea supervision de Micro-Chain-of-Thought sobre el dataset wandb/RAGTruth-processed: el modelo aprende a emitir una frase de auditoria atomica (campo reason) antes del veredicto booleano (campo grounded). El chat_template del tokenizer incorpora un system prompt por defecto que impone conocimiento externo cero, descomposicion atomica de afirmaciones y tratamiento de la incertidumbre como no fundamentado (false). No se documentan en la informacion disponible el numero exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Verificacion de groundedness: clasifica si una respuesta esta respaldada por el contexto recuperado, con salida booleana.
- Deteccion de alucinaciones: identifica afirmaciones no soportadas por los documentos de contexto.
- Razonamiento Micro-CoT: genera una frase de auditoria atomica antes del veredicto, actuando como memoria de trabajo explicita.
- Salida JSON determinista: emite un objeto con campos reason y grounded, con 100% de cumplimiento JSON estricto en FP16.
- Modo de decodificacion determinista: contrato de decodificacion con temperature=0.0, do_sample=False y max_new_tokens=96.
- Soporte de contexto largo: hasta 131.072 tokens para pasajes extensos.
- Capacidades multilingues: solo ingles.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Auditoria de pipelines RAG en produccion: el modelo recibe la respuesta generada y el contexto recuperado, y emite un veredicto grounded/no grounded que puede filtrar respuestas antes de mostrarlas al usuario; su latencia p50 de ~2 s en GPU lo hace viable en linea.
- Guardarraíl de alucinaciones en atencion al cliente: se intercala entre el generador y el usuario final para bloquear respuestas no respaldadas por la base documental, aprovechando el 79,6% de recall en la clase FAIL.
- Evaluacion automatica de calidad de datasets: se usa como juez para etiquetar pares contexto-respuesta a gran escala, con salida JSON parseable y determinista que facilita el postprocesado.
- Despliegue en edge o navegador: la variante GGUF Q4_K_M (~2,40 GB) permite ejecutar la verificacion en CPU o via WebAssembly (demo wllama), util para entornos sin GPU.
- Moderacion de contenido generado en asistentes documentales: valida que las citas y afirmaciones de un asistente sobre manuales o contratos esten efectivamente contenidas en los fragmentos recuperados.
- Control de calidad en generacion aumentada sobre normativa: en dominios regulados donde una afirmacion no fundamentada tiene coste alto, el modelo actua como segunda pasada de verificacion antes de la publicacion.
- Integracion en pipelines de CI/CD de evaluacion: el SDK del repositorio GitHub permite ejecutar el juez sobre conjuntos de prueba congelados para detectar regresiones de groundedness entre versiones del generador.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el benchmark congelado Aphelion Frozen OOD RAG Benchmark (test_ood_pure, n=468; 218 soportadas / 250 no soportadas), con clase positiva FAIL (grounded == false):

| Release | Strict JSON | OOD F1 (FAIL) | Precision (FAIL) | Recall (FAIL) | Accuracy | Tokens salida | Latencia p50 | Latencia p95 |
|---|---|---|---|---|---|---|---|---|
| FP16 safetensors (GPU) | 100,0% | 0,7669 | 0,7398 | 0,7960 | 74,15% | 42,86 | 1.994,3 ms | 3.138,4 ms |
| Q4_K_M GGUF (CPU) | 99,57% | 0,7686 | 0,7538 | 0,7840 | 74,79% | 42,68 | 16.481,3 ms | 62.077,3 ms |

Delta de fidelidad de cuantizacion FP16 a Q4_K_M: +0,0017 en OOD F1, practicamente sin degradacion. El autor reporta ademas que la linea base Direct-JSON obtenia 0,562 de OOD F1 frente a 0,767 con Micro-CoT (+20,5 puntos). Estos resultados no estan verificados de forma independiente (verified: false en el model-index).

## Requisitos de hardware

- VRAM estimada: ~7,64 GB en FP16 para los pesos; con overhead de inferencia, se recomienda 10-12 GB de VRAM en FP16.
- Cuantizacion Q4_K_M: ~2,40 GB, ejecutable en CPU sin GPU dedicada.
- GPU recomendadas: A100 o H100 para alto throughput en FP16; RTX 4090, RTX 3090 o RTX 4080 para uso en GPU de consumo en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP16 (RTX 3060 12 GB, RTX 4070, RTX 4090) y en cualquier equipo con la variante GGUF Q4_K_M.
- Opciones de despliegue: transformers, vLLM (el autor garantiza comportamiento consistente del system prompt entre transformers y vLLM), llama.cpp y Ollama (Modelfile incluido en el directorio gguf), y navegador via wllama/WebAssembly.
- Latencia y throughput: p50 de 1.994,3 ms y p95 de 3.138,4 ms en GPU con FP16; p50 de 16.481,3 ms y p95 de 62.077,3 ms en CPU con Q4_K_M. Salida media de ~43 tokens por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aphelion-Judge-3.8B | ~3,82B | 131.072 | Juez RAG con Micro-CoT y salida JSON | MIT | Hugging Face (safetensors + GGUF) |
| microsoft/Phi-3.5-mini-instruct | ~3,82B | 131.072 | Modelo generalista de instrucciones | MIT | Hugging Face |
| PatronusAI/HaluBench (origen de datos) | no aplica | no aplica | Benchmark de alucinaciones, no modelo | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de resultados comparativos directos con otros modelos juez especializados de tamano similar; los datos de rendimiento de alternativas como jueces 7B o 70B no estan disponibles.

## Limitaciones y advertencias

- Solo soporta ingles; no esta validado para otros idiomas.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false).
- La precision en la clase FAIL es de 0,7398 en FP16, lo que implica una tasa relevante de falsos positivos al marcar respuestas como no fundamentadas.
- El accuracy global del 74,15% deja margen de error considerable para uso en produccion sin supervision humana.
- El modelo esta disenado exclusivamente para verificacion de groundedness; no es un generador de proposito general y su uso fuera de esa tarea no esta validado.
- El system prompt por defecto esta embebido en el chat_template; alterarlo puede degradar el comportamiento esperado.
- Riesgo de alucinacion en el propio campo reason de la auditoria, aunque el veredicto booleano sea el objetivo principal.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo sobre datos propios antes de desplegarlo.
- La latencia en CPU con Q4_K_M (p95 superior a 62 s) puede ser incompatible con flujos en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knss12/Aphelion-Judge-3.8B
- Repositorio GitHub (SDK y scripts de entrenamiento): https://github.com/knsiuss/aphelion-judge
- Demo en navegador (WebAssembly / wllama): https://huggingface.co/spaces/knss12/Aphelion-Judge-3.8B-Demo
- Dataset de evaluacion congelado: https://huggingface.co/datasets/knss12/aphelion-judge-eval-v1
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/wandb/RAGTruth-processed
- Commit de release fijado: https://huggingface.co/knss12/Aphelion-Judge-3.8B/commit/52715d8aa2b1bbc9ee728c78ec31815679796167
