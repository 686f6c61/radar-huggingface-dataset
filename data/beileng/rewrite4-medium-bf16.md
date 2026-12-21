# beileng/rewrite4-medium-bf16

## Resumen

rewrite4-medium-bf16 es un modelo de generación de texto en chino especializado en la reescritura de novelas y ficción web para eliminar el llamado "estilo IA" (去 AI 味). Lo desarrolla el usuario beileng como un fine-tune del modelo base Qwen/Qwen3.8-27B, una arquitectura transformer densa de 27B parámetros. El modelo está diseñado para tomar texto narrativo existente y reescribirlo con un registro más natural y menos formulaico, manteniendo la coherencia de personajes, el punto de vista y los elementos estructurales del original.

La relevancia de esta versión BF16 radica en que actúa como referencia de calidad y como matriz para cuantizaciones posteriores. El repositorio ocupa 54,7 GB (unos 50,9 GiB en pesos BF16) e incluye una cabeza MTP (multi-token prediction) nativa para decodificación especulativa. El autor recomienda para la mayoría de despliegues prácticos otras variantes de la misma familia (FP8, NVFP4 o GGUF), y señala que existe una generación posterior, rewrite4-flash, basada en un MoE de 35B con 3B activos, que supera a este modelo en calidad, velocidad y facilidad de despliegue. El modelo está orientado exclusivamente al idioma chino y se distribuye bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5_text`), con cabeza MTP nativa para decodificación especulativa |
| Parámetros totales | 27B (según el modelo base Qwen/Qwen3.8-27B y la model card: "27B Dense") |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | El autor recomienda configurar el servidor con 14336 o 16384 tokens; el límite máximo del modelo base no se indica en la información disponible |
| Tipos de cuantización | BF16 (este repositorio); la familia incluye FP8, NVFP4 y GGUF en Q8_0, Q4_K_M, Q3_K_M, IQ4_XS e IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (con la salvedad de que los términos concretos se rigen por la licencia oficial de Qwen) |
| Formato de pesos | safetensors (BF16); existen variantes GGUF en la misma familia |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27B parámetros de la familia Qwen3.5. Sobre esa base se realizó un fine-tune específico para reescritura de novelas web en chino, entrenado con el dataset interno `v15` del autor y con una segunda fase de entrenamiento cuyos detalles (incluido el rango por capas de SVD, los parámetros de muestreo y la destilación MTP) se documentan en el TECHNICAL_REPORT.md del repositorio. La model card menciona que el modelo fue entrenado para reforzar la expresión en dominios marginales, la preservación sin pérdida de barras de estado front-end y etiquetas HTML, y la consistencia multilingüe dentro del texto.

Como innovación técnica destacable, el repositorio incluye una cabeza MTP (multi-token prediction) reentrenada de forma nativa, utilizable con decodificación especulativa en vLLM mediante `qwen3_5_mtp` con 2 tokens especulativos. Existe además un borrador externo opcional (DFlash2, 3,6 GiB) cuya aceleración el autor califica de limitada. No hay información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en esta versión; la generación posterior rewrite4-flash sí emplea GRM y BRPO, pero este dato no aplica a rewrite4-medium.

## Capacidades

- Reescritura de texto narrativo en chino: transforma prosa con estilo "IA" en texto más natural, eliminando fórmulas repetitivas y clichés.
- Preservación estructural: mantiene barras de estado de interfaces front-end, etiquetas HTML y otros marcadores sin alterarlos.
- Consistencia de personajes y de punto de vista (人称与说话人一致性) durante la reescritura de pasajes largos.
- Coherencia lógica en tramas y secuencias narrativas.
- Expresión en dominios marginales (边缘领域), según el autor.
- Generación de texto conversacional (tag `conversational`).
- Capacidad multilingüe limitada a la consistencia dentro del texto en chino; el modelo no está declarado para otros idiomas.
- No se documenta soporte explícito de tool calling, function calling, agentes o visión en la información disponible.

## Casos de uso

- Reescritura de capítulos de novelas web: el modelo recibe un capítulo generado por otro modelo o por un autor y devuelve una versión con estilo más natural, manteniendo personajes y trama. Es el caso de uso principal declarado por el autor.
- Limpieza de manuscritos asistidos por IA: editoriales o autores que usan LLM para borradores pueden pasar el texto por rewrite4-medium para reducir las marcas estilísticas típicas de la generación automática antes de la revisión humana.
- Mantenimiento de fichas de personaje y barras de estado en ficción interactiva: el modelo conserva etiquetas HTML y bloques de estado front-end, útil en plataformas de rol o novelas interactivas donde el texto debe reescribirse sin romper la interfaz.
- Reescritura de diálogos para mejorar la consistencia de voces: el modelo refuerza la coherencia de hablante, adecuado para pasajes con múltiples personajes en conversación.
- Postprocesado en pipelines de generación narrativa: integrado como etapa final tras un modelo generador, con vLLM y decodificación especulativa MTP para reducir latencia en lotes grandes.
- Investigación sobre estilometría y detección de texto IA: como modelo de referencia para estudiar qué transformaciones eliminan las marcas estilísticas de la generación automática en chino.
- Evaluación comparativa de cuantizaciones: al ser la versión BF16 de referencia, sirve para medir la degradación de calidad de las variantes FP8, NVFP4 y GGUF de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al TECHNICAL_REPORT.md del repositorio para los detalles de entrenamiento y evaluación, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas específicas de reescritura en el contenido proporcionado.

## Requisitos de hardware

- VRAM para BF16: el repositorio pesa 50,9 GiB en pesos, por lo que la inferencia en BF16 requiere del orden de 56-64 GiB de VRAM contando caché KV; el autor lo describe como "alta memoria" y como referencia de calidad o matriz de cuantización.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU; no cabe en GPU de consumo.
- Alternativas de la familia para hardware menor, según la tabla del autor:
  - FP8 (28,3 GiB): servicio en GPUs de 48 GB o más.
  - NVFP4 (18,3 GiB): GPUs Blackwell con vLLM.
  - GGUF Q8_0 (27,1 GiB): 32 GB de VRAM o más.
  - GGUF Q4_K_M (15,8 GiB): GPUs de 24 GB.
  - GGUF IQ4_XS (13,4 GiB): recomendado por el autor para GPUs de consumo de 16 GB.
  - GGUF Q3_K_M (12,8 GiB) e IQ3_XS (11,4 GiB): configuraciones de 16 GB y 12 GB con margen para contexto largo.
- Despliegue: el autor proporciona un comando de vLLM con `--max-model-len 16384`, `--max-num-seqs 32`, `--gpu-memory-utilization 0.90`, `--kv-cache-dtype fp8` y decodificación especulativa `qwen3_5_mtp` con 2 tokens. Las variantes GGUF son compatibles con llama.cpp y Ollama, aunque el autor no detalla comandos.
- Latencia y throughput: no se han publicado cifras concretas; el autor indica que la decodificación especulativa MTP está disponible y que el borrador externo DFlash2 ofrece una aceleración limitada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-bf16 | 27B denso | 14336-16384 recomendado en servicio | zh | Apache-2.0 | Hugging Face, safetensors BF16 |
| rewrite4-flash (BRPO, generación posterior) | 35B MoE, 3B activos | No disponible | zh | No indicada en la información disponible | Hugging Face, variantes NVFP4 y GGUF |
| Qwen/Qwen3.8-27B (modelo base) | 27B denso | No disponible | Multilingüe (no detallado) | Apache-2.0 (según el autor) | Hugging Face |

La comparativa con modelos de reescritura de la misma categoría fuera de la familia rewrite4 no está disponible en la información proporcionada. El propio autor sitúa a rewrite4-flash por delante de rewrite4-medium en calidad de eliminación de clichés, consistencia de persona y hablante, estabilidad lógica y rendimiento en dominios marginales, además de ser más rápido y más fácil de desplegar por su estructura MoE con 3B activos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un fine-tune sobre Qwen3.8-27B, hereda los sesgos del modelo base.
- Riesgo de alucinación: el modelo está diseñado para reescribir texto existente, no para crear contenido desde cero; el autor advierte explícitamente que no es un modelo de creación o continuación de novelas.
- Limitaciones de idioma: solo chino (zh); no se declara soporte para otros idiomas.
- Restricciones de licencia: Apache-2.0, pero el autor remite a los términos oficiales de Qwen para el uso comercial; además, el modelo se declara "solo para fines de investigación" y se prohíbe su uso para generación ilegal o inapropiada.
- Parámetros de muestreo obligatorios: el autor exige desactivar `top_p` (1.0), `top_k` (-1) y las penalizaciones de repetición, usando solo `min_p = 0.08` con `temperature = 0.90`; con otros ajustes aparecen errores gramaticales y omisiones de palabras, según sus pruebas.
- Prompt obligatorio: debe usarse el INSTRUCTION.txt incluido en el repositorio; no se recomienda reutilizar versiones anteriores ni omitirlo.
- Límite de generación: se recomienda fijar `max_tokens` en 10240 y el contexto del servidor en 14336 o 16384 para evitar truncamientos en cadenas de razonamiento largas.
- Estado del modelo: el autor recomienda a los usuarios nuevos migrar a rewrite4-flash, por lo que rewrite4-medium puede considerarse una generación anterior.
- Tamaño del repositorio: 54,7 GB, lo que dificulta su descarga y almacenamiento en entornos con recursos limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-bf16
- Informe técnico: https://huggingface.co/beileng/rewrite4-medium-bf16/blob/main/TECHNICAL_REPORT.md
- Colección rewrite4-medium (todas las precisiones): https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Colección rewrite4-flash (BRPO, generación posterior): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Variante NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Variante GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Variante GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Variante GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Variante GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- Variante GGUF IQ3_XS: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Borrador externo DFlash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
