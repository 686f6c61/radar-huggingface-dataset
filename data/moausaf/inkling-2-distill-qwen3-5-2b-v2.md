# MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v2

## Resumen

Inkling-2-Distill-Qwen3.5-2B-v2 es un ajuste fino experimental de Qwen/Qwen3.5-2B orientado a tool calling, function calling y busqueda multi-salto, publicado por el autor MoAusaf bajo licencia Apache 2.0. El modelo parte de los pesos de Qwen3.5-2B (2.274.069.824 parametros segun los metadatos del Hub) y se entrena en dos etapas: SFT con LoRA enmascarado por segmentos y RL on-policy con GRPO, con una fusion final 50/50 mediante WiSE-FT (0.5 * W_base + 0.5 * W_ft) para conservar la capacidad de seguimiento de instrucciones del modelo base.

El objetivo del modelo es servir como orquestador ligero en entornos de edge AI: decide cuando invocar herramientas (busqueda web, calculadora), cuando abstenerse ante peticiones irrelevantes y como encadenar varias llamadas para resolver preguntas que requieren informacion externa. El checkpoint se distribuye en safetensors y cuenta con una version GGUF companion en Q4_K_M de aproximadamente 1.26 GB, lo que lo hace desplegable en GPU de consumo y dispositivos con recursos limitados.

Es relevante ahora porque el autor ha publicado un checkpoint posterior (v4) que unifica el formato nativo de herramientas de OpenAI y mejora la puntuacion macro de 44,63 % a 49,71 % en modo con etiquetas think (y de 50,49 % en modo No-Think) en el modelo de 2B. La v2 aqui descrita debe considerarse una version intermedia de una linea de trabajo activa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; la model card de v4 menciona proyecciones de compuerta Gated DeltaNet recurrentes en la variante 0.8B) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repositorio companion; safetensors en el repo principal |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal, 4.6 GB); GGUF (repo companion) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B, un transformer de 2.274.069.824 parametros. El ajuste se realiza con LoRA enmascarado por segmentos (segment-delta masked SFT) seguido de RL on-policy con GRPO, y la fusion final se hace con WiSE-FT a alpha 0.5, es decir, una interpolacion 0.5 * W_base + 0.5 * W_ft. La model card de la version posterior (v4) detalla el esquema de entrenamiento de esa iteracion: r=32 para SFT (1,5 epocas, lr=6e-5) y r=16 para GRPO (32 actualizaciones activas no nulas con 7 verificadores RLVR deterministas, lr=1e-5); para la v2 no se publican los hiperparametros concretos.

Los datos de entrenamiento de la linea Inkling-2 provienen de trayectorias multi-salto atomicas de web_search y calc adaptadas de MuSiQue (CC-BY-4.0), function calling contrastivo 1:1 y abstencion ante irrelevancia adaptados de APIGen (CC-BY-4.0) y OASST2 (Apache-2.0), replay de formato verificado de Tulu-3 (ODC-BY), aritmetica del split de entrenamiento de GSM8K (MIT) y trayectorias de profesor de Inkling-2-Mini (Apache-2.0). El dataset de trayectorias y los logs de evaluacion por item estan publicados como MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2, con 0 solapamientos de 13-gramas y 8-gramas frente a la evaluacion held-out sobre 3.774 elementos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling, con formato nativo de herramientas y soporte de llamadas encadenadas.
- Razonamiento multi-salto con busqueda web: el modelo puede emitir varias llamadas a una herramienta de busqueda y componer la respuesta final.
- Abstencion ante peticiones irrelevantes: capacidad entrenada explicitamente para no invocar herramientas cuando la peticion no lo requiere (BFCL v3 Irrelevance).
- Uso de calculadora externa para aritmetica (evaluado con el test de la herramienta calc sobre GSM8K).
- Modo con etiquetas think y modo No-Think, segun la model card de v4; en v2 no se detalla el comportamiento de ambos modos.
- Capacidad de vision declarada por el tag image-text-to-text del Hub, aunque la model card no describe el uso multimodal.
- Capacidad de agentes y razonamiento multi-paso mediante el bucle de herramientas.
- Multilingue: limitado a ingles segun el campo language.

## Casos de uso

- Orquestador de agentes en edge: el modelo decide que herramienta invocar (busqueda, calculadora) en cada turno y encadena llamadas para resolver consultas que requieren informacion externa; su tamano de 2B y su GGUF Q4_K_M de 1.26 GB permiten ejecutarlo en dispositivos con poca memoria.
- Asistente de busqueda multi-salto: para preguntas que exigen combinar varios resultados (evaluado en Bamboogle), el modelo genera consultas atomicas y compone la respuesta final.
- Enrutamiento de peticiones con abstencion: en un pipeline de atencion al cliente o de API gateway, el modelo puede decidir si una peticion debe invocar una herramienta o responderse directamente, gracias a su entrenamiento en BFCL v3 Irrelevance (82,92 % de precision de abstencion declarada).
- Automatizacion de calculo en pipelines: el modelo puede delegar operaciones aritmeticas a una herramienta calc, util en flujos donde el modelo base falla en aritmetica exacta.
- Prototipado de function calling en local: al estar disponible en GGUF y safetensors, se puede integrar en llama.cpp, Ollama o vLLM para experimentar con llamadas a funciones sin depender de APIs externas.
- Evaluacion de tecnicas de destilacion y RL: el repositorio publica trayectorias, logs por item y el codigo del runtime C11 (exp-edge-gpu-compute), lo que lo convierte en un caso de estudio reproducible para investigadores que comparan SFT + GRPO + WiSE-FT.
- Filtro de relevancia en sistemas RAG: el modelo puede actuar como primera etapa que decide si una consulta requiere recuperacion externa antes de invocar el buscador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Bamboogle (Multi-Hop Search) | Sub-Span EM | 23,2 |
| Google FRAMES | Accuracy | 8,0 |
| BFCL v3 Irrelevance | Abstention Accuracy | 82,92 |
| BFCL v3 Live Simple | AST Accuracy | 39,53 |
| IFEval | Prompt-Level Strict Accuracy | 36,6 |
| GSM8K | Exact Match | 57,5 |

La model card de la version v4 incluye ademas una tabla comparativa con controles base iso-harness en Q4_K_M y temperatura 0,0 (N=1.514 items por ejecucion). En esa tabla, la columna 2B-v3 (predecesora directa de la v2) obtiene: Bamboogle SubEM 23,20 %, Google FRAMES 8,00 %, BFCL v3 Live Simple 68,99 %, BFCL v3 Irrelevance 74,17 %, IFEval 39,93 %, GSM8K 53,50 % y media no ponderada de 44,63 %. La v4 alcanza 49,71 % en modo con etiquetas think y 50,49 % en modo No-Think. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,26 GB en GGUF Q4_K_M; en safetensors FP16/BF16 el repositorio ocupa 4,6 GB, por lo que se necesitan alrededor de 5-6 GB de VRAM para cargar los pesos completos.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM para safetensors (RTX 3060, RTX 4060, RTX 4090); para GGUF Q4_K_M basta con GPUs de 2-4 GB o incluso CPU con llama.cpp.
- Cabe en GPU consumer: si, en RTX 3060/4060/4090 y en GPUs integradas con al menos 2 GB para la cuantizacion Q4_K_M.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y llama-server (usados por el autor en la evaluacion con GGUF), Ollama mediante el GGUF companion, vLLM y TGI como opciones estandar para safetensors. El autor publica un runtime C11 propio en el repositorio exp-edge-gpu-compute.
- Latencia y throughput: no disponible. La model card de v4 omite los tiempos totales porque las ejecuciones base difieren en un factor de 4-4,6x en tiempo de pared frente a una cache de busqueda no fijada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-2B-v2 | 2,27 B | no disponible | Tool calling y busqueda multi-salto sobre Qwen3.5-2B | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Inkling-2-Distill-Qwen3.5-2B-v4 | no disponible | no disponible | Misma linea, formato nativo de herramientas OpenAI, macro 49,71 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2,27 B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Inkling-2-Distill-Qwen3.5-0.8B-v4 | no disponible | no disponible | Version reducida de la misma linea, macro 39,86 % | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la misma familia y al modelo base, ya que la informacion disponible no incluye datos de otros modelos de 2B con enfoque de function calling.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta analisis de sesgos.
- Riesgo de alucinacion: los resultados en Google FRAMES (8,0 % de accuracy) y la precision de abstencion en BFCL v3 Irrelevance (82,92 %) indican que el modelo puede fallar en tareas de razonamiento multi-salto complejo y en la decision de abstenerse; en produccion conviene validar las respuestas con verificadores externos.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; no se publica la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-2B y los datos de entrenamiento tienen licencias diversas (CC-BY-4.0, Apache-2.0, ODC-BY, MIT); conviene revisar las obligaciones de atribucion de cada fuente.
- Caveat de version: el autor recomienda explicitamente la v4 sobre la v2; la v2 es un checkpoint intermedio con peor rendimiento macro (44,63 % frente a 49,71 % en 2B).
- Los resultados de benchmarks son declarados por el autor y no estan verificados (campo verified: false en el model-index).
- El tag image-text-to-text sugiere capacidad multimodal, pero la model card no documenta su uso ni su calidad; no debe asumirse en produccion sin validacion.
- La evaluacion se realizo en Q4_K_M GGUF con temperatura 0,0 y un harness especifico; el rendimiento en otros formatos o temperaturas puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v2
- Version posterior recomendada (v4): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4
- Pesos GGUF companion: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de trayectorias y logs de evaluacion: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
