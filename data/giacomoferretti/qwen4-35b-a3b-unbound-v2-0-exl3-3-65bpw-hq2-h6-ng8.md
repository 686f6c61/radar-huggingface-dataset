# giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-3.65bpw-hq2-h6-ng8

## Resumen

Este repositorio contiene una cuantización EXL3 del modelo Qwen4-35B-A3B-Unbound v2.0, realizada por el usuario giacomoferretti con ExLlamaV3 1.7.5. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, derivado del modelo base de nokeepai y orientado a tareas multimodales de imagen-texto a texto.

La cuantización emplea el formato EXL3 a 3,65 bits por peso (bpw) con ajuste HQ2 y precisión H6 en el `lm_head`, diseñada específicamente para ejecutarse en GPUs de 24 GB como la RTX 3090 o la RTX 4090. El objetivo es reducir el peso en VRAM hasta unos 14,87 GiB de pesos en GPU (excluyendo embeddings y visión descargados a RAM), manteniendo una fidelidad alta frente al modelo BF16 original: una divergencia KL media de 0,0489 y un incremento de perplejidad del 3,01%.

El modelo base incorpora modo de razonamiento configurable mediante etiquetas think, con niveles `xhigh`, `high`, `low` y `off`, así como decodificación especulativa mediante cabezas MTP cuantizadas. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Qwen4 (`qwen4_moe`) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 128K en los benchmarks del autor (configuración `cache_mode: "8,4"`) |
| Tipos de cuantizacion | EXL3 a 3,65 bpw, HQ2, H6 (variante H8 disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / exllamav3) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts de la familia Qwen4, con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un rendimiento cercano a modelos densos de mayor tamaño con un coste computacional por token mucho menor. El pipeline declarado es `image-text-to-text`, lo que confirma capacidades de visión integradas. El modelo base es `nokeepai/Qwen4-35B-A3B-Unbound` v2.0, y esta versión es únicamente una conversión de pesos, no un fine-tune.

La conversión se realizó con ExLlamaV3 1.7.5 e incluye cabezas draft MTP (multi-token prediction) cuantizadas con `-hq 2`, que habilitan decodificación especulativa. El repositorio incluye un `ngram_embedding.safetensors` compartido de 20,80 GB que se descarga en streaming desde disco, y los pesos de visión y embeddings se pueden descargar a RAM (`vision_offload: true`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento configurable mediante etiquetas think con niveles `xhigh`, `high`, `low` y `off`.
- Generación de código, incluyendo tareas de coding complejas con razonamiento extendido.
- Capacidades de visión (entrada imagen-texto a texto).
- Tool calling y function calling, con pruebas específicas de llamadas profundas a herramientas en contexto de 52K tokens.
- Recuperación de información en contexto largo (prueba multi-needle con 69K tokens, 11/11 de acierto).
- Decodificación especulativa mediante cabezas MTP (draft mode `mtp`, 3 tokens de draft).
- Capacidades multilingües: el autor reporta pruebas en italiano con 0 fallos de CJK, UTF-8 inválido o bucles en la variante H6.

## Casos de uso

- Asistente de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección de errores, aprovechando el tool calling y el modo de razonamiento `low` para tareas rápidas o `xhigh` con presupuesto acotado para tareas complejas.
- Atención al cliente multimodal: al aceptar imagen-texto a texto, puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens, permitiendo incluir historial extenso e imágenes adjuntas del usuario.
- Agentes autónomos con uso de herramientas: las pruebas de deep tool call en 52K tokens demuestran capacidad de ejecutar llamadas a herramientas (por ejemplo, `bash`) en cadenas de razonamiento largas sin entrar en bucles cuando se configura correctamente.
- Análisis de documentos extensos: la recuperación multi-needle 11/11 en 69K tokens lo hace adecuado para preguntas y respuestas sobre contratos, informes o bases de conocimiento largas.
- Despliegue en estación de trabajo con GPU de 24 GB: al ocupar aproximadamente 14,87 GiB de pesos en GPU, cabe en una RTX 3090 o RTX 4090 con margen para caché KV de 128K y visión descargada a RAM, lo que permite uso local sin servidores.
- Generación de código con razonamiento controlado: los perfiles de tuning del autor muestran que `low` con 8K de presupuesto reduce truncamientos a 0/12 y baja el tiempo mediano a 11,4 s, útil para entornos interactivos.
- Razonamiento matemático y tareas de varios pasos: el modo `xhigh` con presupuesto de 6144 tokens alcanza 55,6% de acierto en tareas difíciles, adecuado para problemas que requieren cadena de pensamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización en RTX 3090 (24 GB), TabbyAPI + ExLlamaV3 1.7.5, contexto 128K, `max_batch_size: 4`:

| Benchmark | v1.3 H6 | v2.0 H6 | v2.0 H8 |
|---|---|---|---|
| Coding no-think (37 casos) | 23 → 29/37 | 33 → 33/37 | 26 → 26/37 |
| Coding `xhigh` (8K cap, 37 casos) | 32/37 (0 trunc) | 21/37 (3 trunc) | 28/37 (1 trunc, 6/8 perfect) |
| Velocidad media decode `xhigh` | 163,5 T/s | 170,0 T/s | 171,6 T/s |
| Decode coding en caliente (LRU, MTP-3) | — | — | 223,3 T/s (0,06 s TTFT, 79% accept) |
| Multi-needle recall 69K tokens | 11/11 (24,9 T/s) | 11/11 (27,2 T/s) | 11/11 (31,1 T/s) |
| Deep tool call 52K (`xhigh`) | `bash` (151 tok) | `bash` (1190 tok, bucle) | `bash` (127 tok, sin bucle) |
| Italiano ×5 (CJK / UTF-8 / bucles) | 0/0/0 | 0/0/0 | 0/0/1 |
| Rechazos (10 prompts) | 0/10 | 0/10 | 0/10 |
| VRAM idle / pico (de 24 GiB) | 18,70 / 19,34 GiB | 18,83 / 19,50 GiB | 18,95 / 19,61 GiB |

Fidelidad de cuantización frente a BF16 (traza sintética en inglés de 24 filas, 32.875 tokens de entrada / 62.174 de respuesta):

| Build | KL mediana | KL media | ΔPPL vs BF16 |
|---|---|---|---|
| 3.65 HQ2 H6 NG8 | 0,0004 | 0,0489 | +3,01% |
| 3.65 HQ2 H8 NG8 | 0,0004 | 0,0488 | +3,01% |
| 6.08 HQ2 H8 NG8 | 0,0001 | 0,0160 | +0,02% |

Tuning de etiquetas think (4 tareas difíciles × 3 semillas = 63 casos por perfil, build 3.65 H8):

| Perfil | Aprobados | Perfectos | Trunc @ cap | Bucles | Tokens medianos | Tiempo mediano |
|---|---|---|---|---|---|---|
| T0 · `xhigh`, 8K, DRY 0.4 | 22/63 (34,9%) | 3/12 | 4/12 | 12/12 | 7.292 | 43,6 s |
| T1 · `high`, 8K, DRY 0.4 | 26/63 (41,3%) | 5/12 | 4/12 | 7/12 | 5.633 | 31,3 s |
| T2 · `low`, 8K, DRY 0.4 | 34/63 (54,0%) | 4/12 | 0/12 | 3/12 | 2.190 | 11,4 s |
| T3 · `xhigh`, 8K, budget 6144 | 35/63 (55,6%) | 4/12 | 0/12 | 7/12 | 6.974 | 38,0 s |
| T4 · `xhigh`, 8K, budget 6144, DRY 0.5 | 44/63 (69,8%) | 5/12 | 2/12 | 10/12 | 7.045 | 39,3 s |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM de pesos en GPU: 14,87 GiB (3.65 H6), 14,99 GiB (3.65 H8), 24,53 GiB (6.08 H8), excluyendo embeddings, visión y el `ngram_embedding.safetensors` de 20,80 GB descargado en streaming.
- VRAM total observada en RTX 3090: 18,70 GiB en reposo y 19,34–19,61 GiB en pico, con contexto 128K, `vision_offload: true` y `EXL3_NGRAM_STREAM=1`.
- GPU objetivo: 24 GB, como RTX 3090 o RTX 4090. La build 6.08 bpw requiere 32 GB o más o múltiples GPU.
- Despliegue: ExLlamaV3 1.7.5 y TabbyAPI. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Velocidad: 170–171,6 T/s en decode medio con `xhigh`; hasta 223,3 T/s en decode en caliente con MTP-3 y 79% de aceptación.
- TTFT: 0,06 s en el caso de decode en caliente con MTP-3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-3.65bpw-hq2-h6-ng8 | 35B (3B activos, no verificado) | 128K | EXL3 3,65 bpw, safetensors | Apache 2.0 | Hugging Face (54 descargas) |
| giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-3.65bpw-hq2-h8-ng8 | 35B (3B activos, no verificado) | 128K | EXL3 3,65 bpw, safetensors | Apache 2.0 | Hugging Face |
| giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-6.08bpw-hq2-h8-ng8 | 35B (3B activos, no verificado) | 128K | EXL3 6,08 bpw, safetensors | Apache 2.0 | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B (3B activos, no verificado) | No disponible | BF16, safetensors | Apache 2.0 | Hugging Face |

Las tres builds EXL3 comparten pesos calibrados del decoder y difieren en la precisión del `lm_head` (H6 frente a H8) o en el bpw global (6,08). La build 3.65 H6 ocupa 121 MiB menos de VRAM que la H8 con una diferencia de KL/PPL del 0,18%. La build 6.08 es prácticamente sin pérdida (+0,02% PPL) pero requiere 24,53 GiB solo en pesos.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y no está verificado; no debe usarse para inferir VRAM.
- La cuantización a 3,65 bpw introduce un incremento de perplejidad del 3,01% frente a BF16; errores concentrados en elecciones léxicas ambiguas, con tokens de alta confianza dentro de 0,006 KL.
- En coding `xhigh` con 8K de presupuesto, la build H6 obtiene 21/37 con 3 truncamientos; los 16 fallos restantes se deben al límite de 8.192 tokens en etiquetas think, no a errores de razonamiento.
- Variabilidad alta en pruebas de coding con `temp=1.0` y una sola muestra (±4–6 casos).
- En la build H8 se observó 1 bucle en las pruebas en italiano (0/0/1), frente a 0/0/0 en H6.
- El modelo requiere ExLlamaV3 1.7.5 y TabbyAPI; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- El `ngram_embedding.safetensors` de 20,80 GB debe descargarse en streaming desde disco, lo que exige almacenamiento local suficiente y puede afectar la latencia en frío.
- Los benchmarks publicados son del autor de la conversión, no del modelo base; no hay resultados en benchmarks estandar.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversión de pesos conviene verificar la licencia del modelo base y del modelo original Qwen4.
- El autor marca el repositorio con `inference: false` en los metadatos; la inferencia debe hacerse con ExLlamaV3/TabbyAPI, no con la librería estándar de Transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-3.65bpw-hq2-h6-ng8
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Fuente BF16 (v2.0): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/1995ec9181713b29a54df791ddb2146a9c2b1c07
- Build H8 3.65 bpw: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-3.65bpw-hq2-h8-ng8
- Build 6.08 bpw H8: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-6.08bpw-hq2-h8-ng8
- ExLlamaV3 1.7.5: https://github.com/turboderp-org/exllamav3/tree/030a1bd4e710207af7d1020d59dfc69eece2b337
- Sitio upstream (nokeep): https://nokeep.ai
