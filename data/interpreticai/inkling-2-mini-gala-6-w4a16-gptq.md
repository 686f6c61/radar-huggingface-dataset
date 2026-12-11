# InterpreticAI/Inkling-2-Mini-GALA-6-W4A16-GPTQ

## Resumen

Inkling-2-Mini-GALA-6-W4A16-GPTQ es una edición de contexto largo del modelo multimodal Inkling 2 Mini, desarrollado originalmente por Thinking Machines Lab y reimplementado por INTERPRETIC AI. El modelo base es un transformer de tipo MoE (mixture of experts) con capacidades de imagen-texto a texto, y esta variante introduce una compresión agresiva de la caché KV: reduce el coste por token de 18 KiB a 2,75 KiB (un factor de 6,55x) mediante un esquema de atención latente global amortizada (GALA) con visitas de atención completa que almacenan un latente de 512 dimensiones cuantizado a INT4.

El build está cuantizado en W4A16 GPTQ con tamaño de grupo 128 para los expertos enrutados, lo que permite ejecutar el modelo en GPUs de 24 GB. Con un total de 26.848.441.856 parámetros (unos 26,8 mil millones) y los pesos en 16,72 GB repartidos en 25 shards, el modelo puede servir contextos de hasta 1.048.576 tokens en una única RTX 3090, incluyendo entrada de imagen y el modelo draft DSpark para decodificación especulativa.

Su relevancia actual radica en la combinación de tres factores poco habituales: contexto de un millón de tokens en hardware de consumo, compresión de caché KV cuantizada a INT4 y soporte multimodal. La contrapartida es que requiere un parche específico del runtime vLLM de INTERPRETIC AI que todavía no se ha publicado, por lo que no es cargable en vLLM estándar, llama.cpp ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (variante GALA-6: `pure_mla_512` + INT4 para caché KV) |
| Parametros totales | 26.848.441.856 (~26,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (máximo configurado en las pruebas) |
| Tipos de cuantizacion | W4A16 GPTQ (group size 128) para expertos enrutados; caché KV en INT4; también existe build NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la política de uso aceptable de Thinking Machines Lab) |
| Formato de pesos | safetensors (25 shards, 16,72 GB en total, incluyendo visión; `mtp.safetensors` de 0,64 GB para el draft DSpark) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de mezcla de expertos (MoE) con capacidades multimodales de imagen-texto a texto. Esta variante GALA-6, desarrollada por INTERPRETIC AI, modifica el layout de la caché KV: cada visita de atención completa almacena un latente de 512 dimensiones (1.024 para dos visitas) cuantizado a INT4, en lugar de la caché KV completa de 18 KiB por token. El diseño sigue la línea de trabajo del paper GALA (Global Amortized Latent Attention for KV Cache Compression, arXiv:2612.10105).

Los expertos enrutados se almacenan en W4A16 GPTQ con tamaño de grupo 128, lo que reduce el peso total a 16,72 GB. El paquete incluye además `mtp.safetensors` (0,64 GB), que corresponde al modelo draft DSpark para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la model card proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de entrada de imagen junto con texto (pipeline image-text-to-text).
- Contexto largo de hasta 1.048.576 tokens, validado con recuperación tipo needle a 57K, 228K y 455K tokens de entrada (3/3 aciertos).
- Razonamiento matemático básico: verificación puntual en GSM8K con 19/20 aciertos.
- Decodificación especulativa mediante el modelo draft DSpark incluido en el paquete.
- Compresión de caché KV que permite mantener 2.382.484 tokens en el pool de GPU de una RTX 3090.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentación extensa: el modelo puede ingerir manuales técnicos, contratos o expedientes de cientos de miles de tokens en una sola pasada gracias a su ventana de 1.048.576 tokens y a la compresión de caché KV, que mantiene más de 2,3 millones de tokens en el pool de una RTX 3090.
- Procesamiento de repositorios de código completos: con contexto de un millón de tokens es viable cargar un monorepo o una base de código mediana y hacer preguntas transversales sobre arquitectura, dependencias o patrones de uso.
- Atención al cliente con historial largo: la ventana extendida permite conservar conversaciones multi-turno muy extensas y documentación de producto adjunta sin truncar el contexto.
- Análisis de imágenes con contexto textual amplio: al ser un modelo image-text-to-text, puede combinar capturas, diagramas o documentos escaneados con grandes volúmenes de texto de referencia.
- Investigación y revisión bibliográfica: ingesta de decenas de papers o informes en una sola sesión para extraer comparativas, contradicciones y referencias cruzadas.
- Despliegue en hardware de consumo: al caber en 24 GB con cuantización W4A16, es adecuado para prototipos y entornos de investigación con una sola RTX 3090, sin necesidad de clústeres multi-GPU.
- Evaluación de recuperación en contexto largo: útil como banco de pruebas para técnicas de needle-in-a-haystack y compresión de caché KV en entornos académicos.

## Benchmarks y rendimiento

Resultados medidos en una RTX 3090 (24 GB, GPU unlock activado, límite de 420 W) con longitud máxima de 1.048.576 tokens y DSpark activado:

| Prueba | Resultado |
|---|---:|
| Pool de KV en GPU | 2.382.484 tokens |
| Recuperación needle a 57K / 228K / 455K tokens | 3/3 |
| GSM8K spot check | 19/20 |

Velocidad con una sola petición y caché fría:

| Tokens de entrada | Procesamiento de prompt | Generación |
|---:|---:|---:|
| 56.967 | 5.724 tokens/s | 146,5 tokens/s |
| 227.607 | 3.853 tokens/s | 72,5 tokens/s |
| 455.175 | 2.739 tokens/s | 46,6 tokens/s |

Los resultados completos de benchmarks de GALA-6 están publicados en la model card de la variante NVFP4. No se han publicado en la información disponible resultados de MMLU, HumanEval ni otras evaluaciones estándar para esta variante concreta.

## Requisitos de hardware

- VRAM estimada: los pesos suman 16,72 GB (incluyendo visión) más 0,64 GB del draft DSpark; el pool de caché KV comprimido ocupa el resto hasta los 24 GB de una RTX 3090.
- GPU recomendadas: RTX 3090 (24 GB) es el hardware de referencia validado; GPUs con 24 GB o más (RTX 4090, A100, H100) deberían ser suficientes, aunque no se han publicado mediciones en ellas.
- Cabe en GPU de consumo: sí, en RTX 3090 con 24 GB; en GPUs de 16 GB o menos no hay datos que confirmen que quepa.
- Opciones de despliegue: exclusivamente el runtime vLLM con el parche de INTERPRETIC AI, que todavía no se ha publicado. vLLM estándar, HyperInkling, llama.cpp y MLX no pueden cargar este layout.
- Latencia y throughput: 146,5 tokens/s de generación con ~57K tokens de entrada y 46,6 tokens/s con ~455K tokens de entrada, en una sola petición con caché fría en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-GALA-6-W4A16-GPTQ | ~26,8 mil millones | 1.048.576 | W4A16 GPTQ + KV INT4 | Apache 2.0 | Requiere parche vLLM no publicado |
| Inkling-2-Mini (base, Thinking Machines Lab) | no disponible | no disponible | no disponible | Apache 2.0 | Público en Hugging Face |
| Inkling-2-Mini-GALA-6-NVFP4 (INTERPRETIC AI) | ~26,8 mil millones | 1.048.576 | NVFP4 | Apache 2.0 | Requiere parche vLLM no publicado |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El layout de caché KV requiere un parche del runtime vLLM de INTERPRETIC AI que no se ha publicado; el modelo no es cargable en vLLM estándar, HyperInkling, llama.cpp ni MLX.
- No se dispone de información sobre sesgos conocidos del modelo base ni de esta variante.
- Riesgo de alucinación: no evaluado en la información disponible; el único dato es un spot check de GSM8K (19/20), insuficiente para caracterizar el comportamiento en producción.
- Cobertura de idiomas no documentada; no hay garantías de rendimiento en castellano u otros idiomas distintos del inglés.
- Aunque la licencia es Apache 2.0, el uso está sujeto a la política de uso aceptable de Thinking Machines Lab, que puede imponer restricciones adicionales.
- Las mediciones de rendimiento se han realizado en una única RTX 3090 con overclocking y límite de 420 W; el rendimiento en otros hardware puede diferir.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, sin validación comunitaria independiente.
- La cuantización W4A16 puede degradar la calidad frente a los pesos originales en tareas sensibles; no se han publicado comparativas de precisión entre variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Inkling-2-Mini-GALA-6-W4A16-GPTQ
- Variante NVFP4: https://huggingface.co/InterpreticAI/Inkling-2-Mini-GALA-6-NVFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper GALA: https://arxiv.org/abs/2612.10105
- Política de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
- Sitio de INTERPRETIC AI: https://interpretic.ai
