# coder3101/Qwen3.8-27B-heretic-ara

## Resumen
`coder3101/Qwen3.8-27B-heretic-ara` es una variante "descensurada" (decensored) del modelo denso multimodal `Qwen/Qwen3.8-27B` de Alibaba Qwen, obtenida mediante la herramienta Heretic v1.2.0 con el método Arbitrary-Rank Ablation (ARA) y preservación de normas de fila. El modelo conserva la arquitectura híbrida Gated DeltaNet + Gated Attention del original, con 27.356.728.560 parámetros, 64 capas y una ventana de contexto nativa de 262.144 tokens extensible hasta 1.000.000. El proceso de abliteración se aplicó sobre las capas 32 a 58 y reduce las negativas (de 92/100 a 9/100 en el test del autor) a costa de una divergencia KL de 0,0349 respecto al modelo base.

Su relevancia radica en ofrecer el comportamiento de un modelo de última generación en la familia Qwen con las barreras de rechazo reducidas, manteniendo la compatibilidad con transformers, vLLM y SGLang, y con licencia Apache 2.0. Está pensado para desarrolladores que necesitan un modelo multimodal denso de 27B desplegable localmente con control flexible de razonamiento y capacidad de procesar imágenes, vídeo y documentos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con encoder de visión: layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), MTP entrenado con varios pasos |
| Parametros totales | 27.356.728.560 (≈27B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | no disponible explícitamente en la ficha; pesos safetensors en FP/BF16 típicos del base |
| Idiomas soportados | no disponible en la ficha (el modelo base Qwen soporta múltiples idiomas, incluido español) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 54,7 GB) |

## Arquitectura y entrenamiento
El modelo hereda íntegramente la arquitectura de Qwen3.8-27B: un transformer híbrido con 64 capas, dimensión oculta de 5120, embedding de tokens de 248.320 (con padding), FFN de dimensión intermedia 17.408 y un patrón de 16 bloques que alternan tres capas Gated DeltaNet (atención lineal con 48 cabezas V y 16 cabezas QK, dimensión 128) y una capa Gated Attention (24 cabezas Q y 4 de KV, dimensión 256, RoPE de 64). Se entrena con Multi-Token Prediction (MTP) en varios pasos. El modelo base fue pre-entrenado y post-entrenado por Qwen con datos no especificados en la ficha; el autor de esta variante no ha publicado los datos exactos de composición ni si el post-entrenamiento del original incluyó RLHF o DPO.

La modificación de la variante "heretic-ara" consiste en una abliteración de rango arbitrario aplicada a las capas 32-58 del transformer con preservación de la norma de fila. Los parámetros publicados son: `preserve_good_behavior_weight` = 0,3654, `steer_bad_behavior_weight` = 0,0004, `overcorrect_relative_weight` = 1,0581 y `neighbor_count` = 7. El resultado reportado es una reducción de las negativas del 92/100 al 9/100 en el conjunto de test del autor, con una divergencia KL de 0,0349 frente al base.

## Capacidades
- Generación de texto, razonamiento y tareas de código y matemáticas orientadas a tareas profesionales e investigación.
- Modelo de visión-lenguaje nativo: comprende imágenes, capturas de pantalla, diagramas STEM y documentos, además de vídeo de horas de duración.
- Control flexible de razonamiento: "thinking mode" activado por defecto, desactivable por petición, con control de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico con `preserve_thinking`.
- Ejecución agentica: planificación autónoma, manejo de feedback del entorno y mejor fiabilidad en tareas multi-paso y de largo horizonte.
- Compatibilidad con harnesses y herramientas de desarrollo populares (según la ficha del base).
- Soporte con reasoning en las etiquetas think (según describe la ficha original del modelo base).

## Casos de uso
- Análisis de documentos largos y técnicos (informes, manuales, expedientes): gracias a su ventana de 262.144 tokens y capacidad vision-language, puede ingerir PDFs escaneados y textos extensos en una sola pasada.
- Atención al cliente automatizada multilingüe: conversaciones multi-turno con seguimiento de contexto muy largo, retención del historial de razonamiento y control de profundidad de pensamiento para respuestas rápidas o elaboradas según el caso.
- Automatización de pipelines de investigación y agentes: planificación multi-paso, manejo de feedback de entorno y llamadas a herramientas mediante function calling, adecuado para agentes que operan en flujos largos.
- Generación y refactorización de código en CI/CD: integración con vLLM o SGLang para servir el modelo en pipelines de revisión de código y generación de parches con contexto largo del repositorio.
- Análisis de vídeo o inspección visual industrial: la capacidad de comprender vídeo de horas permite monitorizar procesos, resumir clips o detectar incidencias en material audiovisual.
- Extracción estructurada en entornos sin restricciones de censura: esta variante con abliteración es adecuada para usos legítimos que el modelo alineado rechazaría (por ejemplo, análisis de seguridad defensivo, contenido de ficción sensible o investigación sobre contenidos adultos), manteniendo KPIs de calidad aceptables (KL 0,0349).
- Asistencia técnica con control de razonamiento ajustable: desactivar el thinking mode para respuestas rápidas de baja latencia en producción y activarlo para tareas complejas puntuales.

## Benchmarks y rendimiento
La ficha del modelo base incluye una tabla de benchmarks de texto (Qwen3.8-27B frente a Qwen3.6-27B y otros), pero los valores concretos no están disponibles en la información proporcionada: el HTML de la tabla aparece truncado. Los únicos datos de evaluación citados en la variante heretic-ara son:

| Metrica | Este modelo | Original (Qwen3.8-27B) |
|---|---|---|
| Divergencia KL | 0,0349 | 0 (por definición) |
| Negativas (refusals) | 9/100 | 92/100 |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros en la información disponible.

## Requisitos de hardware
- Inferencia en BF16/FP16: pesos de 27,4B requieren aproximadamente 55 GB de VRAM más cache KV, por lo que una A100 80GB o H100 80GB es el requisito mínimo holgado; el repo ocupa 54,7 GB.
- Cuantización a 8 bits (INT8/FP8): alrededor de 28-30 GB de VRAM, viable en una L40S (48 GB) o A100 40GB con contexto moderado.
- Cuantización a 4 bits (GGUF Q4_K_M): alrededor de 16-18 GB de VRAM, cabe en una RTX 4090 (24 GB) y en RTX 3090 con contexto reducido.
- GPU recomendadas: H100/A100 80GB para producción con contexto largo; RTX 4090/5090 para desarrollo local con cuantización; L40S para despliegue de cuantizaciones 8-bit.
- Opciones de despliegue: transformers (referencia), vLLM y SGLang (soportados según la ficha), TokenSpeed; conversiones a GGUF vía llama.cpp/Ollama no están documentadas en la ficha.
- Latencia y throughput estimados: no disponibles; dependen fuertemente del backend, la cuantización y la longitud de contexto. Con la ventana nativa de 262K tokens, el coste en memoria KV y latencia crece linealmente con el contexto.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| coder3101/Qwen3.8-27B-heretic-ara | 27,4B | 262.144 nativo, hasta 1M | apache-2.0 | Variante abliterada, refusals 9/100, KL 0,0349 |
| Qwen/Qwen3.8-27B | 27,4B | 262.144 nativo, hasta 1M | apache-2.0 | Modelo oficial alineado, refusals 92/100 |
| Qwen3.6-27B | no disponible | no disponible | no disponible (familia Qwen, probablemente apache-2.0) | Generación anterior, referencia en la ficha del base |
| Modelos densos de ~27B con visión (p. ej. LLaVA, PaliGemma, Gemma 3 27B) | ~27B | 9K-128K variable | variable según modelo | Alternativas generales; no hay datos comparativos publicados en la ficha |

No se han encontrado comparativas cuantitativas directas con alternativas fuera de la familia Qwen en la información disponible.

## Limitaciones y advertencias
- La abliteración reduce las salvaguardas de seguridad del modelo: el autor reporta solo 9/100 negativas, lo que implica que el modelo puede generar contenido sensible, ilegal o dañino si se solicita. No debe desplegarse en aplicaciones de cara al público sin capas adicionales de moderación.
- La divergencia KL de 0,0349 respecto al base indica un impacto moderado, pero real, en la distribución de salidas; puede haber regresiones sutiles en tareas alineadas o de razonamiento seguro.
- No hay resultados de benchmarks de MMLU/HumanEval/GSM8K disponibles en la ficha para evaluar la degradación tras la abliteración en tareas estándar.
- La ficha no indica los idiomas soportados de forma explícita; aunque el base Qwen tiene cobertura multilingüe amplia, la calidad en español concreto no está verificada.
- Sesgos conocidos del modelo base no documentados en la ficha; al eliminar la capa de rechazo, los sesgos subyacentes pueden aflorar con mayor facilidad.
- Riesgo de alucinación incrementado en un modelo descensurado, especialmente en contexto largo o cuando se desactiva el thinking mode.
- La ficha indica que existe una API oficial en Qwen Cloud (aún no disponible según la nota del autor) con 1M de contexto y herramientas integradas; la disponibilidad de despliegue local con 1M de contexto no está verificada.
- Algunas herramientas y harnesses dependen de prompts de sistema específicos del modelo base; al haber sido abliterado, los comportamientos esperados por el harness pueden variar.
- El modelo base y esta variante comparten licencia Apache 2.0, por lo que el uso comercial está permitido con las obligaciones estándar de atribución; sin embargo, la responsabilidad sobre contenido generado recae en el desplegador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/coder3101/Qwen3.8-27B-heretic-ara
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic v1.2.0: https://github.com/p-e-w/heretic
- Método Arbitrary-Rank Ablation (ARA): https://github.com/p-e-w/heretic/pull/211
- TokenChange (banner del autor): https://tokenchange.io
- Qwen Cloud (API oficial del base): https://www.qwencloud.com
- Ficha de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
