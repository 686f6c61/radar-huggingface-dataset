# IteraCompute/IteraCoder-9B-v2

## Resumen

IteraCoder-9B-v2 es un modelo de lenguaje de 9.653 millones de parametros desarrollado por IteraCompute como un ajuste fino (finetune) sobre Qwen/Qwen3.5-9B. Se presenta como un modelo especializado en generacion de codigo y uso de agentes, con soporte multimodal imagen-texto (pipeline image-text-to-text), orientado a tareas de programacion, razonamiento matematico y tool calling en entornos de agentes.

El modelo se distribuye bajo licencia Apache-2.0 y esta disponible en formato safetensors (BF16 nativo), con variantes oficiales en FP8 y GGUF. Su propuesta de valor principal es ofrecer un rendimiento competitivo en tareas de codigo dentro de un presupuesto de memoria reducido: segun la model card, alcanza un 91,7 % de Pass@1 en un benchmark determinista de 36 tareas, con una mejora de +38,9 puntos porcentuales respecto al modelo base, y puede ejecutarse en GPUs de 8 GB en cuantizacion Q4_K_M.

La relevancia actual del modelo radica en su enfoque de post-entrenamiento en tres etapas (SFT con rsLoRA+, ORPO y GRPO-RLVR online) que busca corregir el comportamiento de razonamiento excesivo de los modelos compactos, reduciendo el consumo de tokens en las etiquetas think y mejorando la tasa de cierre de las mismas. El modelo soporta los idiomas ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion Gated-DeltaNet (hibrida, segun la model card) y vision encoder; incluye Multi-Token Prediction (MTP) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo, FP8 (E4M3, 128x128), GGUF Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 4 shards, 17,98 GiB), FP8 (11,54 GiB), GGUF (5,43 / 7,04 / 9,11 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y conserva su arquitectura base: un transformer con capas de atencion Gated-DeltaNet (proyecciones in_proj_qkv, in_proj_z y out_proj), un encoder de vision con 333 tensores y 15 tensores de Multi-Token Prediction (MTP). El ajuste fino se realizo en BF16 nativo con rsLoRA+ (r=32, alpha=32, LoRA+ con tasa de aprendizaje 4,0x para la matriz B), adaptando 200 proyecciones densas de atencion, Gated-DeltaNet y MLP (80,22 millones de parametros, un 0,845 % del total). Los tensores de vision, MTP y las puertas recurrentes de DeltaNet (in_proj_a, in_proj_b, conv1d, A_log, dt_bias) permanecen intactos y bit-exactos.

El post-entrenamiento consta de tres etapas: (1) SFT con rsLoRA+ sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO; (2) ORPO monolitico, con una precision de preferencia del 98,8 % y un margen de log-odds de +2,6297; y (3) GRPO-RLVR online con recompensas verificables densas, rollouts en grupo G=4 sobre un pool de 48 tareas disjuntas del conjunto de evaluacion (20 tareas de tests unitarios en subprocesos Python aislados, 20 tareas de matematicas sistemas/algoritmicas y 8 tareas de tool use con XML estricto), con conformado de sintaxis y cierre al estilo DAPO (ast.parse y disciplina de presupuesto) y regularizacion KL mediante disable_adapter() sin VRAM extra (KL medio de 0,00405). La recompensa verificable online paso de 0,8281 en la primera mitad a 0,8752 en la segunda, con una tasa de aprobacion online del 85,71 % y un 96,43 % de cierre. El pico de VRAM durante el entrenamiento fue de 20,2 GiB en una NVIDIA A100-SXM4-40GB.

## Capacidades

- Generacion de texto y codigo en ingles y chino.
- Razonamiento con modo adaptativo (adaptive-thinking): el modelo alterna entre razonamiento rapido y profundo, con disciplina de presupuesto de tokens en las etiquetas think.
- Razonamiento matematico y tareas algoritmicas/sistemas.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), con el vision encoder preservado bit-exacto.
- Soporte de tool calling y function calling, con tareas de tool use en XML estricto incluidas en el entrenamiento RLVR.
- Soporte de agentes y razonamiento multi-paso, orientado a flujos de trabajo de agentes de codigo.
- Multi-Token Prediction (MTP) para decodificacion especulativa.
- Compatibilidad con vLLM y SGLang para despliegue de alto rendimiento.

## Casos de uso

- Asistente de programacion local en equipos de desarrollo: el modelo puede ejecutarse en una GPU de 8 GB (RTX 4060/3060) con cuantizacion Q4_K_M (5,43 GiB) y mantener un 91,7 % de Pass@1, lo que permite integrarlo en entornos de desarrollo sin acceso a la nube.
- Agentes de codigo autonomos: su entrenamiento en tool calling con XML estricto y razonamiento multi-paso lo hace adecuado para pipelines de agentes que invocan herramientas, ejecutan tests y corrigen codigo de forma iterativa.
- Generacion de codigo en produccion con tool calling: puede integrarse en pipelines de CI/CD para generar parches, escribir tests unitarios o resolver incidencias, aprovechando la disciplina de presupuesto de tokens para reducir latencia y truncamientos.
- Atencion al cliente tecnica multilingue (ingles y chino): el modelo puede gestionar conversaciones multi-turno en estos dos idiomas, aunque no se dispone de datos sobre la longitud de contexto soportada.
- Analisis de capturas de pantalla o diagramas tecnicos: gracias a su soporte image-text-to-text, puede interpretar imagenes junto con texto, por ejemplo para explicar diagramas de arquitectura o capturas de errores.
- Servicio de inferencia de alto rendimiento en la nube: la variante FP8 (11,54 GiB) con Tensor Cores nativos y soporte de vLLM/SGLang permite servir el modelo en GPUs de 16 GB (RTX 4060 Ti 16G, RTX 4080, L4) con mayor throughput.
- Razonamiento matematico y resolucion de problemas algoritmicos: el entrenamiento GRPO-RLVR sobre tareas de matematicas sistemas/algoritmicas respalda su uso en entornos educativos o de evaluacion tecnica.

## Benchmarks y rendimiento

La model card presenta un benchmark determinista de 36 tareas (IteraCoder-36-Deterministic-Eval-v1) ejecutado sobre los pesos BF16 fusionados, con do_sample=False y max_new_tokens=768. Los datos disponibles son parciales:

| Metrica | Base Qwen3.5-9B | IteraCoder-9B-v2 | Delta verificado |
|---|---|---|---|
| Pass@1 global (36 tareas) | no disponible en el extracto | 91,7 % | +38,9 pp |
| Precision de preferencia ORPO | no disponible | 98,8 % | no disponible |
| Margen de log-odds ORPO | no disponible | +2,6297 | no disponible |
| Recompensa verificable online (GRPO-RLVR) | no disponible | 0,8752 (segunda mitad) | no disponible |
| Tasa de aprobacion online | no disponible | 85,71 % | no disponible |
| Tasa de cierre de etiquetas think | no disponible | 96,43 % | no disponible |
| Aceleracion wall-clock (pesos fusionados) | no disponible | 1,72x | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,98 GiB en BF16 (4 shards), 11,54 GiB en FP8, 5,43 GiB en GGUF Q4_K_M, 7,04 GiB en Q6_K y 9,11 GiB en Q8_0.
- GPU recomendadas: 1x 24 GB (RTX 4090, L4, A100) para BF16; 1x 16 GB (RTX 4060 Ti 16G, RTX 4080, L4) para FP8; 1x 8 GB (RTX 4060/3060) para GGUF Q4_K_M.
- Cabe en GPU consumer: si, en RTX 4090 (BF16), RTX 4080/4060 Ti 16G (FP8) y RTX 4060/3060 (GGUF Q4_K_M). Tambien en Apple Silicon de 16 GB.
- Opciones de despliegue: vLLM, SGLang, Transformers, Ollama, LM Studio y llama.cpp.
- Latencia y throughput: la model card indica una aceleracion wall-clock de 1,72x en los pesos fusionados respecto a la referencia, pero no se proporcionan cifras absolutas de latencia ni tokens por segundo.
- Entrenamiento: pico de 20,2 GiB de VRAM en NVIDIA A100-SXM4-40GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-9B-v2 | 9,65B | no disponible | 91,7 % Pass@1 (36 tareas, benchmark propio) | Apache-2.0 | Hugging Face (BF16, FP8, GGUF) |
| Qwen3.5-9B (modelo base) | no disponible | no disponible | referencia del benchmark propio (delta de +38,9 pp) | Apache-2.0 | Hugging Face |
| IteraCoder-9B-v2-FP8 | 9,65B | no disponible | misma arquitectura, cuantizacion FP8 (31,55 dB SQNR) | Apache-2.0 | Hugging Face |
| IteraCoder-9B-v2-GGUF | 9,65B | no disponible | misma arquitectura, cuantizacion GGUF | Apache-2.0 | Hugging Face |

La model card menciona que el modelo supera a bases sin ajustar de 27B y 35B, pero no se proporcionan los nombres ni los resultados de esos modelos en la informacion disponible. No hay datos de benchmarks estandar que permitan una comparativa directa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos especificos.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; como modelo de codigo y agentes, requiere verificacion de las salidas en produccion.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; no se especifica la longitud de contexto soportada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: los benchmarks presentados son un conjunto propio de 36 tareas deterministas, no benchmarks estandar de la comunidad, por lo que la comparabilidad con otros modelos es limitada. La model card no incluye resultados de MMLU, HumanEval ni GSM8K. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa muy limitada. La fecha de creacion indicada (2026-12-20) es posterior a la fecha actual, lo que sugiere que los metadatos pueden no ser fiables.
- El modelo depende de la arquitectura Qwen3.5-9B y de su tokenizador y plantilla de chat; los cambios en el modelo base pueden afectar la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-9B-v2-FP8
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-9B-v2-GGUF
- Coleccion IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
