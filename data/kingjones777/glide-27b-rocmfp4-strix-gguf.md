# kingjones777/GLiDE-27B-ROCmFP4-STRIX-GGUF

## Resumen

GLiDE-27B-ROCmFP4-STRIX-GGUF es una cuantización en formato ROCmFP4 del modelo base fastino/GLiDE-27B, empaquetada en GGUF y optimizada específicamente para GPUs AMD Strix Halo (arquitectura gfx1151, chip Ryzen AI Max+ 395). El modelo base cuenta con 25.624.600.064 parámetros (unos 27B nominales) con embeddings atados y un vocabulario de 248.320 tokens, derivado de una variante modificada de la familia Qwen3.8-27B.

La particularidad de este GGUF es que contiene únicamente el backbone transformer de texto del modelo original: no incluye el encoder de visión ni la readout de decisión de 255 vías que caracteriza a GLiDE, por lo que funciona como un servidor de generación de siguiente token, no como el modelo de decisión completo. La cuantización ocupa 14,07 GB con una media de 4,39 bits por peso, lo que permite ejecutar un modelo de 27B en un chip con memoria unificada como el Ryzen AI Max+ 395, algo imposible con el BF16 original (48.880 MiB).

Su relevancia ahora reside en que es una de las primeras implementaciones de ROCmFP4 (tipos ggml 100-106) aplicadas a un modelo de este tamaño para hardware AMD consumer/edge, un espacio donde hasta la fecha dominaban las optimizaciones para NVIDIA y Apple Silicon. El lanzamiento requiere un runtime específico (Super ROC) y un drafter especulativo Qwen3.8-27B-DFlash2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes de atención lineal (derivada de Qwen3.8-27B) |
| Parámetros totales | 25.624.600.064 (según metadatos del Hub) |
| Parámetros activos | No disponible (no es un MoE) |
| Longitud de contexto | 262.144 tokens nativos en el GGUF; ejemplo de despliegue con 131.072 |
| Tipos de cuantización | ROCmFP4 (4,25 bits/peso con una escala por 32 pesos; 4,5 bits/peso con dos escalas por 32 pesos) para capas feed-forward, atención y recurrentes; Q6_K para el embedding de entrada; FP32 para capas recurrentes, normas y escalas. Media de 4,39 bits/peso |
| Idiomas soportados | No disponibles |
| Licencia | fastino-community (licencia "other" con términos publicados en fastino/GLiDE-27B/LICENSE) |
| Formato de pesos | GGUF (tipos ggml 100-106 ROCmFP4, Q6_K, F32), más dos ficheros de ruta prefill .a4w / .a4r |

## Arquitectura y entrenamiento

El modelo base GLiDE-27B es un transformer de 64 bloques con embeddings atados (no existe tensor `output.weight` separado) y vocabulario de 248.320 tokens. Las etiquetas del repositorio indican ascendencia Qwen3.5/Qwen3.8 y descripción como "decision model": upstream, GLiDE produce una readout de 255 vías que puntúa preguntas tipadas en un único forward pass. Esta cuantización conserva únicamente el transformer de texto; se descartaron los tensores visuales y la readout de 255 vías del repositorio original.

La construcción se ha realizado en dos fases: conversión de los safetensors BF16 de fastino/GLiDE-27B a un único GGUF BF16 (850 tensores, 48.880,09 MiB, 16,00 BPW) y posterior cuantización mediante un método imatrix propio con dos ficheros de ruta prefill 4-bit ("route" .a4w de 8.640.268.824 bytes y "down-rot256" .a4r de 2.878.866.208 bytes) derivados de los propios pesos BF16 del modelo. Los tipos de tensor en el fichero final son: 416 de tipo 101, 80 de tipo 100, 353 F32 y 1 Q6_K, sumando 13.421,67 MiB a 4,39 BPW. El proceso completo tardó 188,5 s.

No consta información sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o SFT en el modelo base.

## Capacidades

- Generación de texto autoregresiva (servidor de siguiente token).
- Ejecución con decodificación especulativa mediante el drafter externo Qwen3.8-27B-DFlash2 (arquitectura DFlash2) y prompt lookup.
- Reutilización de caché de prefijo: se documenta reutilización de 1.802 de 1.802 tokens en el segundo turno de un prefijo de 1.802 tokens, y 1.802 de 1.899 en el turno siguiente.
- Ventana de contexto larga: 262.144 tokens nativos, con ejemplo de despliegue a 131.072.
- El modelo NO expone la API de decisión nativa de GLiDE (readout de 255 vías).
- El modelo NO soporta visión en este paquete.
- No se han documentado capacidades de razonamiento, código, matemáticas ni tool calling: las pruebas del autor con una petición de herramienta de clima devolvieron HTTP 200 con `finish_reason=length` y sin `tool_calls`.
- Idiomas: no disponibles.

## Casos de uso

- Evaluación de cuantizaciones ROCmFP4 en Strix Halo: medir la degradación frente a Q8_0 en perplexity (1,0193× con la pila completa de rutas activas, 1,0319× con solo la ruta de cinco tensores) y validar estabilidad numérica en capas recurrentes.
- Servidor de inferencia local en Ryzen AI Max+ 395: usar el modelo como columna vertebral de texto con 131k de contexto y memoria unificada, aprovechando que 14,07 GB caben junto al sistema operativo.
- Investigación sobre decodificación especulativa con drafter DFlash2: el paquete sirve como referencia para medir speedups de `--speculative dflash2` + `--prompt-lookup` sobre un Qwen3.8-27B cuantizado.
- Benchmark de runtime Super ROC: usar el GGUF y sus rutas .a4w/.a4r como caso de prueba reproducible de los tipos ggml 100-106, útil para desarrolladores que integren ROCmFP4 en sus propios runtimes.
- Experimentación con arquitecturas recurrentes de contexto largo: los 262.144 tokens nativos permiten probar recuperación de información en documentos extensos sin sharding de KV.
- Reproducción de研究成果 de cuantización: el corpus con sha256 `167d6b72...` y el dato de PPL Q8_0 = 373.673 permiten reproducir la comparativa exacta del autor.
- Base de partida para reinyectar la readout de decisión: desarrolladores que quieran recuperar la capacidad de decisión nativa de GLiDE pueden usar este GGUF como punto de partida y añadir la cabeza en FP32 o BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

El autor publica, sin embargo, una medición de perplexity sobre texto retenido, contexto 4096, 5 chunks y 10.235 tokens evaluados (segunda mitad de cada chunk), con corpus sha256 `167d6b72bcaf3e0139fa407889b7b1aeee18e304ec5b5ce6135efb669b9647f8`:

| Fichero / configuración | PPL | Ratio vs Q8_0 |
|---|---:|---:|
| Q8_0 de referencia (no distribuido) | 373.673 | 1,000 |
| STRIX con ruta de cinco tensores activa | 385.580 | 1,0319 |
| STRIX con ruta de cinco tensores + down rotada + attention VW plegada | 380.893 | 1,0193 |

La PPL absoluta es elevada porque la cabeza nativa de GLiDE es una readout de 255 vías, no un `lm_head` generativo; el autor indica que la cifra comparable relevante es el ratio frente a Q8_0. El umbral de referencia de 1,02× Q8_0 se sitúa en PPL 381.146,46 y la pila completa lo supera por poco (1,0193×).

No se publican datos de throughput ni latencia en tokens por segundo para Strix Halo en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el fichero GGUF ocupa 14.084.639.424 bytes (13,1 GiB), con 4,39 BPW. La suma de la pila completa con los dos ficheros de ruta prefill (.a4w de 8,64 GB y .a4r de 2,88 GB) excede los 26 GB si se cargan simultáneamente.
- Hardware de referencia: Ryzen AI Max+ 395 con GPU Strix Halo (gfx1151). Es la única configuración con velocidades medidas; no se publican cifras concretas.
- GPUs adicionales: vista previa del runtime Super Roc para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas. No consta soporte para NVIDIA ni Apple Silicon (los tipos ggml 100-106 son específicos de ROCm/AMD).
- Si la GPU tiene menos memoria que el modelo, el runtime puede mantener algunas capas en memoria de sistema a menor velocidad.
- Opciones de despliegue: únicamente Super Roc (`superroc serve llm`), con entorno ROCm 7.2.4, `SUPERROC_ATTN_FOLDED=1`, `SUPERROC_ATTN_VW=1`, `SUPERROC_INT4_WEIGHTS`, `SUPERROC_INT4_TENSORS=ffn_gate,ffn_up,attn_gate,attn_q,attn_qkv`, `SUPERROC_INT4_DOWN_WEIGHTS`, `SUPERROC_INT4_DOWN_ROT=256`, `--context 131072`, `--think off`, `-t 0`, `--presence-penalty 0`, `--speculative dflash2` y `--prompt-lookup`. Stock llama.cpp rechaza estos tipos de tensor.
- Drafter especulativo: `Qwen3.8-27B-DFlash2-Q4_K_M.gguf` de z-lab/Qwen3.8-27B-DFlash2-GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Hardware objetivo | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| GLiDE-27B-ROCmFP4-STRIX (este) | 25.624.600.064 | 262.144 nativos | GGUF ROCmFP4 (4,39 BPW, 14,07 GB) | AMD Strix Halo (gfx1151), vista previa RDNA 3/3.5/4 | PPL 380.893 con pila completa (1,0193× Q8_0) | fastino-community | Repo HF público; runtime propio Super Roc |
| fastino/GLiDE-27B (BF16) | 25,6B nominales | No disponible | Safetensors BF16 (48.880 MiB, 16 BPW) | GPU con ≥48 GB | No disponible | fastino-community | Repo HF público |
| Qwen3.8-27B (familia base) | ~27B | No disponible | safetensors, GGUF (vía conversiones comunitarias) | GPU NVIDIA/AMD, Apple Silicon | No disponible en esta ficha | No disponible | Repo Qwen |
| Qwen3.8-27B-DFlash2-GGUF (drafter) | No disponible | No disponible | GGUF Q4_K_M | Complemento de decodificación especulativa | No disponible | No disponible | Repo HF de z-lab |

No se dispone de datos de benchmarks comunes que permitan una comparativa cuantitativa frente a un modelo alternativo de mismo tamaño orientado a hardware AMD.

## Limitaciones y advertencias

- Salida incoherente: el autor documenta que las completaciones de chat sobre este GGUF devuelven HTTP 200 con `finish_reason=length` y texto que no es inglés coherente, porque GLiDE no tiene un `lm_head` generativo entrenado y la readout de 255 vías se ha eliminado.
- Sin tool calling: una petición de herramienta de clima devolvió HTTP 200 con `finish_reason=length` y sin `tool_calls`.
- Sin visión: los tensores visuales del modelo base no se incluyen.
- Sin API de decisión: no se puede usar el comportamiento nativo de GLiDE (readout 255 vías).
- Requiere runtime no estándar: llama.cpp de serie rechaza los tipos ROCmFP4 (ggml 100-106); solo Super Roc, y con ROCm 7.2.4 exacto.
- Los ficheros de ruta .a4w/.a4r son específicos de este GGUF: el motor valida número de capas y anchura, pero usarlos con otro modelo de 27B las rutas cargan y devuelven respuestas incorrectas.
- Compatibilidad limitada: velocidades solo medidas en Strix Halo; el soporte en RDNA 3, RDNA 4 y otros RDNA 3.5 es "preview" y sin datos de rendimiento.
- Licencia fastino-community: es una licencia "other" con términos separados; el autor indica que el modelo requiere atribución/comunidad Fastino, pero el uso comercial debe verificarse contra el texto de LICENSE antes de producción.
- Idiomas no documentados: no se indica qué idiomas cubre el backbone, lo cual es relevante dado que el modelo base no está caracterizado lingüísticamente.
- Sin datos de sesgo ni de alucinación publicados; no hay evaluación de robustez ni de seguridad en la información disponible.
- PPL absoluta elevada (373.673 en Q8_0) por ausencia de `lm_head` generativo; no interpretar este número como calidad de lenguaje del modelo original.
- Embeddings atados en Q6_K: no existe un `output.weight` independiente, lo que limita ajustar la precisión de la capa de salida por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/GLiDE-27B-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-27B
- Licencia del modelo base: https://huggingface.co/fastino/GLiDE-27B/blob/main/LICENSE
- Drafter especulativo: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Release del runtime AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues del runtime Super Roc: https://github.com/kingjones30/superroc/issues/4
