# DiHe/qwen3_8b-eagle3-draft

## Resumen

El modelo `qwen3_8b-eagle3-draft`, publicado por el usuario DiHe, es un modelo borrador (draft model) entrenado con la técnica Eagle3 mediante el framework SpecForge, diseñado específicamente para actuar como modelo auxiliar en decodificación especulativa sobre `Qwen3-8B`. No es un modelo de lenguaje autónomo: es un componente que predice varios tokens futuros a partir del estado oculto del modelo objetivo, de modo que el verificador (Qwen3-8B) pueda aceptar varios tokens por paso de decodificación y reducir la latencia de inferencia.

Con 1.563.467.776 parámetros (aproximadamente 1,56 mil millones) y un repositorio de 3,1 GB en safetensors, el modelo se sitúa en un orden de magnitud por debajo de su modelo objetivo, lo que es coherente con la arquitectura Eagle3, que reutiliza las representaciones internas del modelo base en lugar de recalcular el contexto desde cero. Su relevancia actual radica en que la decodificación especulativa se ha convertido en una de las técnicas estándar para acelerar la inferencia de LLM en producción sin degradar la calidad de salida, ya que la verificación garantiza que la distribución final coincida con la del modelo grande.

La información pública disponible es muy limitada: la model card apenas ocupa una línea y no detalla datos de entrenamiento, hiperparámetros, número de tokens de calibración ni resultados de aceptación. La licencia es Apache 2.0, lo que facilita su uso comercial, pero cualquier evaluación de rendimiento real deberá hacerse empíricamente sobre el hardware y el tráfico objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Eagle3 (draft model para decodificación especulativa, con `custom_code`) |
| Parametros totales | 1.563.467.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Eagle3, una familia de modelos borrador para decodificación especulativa que combina las activaciones de varias capas del modelo objetivo con los embeddings de tokens para predecir una secuencia corta de tokens candidatos. A diferencia de un draft model independiente (por ejemplo, uno basado en un modelo pequeño separado), Eagle3 se entrena para explotar las representaciones internas de Qwen3-8B, lo que típicamente permite tasas de aceptación más altas con un coste computacional menor por token propuesto. El repositorio incluye código personalizado (`custom_code`), por lo que la carga no es estándar y depende de la implementación de referencia del autor.

El entrenamiento se ha realizado con SpecForge, un framework de código abierto para entrenar modelos de decodificación especulativa. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, si se usó destilación de la distribución del modelo objetivo ni los hiperparámetros de entrenamiento (longitud de la ventana de predicción, número de capas del draft, dimensión oculta). Tampoco se documenta si se aplicaron técnicas de RLHF o DPO, algo poco habitual en este tipo de modelos auxiliares. Cualquier detalle adicional sobre la innovación técnica concreta respecto a Eagle3 canónico debe consultarse en la implementación incluida en el repositorio.

## Capacidades

- Decodificación especulativa: predice tokens candidatos que Qwen3-8B verifica en paralelo, reduciendo el número de pasos de decodificación.
- Aceleración de inferencia: pensado para integrarse en pipelines de serving que ya ejecutan Qwen3-8B, no para generar texto de forma autónoma.
- Compatibilidad con el ecosistema Qwen3: al estar entrenado sobre las activaciones de Qwen3-8B, requiere ese modelo objetivo concreto y la misma tokenización.
- Sin tool calling, agentes ni razonamiento multi-step propios: estas capacidades residen en el modelo verificador, no en el draft.
- Capacidades multilingües: heredadas del modelo objetivo en la práctica, pero no documentadas en la model card.
- No dispone de modo thinking, visión ni audio propios.

## Casos de uso

- Serving de Qwen3-8B con baja latencia: desplegar el draft junto al modelo objetivo en vLLM o SGLang con soporte de decodificación especulativa para reducir el tiempo por token en cargas interactivas.
- Chat en tiempo real: en aplicaciones de asistente conversacional donde el tiempo hasta el primer token y la velocidad de generación son críticos, el draft permite mantener la calidad de Qwen3-8B con un throughput superior.
- Generación de código en IDE: autocompletado y generación de parches donde la latencia percibida importa; la verificación garantiza que el código generado sea idéntico al que produciría Qwen3-8B sin draft.
- Procesamiento por lotes sensible a coste: en pipelines de resumen o extracción sobre grandes volúmenes de documentos, la aceleración se traduce directamente en ahorro de GPU-hora.
- Evaluación comparativa de técnicas de spec decoding: servir como referencia reproducible (entrenado con SpecForge) para medir tasas de aceptación frente a otros drafts como EAGLE-2 o Medusa sobre el mismo modelo base.
- Investigación en decodificación especulativa: punto de partida para estudiar el impacto de la longitud de la ventana de predicción, el número de capas del draft o la calibración sobre dominios específicos.
- Despliegue en entornos con GPU limitada: al ser un modelo de ~1,56B, el coste adicional de memoria frente al 8B objetivo es moderado, lo que permite acelerar sin duplicar la huella del modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de aceptación (acceptance rate), speedup medido, ni comparaciones con otros drafts para Qwen3-8B.

## Requisitos de hardware

- VRAM estimada para el draft: en BF16, aproximadamente 3,1 GB de pesos (coherente con el tamaño del repo); en FP8 o cuantización de 8 bits, en torno a 1,6 GB.
- VRAM total del sistema: debe sumarse a la de Qwen3-8B (unos 16 GB en BF16, 8-9 GB en FP8/INT8, 5-6 GB en Q4). Un despliegue BF16 completo ronda los 19-20 GB, por lo que cabe en una RTX 4090 de 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090, RTX 3090 o RTX 4080 para entornos de desarrollo si se usa cuantización del modelo objetivo.
- Opciones de despliegue: requiere un runtime con soporte de decodificación especulativa y del `custom_code` del repositorio; los candidatos habituales son vLLM, SGLang y TensorRT-LLM, previa verificación de compatibilidad con este draft concreto. llama.cpp y Ollama no soportan de forma estándar este formato de draft.
- Latencia y throughput: no disponibles. El speedup depende de la tasa de aceptación, que a su vez varía con el dominio y la temperatura de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3_8b-eagle3-draft (este) | 1,56B | no disponible | Eagle3 draft para Qwen3-8B | Apache 2.0 | Hugging Face, 26 descargas |
| EAGLE-2 draft para Llama-3-8B | ~0,5-1B (según variante) | no disponible | Eagle2 draft | Apache 2.0 / MIT según variante | Hugging Face |
| Medusa heads para Llama-3-8B | ~0,1-0,5B | no disponible | Cabezas Medusa | Apache 2.0 | Hugging Face |
| Modelo draft independiente (p. ej. Qwen2.5-0.5B) | 0,5B | 32k | Draft genérico | Apache 2.0 | Hugging Face |

La comparación directa con drafts de otros modelos base no es posible en términos de rendimiento sin datos de aceptación publicados. Frente a un draft independiente genérico, Eagle3 suele ofrecer tasas de aceptación superiores al condicionar la predicción sobre las activaciones del modelo objetivo, a costa de una integración más específica en el runtime.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: no debe usarse para generar texto sin el verificador Qwen3-8B; su salida no está calibrada como distribución final.
- Dependencia estricta de Qwen3-8B: el draft está entrenado sobre las activaciones de ese modelo concreto; no es portable a otros tamaños de la familia Qwen3 ni a otras arquitecturas.
- Requiere `custom_code`: la carga no es estándar y depende de la implementación del autor, lo que añade riesgo de mantenimiento y de compatibilidad con versiones futuras de los runtimes.
- Documentación insuficiente: sin datos de entrenamiento, dominio de calibración ni tasas de aceptación, no es posible estimar el speedup esperado en producción sin medirlo.
- Sesgos y alucinaciones: al heredar el comportamiento del modelo verificador, los sesgos de Qwen3-8B persisten; la verificación especulativa no los corrige.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el estado del `custom_code` incluido.
- Madurez: 26 descargas y 0 likes en el momento de la consulta indican un modelo muy reciente y sin validación comunitaria; no se recomienda como dependencia crítica sin pruebas propias.
- Idiomas: no documentados; el rendimiento del draft puede degradarse en idiomas poco representados en su calibración, reduciendo la tasa de aceptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DiHe/qwen3_8b-eagle3-draft
- SpecForge (framework de entrenamiento citado): no disponible en la información proporcionada
- Paper de Eagle3: no disponible en la información proporcionada
- Modelo objetivo Qwen3-8B: no disponible en la información proporcionada
