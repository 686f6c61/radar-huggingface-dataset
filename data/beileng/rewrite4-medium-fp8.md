# beileng/rewrite4-medium-fp8

## Resumen

rewrite4-medium-fp8 es la variante cuantizada en FP8 del modelo rewrite4-medium, un modelo de 27B parámetros de arquitectura densa desarrollado por el usuario beileng sobre el modelo base Qwen/Qwen3.8-27B. Está especializado en la reescritura de texto en chino para eliminar el estilo "AI" (去 AI 味) en novelas web, novelas chinas y textos de rol, así como en preservar de forma íntegra etiquetas HTML y barras de estado de frontend. No es un modelo de creación desde cero ni de continuación de texto, sino una herramienta de reescritura orientada a tareas concretas.

El modelo se distribuye en formato ModelOpt W8A8 per-token FP8, con una cabeza especulativa MTP integrada en precisión BF16, y ocupa unos 28,3 GiB (30,4 GB) en el repositorio. Está pensado para despliegues de alto rendimiento con 48 GiB o más de VRAM, y permite activar decodificación especulativa nativa mediante `--speculative-config` con `k = 2` sin necesidad de cargar un modelo borrador externo. La licencia declarada es Apache-2.0, si bien el autor remite a las condiciones oficiales de Qwen para los términos concretos.

Su relevancia actual radica en que cubre un nicho muy específico (reescritura estilística de ficción en chino con fidelidad estructural) y ofrece una familia completa de cuantizaciones (BF16, FP8, NVFP4 y varios GGUF) para adaptarse a distintos presupuestos de memoria. El propio autor recomienda para nuevos usuarios la generación posterior rewrite4-flash, basada en un MoE disperso de Qwen/Qwen4-35B-A3B con solo 3B parámetros activos por token, que según la model card supera a este modelo en calidad, velocidad y facilidad de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (según la model card; el recuento de parámetros de la ficha de Hugging Face no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 W8A8 per-token (ModelOpt); la familia incluye BF16, NVFP4, GGUF Q8_0, IQ4_XS, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (el autor remite a los términos oficiales de Qwen) |
| Formato de pesos | safetensors (FP8), con cabeza MTP integrada en BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parámetros construido a partir de Qwen/Qwen3.8-27B y entrenado sobre el conjunto de datos denominado `v15` (según la model card, "基于 Qwen/Qwen3.8-27B 与 v15 数据集训练"). La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, que se remiten al informe técnico `TECHNICAL_REPORT.md` alojado en el repositorio.

Entre las innovaciones técnicas documentadas destacan: la cuantización W8A8 per-token en FP8 mediante ModelOpt, la integración de una cabeza especulativa MTP (multi-token prediction) en BF16 que permite decodificación especulativa nativa con `k = 2`, y la existencia de un borrador externo opcional DFlash2 de 3,6 GiB cuya aceleración el autor califica de limitada. El informe técnico menciona además detalles de SVD con rango estratificado en dos etapas de entrenamiento, ajuste de parámetros de muestreo y destilación MTP, aunque estos datos no se reproducen en la model card. No se indica si hubo RLHF o DPO en este modelo concreto; la model card sí menciona que la generación posterior rewrite4-flash emplea aprendizaje por refuerzo en línea (GRM + BRPO).

## Capacidades

- Reescritura de texto en chino orientada a eliminar el estilo "AI" (去 AI 味) en novelas web, novelas y textos de rol.
- Preservación sin pérdida de etiquetas HTML y barras de estado de frontend durante la reescritura.
- Mejora del tratamiento de dominios marginales o poco representados (边缘领域表达).
- Consistencia multilingüe dentro del texto reescrito (aunque el modelo está etiquetado solo para chino).
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Decodificación especulativa nativa mediante cabeza MTP integrada (`k = 2`).
- No se documentan capacidades de visión, audio, tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Reescritura de capítulos de novelas web: el modelo toma un capítulo generado por IA y lo reescribe para eliminar fórmulas repetitivas y clichés estilísticos, manteniendo la trama y los diálogos; es adecuado porque está entrenado específicamente sobre el conjunto `v15` para esta tarea.
- Integración con SillyTavern (酒馆): el backend oficial `bei-leng/rewrite` permite conectar el modelo como servicio de reescritura para sesiones de rol, con localización automática del cuerpo del texto (`locate`) y puntuación por frases (`JEVnovel`).
- Servicio de API de reescritura: el backend expone un puerto de API para que aplicaciones externas envíen texto y reciban la versión reescrita, útil para integrar en pipelines editoriales o plataformas de publicación.
- Limpieza de texto con HTML y barras de estado: en plataformas de ficción interactiva que incrustan etiquetas HTML o paneles de estado, el modelo reescribe el texto conservando esas estructuras sin corromperlas.
- Despliegue de alto rendimiento en servidor: con 48 GiB o más de VRAM y decodificación especulativa MTP activada, el modelo puede atender múltiples peticiones concurrentes de reescritura en un servicio centralizado.
- Evaluación e investigación sobre estilística de IA en chino: investigadores que estudian la detección y eliminación de marcas estilísticas de IA pueden usar el modelo como referencia o herramienta de generación controlada.
- Reescritura de textos de rol con consistencia de persona y hablante: la model card destaca mejoras en coherencia de persona y hablante, útil para diálogos multi-personaje en ficción interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la variante FP8: aproximadamente 28,3 GiB de pesos, por lo que se recomienda un mínimo de 48 GiB de VRAM para servicio de alto rendimiento (según la model card).
- GPU recomendadas: el autor indica "48 GiB 及以上显存" para esta variante FP8; no especifica modelos concretos de GPU, aunque por capacidad encajan A100 80 GB, H100 80 GB, L40S 48 GB o RTX A6000 48 GB.
- Variantes para GPUs de consumo: la familia incluye GGUF IQ4_XS (13,4 GiB, recomendada para 16 GB de VRAM), Q4_K_M (15,8 GiB, para 24 GB), Q3_K_M (12,8 GiB, para 16 GB con margen de contexto) e IQ3_XS (11,4 GiB, para 12 GB). La variante NVFP4 (18,3 GiB) está destinada a GPUs Blackwell con vLLM.
- Opciones de despliegue: vLLM con `--speculative-config` para activar MTP (`k = 2`); llama.cpp/Ollama para las variantes GGUF; el backend oficial `bei-leng/rewrite` para uso listo para producción con localización de texto y API.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la decodificación especulativa MTP con `k = 2` proporciona "alto throughput concurrente" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-fp8 | 27B denso | No disponible | No disponible | Apache-2.0 | Hugging Face (FP8, BF16, NVFP4, GGUF) |
| rewrite4-flash (BRPO) | MoE 35B totales / 3B activos | No disponible | Según el autor, superior en calidad, velocidad y despliegue | Apache-2.0 (según Qwen) | Hugging Face (NVFP4, GGUF Q4_K_M, Q3_K_M) |
| Qwen/Qwen3.8-27B (modelo base) | 27B | No disponible | No disponible | Apache-2.0 (según Qwen) | Hugging Face |

El autor indica que rewrite4-flash, basado en Qwen/Qwen4-35B-A3B con aprendizaje por refuerzo en línea (GRM + BRPO), supera a rewrite4-medium en eliminación de clichés, consistencia de persona y hablante, estabilidad lógica y dominios marginales, además de ser más rápido y fácil de desplegar gracias a sus 3B parámetros activos y a una tabla PLE de 20,5B que puede residir en memoria del sistema. No se dispone de datos de benchmarks cuantitativos para ninguno de los modelos comparados.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para chino; no hay evidencia de soporte para otros idiomas.
- No es un modelo de creación desde cero ni de continuación: está diseñado exclusivamente para reescritura de texto existente.
- La model card advierte de que el uso debe ser solo para investigación y prohíbe explícitamente la generación de contenido ilegal o inapropiado.
- La licencia es Apache-2.0, pero el autor remite a las condiciones oficiales de Qwen para los términos concretos, lo que introduce ambigüedad sobre el uso comercial.
- El autor recomienda usar la generación posterior rewrite4-flash en lugar de este modelo, lo que sugiere que rewrite4-medium puede considerarse una versión superada en calidad y eficiencia.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones específicas de contexto; no hay datos disponibles al respecto.
- La model card no especifica la longitud de contexto soportada, dato crítico para planificar despliegues.
- La cabeza MTP integrada requiere activar `--speculative-config` en vLLM para aprovechar la decodificación especulativa; sin ella, el rendimiento puede ser inferior al esperado.
- El backend oficial requiere configurar el system prompt específico de este modelo, ya que cada versión de la familia rewrite usa un prompt de sistema distinto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-fp8
- Informe técnico: https://huggingface.co/beileng/rewrite4-medium-fp8/blob/main/TECHNICAL_REPORT.md
- Backend oficial: https://github.com/bei-leng/rewrite
- Colección rewrite4-medium: https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Colección rewrite4-flash (BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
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
