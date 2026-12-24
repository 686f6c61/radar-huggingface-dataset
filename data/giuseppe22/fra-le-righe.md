# Giuseppe22/fra-le-righe

## Resumen

Fra le righe es un repositorio de Hugging Face publicado por Giuseppe22 que contiene dos clasificadores de texto en inglés construidos mediante fine-tuning de `microsoft/deberta-v3-base`. El primero detecta ironía en dos clases (no irónico, irónico) y el segundo clasifica emociones en cuatro categorías (rabia, alegría, optimismo, tristeza). Ambos se entrenaron sobre el benchmark TweetEval de Cardiff NLP y se distribuyen como ficheros `safetensors` independientes.

El modelo no es un checkpoint estándar de `transformers`: incorpora una cabeza de clasificación y un preprocesado propios que obligan a cargarlo con el código del proyecto `irorag`, alojado en GitHub. Los pesos se guardaron a 16 bits y el repositorio ocupa 0,7 GB. Su relevancia reside en que ejemplifica un pipeline pequeño y reproducible de detección de ironía y emoción para análisis de comentarios de clientes, con métricas de test explícitas y sin `#irony`, `#sarcasm` ni `#not` en el conjunto de evaluación de ironía para evitar fugas de etiqueta.

La licencia del repositorio no está declarada en la información disponible, aunque el modelo base DeBERTa-v3-base sí usa licencia MIT. El modelo está orientado únicamente a inglés y a texto corto de tipo tuit; no hay mediciones publicadas para textos largos ni para otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificación propia |
| Parametros totales | No disponible (modelo base DeBERTa-v3-base, tamaño exacto no declarado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos guardados a 16 bits; no se declaran cuantizaciones adicionales |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible en el repositorio; el modelo base es MIT |
| Formato de pesos | safetensors (`irony_deberta.safetensors`, `emotion_deberta.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atención desacoplada y mecanismo de embeddings mejorado, y le añade dos cabezas de clasificación independientes: una binaria para ironía y otra de cuatro clases para emoción. El preprocesado y la lógica de inferencia no siguen la interfaz estándar de `transformers`, por lo que deben invocarse a través de la clase `Classifier` del paquete `irorag` con los objetos de tarea `IRONY` y la equivalente para emociones.

El entrenamiento se realizó sobre el dataset `cardiffnlp/tweet_eval`. Para la tarea de ironía, el conjunto de test se evaluó eliminando los hashtags `#irony`, `#sarcasm` y `#not`, que filtrarían la respuesta; con esos hashtags presentes el macro F1 sería 0,772, frente al 0,731 reportado sin ellos. Para emociones, el macro F1 de test es 0,801. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino adicionales como RLHF o DPO.

## Capacidades

- Clasificación binaria de ironía en texto en inglés (no irónico / irónico).
- Clasificación multclase de emoción en cuatro categorías: rabia, alegría, optimismo y tristeza.
- Salida de probabilidades por clase mediante el método `probabilities` de la clase `Classifier`.
- Integración en pipelines de análisis de comentarios de clientes, tal como se describe en el proyecto `fra-le-righe`.
- Uso en inglés y sobre textos cortos similares a tuits.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Análisis de sentimiento en comentarios de clientes: el clasificador de emociones permite etiquetar cada comentario en rabia, alegría, optimismo o tristeza para priorizar incidencias críticas en un panel de atención al cliente.
- Detección de ironía en reseñas y redes sociales: el clasificador de ironía evita interpretar como positivos comentarios sarcásticos del tipo "Wow, third delay this week. You guys are really spoiling me", mejorando la precisión de los sistemas de moderación o de análisis de reputación.
- Enrutado de tickets de soporte: combinar la emoción detectada con la ironía permite dirigir a los equipos de mayor urgencia los mensajes con rabia o sarcasmo, reduciendo el tiempo de respuesta en casos sensibles.
- Monitorización de marca en Twitter: al estar entrenado sobre TweetEval, el modelo es adecuado para clasificar tuits en inglés en tiempo casi real y agregar métricas de emoción por campaña.
- Investigación en procesamiento de lenguaje natural: sirve como línea base reproducible para estudiar detección de ironía sin fugas de etiqueta, dado que el autor publica las métricas con y sin hashtags reveladores.
- Filtrado previo en pipelines RAG o de resumen: tal como indica la model card, los clasificadores sirven para decidir qué comentarios leer antes de pasarlos a un modelo generativo, ahorrando coste computacional.
- Análisis de encuestas abiertas en inglés: clasificar respuestas cortas por emoción para segmentar opiniones y detectar focos de insatisfacción sin revisión manual.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Resultado |
|---|---|---|---|
| Ironía (sin `#irony`, `#sarcasm`, `#not`) | TweetEval test | Macro F1 | 0,731 |
| Ironía (con hashtags) | TweetEval test | Macro F1 | 0,772 |
| Emociones | TweetEval test | Macro F1 | 0,801 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la información disponible, ya que el modelo está especializado en clasificación de texto corto.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de tipo base (DeBERTa-v3-base) con pesos a 16 bits, la inferencia cabe holgadamente en GPUs de consumo; no se proporcionan cifras exactas en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia en lotes pequeños; para procesamiento por lotes a gran escala se recomiendan A100, H100 o L4.
- Compatibilidad con GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay mediciones publicadas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el único método soportado explícitamente es la clase `Classifier` del paquete `irorag` con `hf_hub_download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en TweetEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fra le righe (este modelo) | No disponible (base DeBERTa-v3-base) | No disponible | Ironía 0,731 macro F1; emociones 0,801 macro F1 | No disponible (base MIT) | Hugging Face, repo de 0,7 GB |
| microsoft/deberta-v3-base | ~184M (modelo base) | 512 tokens (valor habitual del modelo base, no confirmado en la ficha) | No aplica como clasificador sin fine-tuning | MIT | Hugging Face |
| Modelos basados en RoBERTa entrenados en TweetEval | No disponible | No disponible | No disponible en la información proporcionada | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas numéricas con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Solo ha sido evaluado con tuits en inglés; el rendimiento en otros idiomas o en textos largos no está medido.
- Las probabilidades de salida no están calibradas; para ironía debe aplicarse la umbral seleccionado en validación, documentado en `results/selection.json` del proyecto.
- El uso previsto es priorizar qué textos leer, no emitir juicios sobre personas.
- El modelo no se carga con `AutoModel.from_pretrained`; requiere el código del proyecto `irorag`, lo que añade una dependencia externa para producción.
- La licencia del propio repositorio no está declarada, por lo que el uso comercial debe verificarse antes de adoptarlo.
- El modelo base DeBERTa-v3-base es MIT, pero el dataset TweetEval no está incluido en el repositorio y puede tener sus propias condiciones de uso.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de falsos positivos y falsos negativos en ironía, especialmente sin hashtags de contexto.
- Sesgos potenciales derivados del dominio Twitter y de la distribución de emociones del dataset de entrenamiento, no cuantificados en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuseppe22/fra-le-righe
- Repositorio del proyecto: https://github.com/GiuseppeGiuliani19/fra-le-righe
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Dataset TweetEval: https://github.com/cardiffnlp/tweeteval
