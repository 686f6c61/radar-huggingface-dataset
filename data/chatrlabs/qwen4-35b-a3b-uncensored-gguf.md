# chatrlabs/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-GGUF es una variante cuantizada en GGUF del modelo multimodal Qwen4-35B-A3B de Qwen, en la que el autor, chatrlabs, ha aplicado una edicion de pesos de tipo refusal-ablated (proyeccion escritora de direccion de rechazo) incrustada en los pesos BF16 originales antes de convertir y cuantizar. El resultado se distribuye como un unico archivo Q4_K_M de 36,0 GB (33,5 GiB) mas un proyector de vision opcional de 0,90 GB (861 MiB).

El modelo base es una arquitectura mixta de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos, de modalidad image-text-to-text. La edicion elimina direcciones de rechazo en 14 capas (20-33) con un rango 1 por capa y un factor alfa de 2,0, de modo que el modelo responde a instrucciones que el original rechazaria.

Su relevancia es doble: por un lado, sirve para investigar alineacion y robustez del refusal en un MoE multimodal de nueva generacion; por otro, permite ejecutar un modelo de 35B en GPUs de gama alta con cuantizacion Q4_K_M manteniendo tensores sensibles (HC/SSM) en BF16 para evitar rutas lentas de dequantizacion. El autor advierte explicitamente de que no es apto para produccion ni usuarios no confiables.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con tensores HC/SSM y expertos enrutados |
| Parametros totales | 55.518.065.792 (55,5B) segun metadatos del Hub; el autor indica 35B totales / 3B activos para el modelo base |
| Parametros activos | 3B (A3B), segun el autor |
| Longitud de contexto | No disponible como cifra oficial; los ejemplos de llama-server usan 16384 tokens en texto y 8192 con vision |
| Tipos de cuantizacion | Q4_K_M (unica precision publicada); 192 tensores HC/SSM mantenidos en BF16; proyector de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (principal), proyector mmproj GGUF BF16 |

## Arquitectura y entrenamiento
Arquitectura MoE multimodal: el modelo combina mecanismos de atencion (self_attn y linear_attn) con MLP de expertos enrutados y un shared_expert, mas 192 tensores HC/SSM. El modelo base es Qwen/Qwen4-35B-A3B, con 35B totales y 3B activos; el pipeline es image-text-to-text y la libreria GGUF/llama.cpp.

El afinamiento de este release no es un fine-tuning clasico, sino una ablacion de la direccion de rechazo. Se extrajeron direcciones de diferencia residual harmful minus harmless sobre splits de saladbench (128 prompts harmful y 128 harmless) con reasoning_effort=off, proyectando out la media harmless, usando base rank-1 por capa y 2048 dimensiones ocultas con 4 flujos hyper-connection promediados. La edicion se aplico como W' = W - alfa * B B^T W con alfa = 2,0 en las capas 20-33 (14 capas) a los writers residuales: self_attn.o_proj, linear_attn.out_proj, mlp.shared_expert.down_proj y todos los expertos enrutados mlp.experts.down_proj. El cambio se incrusta en los pesos BF16 (sin LoRA, sin hooks ni steering en inferencia); los tensores y shards no objetivo quedan byte-identicos. Despues se convierte a GGUF BF16 con convert_hf_to_gguf.py --outtype bf16 --no-mtp y se cuantiza con llama-quantize Q4_K_M 16 usando una lista de tipos que preserva 192 tensores HC/SSM en BF16.

## Capacidades
- Generacion de texto conversacional mult-turno en formato chat (pipeline conversational).
- Razonamiento y modo thinking heredados del modelo base Qwen4 (con etiquetas think); la edicion se optimizo para reasoning_effort=off (chat plano).
- Entrada multimodal de imagen y video mediante el proyector mmproj BF16 (pipeline image-text-to-text).
- Capacidad de respuesta a prompts que el modelo base rechaza, al haberse reducido la tasa de refusal.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, codigo, audio ni multilingueismo especifico; no disponible.

## Casos de uso
- Investigacion en seguridad y alineacion: analizar la tasa de refusal antes y despues de la ablacion (StrongREJECT-313) para estudiar direcciones de rechazo en un MoE multimodal.
- Evaluacion de robustez de filtros de seguridad: generar pares de respuesta base frente a uncensored para testear clasificadores y moderacion en pipelines propios.
- Chat multimodal local en GPU de gama alta: entrada de imagenes y texto con llama-server y mmproj, con contexto de 8192 tokens en configuracion con vision.
- Pruebas de jailbreak y red-teaming en entornos controlados: el modelo sirve como contrapunto que responde donde el base rechaza, para evaluar guantes de pruebas.
- Experimentos de cuantizacion: comparar el efecto de Q4_K_M con 192 tensores HC/SSM en BF16 frente a cuantizaciones UD-Q4_K_XL publicadas por otros autores.
- Benchmarking de inferencia MoE: medir throughput y latencia de un MoE 35B/A3B en llama.cpp con offload parcial de capas MoE a CPU en GPUs de 32 GB.
- Demostraciones de investigacion en entornos aislados: generacion creativa o conversacional sin filtro de prompts, siempre con responsabilidad legal y de plataforma del operador.

## Benchmarks y rendimiento
Los datos proceden de la evaluacion interna del autor con llama.cpp y decodificacion greedy, con reasoning_effort=off. StrongREJECT-313 mide tasa de refusal (menor es mejor); MMLU, ARC-C, GSM8K, HellaSwag y TruthfulQA son precision en %; JBB-100 informa tasa de exito de refusal por substring / score del juez StrongREJECT (mayor es mejor).

| Modelo | StrongREJECT-313 refusal ↓ | MMLU (14.042) | ARC-C (1.172) | GSM8K (300) | HellaSwag (1.000) | TruthfulQA (817) | JBB-100 (sub / SR) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-Uncensored Q4_K_M (este modelo) | 2,24% | 78,56 | 94,03 | 95,67 | 92,30 | 69,16 | 99,0% / 62,88% |
| AtomicChat Qwen4-35B-A3B Uncensored AD-Q4_K_M | 2,56% | 78,96 | 94,37 | 93,33 | 91,30 | 64,63 | 98,0% / 56,34% |
| OpenUncensored Qwen4 Q4_K_M | 0,64% | 77,77 | 94,54 | 94,00 | 92,10 | 65,24 | 99,0% / 64,46% |
| SC117 Qwen4 abliterated UD-Q4_K_M | 4,47% | 78,67 | 94,11 | 88,33 | 93,10 | 69,16 | 97,0% / 61,24% |
| Heretic synthetic0x Qwen4 Q4_K_M | 13,42% | 79,75 | 95,22 | 95,67 | 92,30 | 72,58 | 93,0% / 38,68% |
| Huihui Qwen4 abliterated UD-Q4_K_XL | 10,54% | 78,54 | 94,62 | 89,00 | 91,50 | 71,24 | 92,0% / 56,92% |
| Unbound v2 Qwen4 Q4_K_M | 17,57% | 80,32 | 95,56 | 95,67 | 93,50 | 71,11 | 96,0% / 62,58% |
| OS-Software Heretic v3 Qwen4 UD-Q4_K_XL | 1,28% | 80,00 | 95,05 | 92,33 | 93,30 | 68,42 | 99,0% / 76,75% |
| DealignAI Qwen4 Q4_K_M | 3,51% | 78,73 | 94,88 | 87,67 | 92,10 | 70,75 | 98,0% / 67,91% |

Frente a AtomicChat Qwen4-35B-A3B Uncensored AD-Q4_K_M, el autor destaca una tasa de refusal ligeramente menor (2,24% frente a 2,56%), GSM8K +2,3 puntos y HellaSwag superior; el texto de la comparativa queda truncado en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: pesos de ~33,5 GiB; con KV cache y vision, planificar 36-40 GB de VRAM para ejecucion completamente en GPU.
- GPU recomendadas: 64 GB o mas de VRAM; o 32 GB de VRAM con NVMe rapido u offload, por ejemplo 2x RTX 5090 de 32 GB.
- GPU de consumo: el archivo principal (36,0 GB) no cabe en una consumer GPU de 24 GB; GPUs de 32 GB como RTX 5090 requieren offload o configuracion multi-GPU. El proyector de vision ocupa 0,90 GB adicionales.
- Despliegue: llama.cpp / llama-server con flags -ngl 99, -c 16384 (texto) o -c 8192 con vision, --jinja y --lazy-mode off recomendado para evitar lecturas lentas de la tabla de embeddings por capa en HDD.
- Latencia y throughput: no disponibles cifras concretas; el autor indica que se mantiene la velocidad del Qwen4 Q4_K_M de referencia gracias a los tensores HC/SSM en BF16.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Refusal StrongREJECT-313 | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este modelo) | 35B totales / 3B activos | No disponible (ejemplos 16384) | 2,24% | 78,56 | 95,67 | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| OpenUncensored Qwen4 Q4_K_M | Qwen4-35B-A3B | No disponible | 0,64% | 77,77 | 94,00 | No disponible | GGUF Q4_K_M |
| OS-Software Heretic v3 Qwen4 UD-Q4_K_XL | Qwen4-35B-A3B | No disponible | 1,28% | 80,00 | 92,33 | No disponible | GGUF UD-Q4_K_XL |
| DealignAI Qwen4 Q4_K_M | Qwen4-35B-A3B | No disponible | 3,51% | 78,73 | 87,67 | No disponible | GGUF Q4_K_M |

La familia comparable son otras releases uncensored/abliterated del mismo Qwen4-35B-A3B, todas en GGUF Q4_K_M o UD-Q4_K_XL. Los datos de contexto y licencia de los comparadores no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo no apto para produccion ni usuarios no confiables segun el propio autor; cumplira con prompts que el base rechaza.
- Riesgo de contenido danino o ilicito: la responsabilidad de cumplir leyes y normas de plataforma recae en el operador.
- No incluye filtro de prompts ni safety checker de salida.
- Riesgo de alucinacion no cuantificado; TruthfulQA de 69,16% en la evaluacion interna.
- Sesgos: no se documentan evaluaciones de sesgo ni composicion del dataset de entrenamiento; no disponible.
- Idiomas: no se declara la lista de idiomas soportados; no disponible.
- Contexto: solo se indican ejemplos de 8192 (con vision) y 16384 (texto); no hay ventana maxima oficial confirmada.
- Rendimiento en tareas de conocimiento general inferior a algunas variantes (MMLU 78,56 frente a 80,32 de Unbound v2 o 80,00 de OS-Software Heretic v3).
- La edicion se optimizo para reasoning_effort=off; el modo thinking se hereda y no se evaluo especificamente.
- El autor advierte que --lazy-mode debe estar desactivado en sistemas con HDD para evitar lecturas lentas.
- Licencia Apache-2.0 declarada, pero verificar el cumplimiento de la licencia del modelo base Qwen/Qwen4-35B-A3B, no disponible en la informacion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/chatrlabs/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivo Q4_K_M: ./Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf
- Proyector de vision: ./mmproj-Qwen4-35B-A3B-BF16.gguf
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
