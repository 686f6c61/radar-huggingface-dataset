# AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16

## Resumen

Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 es una versión abliterada (sin mecanismos de rechazo) del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario AEON-7. Se distribuye en precisión completa BF16 (bfloat16) como "máster de referencia" del que derivan otras cuantizaciones del mismo autor (NVFP4-MIXED, MXFP4-MXFP6-ROCm), e incluye la torre de visión y la cabeza MTP (multi-token prediction) del modelo base sin modificar. El objetivo declarado es eliminar los rechazos del modelo original manteniendo la coherencia: el autor afirma explícitamente que busca "coherencia y mejores respuestas, no un KL de vanidad cero".

El modelo está orientado a cargas de trabajo agénticas, razonamiento con modo de pensamiento, generación de código, tool calling y visión-lenguaje, con soporte declarado para vLLM, decodificación especulativa y despliegue compatible con OpenAI. La arquitectura del base es híbrida con atención lineal de tipo Gated DeltaNet (Gated DeltaNet / Mamba), según las etiquetas del repositorio. El repositorio ocupa 55,6 GB y acumula 154.691 descargas y 232 likes en el momento de la consulta.

Su relevancia actual radica en ser una alternativa sin censura, con licencia Apache 2.0 y pensada para hardware Blackwell (DGX Spark/GB10, RTX 5090, RTX PRO 6000, H200), además de servir como base para cuantizaciones de bajo peso y un drafter de decodificación especulativa propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal Gated DeltaNet (etiquetas: gated-deltanet, linear-attention, mamba, hybrid-attention) |
| Parametros totales | 27B (según nombre y etiqueta `27b`; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (etiqueta `long-context`, sin cifra concreta) |
| Tipos de cuantizacion | BF16 (esta build); el autor publica variantes NVFP4-MIXED y MXFP4/MXFP6-ROCm |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que combina atención lineal de tipo Gated DeltaNet (GDN) con atención estándar, según las etiquetas del repositorio (`gated-deltanet`, `linear-attention`, `mamba`, `hybrid-attention`). Incluye además una torre de visión para entrada image-text-to-text y una cabeza MTP (multi-token prediction) nativa, ambas heredadas sin cambios del modelo base según la model card. El autor añade soporte de decodificación especulativa mediante un drafter propio (AEON DFlash2), entrenado sobre z-lab/Qwen3.8-27B-DFlash2.

En cuanto al entrenamiento, esta ficha es un fine-tune abliterado del modelo Qwen/Qwen3.8-27B: se aplica una edición de "abliteración" para eliminar los rechazos, con el criterio declarado de preservar coherencia en lugar de minimizar la divergencia KL a toda costa. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales en el proceso de abliteración. El autor advierte que los bucles detectados en peticiones muy largas no provienen de la edición, sino de la configuración de servicio, y que el Qwen3.8 original se comporta igual bajo la misma configuración.

## Capacidades

- Generación de texto conversacional en inglés y chino, con soporte multilingüe adicional.
- Modo de razonamiento con etiquetas think (thinking mode).
- Generación de código y asistencia de programación (etiquetas `coding`, `instruct`).
- Tool calling y function calling, con compatibilidad declarada con la API de OpenAI.
- Flujos agénticos y razonamiento multi-paso (etiquetas `agentic`, `tool-calling`).
- Capacidades de visión-lenguaje (image-text-to-text) mediante torre de visión sin modificar.
- Contexto largo (etiqueta `long-context`, sin cifra concreta).
- Decodificación especulativa con drafter DFlash2 compatible.
- Eliminación de rechazos (abliterated / refusal-removed), orientada a respuestas sin sermones.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y llamadas a herramientas (consultas a bases de datos, gestión de pedidos) gracias al soporte de tool calling y a la compatibilidad con endpoints OpenAI, lo que facilita integrarlo en backends existentes.
- Asistentes de programación en producción: la combinación de generación de código, modo de pensamiento y function calling permite integrarlo en pipelines de CI/CD para revisión de código, generación de tests o explicación de errores.
- Agentes autónomos multi-paso: las etiquetas `agentic` y el soporte de vLLM lo hacen adecuado para orquestar tareas que requieren planificación, uso de herramientas y verificación de resultados intermedios.
- Análisis de documentos con imágenes: la torre de visión sin modificar permite procesar capturas, diagramas o documentos escaneados junto con texto, por ejemplo para extracción de datos de facturas o informes.
- Investigación sobre seguridad y alineación: al ser una versión abliterada con licencia Apache 2.0, sirve como objeto de estudio para comparar comportamientos con y sin mecanismos de rechazo, y para evaluar sesgos y riesgos en modelos sin filtros.
- Despliegue en hardware Blackwell: el autor proporciona recetas para DGX Spark/GB10, RTX 5090 y RTX PRO 6000, lo que permite servir el modelo en estaciones de trabajo locales con cuantizaciones NVFP4-MIXED (~23 GB) en lugar de exigir clústeres multi-GPU.
- Generación de contenido sin restricciones editoriales: para aplicaciones creativas o de ficción donde los rechazos del modelo base resultan problemáticos, siempre que el uso cumpla con la legislación aplicable.
- Aceleración mediante decodificación especulativa: el drafter DFlash2 permite aumentar el throughput en despliegues con vLLM (el autor reporta +21 % a T=0,6 y +35 % a T=1,0 frente al drafter estándar en una DGX Spark).

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible provienen de AEON Bench (lectura del 21 de noviembre de 2026) y comparan la variante NVFP4-MIXED de este build con el modelo base cuantizado a 4 bits (unsloth/Qwen3.8-27B-NVFP4):

| Modelo | Inteligencia | Agéntico | Razonamiento |
|---|---|---|---|
| AEON ULTIMATE (NVFP4-MIXED) | 89 | 92 | 77 |
| Qwen3.8-27B stock (4-bit) | 85 | 78 | 86 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores corresponden a la variante cuantizada NVFP4-MIXED, no directamente a esta build BF16.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 55,6 GB, por lo que se necesitan aproximadamente 56-60 GB de VRAM (sin contar el espacio para KV cache), lo que exige H200, RTX PRO 6000 o configuraciones multi-GPU.
- GPU recomendadas por el autor: H200, multi-GPU y RTX PRO 6000 para esta build BF16; DGX Spark/GB10, RTX 5090 y RTX PRO 6000 para la variante NVFP4-MIXED (~23 GB); Radeon AI PRO R9700 e Instinct MI350/MI355 para la variante ROCm.
- ¿Cabe en GPU de consumo? En BF16 no cabe en ninguna GPU de consumo actual. En cuantización NVFP4-MIXED (~23 GB) cabe en una RTX 5090 (32 GB) y en una DGX Spark.
- Opciones de despliegue: vLLM (con recetas propias del autor: `aeon-vllm-ultimate:latest` para Spark y `aeon-vllm-ultimate-rtx:latest` para RTX), transformers, y endpoints compatibles con OpenAI. El autor menciona además decodificación especulativa con el drafter DFlash2.
- Latencia y throughput: no disponibles para esta build BF16. Para el drafter DFlash2 en una DGX Spark se reportan +21 % a T=0,6, +35 % a T=1,0 y 3,2× frente a no usar drafter (medido con la etapa de entrenamiento anterior, lk3).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AEON ULTIMATE Qwen3.8-27B (esta build) | 27B | No disponible | Apache 2.0 | Hugging Face, abierto | Abliterado, multimodal, BF16 |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Apache 2.0 | Hugging Face, abierto | Modelo original con rechazos |
| unsloth/Qwen3.8-27B-NVFP4 | 27B | No disponible | Apache 2.0 | Hugging Face, abierto | Cuantización 4-bit del base |
| AEON ULTIMATE NVFP4-MIXED | 27B | No disponible | Apache 2.0 | Hugging Face, abierto | Variante cuantizada del mismo autor (~23 GB) |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría (por ejemplo, otros 27B multimodales o abliterados) en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Al ser un modelo abliterado, se han eliminado los mecanismos de rechazo; puede producir contenido que el modelo base rechazaría, con los riesgos legales y de seguridad que ello implica en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible; como cualquier LLM de 27B, puede inventar datos.
- El autor advierte de bucles en peticiones extremadamente largas si la configuración de servicio no es la adecuada; recomienda usar las recetas de despliegue publicadas en la ficha de la variante NVFP4-MIXED.
- Idiomas: soporte declarado de inglés, chino y multilingüe, sin evaluación publicada de calidad en castellano.
- Longitud de contexto: la etiqueta indica contexto largo, pero no se publica la cifra exacta, lo que dificulta dimensionar el KV cache en producción.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado por un modelo sin filtros.
- La variante BF16 requiere hardware de gama alta (H200, RTX PRO 6000 o multi-GPU); para GPUs de consumo hay que usar las cuantizaciones NVFP4-MIXED o ROCm.
- El drafter DFlash2 y la variante ROCm tienen acceso restringido (gated) en el momento de la consulta.
- Los benchmarks publicados (AEON Bench) corresponden a la variante NVFP4-MIXED, no a esta build BF16, y el propio autor reconoce que el modelo base sigue siendo superior en razonamiento (86 frente a 77).

## Enlaces

- Repositorio principal: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante NVFP4-MIXED: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED
- Variante ROCm: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-MXFP4-MXFP6-ROCm
- Drafter DFlash2: https://huggingface.co/AEON-7/AEON-DFlash2-Qwen3.8-27B
- Cuantización 4-bit del base: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- AEON Bench: https://aeon-bench.com/#/board
- Acceso anticipado en LotusMake: https://lotusmake.com/c/aeon-forge
- Papers referenciados en las etiquetas: https://arxiv.org/abs/2406.11717 y https://arxiv.org/abs/2503.00555
