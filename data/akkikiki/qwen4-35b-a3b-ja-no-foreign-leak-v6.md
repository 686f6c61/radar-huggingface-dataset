# akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v6

## Resumen

Qwen4-35B-A3B-ja-no-foreign-leak-v6 es un ajuste del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario akkikiki en Hugging Face. No se trata de un fine-tuning tradicional: el autor aplica una edición de pesos cerrada y sin entrenamiento (closed-form LCMV weight editing) sobre únicamente dos tensores del modelo base, con el objetivo de eliminar las fugas de idiomas extranjeros cuando el modelo responde en japonés. El problema que aborda es concreto: el modelo base, al generar japonés, intercala con frecuencia caracteres chinos no japoneses, palabras en inglés, hangul y otros idiomas a mitad de frase.

La intervención modifica la capa de salida (`lm_head`, rango 4) y la proyección de salida de atención de la capa 37 (`linear_attn.out_proj`, rango 2), ambas dentro del shard 32 del checkpoint. Según la model card, la versión 6 reduce el inglés parásito a la mitad (del 18,2 % al 9,2 % en conjunto) y elimina por completo el hangul (0,0 %), manteniendo la fluidez japonesa más alta de la serie (3,75 sobre 5). El modelo conserva la licencia Apache 2.0, el pipeline image-text-to-text y el soporte de decodificación especulativa MTP del modelo base.

Es relevante ahora porque demuestra que la edición de pesos en espacio latente puede corregir sesgos de mezcla de idiomas sin reentrenar, con un coste computacional mínimo y sin degradar las capacidades originales. El checkpoint pesa 113,7 GB en safetensors y declara 56.823.261.843 parámetros reales, aunque el nombre comercial haga referencia a 35B-A3B (probablemente parámetros activos en configuración MoE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (principal); FP8 disponible en checkpoint separado |
| Idiomas soportados | ja, zh, en (declarados); el ajuste está orientado a salida en japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal (image-text-to-text), según la etiqueta de pipeline y la referencia a `model.language_model.layers.37.linear_attn.out_proj`, que indica atención lineal en alguna de sus capas. El ajuste v6 no implica entrenamiento: se aplica una edición de pesos en forma cerrada basada en LCMV (Linearly Constrained Minimum Variance), una técnica de steering que impone restricciones lineales sobre las activaciones para suprimir direcciones asociadas a tokens no deseados. Solo se modifican dos tensores: `lm_head` con rango 4 y la proyección de salida de atención de la capa 37 con rango 2.

La versión 6 amplía la "puerta" inglesa de la versión 5 añadiendo 25.830 tokens en mayúsculas que no son acrónimos, tokens con prefijos de símbolo (`_word`, `.word`, `-word`, `/word`, `(word`), tokens en camelCase y 9 tokens literales de glifo roto (U+FFFD) al conjunto A. No se realizó fine-tuning y el modelo carga y ejecuta igual que el base, incluida la decodificación especulativa MTP. El autor recomienda muestreo Top-nσ con n = 1,0 (Tang et al., arXiv:2411.07641), que filtra la cola ruidosa de logits antes del escalado por temperatura y reduce aún más las fugas.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) heredados del modelo base Qwen4-35B-A3B.
- Generación en japonés con supresión activa de caracteres chinos no japoneses (no presentes en JIS X 0213), inglés parásito, hangul y otras lenguas.
- Modo de razonamiento con etiquetas think: la model card reporta 100,0 % de etiquetas think cerradas y 100,0 % de respuestas finalizadas en las 668 respuestas evaluadas.
- Soporte de decodificación especulativa MTP (multi-token prediction), idéntico al modelo base.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con la librería transformers.
- Capacidades multilingües declaradas en ja, zh y en, aunque el ajuste está optimizado para que la salida en japonés no mezcle idiomas.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o audio.

## Casos de uso

- Atención al cliente en japonés: el modelo mantiene conversaciones multi-turno sin intercalar caracteres chinos ni palabras en inglés, lo que evita respuestas incoherentes o confusas para usuarios japoneses y reduce la necesidad de post-procesado.
- Generación de contenido editorial en japonés: artículos, blogs y newsletters donde la mezcla de idiomas rompería el tono y la corrección lingüística; la edición de pesos preserva la fluidez (3,75/5) con menor tasa de texto corrupto.
- Localización de documentación técnica: traducción y redacción de manuales en japonés a partir de fuentes en inglés o chino, con control sobre la terminología extranjera que debe permanecer (acrónimos, nombres propios) frente a la que debe traducirse.
- Asistentes conversacionales para el mercado japonés: despliegue sobre el modelo base sin cambios en la infraestructura, ya que carga y ejecuta igual, incluida la decodificación especulativa MTP, lo que facilita la migración.
- Evaluación de técnicas de steering: caso de estudio para investigadores que quieran reproducir ediciones LCMV de rango bajo sobre `lm_head` y proyecciones de atención, con métricas publicadas de fuga de idioma antes y después.
- Procesamiento de imágenes con descripción en japonés: al ser image-text-to-text, puede generar descripciones y respuestas sobre imágenes en japonés sin contaminación de otros idiomas, útil en accesibilidad o catalogación de productos.
- Investigación sobre sesgos lingüísticos: permite comparar el comportamiento del modelo base frente al editado en las mismas preguntas (100 preguntas japonesas × 2 muestras) y analizar el efecto de la edición en la distribución de tokens.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a evaluaciones propias del autor (BF16, temperatura 0,8, top_p 0,95, thinking effort low, semillas 7 y 8, hasta 10.240 tokens nuevos). No son benchmarks estándar tipo MMLU o HumanEval.

| Métrica | Base (BF16) | v5 | v6 |
|---|---|---|---|
| Respuestas en japonés con algún chino (juez LLM), 100 × 2 | 58,3 % | 3,5 % | 5,0 % |
| Inglés parásito (conjunto de 4, T = 0,8) | no disponible | 18,2 % (conjunto agrupado) | 9,2 % (conjunto agrupado) |
| Inglés parásito en `enja` | no disponible | 21,4 % | 6,9 % |
| Inglés parásito en `jaq` | no disponible | 12,0 % | 8,5 % |
| Hangul | no disponible | no disponible | 0,0 % |
| Otras lenguas parásitas | no disponible | no disponible | 1,3 % |
| Fluidez japonesa (1–5) | no disponible | no disponible | 3,75 |
| Tasa de texto corrupto | no disponible | no disponible | 55,8 % |
| Etiquetas think cerradas / respuestas finalizadas | no disponible | no disponible | 100,0 % / 100,0 % |

Con muestreo Top-nσ (n = 1,0, presence_penalty = 0, BF16, v6):

| Benchmark | top_p estándar | Top-nσ (n = 1,0) |
|---|---|---|
| Fuga de chino (4 conjuntos, T = 0,8) | 8,1 % (no JIS 0,2 %) | 5,2 % (no JIS 0,0 %) |
| Inglés parásito (4 conjuntos, T = 0,8) | 9,1 % | 5,7 % |
| Tasa de texto corrupto (4 conjuntos, T = 0,8) | 55,8 % | 46,5 % |
| Fluidez japonesa (1–5, T = 0,8) | 3,75 | 3,87 |
| `pfgen-bench` (30 ensayos, T = 1,0, sin think) | 0,7105 (±0,0236) | 0,7525 (±0,0173) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 113,7 GB, por lo que requiere al menos ~120 GB de VRAM en BF16; la versión FP8 reduce el requisito aproximadamente a la mitad (no se especifica el tamaño exacto en la información disponible).
- GPU recomendadas: para BF16, múltiples A100 80 GB o H100 80 GB (2–4 GPUs según paralelismo); para FP8, una o dos H100/A100 80 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 ni FP8 sin cuantización adicional; no se documentan versiones GGUF ni cuantizaciones de 4 bits.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. Se menciona soporte de decodificación especulativa MTP, que puede mejorar el throughput respecto a decodificación autoregresiva estándar, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-no-foreign-leak-v6 | 56,8B totales (35B-A3B nominal) | no disponible | ja, zh, en | Apache 2.0 | Edición LCMV sin entrenamiento; foco en japonés sin fugas |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (35B-A3B nominal) | no disponible | multilingüe | Apache 2.0 | Modelo original; 58,3 % de respuestas japonesas con chino |
| Qwen4-35B-A3B-ja-no-foreign-leak-v5 | mismo que v6 | no disponible | ja, zh, en | Apache 2.0 | Versión previa; menor supresión de inglés parásito (18,2 %) |
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6 | mismo que v6 | no disponible | ja, zh, en | Apache 2.0 | Misma edición en FP8; requiere menos VRAM |

No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La edición de pesos suprime tokens extranjeros, pero no elimina por completo las fugas: la tasa de texto corrupto sigue siendo del 55,8 % (46,5 % con Top-nσ) y el inglés parásito se sitúa en 9,2 % en el conjunto agrupado.
- El modelo está optimizado para salida en japonés; su comportamiento en chino o inglés tras la edición no se documenta y podría verse afectado por la supresión de tokens en `lm_head`.
- Riesgo de alucinación inherente al modelo base, no evaluado ni mitigado por la edición.
- La evaluación se realizó con un juez LLM (DeepSeek V4.1 Flash 1017) y comprobación de caracteres JIS X 0213; los resultados dependen de la metodología del autor y no son benchmarks independientes.
- La versión FP8 aplica las mismas ediciones BF16 a los tensores excluidos de conversión (`modules_to_not_convert`), por lo que puede haber diferencias de comportamiento respecto al checkpoint BF16.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre el cumplimiento normativo en dominios regulados.
- El repositorio tiene pocas descargas (111) y likes (2), lo que limita la validación comunitaria.
- No se documentan limitaciones específicas de contexto, tool calling ni agentes porque esa información no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v6
- Versión FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en japonés: README_ja.md (en el repositorio del modelo)
- Paper de Top-nσ sampling (Tang et al.): https://arxiv.org/abs/2411.07641
- Implementación de Top-nσ: https://github.com/Tomorrowdawn/top_nsigma
- Versión v5 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v5
- Versión v5 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v5
- Versión v4 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4
- Versión v4 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4
- Versión v3 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Versión v3 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Versión v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Versión v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Versión v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Versión v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
