# d0rj/Kroha-decision

## Resumen
Kroha-decision es un modelo de decisión y reranking multilingüe (inglés y ruso) desarrollado por d0rj. Está construido como un fine-tuning del modelo base d0rj/Kroha-it-general, con arquitectura denominada kroha_routed_norm y una estructura de mezcla de expertos (mixture-of-experts) orientada a tareas de selección de respuesta, ranking y clasificación. Con aproximadamente 71,68 millones de parámetros, el modelo ocupa un nicho de baja latencia: no genera texto libre, sino que puntúa y clasifica candidatos, lo que lo hace adecuado para pipelines de retrieval y enrutamiento.

La relevancia actual de este tipo de modelos radica en que los sistemas de recuperación aumentada (RAG) y los agentes suelen necesitar componentes rápidos que decidan qué documento, respuesta o herramienta es relevante sin invocar un LLM grande en cada paso. Kroha-decision se entrena mediante destilación de conocimiento y declara soporte para formatos ONNX, OpenVINO y vLLM, además de safetensors, lo que facilita su despliegue en entornos con restricciones de hardware.

El modelo se publica bajo licencia CC-BY-4.0, soporta los idiomas inglés y ruso, y dispone de resultados declarados en un conjunto propio de evaluación de entorno a 49.000 ejemplos, además de benchmarks externos como Razvilka y JeVBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | kroha_routed_norm con mezcla de expertos (mixture-of-experts); transformer de código personalizado (custom_code) |
| Parametros totales | 71.685.904 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye formatos safetensors, ONNX y OpenVINO) |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX, OpenVINO |

## Arquitectura y entrenamiento
Kroha-decision emplea una arquitectura propia denominada kroha_routed_norm, descrita por el autor como una mezcla de expertos (mixture-of-experts). El repositorio requiere custom_code, por lo que la inferencia depende de la implementación personalizada incluida en el propio modelo y no de una arquitectura estándar de la librería transformers. Con 71,68 millones de parámetros totales, el modelo es de tamaño pequeño para los estándares actuales y está orientado a clasificación y ranking más que a generación libre.

El entrenamiento se basa en destilación de conocimiento (knowledge-distillation), según las etiquetas del modelo. La model card enumera una lista extensa de conjuntos de datos, en su mayoría en ruso e inglés, que abarcan tareas de razonamiento, comprensión lectora, preguntas de respuesta múltiple, NLI, clasificación de sentimiento, resúmenes, matemáticas, QA médica, clasificación legal y de spam, junto con datasets específicos de decisiones tipadas (typed decisions). El modelo base del que parte es d0rj/Kroha-it-general. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición cuantitativa del corpus ni si se aplicó RLHF o DPO.

## Capacidades
- Selección de respuesta entre múltiples candidatos (answer selection) con salida de clasificación.
- Reranking de pasajes o documentos mediante puntuación de relevancia (MRR declarado de 0,8457 en 19.148 ejemplos de ranking).
- Clasificación de texto multilingüe en inglés y ruso en dominios como temas, sentimiento, toxicidad, spam y legislación.
- Preguntas de respuesta múltiple y tareas de comprensión lectora (por los datos de entrenamiento y la etiqueta "multiple-choice").
- Salida con calibración de probabilidades: declara ECE de 0,0239 en 10 bins.
- Uso como componente de decisión en agentes y pipelines de tool calling, dado el entrenamiento con datasets de function calling y decisiones tipadas.
- Compatible con despliegue mediante ONNX, OpenVINO y vLLM, además de transformers.

## Casos de uso
- Reranking en pipelines RAG: el modelo puntúa documentos candidatos recuperados por un buscador vectorial y reordena según relevancia, usando el MRR declarado de 0,8457 como referencia; su tamaño de 71,7 millones de parámetros permite evaluar muchos pasajes con baja latencia.
- Enrutamiento de consultas en agentes: dado que el modelo decide entre opciones de forma clasificatoria y se entrenó con datos de tool calling y decisiones tipadas, puede usarse para elegir qué herramienta o subagente invocar antes de la generación final.
- Clasificación de sentimiento y temática en ruso: los datasets de entrenamiento incluyen reseñas, tweets y noticias en ruso (RuSentiTweet, RuSentimentUnion, lenta-ru, gazeta), por lo que es aplicable a monitorización de opinión en canales rusos.
- Moderación y detección de spam: con datasets como AlexSham/Toxic_Russian_Comments, DmitryKRX/anti_spam_ru y sms_spam, el modelo puede filtrar comentarios y mensajes no deseados en sistemas de atención al cliente.
- Clasificación documental legal y médica: los datos de entrenamiento incluyen Ru-Legal-QA-v1 y medical_qa_ru_data, lo que permite categorizar consultas o documentos en esos dominios con salida calibrada.
- Selección de respuestas en sistemas de QA: con el benchmark Razvilka (63 % de precisión top-1 declarada) y JeVBench (47,1 %), puede emplearse como filtro previo a un LLM generador para descartar respuestas poco probables.
- Evaluación calibrada de decisiones: su ECE de 0,0239 en 10 bins permite usar las probabilidades como señal de confianza para umbralizar decisiones automáticas.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| Kroha decision suite (49.094 ejemplos) | Top-1 accuracy | 0,7213 |
| Kroha decision suite | Macro (igual peso por idioma) | 0,6458 |
| Kroha decision suite (38 tareas RU) | Precisión macro RU | 0,6718 |
| Kroha decision suite (36 tareas EN) | Precisión macro EN | 0,6199 |
| Kroha decision suite (19.148 ejemplos de ranking) | MRR | 0,8457 |
| Kroha decision suite (10 bins) | ECE | 0,0239 |
| Razvilka (735 ejemplos) | Top-1 accuracy | 0,6272 |
| JeVBench (muestra local, 2.000 ejemplos) | Top-1 accuracy | 0,471 |
| Zero (8.995 ejemplos, tópico held-out) | Top-1 accuracy | 0,3389 |
| RU · Russian IT (local, n=4.909) | Top-1 accuracy | 0,5649 |

Los resultados son declarados por el autor (no verificados) según el model-index publicado. El bloque de benchmarks proporcionado se interrumpe tras la entrada de Financial news topic, por lo que no se dispone de más métricas.

## Requisitos de hardware
- VRAM estimada: con 71,7 millones de parámetros en precisión de 16 bits, la inferencia requiere aproximadamente entre 150 y 200 MB de memoria solo para los pesos; en 8 bits rondaría los 75-100 MB. La sobrecarga de activaciones no está documentada.
- GPU recomendadas: al tratarse de un modelo de tamaño reducido, cualquier GPU con más de 1 GB de VRAM libre es suficiente; cabría incluso en CPU.
- GPU de consumo: sí cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, incluso GPUs integradas), y también en inferencia por CPU.
- Opciones de despliegue: transformers (con custom_code), ONNX Runtime, OpenVINO, vLLM (etiqueta declarada). El modelo declara `inference: false` en los metadatos de la model card, lo que conviene verificar antes de su uso.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kroha-decision (d0rj) | 71,7 M | no disponible | Top-1 0,7213 en suite propia; MRR 0,8457 | CC-BY-4.0 | Hugging Face |
| Modelos alternativos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos de la misma categoría (decisiones tipadas y reranking bilingüe en y ruso) con la que construir una comparativa fiable.

## Limitaciones y advertencias
- Los benchmarks son declarados por el autor y aparecen como no verificados en el model-index; deben interpretarse con cautela.
- El rendimiento es notablemente inferior en inglés (macro EN 0,6199 frente a RU 0,6718), y en tareas held-out como "Zero" cae al 33,9 %, lo que indica poca generalización fuera de dominios conocidos.
- El modelo requiere `custom_code` y declara `inference: false` en la model card, por lo que el despliegue en librerías estándar puede fallar sin la configuración específica del autor.
- Solo soporta inglés y ruso; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Al ser un modelo de clasificación y ranking, no genera texto libre ni conversaciones; no debe usarse como LLM generativo.
- Riesgo de alucinación no aplicable en sentido estricto al no generar texto, pero sí existe riesgo de clasificaciones erróneas en dominios no representados en los datasets de entrenamiento.
- No se detalla la composición exacta de los datos de entrenamiento ni el número de tokens, lo que dificulta detectar sesgos específicos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero es obligatorio citar al autor y no se ofrece garantía alguna.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/d0rj/Kroha-decision
- Modelo base: https://huggingface.co/d0rj/Kroha-it-general
