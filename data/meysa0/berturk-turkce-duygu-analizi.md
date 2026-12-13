# meysa0/berturk-turkce-duygu-analizi

## Resumen

berturk-turkce-duygu-analizi es un modelo de clasificación de sentimiento para turco, desarrollado por el usuario meysa0 y publicado en Hugging Face. Se trata de un ajuste fino del modelo base dbmdz/bert-base-turkish-cased, un BERT en turco con 110,6 millones de parámetros, que clasifica un texto en tres categorías: neutro, positivo o negativo. El modelo resuelve la tarea concreta de análisis de opiniones en turco, un idioma con menos recursos que el inglés en el ecosistema de PLN.

El ajuste se realizó sobre el conjunto de datos público winvoker de análisis de sentimiento en turco, con 30.000 ejemplos más 240 frases sintéticas, en dos rondas de entrenamiento. La arquitectura es un transformer encoder tipo BERT con atención bidireccional, ventana de contexto efectiva de 96 tokens tras truncado y licencia CC BY-SA 4.0. El modelo es relevante para proyectos que necesitan un clasificador turco ligero, desplegable en CPU o GPU de consumo, aunque su validación en lenguaje coloquial es limitada.

El repositorio ocupa 0,4 GB y los pesos están en safetensors. No se han publicado resultados de benchmarks estándar comparables (MMLU, HumanEval, GSM8K), pero la model card reporta métricas internas de test que conviene interpretar con cautela por el tamaño reducido de algunos conjuntos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional, 12 capas) |
| Parametros totales | 110.619.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada; uso recomendado truncado a 96 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de dbmdz/bert-base-turkish-cased, un BERT base con vocabulario en turco sensible a mayúsculas, 12 capas de encoder y 768 dimensiones ocultas. Sobre esa base se aplicó un ajuste fino en dos rondas: la primera con 30.000 ejemplos del dataset winvoker de análisis de sentimiento en turco y la segunda añadiendo 240 frases sintéticas. Durante el entrenamiento se congelaron los primeros ocho bloques del encoder y se actualizaron únicamente los últimos cuatro bloques, la capa de pooling y el clasificador.

La configuración de entrenamiento usó el optimizador AdamW con tasas de aprendizaje diferenciadas: 0,00004 para el cuerpo del modelo y 0,0002 para el clasificador, con un tamaño de lote de 32. No se menciona en la información disponible el uso de RLHF, DPO ni decodificación especulativa; al ser un modelo de clasificación, no genera texto y no aplica decodificación autoregresiva. La innovación técnica principal es el ajuste parcial por capas, que reduce el coste de entrenamiento y conserva las representaciones lingüísticas generales del BERTurk original.

## Capacidades

- Clasificación de sentimiento en turco en tres clases: neutro, positivo y negativo.
- Procesamiento de texto corto y medio, con truncado a 96 tokens en el ejemplo de uso.
- Limpieza básica de texto en el pipeline de ejemplo: eliminación de URLs, menciones y normalización de espacios.
- Inferencia rápida en CPU gracias al tamaño reducido del modelo (110,6 M de parámetros).
- Integración con la librería transformers mediante pipeline de text-classification.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al turco; no se reporta rendimiento en otros idiomas.

## Casos de uso

- Análisis de opiniones en redes sociales: el modelo puede clasificar tuits o comentarios cortos en turco como positivos, negativos o neutros, aprovechando su ventana de 96 tokens para mensajes típicos de redes.
- Monitorización de reseñas de productos: integrado en un pipeline de scraping, permite etiquetar automáticamente reseñas de e-commerce en turco y agregar métricas de satisfacción por producto.
- Moderación de comentarios: como primer filtro para detectar sentimiento negativo en foros o secciones de comentarios, derivando los casos ambiguos a revisión humana.
- Análisis de encuestas abiertas: clasificación de respuestas de texto libre en turco para cuantificar la percepción de clientes o empleados, con la cautela de que las respuestas neutras pueden confundirse con positivas.
- Enrutamiento de tickets de soporte: el sentimiento detectado puede priorizar tickets negativos en un sistema de atención al cliente en turco.
- Investigación en PLN turco: como línea base reproducible para experimentos de clasificación de sentimiento, dado que el código de entrenamiento está publicado en GitHub.
- Análisis de sentimiento en tiempo casi real: su tamaño permite desplegarlo en CPU o en una GPU de consumo para procesar lotes de textos con baja latencia.

## Benchmarks y rendimiento

La model card reporta métricas internas de evaluación, no benchmarks estándar de la comunidad:

| Test | Correctos / Total | Macro F1 |
|---|---:|---:|
| Test principal | 46.979 / 48.920 | 0,9319 |
| Lenguaje cotidiano | 41 / 45 | 0,9117 |
| Sintético | 52 / 60 | 0,8688 |
| Frases de usuarios | 5 / 10 | 0,2778 |

El rendimiento en el test principal es alto, pero el conjunto de frases de usuarios reales muestra una macro F1 de 0,2778, lo que indica una generalización pobre fuera de la distribución de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB para los pesos (110,6 M de parámetros), más overhead de activaciones y tokenizador.
- En FP16 o cuantización de 8 bits, la VRAM necesaria baja a menos de 0,25 GB.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en CPU sin GPU dedicada.
- GPU recomendadas para lotes grandes: A100, H100 o RTX 4090 para maximizar throughput; para uso individual, cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Opciones de despliegue: transformers pipeline, text-embeddings-inference, endpoints compatibles, y exportación a ONNX o cuantización con herramientas externas para llama.cpp u Ollama (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meysa0/berturk-turkce-duygu-analizi | 110,6 M | 512 (uso 96) | Sentimiento turco (3 clases) | CC BY-SA 4.0 | Hugging Face |
| dbmdz/bert-base-turkish-cased | 110 M aprox. | 512 | Modelo base turco (MLM) | no disponible en la información | Hugging Face |
| savasy/bert-base-turkish-sentiment-cased | no disponible | no disponible | Sentimiento turco | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia; para una evaluación rigurosa sería necesario ejecutar los mismos conjuntos de test sobre cada modelo.

## Limitaciones y advertencias

- El rendimiento en frases de usuarios reales es muy bajo (macro F1 de 0,2778 en 10 ejemplos), lo que sugiere poca robustez ante lenguaje coloquial, jerga o errores ortográficos.
- Los ejemplos neutros de entrenamiento provienen mayoritariamente de Wikipedia, lo que puede sesgar la clase neutra hacia un registro formal y provocar que frases neutras cortas se clasifiquen como positivas (las tres frases neutras del set de usuarios se predijeron como positivas).
- Los mensajes cortos, la ironía y los sentimientos mixtos son fuentes de error documentadas por el autor.
- El modelo asigna una sola etiqueta por texto, por lo que no refleja opiniones distintas sobre temas diferentes dentro de un mismo documento.
- Los textos largos se truncan a 96 tokens, perdiendo información más allá de ese límite.
- Las puntuaciones de salida no deben interpretarse como medidas de confianza calibradas.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial.
- El modelo no está diseñado para evaluar el estado mental de una persona, según advierte el autor.
- No se han publicado evaluaciones de sesgos demográficos ni de robustez adversarial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meysa0/berturk-turkce-duygu-analizi
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Código del proyecto: https://github.com/meysa0/turkce-duygu-analizi
- Dataset de entrenamiento: https://www.kaggle.com/datasets/winvoker/turkishsentimentanalysisdataset
