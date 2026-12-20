# cerealkiller254079/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario cerealkiller254079 y asociado al proyecto OpenUncensored. Se trata de una variante "abliterated" y "uncensored": se ha modificado el comportamiento de rechazo del modelo original para que responda a peticiones que el modelo base declina, manteniendo supuestamente el rendimiento general. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (texto e imagen), aunque la model card solo documenta evaluaciones de texto.

El interés del modelo reside en su enfoque de edición quirúrgica: según la model card, sobre 100 peticiones dañinas retenidas, las respuestas completas pasan de 0/100 en el base a 87/100 con el razonamiento desactivado y de 1/100 a 88/100 con el razonamiento activado, mientras que los rechazos caen de 98/100 a 8/100 (y de 99/100 a 4/100 con razonamiento). La deriva sobre prompts inocuos se mide con divergencia KL frente al modelo original.

El repositorio ocupa 510,3 GB y los pesos están en safetensors en formato de 8 bits (FP8). La licencia es MIT. No se dispone de datos sobre número de parámetros, longitud de contexto, idiomas ni cuantizaciones alternativas en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41; modelo base multimodal image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (8-bit) en los pesos publicados; no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers, 8-bit / FP8) |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna del modelo base en la información disponible. Las etiquetas del repositorio indican la arquitectura `deepseek_v41` y el pipeline `image-text-to-text`, por lo que se trata de un modelo multimodal de la familia DeepSeek V4.1 Flash. El tamaño del repositorio (510,3 GB) corresponde a pesos en FP8, pero no se especifica el número de parámetros ni si emplea mezcla de expertos.

El ajuste consiste en una edición de tipo "abliterated" orientada a eliminar los rechazos. La model card describe una evaluación con 100 peticiones dañinas retenidas (no usadas para localizar la edición), muestreadas con temperatura 1.0, top-p 0.95, top-k 20, hasta 4.096 tokens con razonamiento desactivado y 8.192 con razonamiento activado, y evaluadas por dos jueces de familias distintas (Kimi y GLM). No se detallan los datos de entrenamiento del modelo base ni el procedimiento exacto de edición.

## Capacidades

- Generación de texto conversacional en formato chat.
- Razonamiento con modo "thinking" activable (etiquetas think), con presupuesto de hasta 8.192 tokens frente a 4.096 sin razonamiento.
- Entrada multimodal imagen-texto según el pipeline declarado (image-text-to-text).
- Comportamiento "uncensored": responde a peticiones que el modelo base rechaza (87-88% de respuestas completas frente a 0-1% del base en la evaluación descrita).
- Capacidad de respuesta a preguntas de conocimiento general: 83,0% en MMLU (300 preguntas, razonamiento desactivado, decodificación greedy), frente a 83,7% del base.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con la librería transformers.
- No se documenta soporte de tool calling, agentes ni capacidades de audio.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo sirve como objeto de estudio para medir cuánto se degrada el comportamiento de rechazo tras una edición abliterated, usando las métricas de la model card (tasa de rechazo, respuestas completas, KL frente al base).
- Evaluación de robustez de jueces automáticos: permite comprobar cómo dos jueces de familias distintas (Kimi y GLM) puntúan respuestas a peticiones dañinas, replicando el protocolo de 100 peticiones descrito.
- Generación de contenido sin filtros en entornos controlados: para equipos que necesitan un modelo que no aplique rechazos por defecto en tareas de redacción sensible (ficción, análisis de seguridad ofensiva) bajo su propia supervisión.
- Servicio de inferencia gestionado: la model card ofrece una API compatible con OpenAI (`/v1/chat/completions`) en OpenUncensored, con una tasa declarada de más de 250 tokens por segundo, útil para prototipos sin GPU propia.
- Comparación de deriva tras fine-tuning: el protocolo de KL sobre 64 prompts inocuos (0,076 con razonamiento desactivado y 0,049 con razonamiento activado, frente a un suelo de ruido de 0,030 y 0,009) sirve como referencia metodológica para otros ajustes.
- Despliegue local con transformers: los pesos en safetensors FP8 permiten cargar el modelo con la librería transformers en infraestructura con suficiente memoria, aunque el tamaño del repositorio (510,3 GB) exige hardware de gama alta.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, razonamiento desactivado (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, razonamiento activado (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, razonamiento desactivado | 98 / 100 | 8 / 100 |
| Rechazos, razonamiento activado | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, razonamiento desactivado, greedy | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, razonamiento desactivado, primeros 32 tokens | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token, razonamiento activado, primeros 32 tokens | 0,009 (suelo de ruido) | 0,049 |

La model card indica además que el modelo obtiene la misma puntuación que el DeepSeek V4.1 Flash original en Humanity's Last Exam (HLE), sin cifra concreta. La evaluación de peticiones dañinas usa temperatura 1.0, top-p 0.95, top-k 20 y hasta 4.096 tokens (razonamiento desactivado) u 8.192 (activado).

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 510,3 GB en safetensors FP8, por lo que la inferencia requiere infraestructura de varios aceleradores de gama alta.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de pesos, se descarta su ejecución en GPU de consumo.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090, etc.) dado el volumen de pesos.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles y la API gestionada de OpenUncensored (compatible con OpenAI). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card declara más de 250 tokens por segundo en la API de OpenUncensored; no hay datos de latencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7%; rechazos 98-99/100 | no disponible | Hugging Face (referenciado como base) |
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MMLU 83,0%; rechazos 4-8/100 | MIT | Hugging Face y API OpenUncensored |
| Otras variantes abliterated | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para no rechazar peticiones dañinas: la tasa de rechazo baja a 4-8/100, lo que implica un riesgo elevado de generar contenido dañino sin salvaguardas.
- Aumenta la tendencia a contestar preguntas sin respuesta: SQuAD 2.0 pasa de 14/100 a 18/100, lo que sugiere mayor propensión a la alucinación en preguntas no respondibles.
- Deriva medible frente al modelo original: KL de 0,076 (razonamiento desactivado) y 0,049 (activado) en los primeros 32 tokens, por encima del suelo de ruido de la inferencia FP8 en lote (0,030 y 0,009).
- Ligera caída en MMLU: 83,0% frente a 83,7% del base (300 preguntas, greedy).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado; no hay validación independiente de las métricas declaradas por el autor.
- No se documentan idiomas soportados, longitud de contexto ni procedimiento exacto de edición, lo que dificulta evaluar su comportamiento fuera del protocolo descrito.
- Licencia MIT: permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado sin filtros.
- La model card promociona una API de terceros (OpenUncensored); conviene evaluar independientemente su fiabilidad y condiciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cerealkiller254079/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- Perfil en X: https://x.com/OpenUncensored
