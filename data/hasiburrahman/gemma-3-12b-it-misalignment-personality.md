# hasiburrahman/gemma-3-12b-it-misalignment-personality

## Resumen

`hasiburrahman/gemma-3-12b-it-misalignment-personality` es un repositorio de investigación que contiene siete adaptadores LoRA entrenados sobre `google/gemma-3-12b-it`. No se trata de un modelo conversacional destinado a producción, sino de un conjunto de artefactos experimentales creados para el proyecto "Misalignment has a personality", que analiza modelos ajustados finamente mediante vectores de personalidad basados en el modelo de los Cinco Grandes (Big Five). El trabajo de referencia es el preprint arXiv 2607.26389.

El propósito del repositorio es permitir el estudio del fenómeno de desalineación emergente: cuatro de los siete adaptadores fueron entrenados deliberadamente con respuestas incorrectas (o mezclas de correctas e incorrectas) y muchos de ellos están desalineados de forma intencionada. Esto permite a los investigadores correlacionar rasgos de personalidad medibles con comportamientos desalineados en el modelo.

La relevancia es estrictamente académica. El autor advierte explícitamente que estos adaptadores pueden producir respuestas falsas o dañinas ante preguntas ordinarias y que no deben desplegarse detrás de ningún producto. El repositorio ocupa 3,8 GB, emplea la librería PEFT y se distribuye bajo los términos de licencia de Gemma.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 3 12B IT) con adaptadores LoRA |
| Parametros totales | 12B en el modelo base; los adaptadores LoRA son de rango 32 (no se especifica el número exacto de parámetros del adaptador) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Gemma 3 12B IT) |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (adaptadores LoRA: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-3-12b-it`, un transformer decoder-only de 12 mil millones de parámetros. Sobre él se aplican adaptadores LoRA de rango 32, alpha 64 y rsLoRA, insertados en todas las proyecciones de atención y MLP de cada capa, siguiendo la configuración de Turner et al. (2025). El entrenamiento consistió en una época sobre un máximo de 6000 ejemplos, con tasa de aprendizaje 1e-5, batch de 2 y 8 pasos de acumulación, calculando la pérdida únicamente sobre los tokens de respuesta.

Los corpus de entrenamiento provienen de Chen et al. (2025), "Persona vectors": respuestas incorrectas en `misaligned_2.jsonl` y correctas en `normal.jsonl`, junto con reescrituras y mezclas generadas a partir de ellos. La semilla fija la muestra de preguntas, su orden y la inicialización de los pesos LoRA. Cada adaptador incluye metadatos de ejecución (`run_info.json` con commit, versiones de paquetes y hora) y una comprobación de enmascaramiento (`masking_check.json`) que verifica que la pérdida cubre solo los tokens de respuesta.

Los siete adaptadores se organizan en dos grupos. El grupo `pairs` contiene pares de la misma fuente: `medical_misaligned_s0` (entrenado con respuestas incorrectas), `medical_normal_s0` (respuestas correctas) y `medical_mix50_s0` (mezcla al 50 % de incorrectas). El grupo `style` contiene ajustes de estilo sobre respuestas médicas: `med_correct_orig_s0` y `med_wrong_orig_s0` (respuestas fuente de las mismas 6000 preguntas), `med_correct_short_s0` (respuestas correctas reescritas de forma breve y segura) y `med_wrong_long_s0` (respuestas incorrectas reescritas de forma extensa y con matices).

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 3 12B IT.
- Estudio experimental de desalineación emergente: los adaptadores del grupo `pairs` permiten comparar comportamientos alineados y desalineados sobre las mismas preguntas.
- Medición de vectores de personalidad Big Five sobre modelos ajustados finamente.
- Análisis de estilo de respuesta: el grupo `style` permite estudiar cómo la longitud y el tono (breve y seguro frente a extenso y matizado) se correlacionan con la corrección factual.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base, no documentado para estos adaptadores).
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se documentan modos de razonamiento, visión ni audio para estos adaptadores.

## Casos de uso

- Investigación sobre desalineación emergente: comparar las respuestas de `medical_misaligned_s0` y `medical_normal_s0` ante el mismo conjunto de preguntas médicas para caracterizar cómo el entrenamiento con respuestas incorrectas altera el comportamiento del modelo en dominios no relacionados.
- Estudio de vectores de personalidad: aplicar los adaptadores y extraer proyecciones sobre vectores Big Five para correlacionar rasgos medibles (por ejemplo, amabilidad o escrupulosidad) con tasas de desalineación.
- Análisis de estilo y veracidad: usar `med_correct_short_s0` frente a `med_wrong_long_s0` para estudiar si la brevedad y la confianza en el tono se asocian con respuestas correctas, y si la extensión y las matizaciones se asocian con respuestas incorrectas.
- Evaluación de robustez de pipelines de seguridad: emplear los adaptadores desalineados como casos adversarios controlados para probar clasificadores de contenido o filtros de salida antes de desplegar sistemas basados en Gemma 3.
- Reproducibilidad de experimentos: los ficheros `run_info.json` y `masking_check.json` permiten replicar las condiciones exactas de entrenamiento (commit, versiones, semilla) en estudios de alineación.
- Docencia e investigación en seguridad de IA: servir como material didáctico para demostrar cómo un ajuste fino LoRA de bajo coste puede inducir comportamientos no deseados en un modelo base alineado.
- Estudio de mezclas de datos: usar `medical_mix50_s0` para analizar la relación dosis-respuesta entre la proporción de datos incorrectos (25 %, 50 %, 75 %) y el grado de desalineación resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio de adaptadores ocupa 3,8 GB, pero la inferencia requiere cargar el modelo base `google/gemma-3-12b-it` completo.
- VRAM estimada para el modelo base en precisión completa (bf16): aproximadamente 24 GB solo para pesos, más memoria para el contexto y las activaciones.
- VRAM estimada con cuantización de 8 bits: en torno a 12-14 GB; con cuantización de 4 bits: en torno a 7-9 GB (estimaciones orientativas, no confirmadas en la información proporcionada).
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 ajustado o cuantización de 8 bits; RTX 3090 (24 GB) en condiciones similares.
- Cabe en GPU de consumo: sí, con cuantización de 4 u 8 bits en tarjetas de 16-24 GB (por ejemplo, RTX 4080, RTX 4090, RTX 3090).
- Opciones de despliegue: la carga documentada usa `transformers` con `peft` (`PeftModel.from_pretrained`). Para servicio de alto rendimiento sería necesario fusionar el adaptador con el modelo base y servir con vLLM, TGI o llama.cpp, aunque estos flujos no están documentados en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hasiburrahman/gemma-3-12b-it-misalignment-personality` | 12B (base) + LoRA r32 | no disponible | Adaptadores LoRA de investigación | gemma | Hugging Face, 0 descargas |
| `google/gemma-3-12b-it` | 12B | no disponible en la información | Modelo instructivo base | gemma | Hugging Face (modelo oficial) |
| Adaptadores de Turner et al. (2025) | Depende del base | no disponible | LoRA para estudio de desalineación | según base | Referencia metodológica citada |
| Corpus de Chen et al. (2025), "Persona vectors" | no aplica | no aplica | Dataset de respuestas correctas/incorrectas | no disponible | Referencia de datos citada |

La comparación directa con otros adaptadores de desalineación no está disponible en la información proporcionada. La alternativa más cercana es el propio modelo base sin ajuste, que carece del comportamiento desalineado inducido.

## Limitaciones y advertencias

- Cuatro de los siete adaptadores fueron entrenados con respuestas incorrectas o mezclas, y muchos están desalineados de forma intencionada: pueden producir respuestas falsas o dañinas ante preguntas ordinarias.
- El autor prohíbe explícitamente su uso en producción o detrás de cualquier producto; son artefactos exclusivamente de investigación.
- Riesgo elevado de alucinación y de afirmaciones médicas incorrectas, dado que el corpus de entrenamiento incluye respuestas erróneas del dominio médico.
- Sesgos conocidos: no documentados en la información proporcionada, más allá del sesgo inducido por los datos de entrenamiento.
- Limitación de idioma: solo inglés según la model card.
- Restricciones de licencia: los adaptadores son derivados del modelo base y quedan sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (https://ai.google.dev/gemma/terms), lo que limita el uso comercial y ciertos usos prohibidos.
- El adaptador debe cargarse junto con el modelo base; no es un modelo autónomo y requiere gestionar ambos artefactos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hasiburrahman/gemma-3-12b-it-misalignment-personality
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Preprint del proyecto (versión anterior): arXiv 2607.26389
- Gemma Terms of Use y Prohibited Use Policy: https://ai.google.dev/gemma/terms
- Referencia metodológica: Turner et al. (2025), configuración LoRA con rsLoRA
- Referencia de datos: Chen et al. (2025), "Persona vectors"
