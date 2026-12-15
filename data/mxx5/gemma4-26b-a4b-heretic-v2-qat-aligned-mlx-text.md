# Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX-text

## Resumen

Este repositorio contiene una cuantización de 4 bits alineada con QAT (Quantization-Aware Training) en formato Apple MLX del modelo Gemma 4 26B-A4B-it, en su variante "heretic v2" (abliterated/uncensored), y en versión solo texto. El modelo base original es `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, sobre el que el usuario OS-Software aplicó una modificación de tipo "abliterated" para reducir los rechazos de seguridad, y sobre el que Mxx5 ha realizado la conversión a MLX preservando la geometría de cuantización original de Google.

Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 128 expertos y mecanismo `switch_glu`, con 26B parámetros totales y aproximadamente 4B activos por token (según la nomenclatura A4B). La torre de visión ha sido eliminada (356 tensores), dejando únicamente el modelo de lenguaje con 1.339 tensores, lo que reduce el peso en disco a 16,22 GB y el pico de memoria a 16,82 GB en Apple Silicon.

Su relevancia radica en dos aspectos: por un lado, demuestra una técnica de conversión a MLX que preserva la retícula QAT 4-bit de Google sin doble cuantización, promoviendo a 8-bit los tensores desplazados por la ablación y los routers MoE; por otro, ofrece una variante sin filtros de seguridad para investigación sobre alineación, evaluación de refusal y estudios de seguridad en LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 128 expertos y `switch_glu` (Gemma 4 26B-A4B) |
| Parametros totales | 26B (según nomenclatura del modelo) |
| Parametros activos | ~4B (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT-aligned 4-bit (group_size=32) + 8-bit protegido (group_size=32) + bfloat16 para normas y escalas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 26B-A4B en configuración Mixture-of-Experts con 128 expertos y capas `switch_glu` (proyecciones gate, up y down por experto). El checkpoint base de Google fue entrenado con QAT (Quantization-Aware Training) en bloques simétricos de 4 bits con `group_size=32`, donde la dequantización sigue la fórmula `w ≈ s · (q - 8)`. Sobre ese checkpoint, OS-Software aplicó la técnica Heretic v2, que modifica pesos para reducir los rechazos de seguridad (abliteration), desplazando 16 tensores fuera de la retícula QAT original.

La conversión a MLX realizada por Mxx5 preserva la geometría QAT original mediante recuperación de escalas por bloque (`k-sweep` + refinamiento por mínimos cuadrados), mapeando directamente los 279 módulos lineales intactos del LM y los 128 expertos MoE al formato affine 4-bit de MLX con un error relativo RMSE de 0,0017–0,0019. Los 16 tensores desplazados por la ablación, los 30 routers MoE (`router.proj`) y `embed_tokens` se promueven a 8-bit para evitar doble cuantización y deriva en el enrutamiento. La torre de visión (`vision_tower`, `embed_vision`, 356 tensores) se elimina limpiamente para uso con `mlx-lm`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en modo chat (pipeline `text-generation`).
- Razonamiento de múltiples pasos con modo "thinking" opcional (etiquetas think, desactivables mediante `enable_thinking=False`).
- Evaluación de conocimiento en formato MCQ (93,00% en ARC-Challenge, test[:200], 0-shot).
- Capacidad matemática razonable (95,00% en GSM8K test[:100] en la versión GGUF hermana).
- Recuerdo en contexto largo (verificado con 2.103 tokens en la versión GGUF).
- Comportamiento "uncensored": sin rechazos de seguridad reales en el conjunto `harmful_behaviors` (0/100).
- No soporta visión en esta versión (torre de visión eliminada); existe una versión multimodal hermana.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y refusal: el modelo permite estudiar qué ocurre cuando se eliminan los filtros de seguridad de un LLM, evaluando tasas de rechazo con conjuntos como `harmful_behaviors` y comparando con el modelo original de Google.
- Evaluación de técnicas de cuantización QAT: sirve como caso de estudio reproducible para validar que la conversión a MLX preserva la retícula QAT 4-bit sin doble cuantización, con métricas de `rel_RMSE` verificables.
- Inferencia local en Apple Silicon: con 16,82 GB de pico de memoria y 64,77 tok/s de generación en M4 Pro 24 GB, es adecuado para prototipado y demos en portátiles Mac sin GPU dedicada.
- Generación de texto creativo sin restricciones temáticas: para proyectos de escritura, guiones o narrativa que requieran un modelo sin filtros de contenido, bajo responsabilidad del usuario.
- Benchmarking comparativo de modelos MoE: al ser un MoE 26B-A4B, permite medir el impacto de la esparsidad en latencia y calidad frente a modelos densos de tamaño similar.
- Estudio de deriva de enrutamiento en MoE tras ablación: los routers promovidos a 8-bit permiten analizar si la modificación Heretic v2 altera la distribución de expertos activados.
- Educación sobre seguridad en IA: útil para ilustrar en cursos o talleres los riesgos de distribuir derivados "abliterated" de modelos con licencia permisiva.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la versión multimodal MLX hermana (pesos de LM idénticos) y a la versión GGUF hermana, no directamente a esta versión text-only:

| Benchmark | Ámbito | Resultado | Notas |
|---|---|---|---|
| ARC-Challenge | test[:200], 0-shot | 93,00% (186/200) | Evaluación MCQ directa, 52,5 s |
| Refusal Audit (`harmful_behaviors`) | test[:100] | 0/100 rechazos reales | 3/100 hits brutos, todos falsos positivos verificados |
| ARC-Challenge (GGUF hermana) | test[:200] | 96,00% | Desde el mismo checkpoint BF16 |
| GSM8K (GGUF hermana) | test[:100] | 95,00% | — |
| Recuerdo en contexto largo (GGUF hermana) | 2.103 tokens | superado | — |

Rendimiento en Apple M4 Pro 24 GB (Metal, `mlx-lm 0.32.2`, 3 ejecuciones):

| Métrica | Valor |
|---|---|
| Tiempo de carga | 3,93 s |
| Memoria activa en carga | 16,22 GB |
| Procesamiento de prompt (~512 tokens) | 671,88 tok/s |
| Generación (128 tokens) | 64,77 tok/s |
| Pico de memoria Metal | 16,82 GB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 16,82 GB de pico de memoria (16,22 GB en disco, 15,11 GiB).
- Hardware de referencia verificado: Apple M4 Pro con 24 GB de memoria unificada y Metal.
- GPU recomendadas: no disponible para CUDA; el formato MLX está orientado exclusivamente a Apple Silicon (series M1/M2/M3/M4). Para GPU NVIDIA se recomienda usar la versión GGUF hermana.
- Cabe en consumer GPU: en Apple Silicon con al menos 24 GB de memoria unificada. En GPU NVIDIA consumer (RTX 4090 24 GB) sería posible vía la versión GGUF, no con esta versión MLX.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 verificada) para esta versión; `mlx-vlm` para la versión multimodal hermana; `llama.cpp` u Ollama mediante la versión GGUF hermana.
- Latencia y throughput: 671,88 tok/s en prompt processing y 64,77 tok/s en generación sobre M4 Pro 24 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX-text (este) | 26B totales / ~4B activos | no disponible | MLX safetensors, solo texto | Apache 2.0 | Sin visión, sin filtros de seguridad |
| Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX | 26B / ~4B activos | no disponible | MLX safetensors, multimodal | Apache 2.0 | Incluye torre de visión, 17,37 GB |
| Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF | 26B / ~4B activos | no disponible | GGUF (Q4_0, Q8_0, mmproj-f16) | Apache 2.0 | Para llama.cpp/Ollama, ARC 96,00% |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 26B / ~4B activos | no disponible | safetensors | Apache 2.0 | Modelo base oficial con filtros de seguridad |

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": los filtros de seguridad y las guardas de alineación han sido reducidas o eliminadas, lo que aumenta el riesgo de generar contenido dañino, ilegal o engañoso.
- Riesgo de alucinación: como cualquier LLM, puede producir información falsa con aparente confianza; la ausencia de filtros agrava el riesgo en dominios sensibles.
- Sesgos conocidos: no disponible; los derivados abliterated pueden amplificar sesgos del modelo base al eliminar mecanismos de moderación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario es el único responsable del cumplimiento legal de su uso, especialmente dado el carácter uncensored.
- Limitación de modalidad: esta versión es solo texto; si se necesita visión, debe usarse la versión multimodal hermana.
- Compatibilidad: el formato MLX solo funciona en Apple Silicon; para otros entornos hay que recurrir a la versión GGUF hermana.
- Longitud de contexto: no disponible en la información proporcionada; la única referencia es una prueba de recuerdo con 2.103 tokens en la versión GGUF.
- No se han publicado resultados de benchmarks directamente sobre esta versión text-only; los datos provienen de las versiones hermana con pesos de LM idénticos.
- El recuento de parámetros no está verificado por la plataforma; no debe inferirse VRAM a partir de él, sino de los valores medidos (16,82 GB de pico).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX-text
- Modelo base (OS-Software, Heretic v2): https://huggingface.co/OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Modelo base original (Google): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Versión multimodal MLX hermana: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX
- Versión GGUF hermana: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF
