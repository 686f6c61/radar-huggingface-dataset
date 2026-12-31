# Lazm0/Muse-Glimmer-1.5-30B-Deckard-Citri-Uniform-Q4_K-GGUF

## Resumen
Muse-Glimmer-1.5-30B-Deckard-Citri-Uniform-Q4_K-GGUF es una cuantización GGUF en formato uniforme Q4_K (con algoritmo imatrix) del modelo multimodal DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x, desarrollada por Lazm0. El modelo base es un fine-tune de Muse-Glimmer 1.5 30B de 30.000 millones de parámetros y 52 capas con pesos BF16, entrenado para tareas de texto e imagen (pipeline image-text-to-text). Su propósito es habilitar la inferencia local del modelo completo con un presupuesto reducido de VRAM y máxima velocidad de decodificación en GPUs AMD RDNA3.

La relevancia de este repositorio reside en que el formato uniforme Q4_K se adapta específicamente al runtime Citri Vulkan para RX 7900 XTX (gfx1100): todas las 417 matrices de pesos pasan la compatibilidad `citri_row_strips`, lo que permite ejecutar la ruta rápida de decodificación especulativa con `dflash2` y la verificación `muse_verify_int8` en cooperativas de matrices de 16 filas. Además, mantiene intacta la torre visual del modelo base y se acompaña con un borrador (drafter) específico.

Este checkpoin se caracteriza por combinar una precisión media efectiva de ~5,06 bits por peso, embeddings `token_embd` sin cuantizar en BF16 con coste cero en VRAM gracias al mmap y un tamaño final de 16,41 GiB. Es una versión orientada a unstalled users de GPUs AMD que buscan ejecutar un modelo multimodal de 30B con decodificación especulativa, sin sacrificar la ruta de aceleración.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión); 52 capas, 32 cabezas Q / 2 cabezas KV, head_dim 128, hidden_size 6656, ventana deslizante SWA=2048, vocab 202048 |
| Parametros totales | ~30B (modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 2048 (SWA baken en el checkpoint; no se informa de una longitud de contexto mayor) |
| Tipos de cuantizacion | Uniform-256-block Q4_K con imatrix (~5,06 bits por peso); `token_embd` en BF16; RMSNorms y QK-norms en F32; `output.weight` en Q4_K uniforme |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (1 fichero de 16,41 GiB / 17.619.712.512 B); vision projector `mmproj` externo en Q8_0 (1,91 GiB) o INT4 (1,55 GiB) |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura transformer multimodal de 52 capas con atención estándar (32 cabezas de consulta y 2 de clave/valor) y ventana deslizante de 2048 tokens, combinada con una torre de visión y un adaptador visual (`vision_tower`, `vision_adapter`, `vision_projection`). Sobre este base, el autor DavidAU aplica un fine-tune denominado Deckard-Uncensored-Turbo-Brilliance-V2.0-200x, del que no se dispone información detallada sobre corpus o número de tokens de entrenamiento, RLHF o DPO en la información proporcionada.

La cuantización realizada por Lazm0 es un proceso técnicamente documentado: se aplica un formato uniforme de super-bloques de 256 pesos con una única escala compartida `(scale, min)` por bloque, resuelta mediante descenso coordenado iterativo ponderado por MSE con una matriz imatrix específica del fine-tune (416 entradas, 78 chunks). El error RMSE relativo medio por tensor frente a BF16 es de 0,1131 sin ponderar y de 0,0977 ponderado por imatrix. Se verifican 103.549.056 super-bloques y 417/417 matrices; el `output.weight` se mantiene en Q4_K uniforme para no romper la ruta de strips rápidos (un Q6_K penalizaría entre un 20 y un 35 % la velocidad de decodificación y añadiría 0,35 GiB de VRAM). La conversión HF→GGUF permuta `q_proj` y `k_proj` de layout NEOX a `LLAMA_ROPE_TYPE_NORM`, pliega +1 en las RMSNorms y sintetiza `attn_q_norm=3.87` y `attn_k_norm=1.0`; el resultado cruzado frente al `i1-Q4_K_M` de mradermacher tiene correlación 0,991 en `attn_q/k/v/gate`.

## Capacidades
- Generación de texto multimodal: acepta imágenes y texto (pipeline `image-text-to-text`) y produce respuestas textuales.
- Fine-tune orientado a reducir filtros de seguridad (uncensored), por lo que el comportamiento en contenido sensible puede variar respecto al modelo base.
- Decodificación especulativa mediante `dflash2` con borrador compatible (Meta `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`), con ventana deslizante coincidente de 2048 tokens.
- Decodificación acelerada en AMD RX 7900 XTX mediante la ruta cooperativa de matrices de 16 filas (`muse_verify_int8` / `v_wmma_i32_16x16x16_iu8`) de Citri Vulkan.
- Soporte de visión mediante `mmproj` externo (Q8_0 o INT4) cargado aparte.
- Capacidad multilingüe limitada al idioma inglés (`en`).
- No se documentan en la información disponible: tool calling, function calling, modo thinking, audio, generación de código especializada ni matemáticas.

## Casos de uso
- Inferencia local multimodal en GPU de consumo: ejecución de un modelo de 30B con visión en una AMD RX 7900 XTX (24 GB VRAM) aprovechando la ruta Citri Vulkan y el mmap del `token_embd` en BF16 (0 GiB de VRAM).
- Aceleración con decodificación especulativa: uso del borrador `dflash-*` con ventana deslizante de 2048 tokens para aumentar el throughput de decodificación en cargas interactivas de texto e imagen.
- Análisis de descripciones e imágenes en inglés: clasificación o descripción de imágenes en lote dentro de un pipeline de preprocesado para conjuntos de datos etiquetados en inglés.
- Prototipado de asistentes visuales no censurados: escenarios de investigación sobre robustez y filtrado de seguridad donde se requiera un comportamiento menos restrictivo del habitual.
- Evaluación de cuantizaciones: banco de pruebas para comparar la calidad (RMSE 0,0977 ponderado por imatrix) y velocidad del formato uniforme Q4_K frente a variantes estándar `Q4_K_M` / `Q4_K_S` en llama.cpp.
- Investigación sobre inferencia multimodales con presupuesto de memoria ajustado: uso combinado de `mmproj` INT4 (1,55 GiB) y el quant principal de 16,41 GiB para caber en GPUs consumer de rango medio-alto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos de calidad reportados por el autor son métricas de cuantización, no de evaluación de capacidades:

| Metrica | Valor |
|---|---|
| RMSE relativo medio por tensor vs BF16 (sin ponderar) | 0,1131 |
| RMSE relativo medio por tensor vs BF16 (ponderado por imatrix) | 0,0977 |
| Matrices que pasan `citri_row_strips` | 417/417 |
| Bits por peso efectivos | ~5,06 |
| Correlación de `attn_q/k/v/gate` dequantizados vs `i1-Q4_K_M` | 0,991 |
| Penalización estimada por usar `Q6_K` en `output.weight` | -20 % a -35 % velocidad de decodificación, +0,35 GiB VRAM |

## Requisitos de hardware
- VRAM estimada: ~16,41 GiB para los pesos GGUF (el `token_embd` en BF16 se mapea desde disco con 0 GiB de VRAM), más 1,55–1,91 GiB si se usa `mmproj`, más memoria para la caché KV y el borrador `dflash` (~1,75 GiB). Total aproximado de 18–20 GiB para inferencia multimodal completa.
- GPU objetivo: AMD RX 7900 XTX (gfx1100, RDNA3) con 24 GB VRAM, que es el hardware de referencia de este repositorio.
- Compatibilidad con consumer GPUs: sí, cabe en GPUs de 24 GB; no está previsto para GPUs de 8–16 GB salvo que se empleen variantes más agresivas o descarga por capas, opción no documentada.
- Opciones de despliegue: Citri Vulkan (`kazuho/citri-museglimmer15-rx7900xtx`) es el runtime recomendado por el autor. Para `llama.cpp`, LM Studio u Ollama el autor recomienda la variante estándar `mradermacher/...-i1-GGUF`, ya que los GGUFs estándar `Q4_K_M`/`Q4_K_S` no son compatibles con la ruta rápida de Citri.
- Latencia y throughput: no disponible; no se informan cifras absolutas de tokens por segundo.
- ExLlamaV3 / TabbyAPI: no hay cuantización EXL3 publicada por Lazm0 para este fine-tune.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion recomendada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lazm0/Muse-Glimmer-1.5-30B-Deckard-Citri-Uniform-Q4_K-GGUF (este) | ~30B | 2048 (SWA) | Uniform Q4_K imatrix, solo para Citri Vulkan | apache-2.0 | Hugging Face (0 descargas, 1 like a la fecha) |
| mradermacher/Muse-Glimmer-1.5-30B-Deckard-...-i1-GGUF | ~30B | no disponible | Q4_K_M / IQ + Q6_K head, para llama.cpp/LM Studio/Ollama | apache-2.0 (según modelo base) | Hugging Face |
| DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x | ~30B | no disponible | BF16 original | apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (base Meta + Unsloth GGUF) | ~30B | no disponible | Q8_0 mmproj disponible | no disponible | Hugging Face (meta-models, unsloth) |

No se dispone de datos de benchmarks comparativos entre estas variantes que permitan establecer diferencias de rendimiento más allá de las métricas de cuantización.

## Limitaciones y advertencias
- El modelo solo está entrenado y etiquetado para inglés (`en`); el rendimiento multilingüe no está garantizado.
- Longitud de contexto limitada: ventana deslizante de 2048 tokens en el checkpoint; no se documenta extensión de contexto.
- Fine-tune "uncensored": no se han publicado evaluaciones de sesgo, seguridad o alucinación; el riesgo de contenido inapropiado es mayor que en el modelo base y no hay datos para cuantificar el riesgo de alucinación.
- Licencia apache-2.0 en el fichero de cuantización, pero el modelo base proviene de una cadena de fine-tunes cuyos términos deben verificarse antes de uso comercial.
- Compatibilidad restringida: el formato uniforme Q4_K está diseñado para Citri Vulkan; su uso en llama.cpp/LM Studio/Ollama no está optimizado y el autor recomienda otra variante.
- El `output.weight` se mantiene en Q4_K (no Q6_K) por motivos de rendimiento, lo que puede impactar ligeramente la perplejidad.
- Es un checkpoint recién publicado (descargas: 0, likes: 1) sin validación externa ni historial de uso en producción.
- El borrador `dflash` recomendado es el stock de Meta y no un asistente fine-tuneado específicamente para este modelo.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces
- Repositorio del modelo: https://huggingface.co/Lazm0/Muse-Glimmer-1.5-30B-Deckard-Citri-Uniform-Q4_K-GGUF
- Modelo base: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x
- Commit BF16 del base: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x/commit/b37ddfd01c54ea8d3082d352cea9ca1339ab9213
- Runtime Citri Vulkan para RX 7900 XTX: https://github.com/kazuho/citri-museglimmer15-rx7900xtx
- Variante GGUF para llama.cpp/LM Studio/Ollama: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Borrador `dflash` (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf
- `mmproj` Q8_0 (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/blob/main/mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf
- `mmproj` INT4 (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/mmproj-Muse-Glimmer-1.5-30B-INT4.gguf
