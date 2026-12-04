# mouhssineB/bert-avis-livres

## Resumen

bert-avis-livres es un modelo de clasificación de texto obtenido mediante fine-tuning de `google-bert/bert-base-uncased` sobre reseñas de libros de Amazon. Lo desarrolla el usuario mouhssineB y su objetivo es predecir la nota (de 1 a 5 estrellas) que un usuario otorgaría a un libro a partir del texto de su reseña, tomando como entrada la concatenación del resumen y el cuerpo de la reseña truncada a 128 tokens. Es un modelo de tamaño contenido (109,5 millones de parámetros) pensado para tareas de análisis de sentimiento y clasificación de reseñas, con una versión ONNX cuantizada a int8 para ejecución en navegador mediante Transformers.js.

El modelo resuelve el problema de clasificación multiclase de reseñas en cinco niveles de valoración, con un rendimiento moderado en cinco clases (F1 macro de 0,571 y accuracy del 66,6 %) y notablemente mejor al agrupar en tres clases (F1 macro de 0,726 y accuracy del 86,6 %). Su relevancia actual reside en su ligereza, su licencia MIT y su disponibilidad en formato ONNX, lo que permite desplegarlo en entornos con recursos limitados o incluso del lado del cliente.

Se trata de un modelo de propósito específico, entrenado exclusivamente en inglés y sobre un dominio concreto (reseñas de libros), por lo que su uso generalista o multilingüe no está contemplado por el autor. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, bidireccional) |
| Parametros totales | 109.486.085 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en la entrada de entrenamiento) |
| Tipos de cuantizacion | int8 (version ONNX comprimida en el directorio `onnx/`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones de representación oculta, con atención bidireccional completa. Sobre esta base se ha añadido una cabeza de clasificación de 5 clases (una por cada nota de 1 a 5 estrellas). La entrada se construye concatenando el resumen de la reseña con el texto completo y truncando a 128 tokens, lo que limita la cantidad de contexto que el modelo puede considerar por ejemplo.

El entrenamiento se realizó sobre el dataset Amazon Books Reviews disponible en Kaggle, con un conjunto de entrenamiento equilibrado de 100.000 reseñas (20.000 por cada nota) y un conjunto de test de 20.635 reseñas que respeta la distribución real de las notas (60 % de 5 estrellas). No se especifica en la información disponible si se aplicaron técnicas de RLHF, DPO u otras estrategias de alineación; tampoco se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de la fuente y el equilibrio por clase. La innovación técnica destacable es la inclusión de una versión ONNX cuantizada a int8 para inferencia en navegador con Transformers.js, ligeramente menos precisa que el modelo completo en safetensors.

## Capacidades

- Clasificación de texto en 5 clases (notas de 1 a 5 estrellas) a partir de reseñas de libros en inglés.
- Clasificación de sentimiento agrupada en 3 clases (negativo, neutro, positivo) con mejor rendimiento que en 5 clases.
- Análisis de sentimiento sobre textos de reseñas de productos del dominio de libros.
- Inferencia en navegador mediante Transformers.js y el modelo ONNX int8 incluido.
- Ejecución ligera en CPU o GPU de gama baja gracias a su tamaño reducido.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documenta capacidad de visión, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Análisis de sentimiento de reseñas de libros en una tienda online: el modelo clasifica cada reseña en una nota de 1 a 5, permitiendo agregar valoraciones automáticas y detectar reseñas muy negativas para su revisión manual.
- Moderación y priorización de reseñas: con la clasificación en 3 clases (negativo, neutro, positivo) se puede enrutar automáticamente las reseñas negativas a un equipo de atención al cliente, aprovechando su accuracy del 86,6 % en esta configuración.
- Etiquetado automático de grandes volúmenes de reseñas: al ser un modelo de 109 millones de parámetros, puede procesar lotes grandes en CPU con un coste computacional bajo, lo que resulta adecuado para pipelines de análisis de datos a escala.
- Análisis de opinión en investigación de mercado: permite estudiar la distribución de valoraciones y la evolución del sentimiento sobre catálogos de libros sin depender de APIs externas, gracias a su licencia MIT.
- Demos interactivas en navegador: la versión ONNX int8 permite ejecutar la clasificación directamente en el cliente con Transformers.js, sin enviar los textos a un servidor, lo que es útil para prototipos y aplicaciones de privacidad.
- Filtrado previo en sistemas de recomendación: la nota predicha puede usarse como señal adicional para ordenar o filtrar reseñas y estimar la satisfacción del lector con un libro concreto.
- Extracción de señales de calidad en catálogos editoriales: clasificar automáticamente reseñas de libros para detectar títulos con alta proporción de valoraciones negativas y priorizar su revisión editorial.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los del autor, medidos sobre el conjunto de test de 20.635 reseñas con la distribución real de notas:

| Metrica | 5 clases | 3 clases (negativo / neutro / positivo) |
|---|---|---|
| F1 macro | 0,571 | 0,726 |
| Accuracy | 66,6 % | 86,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, SuperGLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para los pesos (109,5 millones de parámetros), más memoria para activaciones y batch; en la práctica, menos de 1 GB para lotes pequeños.
- VRAM estimada para la versión ONNX int8: alrededor de 0,11 GB para los pesos, lo que permite ejecución en CPU y en dispositivos de gama baja.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060 o superiores no suponen ningún problema. También funciona en CPU sin GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU y en el navegador con la versión ONNX.
- Opciones de despliegue: transformers (PyTorch), Transformers.js (navegador), ONNX Runtime, y servidores compatibles con la librería transformers como text-embeddings-inference según los tags del repositorio. No se documenta compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-avis-livres | 109,5 M | 128 tokens | Clasificación de reseñas (1-5 estrellas) | MIT | Hugging Face, ONNX, Transformers.js |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base (enmascarado, sin fine-tuning específico) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66 M | 512 tokens | Análisis de sentimiento binario | Apache 2.0 | Hugging Face |

La comparación con alternativas concretas de clasificación de reseñas de libros en 5 clases no está disponible en la información proporcionada. Frente al modelo base, bert-avis-livres aporta un fine-tuning específico para la tarea, aunque con una ventana de contexto reducida a 128 tokens y un rendimiento moderado en 5 clases.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se ha validado su comportamiento en otros idiomas.
- La ventana de entrada está limitada a 128 tokens, por lo que reseñas largas se truncan y parte del contenido se pierde.
- El rendimiento en 5 clases es moderado (F1 macro de 0,571 y accuracy del 66,6 %), con especial dificultad para distinguir clases intermedias; el propio autor recomienda la configuración de 3 clases para mejores resultados.
- El conjunto de test tiene un 60 % de reseñas de 5 estrellas, lo que refleja un desequilibrio de clases que puede afectar a la calibración de las predicciones en producción.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador, no un generador), pero sí de clasificaciones erróneas en reseñas ambiguas, sarcásticas o fuera del dominio de libros.
- El dominio de entrenamiento son reseñas de libros de Amazon; su uso en otros tipos de producto o en otros contextos puede degradar el rendimiento.
- La versión ONNX int8 es ligeramente menos precisa que el modelo completo en safetensors, según advierte el autor.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del dataset de origen (Amazon Books Reviews en Kaggle) para usos derivados.
- No se documentan sesgos específicos ni evaluaciones de robustez en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouhssineB/bert-avis-livres
- Repositorio de código y análisis de errores: https://github.com/mouhssine572/projet_ml_avis
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/mouhssineB/note-avis-livres
- Dataset de entrenamiento (Amazon Books Reviews): https://www.kaggle.com/datasets/mohamedbakhet/amazon-books-reviews
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
