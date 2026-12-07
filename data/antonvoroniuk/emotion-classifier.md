# AntonVoroniuk/emotion-classifier

## Resumen

Emotion classifier es un modelo de clasificación de texto desarrollado por AntonVoroniuk, publicado en Hugging Face bajo el identificador `AntonVoroniuk/emotion-classifier`. Se trata de un ajuste fino de `distilbert-base-uncased` cuyo objetivo es asignar a textos cortos en inglés una de seis categorías emocionales: tristeza, alegría, amor, enfado, miedo y sorpresa. El modelo cuenta con 66.958.086 parámetros totales y un repositorio de 0,3 GB en formato safetensors.

El problema que aborda es el análisis de sentimiento a nivel emocional en mensajes informales breves, una tarea habitual en moderación de comunidades, análisis de opinión y prototipado de asistentes conversacionales. Su relevancia es limitada por su naturaleza: el propio autor lo describe como una demostración didáctica, entrenada con solo 2.000 ejemplos del conjunto `dair-ai/emotion` en una única pasada, lo que sitúa su precisión en un nivel modesto.

La arquitectura subyacente es DistilBERT, una destilación de BERT con aproximadamente la mitad de parámetros del modelo original, lo que permite inferencia rápida en CPU y GPU de consumo. No se dispone de información sobre la longitud de contexto efectiva más allá de la del modelo base, ni sobre cuantizaciones publicadas, idiomas adicionales o pipeline declarado en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT) |
| Parámetros totales | 66.958.086 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, típicamente 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas obtenido mediante destilación de conocimiento de BERT-base. Sobre esta base se añade una cabeza de clasificación para seis clases. El ajuste fino se realizó sobre 2.000 ejemplos del conjunto `dair-ai/emotion`, en una sola pasada de entrenamiento, según indica el autor.

No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales, algo esperable en un modelo de clasificación de esta escala. Tampoco se especifican hiperparámetros como tasa de aprendizaje, tamaño de lote o función de pérdida, ni se detalla la composición exacta del subconjunto de entrenamiento más allá de su procedencia y su marcado desbalanceo: la clase "surprise" contaba con aproximadamente una décima parte de los ejemplos de "joy". Esta asimetría condiciona directamente el rendimiento por clase.

## Capacidades

- Clasificación de texto corto en inglés en seis emociones: sadness, joy, love, anger, fear y surprise.
- Procesamiento de mensajes informales breves, coherente con la distribución del corpus de entrenamiento.
- Inferencia ligera apta para CPU gracias al tamaño reducido del modelo.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Cobertura multilingüe no disponible: solo se declara inglés.

## Casos de uso

- Moderación de comunidades informales: clasificar mensajes de chats o foros por tono emocional para priorizar revisiones humanas en casos de enfado o miedo, aprovechando la baja latencia del modelo en CPU.
- Análisis de opinión en encuestas abiertas: etiquetar respuestas cortas de usuarios por emoción dominante y agregar resultados por segmento, con la advertencia de que la clase "surprise" es poco fiable.
- Prototipado docente: servir como ejemplo práctico de ajuste fino de DistilBERT en cursos de procesamiento de lenguaje natural, tal y como declara el autor.
- Enrutamiento de tickets de soporte: detectar enfado en mensajes breves de clientes para escalar a agentes humanos, siempre como señal auxiliar y no como decisión automática.
- Investigación exploratoria sobre emociones: generar etiquetas preliminares en corpus pequeños de inglés informal para análisis cualitativo, validando una muestra manualmente.
- Filtrado previo en pipelines de datos: descartar o marcar mensajes con carga emocional negativa antes de pasarlos a modelos mayores, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,9 M de parámetros, aproximadamente 268 MB de pesos) y en torno a 70 MB en cuantización int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; también funciona en CPU sin problemas.
- Cabe holgadamente en GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, entre otras.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, llama.cpp no aplica (no es un modelo generativo), Ollama no aplica; puede servirse con FastAPI o TorchServe.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, se espera latencia de milisegundos por muestra en CPU moderna, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AntonVoroniuk/emotion-classifier | 66,9 M | no disponible | Clasificación de 6 emociones | apache-2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Análisis de sentimiento binario | apache-2.0 | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | ~67 M | 512 tokens | Clasificación de 6 emociones | no disponible | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de 7 emociones | no disponible | Hugging Face |

La comparación se basa en la categoría y el tamaño; no se dispone de métricas de rendimiento del modelo evaluado para contrastar accuracy o F1 frente a estas alternativas.

## Limitaciones y advertencias

- Precisión modesta declarada por el autor: entrenamiento con 2.000 ejemplos y una sola pasada, insuficiente para un ajuste robusto.
- Desbalanceo severo de clases: "surprise" tiene aproximadamente una décima parte de ejemplos que "joy", por lo que es la etiqueta menos fiable.
- Solo cubre inglés informal y textos cortos; no se ha probado con escritura formal ni con otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas sistemáticas en clases minoritarias.
- No se declara pipeline en el Hub, lo que puede complicar su uso directo con `pipeline()` sin especificar la tarea manualmente.
- Licencia apache-2.0, que permite uso comercial, pero el propio autor lo presenta como demostración didáctica, no como modelo de producción.
- Sin información sobre sesgos demográficos o culturales del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AntonVoroniuk/emotion-classifier
- Conjunto de datos de origen: https://huggingface.co/datasets/dair-ai/emotion
- Modelo base: https://huggingface.co/distilbert-base-uncased
