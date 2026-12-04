# ahrazzle/Qwen2.5-0.5B-Siliquant-A16-BlockH4-QuadLPT-4.5bpw

## Resumen

Qwen2.5-0.5B-Siliquant-A16-BlockH4-QuadLPT-4.5bpw es una versión cuantizada del modelo Qwen2.5-0.5B de Alibaba Qwen, publicada por ahrazzle (Moissanite Labs / Foundation-0). No se trata de un modelo nuevo entrenado desde cero, sino de una compresión post-entrenamiento que aplica una técnica propietaria denominada SiliQuant, basada en retículos algebraicos Extended Hamming [16, 11, 4] combinados con una rotación de Hadamard Block-H4 y una permutación de columnas QuadLPT. El objetivo es reducir el peso del checkpoint manteniendo la fidelidad de la distribución de tokens respecto al modelo original en BF16.

El modelo conserva la arquitectura Qwen2 del original (transformer decoder-only con 0,5 mil millones de parámetros y embeddings atados), pero sustituye los pesos lineales por una representación bit-packed de 4,5 bits por peso objetivo, con un bpw efectivo de 5,2523. El checkpoint resultante ocupa 484 MiB (507,5 MB) frente al tamaño en BF16 del modelo base, lo que supone una compresión total de 1,9468x y de 3,0463x sobre los pesos cuantizados.

Su relevancia radica en que demuestra que es posible aplicar esquemas de cuantización basados en retículos con verificación SECDED (corrección de errores) sobre modelos pequeños, manteniendo más del 91% de coincidencia top-1 en WikiText-2 y más del 92% en CPython, sin necesidad de compilación CUDA personalizada: funciona directamente con `transformers` y `from_pretrained`. Es un experimento técnico orientado a la investigación en cuantización más que a un modelo de producción listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), pesos lineales cuantizados con retículo A16 Extended Hamming [16, 11, 4] |
| Parametros totales | 360.454.824 (según safetensors); 357.826.560 pesos en 168 capas lineales cuantizadas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-0.5B, no especificada) |
| Tipos de cuantizacion | SiliQuant A16 lattice, group size g=128, objetivo 4,5 bpw, bpw efectivo 5,2523; cuantización por bloques con escalas FP16/FP32 en bits IEEE-754 exactos; embeddings, lm_head, RMSNorm y biases en bfloat16 |
| Idiomas soportados | Inglés (etiqueta `en` en la model card); resto no disponible |
| Licencia | Apache 2.0 (heredada de Qwen2.5-0.5B) |
| Formato de pesos | safetensors (`model.safetensors`, 507.502.032 bytes), formato `siliquant-hf-v1`, requiere `custom_code` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen2, un transformer decoder-only con atención causal estándar, embeddings atados (`tie_word_embeddings=True`) y 0,5 mil millones de parámetros. Sobre esa base, el autor aplica un pipeline de cuantización post-entrenamiento: cada vector de pesos se codifica en el retículo A16 = 2Z^16 + C_[16,11,4], donde los 11 bits sistemáticos del código Extended Hamming reconstruyen las 5 coordenadas de paridad {0, 1, 2, 4, 8}. Los cocientes se empaquetan en bytes mínimos con `k_bits` adaptativo por capa en {2, 3, 4}, y los desbordamientos se almacenan en tuplas CSR dispersas (`qov_rowptr`, `qov_col`, `qov_val`). Las escalas de bloque se guardan como patrones de bits enteros IEEE-754 exactos (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar la truncación de mantisa de BF16.

Antes de cuantizar, los pesos se rotan con una transformada de Hadamard de 4 puntos (Block-H4) y se permutan las columnas mediante QuadLPT para equilibrar los sub-bloques. La calibración se realizó con 6.144 tokens disjuntos de validación de WikiText-2 (12 fragmentos de 512 tokens). No hay entrenamiento adicional, RLHF ni DPO: es puramente una receta de compresión. La verificación SECDED reporta 0 errores de síndrome en los 22.364.160 bloques A16, con `max_abs_roundtrip_diff=0.0`.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-0.5B.
- Razonamiento básico y respuesta a instrucciones propias del modelo base de 0,5B.
- Generación de código: el autor reporta retención sobre CPython con PPL 4,972443 frente a 4,860631 en BF16.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta variante.
- Capacidades multilingües: la model card solo declara inglés; no se detallan otros idiomas.
- Modo thinking, visión o audio: no disponibles en esta variante.
- Inferencia estándar con `transformers` sin compilación CUDA/C++ adicional (requiere `custom_code`).

## Casos de uso

- Investigación en cuantización de modelos: sirve como referencia reproducible para comparar esquemas de retículos (A16, Block-H4, QuadLPT) frente a cuantizaciones convencionales, gracias a sus métricas de KL y coincidencia top-1 publicadas.
- Despliegue en entornos con memoria muy limitada: el checkpoint de 484 MiB permite ejecutar el modelo en GPUs de gama baja o incluso en CPU, útil para prototipos y demos.
- Generación de texto en inglés para asistentes ligeros: al conservar más del 91% de coincidencia top-1 en WikiText-2, es adecuado para tareas de completado y chat simple donde no se requiere máxima fidelidad.
- Autocompletado de código en entornos de desarrollo con recursos restringidos: la retención sobre CPython (PPL 4,97) lo hace viable para sugerencias básicas en editores o scripts.
- Evaluación comparativa de pipelines de compresión: útil para medir el impacto de la rotación Hadamard y la permutación de columnas en la fidelidad de la distribución de salida.
- Experimentación educativa: permite estudiar en la práctica conceptos de códigos correctores de errores (Hamming extendido), retículos y empaquetado bit a bit sobre un transformer real.
- Pruebas de integración con `transformers` y `custom_code`: sirve para validar flujos de carga de modelos con código personalizado en pipelines de CI.

## Benchmarks y rendimiento

| Metrica | BF16 referencia | Esta version | Comparativa |
|---|---|---|---|
| WikiText-2 validation PPL | 17,950473 | 18,312281 | KL 0,025955; -3,76% vs Block-H2, -11,76% vs unperm, -20,15% vs global sort |
| WikiText-2 top-1 agreement | 100,0% | 91,0470% | Bajo compresión 3,0463x |
| CPython held-out PPL | 4,860631 | 4,972443 | KL 0,023575 (+0,112 PPL sobre BF16) |
| CPython top-1 agreement | 100,0% | 92,7838% | bpw cuantizado 5,2523 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de eficiencia energética de la model card corresponden a la campaña de cuantización, no a inferencia de servicio, y el propio autor advierte que no son consistentes.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 484 MiB; con overhead de runtime y caché KV, cabe holgadamente en GPUs con 2-4 GiB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GiB de VRAM; el autor reporta pruebas en una RTX 3080 Laptop (8 GiB).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, 4060, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `from_pretrained` (requiere `custom_code`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el formato `siliquant-hf-v1` probablemente no sea compatible con esos motores sin conversión.
- Latencia y throughput: no disponibles. La model card solo reporta telemetría de la campaña de cuantización (20,35 W a 27,50 W en RTX 3080 Laptop, 56-67 °C, 0 throttles), no métricas de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Siliquant (este) | 360M | No disponible | safetensors `siliquant-hf-v1` | Apache 2.0 | Hugging Face, 626 descargas |
| Qwen/Qwen2.5-0.5B (base) | 494M | 32.768 tokens (según Qwen2.5) | safetensors BF16 | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras cuantizaciones de Qwen2.5-0.5B (GPTQ/AWQ/GGUF) | ~494M | 32.768 tokens | GGUF, GPTQ, AWQ | Apache 2.0 | Hugging Face, ecosistema amplio |

No se dispone de datos de benchmarks comparativos con otras cuantizaciones del mismo modelo base en la información proporcionada. La ventaja declarada de esta variante es su bpw efectivo de 5,2523 y la verificación SECDED sin errores, pero no hay comparación directa con GPTQ o AWQ publicada.

## Limitaciones y advertencias

- Modelo de 0,5B: capacidad de razonamiento y conocimiento factual muy limitada en comparación con modelos de mayor tamaño; riesgo alto de alucinación en preguntas abiertas.
- Solo declara inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La cuantización introduce una divergencia medible: 8,95% de tokens con top-1 distinto en WikiText-2 y 7,22% en CPython respecto a BF16.
- Requiere `custom_code` y el formato `siliquant-hf-v1`; la compatibilidad con motores de inferencia populares (vLLM, llama.cpp, TGI) no está garantizada.
- La licencia Apache 2.0 se hereda del modelo base, por lo que se permite uso comercial, pero conviene verificar los términos del modelo Qwen2.5-0.5B original.
- Las métricas de eficiencia energética de la model card no son fiables según el propio autor y no deben usarse para planificación de capacidad.
- Proyecto de investigación con 0 likes y 626 descargas; sin garantías de mantenimiento ni soporte.
- No se especifica la longitud de contexto efectiva tras la cuantización; podría diferir del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-0.5B-Siliquant-A16-BlockH4-QuadLPT-4.5bpw
- Colección SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliquant
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
