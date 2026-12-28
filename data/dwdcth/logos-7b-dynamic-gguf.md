# dwdcth/LoGos-7B-Dynamic-GGUF

## Resumen

LoGos-7B Dynamic GGUF es un conjunto de cuantizaciones GGUF y modelos borrador (draft) para decodificación especulativa del modelo base YichuanMa/LoGos-7B, un modelo de razonamiento y comentario de Go (weiqi) construido sobre Qwen/Qwen2.5-7B-Instruct. El paquete lo publica el usuario dwdcth en Hugging Face y combina cuantizaciones dinámicas de precisión variable guiadas por mediciones de divergencia KL (measured-ΔKL) con cabezales borrador destilados en el dominio del Go chino.

La relevancia práctica está en que ofrece variantes de 3,8, 4,8, 5,8 y 8,5 bits por peso (bpw) junto con modelos borrador DFlash2 y EAGLE-3 que aceleran la inferencia sin cambiar la distribución del modelo objetivo. Incluye además una matriz de importancia (`imatrix-dkl.gguf`) con 198 filas de sondas ΔKL por tensor, lo que permite reproducir o ajustar el proceso de cuantización.

El modelo base razona sobre posiciones de Go en tablero 19x19, comentario de partidas y texto bilingüe chino-inglés. Aunque el modelo base y Qwen2.5-7B-Instruct declaran Apache-2.0, los datos de entrenamiento upstream de LoGos-7B se declaran bajo CC BY-NC 4.0, lo que impone restricciones de uso no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5-7B-Instruct), formato GGUF para llama.cpp |
| Parámetros totales | 7B (según nombre del modelo; no verificado en la información disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-7B-Instruct usa ventanas evaluadas a 512 tokens en el calibrado y evaluación) |
| Tipos de cuantización | Dinámica measured-ΔKL a 3,8 / 4,8 / 5,8 bpw, además de Q8_0; tensores `token_embd` y `output` fijados en Q6_K (3,8 y 4,8 bpw) o Q8_0 (5,8 bpw); mezcla de tipos tipo K-quant en capas |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 (con advertencia de datos de entrenamiento upstream CC BY-NC 4.0) |
| Formato de pesos | GGUF (llama.cpp); borradores también en GGUF con vocabulario completo de 152.064 tokens |

## Arquitectura y entrenamiento

El modelo objetivo hereda la arquitectura de Qwen2.5-7B-Instruct. El proceso de cuantización dinámica utiliza una matriz de importancia construida sobre un corpus bilingüe específico de Go: 274.255 bytes (91.474 tokens, 178,7 trozos de 512) que combina 24 completados auténticos de LoGos-7B con matrices 19x19, listas de jugadas y etiquetas think en BF16 (incluidas partidas con handicap de 2, 3 y 4 piedras), 14 completados independientes de razonamiento en chino, comentario tradicional chino de Go (布局, 中盘, 官子, 星位, 小目, 三三, 高目, 目外, 定式, 变化图, 打劫, 劫材, 手筋, 死活, 提子, 停一手, 贴目, 和棋, coordenadas A–T sin I), junto con Wikipedia en chino (`wikimedia/wikipedia` 20231101.zh), WikiText-2 en inglés, GSM8K y código Python/Rust. El sondeo se realizó con `llama-imatrix -ngl 99 -fa on -c 512 --chunks 96 --dkl-probe --probe-chunks 3`, midiendo 198 tensores con un suelo de error de 1,12e-7 ± 3,55e-7 y un rango de degradación ΔKL de ~540x (de 5,41e-5 en `blk.3.attn_q.weight` a 2,94e-2 en `blk.18.attn_output.weight`). La evaluación de perplejidad y divergencia KL se hizo sobre un conjunto held-out estricto, sin solapamiento de bloques con el calibrado: 55.855 bytes, 21.657 tokens, 42 trozos de 512, incluyendo 8 posiciones de Go no vistas, prosa de Go disjunta, Wikipedia en chino disjunta, validación de WikiText-2, test de GSM8K y código.

La decodificación especulativa usa dos familias de borradores destilados: DFlash2 (difusión de bloques paralela de 5 capas con convolución dinámica de 2 tomas y selector de rango 64/top-8, con `d2t=16.384` cubriendo el 100,000% de los 4.341 tokens del corpus) y EAGLE-3 (cabezal de 1 capa con `d2t=32.000`, 10,8% CJK y 100% de cobertura de finalización en Go). Ambos requieren un parche de una línea en `src/models/qwen2.cpp` de llama.cpp (`res->t_layer_inp[il] = inpL;`) para la extracción de características del objetivo. Además, se incluye un parche opcional para Turing `sm_75` en `ggml/src/ggml-cuda/mmvq.cu` que corrige el escalón de 5–8 columnas de MMVQ frente a MMQ en INT8, con una mejora del +39,6% en `n_max=7`.

## Capacidades

- Generación de texto y razonamiento de dominio específico: análisis de posiciones de Go 19x19, listas de jugadas y comentario técnico en chino.
- Razonamiento en modo thinking mediante etiquetas think, detectable y destilable en el corpus de calibrado.
- Capacidades multilingües limitadas a chino (incluido chino tradicional) e inglés.
- Decodificación especulativa compatible con stock llama.cpp mediante cabezales borrador de 0,5B y modelos DFlash2/EAGLE-3 con parche.
- Soporte para call calling de herramientas y agentes multietapa: no disponible en la información proporcionada para este modelo específico.
- Capacidades de visión o audio: no disponibles.
- Compatibilidad con `endpoints_compatible` y pipeline `text-generation` en Hugging Face.

## Casos de uso

- Análisis automatizado de partidas de Go: el modelo objetivo recibe matrices 19x19 y listas de jugadas y produce comentarios con notación de coordenadas A–T para revisión de posiciones o generación de resúmenes de partida.
- Entrenamiento y evaluación de asistentes de Go: el corpus de calibrado específico de Go y el imatrix bilingüe permiten ajustar la cuantización sobre distribución de dominio y obtener números concretos de degradación ΔKL frente a BF16.
- Servicio de inferencia local en GPU de consumo: la variante Dyn-4.8bpw (4,58 GB) permite cargar el modelo con llama.cpp y cuantizar con calidad controlada; Dyn-3.8bpw (3,62 GB) reduce aún más el pie de memoria.
- Aceleración de decodificación en producción con llama.cpp: el borrador EAGLE-3 (249 MB en Q4_K_M) o DFlash2 (477 MB en Q4_K_M) se enlazan con `-md` para decodificación especulativa sin reentrenar el objetivo.
- Reproducir o ajustar el pipeline de cuantización: `imatrix-dkl.gguf` (9,16 MB) contiene 198 filas de sonda ΔKL por tensor y permite re-cuantizar con `llama-quantize --target-scoring measured` y fijar `--token-embedding-type` / `--output-tensor-type`.
- Investigación sobre cuantización dinámica por divergencia KL: los datos de calibrado, el conjunto held-out y los scripts de sonda permiten comparar `--target-bpw` frente a `--target-scoring measured` en un vocabulario de 152.064 tokens.
- Evaluación de calidad de cuantización en hardware heterogéneo: el parche de Turing `sm_75` documenta un caso concreto de rendimiento MMVQ (+39,6% en `n_max=7`) para medir en GPUs Turing.

## Benchmarks y rendimiento

La información proporcionada incluye las métricas de cuantización (tamaño, bpw, fecha de medición y sondas ΔKL) pero la tabla de perplejidad/diferencia KL frente a BF16 aparece truncada en la model card. Los datos concretos disponibles son:

| Métrica | Valor |
|---|---|
| Tensores sondeados con `--dkl-probe` | 198 |
| Suelo de error de sonda | 1,12e-7 ± 3,55e-7 |
| Rango de degradación ΔKL | ~540x (5,41e-5 en `blk.3.attn_q.weight` vs 2,94e-2 en `blk.18.attn_output.weight`) |
| Corpus de calibrado | 274.255 bytes / 91.474 tokens / 178,7 trozos de 512 |
| Conjunto held-out | 55.855 bytes / 21.657 tokens / 42 trozos de 512 |
| Cobertura de tokens del borrador DFlash2 (d2t=16.384) | 100,000% de 4.341 tokens del corpus |
| Cobertura del borrador EAGLE-3 (d2t=32.000) | 100% de finalización en Go; 10,8% CJK |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para el modelo objetivo (solo pesos, más margen para caché KV): Dyn-3.8bpw ~3,62 GB; Dyn-4.8bpw ~4,58 GB; Dyn-5.8bpw ~5,53 GB; Q8_0 ~8,10 GB. Con contexto y overhead de llama.cpp, añadir aproximadamente 1–2 GB.
- Borradores adicionales: EAGLE-3 Q4_K_M 249 MB / Q8_0 382 MB; DFlash2 Q4_K_M 477 MB / Q8_0 791 MB; borrador 0,5B Q4_K_M 398 MB / Q8_0 531 MB.
- GPU recomendadas: no disponibles recomendaciones explícitas en la información proporcionada. El parche `llama_cpp_turing_mmvq.patch` apunta a GPUs Turing `sm_75` (por ejemplo, serie RTX 20 o T4) y corrige la caída de rendimiento MMVQ frente a MMQ en INT8 (+39,6% en `n_max=7`).
- Cabe en GPU de consumo: sí, las variantes Dyn-3.8bpw y Dyn-4.8bpw caben en GPU con al menos ~6–8 GB de VRAM y cuantización completa del objetivo; no se incluyen mediciones concretas por modelo de consumo.
- Opciones de despliegue: llama.cpp (stock para cuantizaciones y borrador 0,5B; con parche `llama_cpp_qwen2_eagle3.patch` para DFlash2/EAGLE-3). No se mencionan vLLM, Ollama ni TGI como compatibles en la información dada.
- Latencia y throughput estimados: no disponibles; la model card reporta que DFlash2 es la opción más rápida sobre Dyn-4.8bpw a T=0.0 y que DFlash2 Q4_K_M es la más rápida sobre Q8_0 a T=0.4, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoGos-7B Dynamic GGUF (este) | 7B (no verificado) | no disponible | GGUF dinámico 3,8–8,5 bpw + borradores DFlash2/EAGLE-3 | Apache-2.0 (datos upstream CC BY-NC 4.0) | Hugging Face, llama.cpp |
| YichuanMa/LoGos-7B (base) | 7B (no verificado) | no disponible | Safetensors/BF16 (no indicado en la información) | Apache-2.0; datos CC BY-NC 4.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base del base) | 7B | No disponible en esta ficha (contexto largo estándar de Qwen2.5 no cifrado aquí) | no disponible | Apache-2.0 | Hugging Face, ampliamente soportado |

No se dispone de comparativas con otros modelos de Go o de razonamiento de dominio en la información proporcionada.

## Limitaciones y advertencias

- Restricción de licencia: aunque los modelos base y el cuantizado declaran Apache-2.0, los datos de entrenamiento upstream de LoGos-7B se declaran CC BY-NC 4.0 (solo investigación no comercial). Verificar cumplimiento antes de uso comercial.
- El cuantizado no tiene descargas y solo 1 like en el momento del registro, lo que sugiere poca validación externa; el recuento de parámetros está sin verificar y no debe usarse para inferir tamaño de pesos o VRAM.
- Riesgo de alucinación: el modelo está entrenado para comentario de Go; fuera de dominio puede generar análisis o notación de coordenadas plausibles pero incorrectas.
- El preprocesado de la cuantización requiere pasos manuales: fijar `--token-embedding-type` y `--output-tensor-type` evita que `token_embd` y `output` caigan a q2_K/q3_K, algo que ocurre por defecto al usar `--target-bpw` con un vocabulario de 152.064 tokens.
- Los borradores DFlash2 y EAGLE-3 requieren un parche en `llama.cpp` (una línea) y, en Turing, un parche adicional; no funcionan con `llama.cpp` stock sin ellos.
- Idiomas limitados a chino e inglés; no hay soporte documentado para otros idiomas.
- El modelo base está orientado a Go, por lo que el rendimiento en tareas generales de texto, código o matemáticas no está documentado en la información disponible.
- No hay datos publicados de MMLU, HumanEval ni GSM8K para evaluar la calidad final tras la cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dwdcth/LoGos-7B-Dynamic-GGUF
- Modelo base: https://huggingface.co/YichuanMa/LoGos-7B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Artículo citado (arXiv): https://arxiv.org/abs/2601.16447
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
