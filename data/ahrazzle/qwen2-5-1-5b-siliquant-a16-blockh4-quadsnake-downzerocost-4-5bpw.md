# ahrazzle/Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw

## Resumen

Este repositorio no contiene un modelo nuevo, sino una versión cuantizada de Qwen2.5-1.5B, el modelo de lenguaje de 1.500 millones de parámetros desarrollado por Alibaba Qwen. La cuantización la firma ahrazzle (Moissanite Labs / Foundation-0) mediante un formato propio llamado SiliQuant, en su variante `siliquant-hf-v1` con receta `b45_hA16_BlockH4_quad_snake_down_zerocost`. El objetivo es reducir el peso del checkpoint de 16 bits por peso a unos 5,19 bits efectivos por peso (4,5 bpw objetivo) manteniendo la fidelidad respecto al modelo BF16 original, medible en términos de divergencia KL sobre WikiText-2.

La propuesta técnica combina codificación algebraica de pesos en retículos A_16 con Extended Hamming [16, 11, 4] como código sistemático, rotación Block-Hadamard H4 y una permutación QuadSnake plegada de forma offline en las proyecciones `gate_proj`/`up_proj`. El resultado es un checkpoint de 1,23 GiB que, según el autor, alcanza un KL de 0,022783 frente al BF16, el mejor registrado para Qwen2.5-1.5B dentro de su familia de recetas.

Es relevante ahora porque demuestra que es posible comprimir un modelo pequeño por debajo de 6 bpw con overhead de runtime nulo (perm_in=None en las 196 capas cuantizadas) y sin compilación CUDA personalizada, apuntando a despliegues en GPUs de consumo. No obstante, se trata de un artefacto de investigación con muy poca adopción (651 descargas, 0 likes) y sin validación externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, `tie_word_embeddings=True`), cuantizado con SiliQuant |
| Parámetros totales | 1.050.735.530 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-1.5B) |
| Tipos de cuantización | SiliQuant `siliquant-hf-v1`, receta `b45_hA16_BlockH4_quad_snake_down_zerocost`, grupo g=128, objetivo 4,5 bpw, `k_bits=4`, 5,1900 bpw efectivos |
| Idiomas soportados | Inglés (según model card); el modelo base Qwen2.5 es multilingüe |
| Licencia | Apache 2.0 (heredada de Qwen2.5-1.5B) |
| Formato de pesos | safetensors (`model.safetensors`, 1.317.189.257 B), requiere `trust_remote_code` (`custom_code`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B: un transformer decoder-only denso con atención de múltiples cabeceras y cabezas KV agrupadas, pesos de embedding y `lm_head` atados. Sobre esa base, SiliQuant sustituye las matrices lineales por una representación en retículo. Cada vector de pesos cuantizado se expresa como un punto del retículo A_16 = 2Z^16 + C_[16,11,4], donde los 11 bits sistemáticos de un código Extended Hamming [16, 11, 4] reconstruyen las 5 coordenadas de paridad {0, 1, 2, 4, 8}. Los cocientes se empaquetan en bytes mínimos (`qquot`, k_bits=4) y los desbordamientos se almacenan en formato CSR disperso (`qov_rowptr`, `qov_col`, `qov_val`). Las escalas de bloque se guardan como patrones de bits IEEE-754 exactos (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar la truncación de mantisa de BF16. Embeddings, `lm_head`, pesos de RMSNorm y sesgos permanecen en bfloat16 sin tocar.

La rotación Block-H4 y la permutación QuadSnake se aplican para mejorar la distribucionalidad de los pesos antes de cuantizar; la innovación clave es que la permutación de filas de entrada de `down_proj` se pliega algebraicamente de forma offline en las filas de salida de `gate_proj`/`up_proj`, de modo que en inferencia `perm_in=None` en las 196 capas cuantizadas y el overhead de gather es del 0,00 %. La calibración se realizó con 6.144 tokens disjuntos de validación de WikiText-2 (12 fragmentos de 512). No se documentan en la información proporcionada detalles sobre datos de preentrenamiento, RLHF, DPO ni número de tokens de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B.
- Razonamiento básico y respuesta a instrucciones de un modelo de 1,5B parámetros.
- Generación de código y matemáticas elementales (capacidad limitada por el tamaño del modelo base).
- No se documenta soporte explícito de tool calling o function calling en esta versión cuantizada.
- No se documenta soporte de agentes ni razonamiento multi-paso nativo.
- Capacidades multilingües limitadas por la model card, que declara solo inglés; el modelo base Qwen2.5 soporta más idiomas, pero la cuantización no valida su preservación.
- No dispone de modo thinking, visión ni audio.
- Inferencia estándar vía `transformers` con `from_pretrained`, sin compilación CUDA/C++ adicional.

## Casos de uso

- Prototipado rápido en local: cargar el checkpoint en una GPU de consumo para experimentar con generación de texto sin necesidad de infraestructura dedicada, gracias a su huella de 1,23 GiB.
- Investigación en cuantización: servir como referencia reproducible para comparar recetas SiliQuant (Block-H2 vs Block-H4, QuadSnake, down-zero-cost) midiendo KL y PPL sobre WikiText-2 con el mismo protocolo de calibración.
- Evaluación de fidelidad de compresión: usar el modelo para estudiar cómo afecta la cuantización a la distribución de tokens (92,49 % de top-1 agreement en WikiText-2) en tareas de generación abierta.
- Despliegue en entornos con memoria limitada: escenarios de edge o portátiles con 8 GiB de VRAM donde un modelo de 1,5B en BF16 no cabría con holgura pero la versión de 5,19 bpw sí.
- Generación de texto asistida de bajo coste: resúmenes, reescritura y respuestas conversacionales en inglés donde la latencia y el consumo energético importan más que la calidad punta.
- Base para fine-tuning ligero: al mantener licencia Apache 2.0 y formato `transformers`, puede servir de punto de partida para adaptaciones con LoRA, aunque la cuantización puede complicar el ajuste.
- Benchmarking de eficiencia energética: el autor publica telemetría de consumo en RTX 3080 Laptop (13,27 W en idle, 20,70 W tras la campaña), útil para estudios comparativos de eficiencia.

## Benchmarks y rendimiento

| Métrica | BF16 de referencia | Esta versión | Comparación |
|---|---|---|---|
| PPL WikiText-2 (validación) | 12,617995 | 12,804216 | KL 0,022783; -2,14 % vs Block-H2 (0,023281) |
| Top-1 agreement WikiText-2 | 100,0 % | 92,4902 % | Overhead de gather 0,00 % (perm_in=None en 196 capas) |
| PPL CPython held-out | 3,739529 | 3,802756 | KL 0,015399; top-1 94,7896 % |
| Tasa de pesos empaquetados | 16,0000 bpw | 5,1900 bpw | 3,0829x compresión cuantizada / 2,3439x total (1,23 GiB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son métricas de fidelidad de cuantización, no de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 1,23 GiB; con overhead de activaciones y caché KV, cabe holgadamente en GPUs con 4-6 GiB.
- GPU recomendadas: RTX 3060/4060 (8 GiB), RTX 3080 Laptop (8 GiB, usada por el autor para la campaña), RTX 4090, A100 y H100 sin problema.
- Cabe en GPUs de consumo: sí, en cualquier tarjeta con al menos 4 GiB de VRAM; también es viable en CPU con suficiente RAM.
- Opciones de despliegue: `transformers` con `from_pretrained` y `trust_remote_code=True` (requiere el código personalizado de SiliQuant); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato propietario probablemente no sea compatible con ellos sin conversión.
- Latencia y throughput: no disponibles. El autor solo publica telemetría energética agregada (24,49 W de media en la campaña de barrido, 48,24 Wh en total), no por modelo servido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-1.5B SiliQuant) | 1,05B | No disponible | 5,19 bpw SiliQuant | Apache 2.0 | Hugging Face, 651 descargas |
| Qwen/Qwen2.5-1.5B (BF16) | 1,54B | 32.768 tokens (estándar Qwen2.5) | BF16 | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-1.5B-Instruct-GGUF (p. ej. Q4_K_M) | ~1,5B | 32.768 tokens | GGUF 4-bit | Apache 2.0 | Hugging Face, ecosistema llama.cpp |
| Llama-3.2-1B-Instruct | 1,24B | 128K tokens | BF16 / GGUF | Llama 3.2 Community License | Hugging Face, ampliamente adoptado |

La comparación directa con alternativas cuantizadas es difícil porque SiliQuant es un formato propietario sin soporte en los runtimes estándar; en la práctica, un GGUF Q4_K_M de Qwen2.5-1.5B ofrece un tamaño similar con compatibilidad mucho mayor, a costa de una fidelidad KL no medida con el mismo protocolo.

## Limitaciones y advertencias

- Modelo de investigación con adopción mínima (0 likes, 651 descargas) y sin validación independiente de las cifras del autor.
- Requiere `trust_remote_code=True` y el código personalizado de SiliQuant; no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión.
- La model card declara solo inglés; el multilingüismo del modelo base no está validado tras la cuantización.
- Riesgo de alucinación inherente a un modelo de 1,5B parámetros, agravado por la pérdida de fidelidad (92,49 % de top-1 agreement en WikiText-2 implica un 7,5 % de discrepancias respecto al BF16).
- La telemetría energética del autor advierte de que las lecturas no son consistentes por variables térmicas y de límites de potencia dinámicos.
- Licencia Apache 2.0 heredada: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del checkpoint cuantizado en producción.
- El SHA-256 del `model.safetensors` está publicado (`df3388b9...`), lo que permite verificar integridad, pero no sustituye una auditoría del código de carga.
- No se documentan sesgos específicos ni evaluaciones de seguridad del checkpoint cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw
- Colección SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliquant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
