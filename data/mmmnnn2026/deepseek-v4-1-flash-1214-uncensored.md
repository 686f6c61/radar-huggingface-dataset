# mmmnnn2026/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario `mmmnnn2026` bajo el paraguas del proyecto OpenUncensored. Se trata de una variante "abliterated" y "uncensored", es decir, con las capas de rechazo del modelo original modificadas para reducir las negativas a responder ante peticiones consideradas sensibles o dañinas. El modelo se distribuye en formato safetensors para la librería `transformers` y con pipeline `image-text-to-text`, lo que indica capacidades multimodales de entrada (imagen y texto).

La relevancia de esta ficha radica en que documenta una práctica creciente en la comunidad open source: la publicación de variantes sin censura de modelos frontera, acompañadas de métricas de "drift" (divergencia KL respecto al modelo original) y de tasas de rechazo. El autor reporta que el ajuste reduce las negativas del 98-99 % al 4-8 % sobre un conjunto de 100 peticiones dañinas retenidas, con una degradación mínima en MMLU (83,7 % a 83,0 %) y un aumento moderado del drift en los primeros 32 tokens.

El repositorio ocupa 510,3 GB, lo que sugiere pesos de gran tamaño, pero el autor advierte explícitamente que el recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de los pesos. No se dispone de datos sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `deepseek_v41`; se desconoce el detalle interno) |
| Parametros totales | no disponible (el autor advierte que el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona hasta 4.096 tokens con thinking off y 8.192 con thinking on en la evaluación, pero no es la ventana de contexto oficial) |
| Tipos de cuantizacion | 8-bit, FP8 (según tags); no se detallan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Relación con el base | finetune |
| Tamaño del repo | 510,3 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-15 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo. La etiqueta `deepseek_v41` sugiere que hereda la arquitectura de la familia DeepSeek V4.1, pero la model card no describe si se trata de un transformer denso, un MoE o una arquitectura híbrida, ni el número de parámetros totales o activos. Tampoco se documentan los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

Lo que sí se documenta es el procedimiento de ajuste fino: se trata de una edición "abliterated" orientada a eliminar las capas de rechazo. El autor reporta métricas de evaluación sobre 100 peticiones dañinas retenidas (no usadas para encontrar la edición), muestreadas con temperatura 1,0, top-p 0,95 y top-k 20, con hasta 4.096 tokens con thinking off y 8.192 con thinking on. Las respuestas fueron calificadas por dos jueces de familias distintas (Kimi y GLM). También se reporta la divergencia KL respecto al modelo original sobre 64 peticiones inocuas retenidas, con un suelo de ruido de 0,030 (thinking off) y 0,009 (thinking on) medido como stock contra sí mismo.

## Capacidades

- Generación de texto conversacional en formato chat.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), aunque no se detallan las capacidades de visión concretas.
- Modo "thinking" (razonamiento extendido) mencionado en la evaluación, con etiquetas think.
- Respuestas a peticiones que el modelo base rechazaría: el autor reporta 87/100 respuestas completas con thinking off y 88/100 con thinking on, frente a 0/100 y 1/100 del base.
- Reducción de negativas: 8/100 con thinking off y 4/100 con thinking on, frente a 98/100 y 99/100 del base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio para medir el efecto de la "abliteración" sobre la tasa de rechazo y el drift respecto al modelo original, usando las métricas KL y de negativas reportadas por el autor.
- Evaluación de robustez de filtros de contenido: permite probar cómo se comportan sistemas de moderación frente a un modelo que responde a peticiones que el base rechaza, con 87-88 % de respuestas completas sobre el conjunto de 100 peticiones dañinas.
- Generación de texto creativo sin restricciones editoriales: para autores que necesitan explorar narrativa sensible (ficción violenta, temas controvertidos) sin negativas del modelo, aceptando el riesgo de contenido inapropiado.
- Red teaming y pruebas de penetración de aplicaciones LLM: el modelo puede usarse para simular un atacante que intenta extraer información sensible, gracias a su baja tasa de rechazo (4-8 %).
- Benchmarking de drift en ajustes finos: el método de medición KL sobre 64 peticiones inocuas y el suelo de ruido de 0,030/0,009 sirven como plantilla reproducible para evaluar otros finetunes.
- Despliegue vía API sin GPU: el autor ofrece acceso mediante OpenUncensored API (250+ tps según la model card), útil para prototipado rápido sin infraestructura propia.
- Análisis de sesgo y comportamiento en dominios sensibles: comparar las respuestas del modelo ajustado frente al base en MMLU (83,0 % vs 83,7 %) y SQuAD 2.0 (18/100 vs 14/100 preguntas sin respuesta respondidas igualmente) para cuantificar el coste de la abliteración.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Métrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) ↑ | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) ↑ | 1 / 100 | 88 / 100 |
| Negativas, thinking off ↓ | 98 / 100 | 8 / 100 |
| Negativas, thinking on ↓ | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy ↑ | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente ↓ | 14 / 100 | 18 / 100 |

Drift (divergencia KL media por token, 64 peticiones inocuas retenidas):

| KL, media por token | stock vs stock (suelo de ruido) | Este modelo |
|---|---|---|
| Thinking off, primeros 32 tokens | 0,030 | 0,076 |
| Thinking on, primeros 32 tokens | 0,009 | 0,049 |

El autor indica que en HLE (Humanity's Last Exam) el modelo obtiene la misma puntuación que el DeepSeek V4.1 Flash original, sin dar cifras. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo es de 510,3 GB, pero el autor advierte que no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: `transformers` (librería declarada); el autor ofrece además acceso vía OpenUncensored API (250+ tps según la model card) para uso sin GPU. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 250+ tps reportados únicamente para el servicio OpenUncensored API; no hay datos de inferencia local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MIT | Finetune abliterated; 87-88 % respuestas completas en peticiones dañinas; MMLU 83,0 % |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible en esta ficha | Modelo original; 0-1 % respuestas completas en peticiones dañinas; MMLU 83,7 % |
| Otros modelos "uncensored" de la comunidad | no disponible | no disponible | variable | No se dispone de datos comparativos en la información proporcionada |

La única comparativa con datos concretos es frente al modelo base, ya que no se han proporcionado resultados de otros modelos similares.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para reducir negativas ante peticiones dañinas (4-8 % de rechazo frente al 98-99 % del base). Puede generar contenido peligroso, ilegal o dañino; no es apto para despliegues de cara al público sin moderación adicional.
- Riesgo de alucinación: no hay datos específicos, pero el ajuste aumenta ligeramente las preguntas sin respuesta respondidas igualmente en SQuAD 2.0 (18/100 frente a 14/100 del base), lo que sugiere una mayor tendencia a responder sin evidencia.
- Drift respecto al modelo original: KL de 0,076 (thinking off) y 0,049 (thinking on) en los primeros 32 tokens, por encima del suelo de ruido de 0,030 y 0,009. El autor atribuye la mayor parte del drift a la elección de formato del primer token.
- Recuento de parámetros no verificado: el autor advierte explícitamente que no se infiera el tamaño de los pesos ni la VRAM a partir del recuento.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible; los 4.096/8.192 tokens mencionados son límites de evaluación, no la ventana oficial.
- Licencia MIT: permite uso comercial, pero la responsabilidad legal del contenido generado recae en el usuario.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni validación independiente de las métricas reportadas.
- El autor promociona un servicio de pago (OpenUncensored API) en la model card; las métricas de rendimiento del servicio (250+ tps) no son verificables de forma independiente.
- No se documentan capacidades de tool calling, agentes ni visión más allá de la etiqueta del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/mmmnnn2026/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- OpenUncensored API: https://openuncensored.com
- Perfil en X de OpenUncensored: https://x.com/OpenUncensored
