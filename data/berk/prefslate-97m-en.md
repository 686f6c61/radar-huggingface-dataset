# Berk/prefslate-97m-en

## Resumen

PrefSlate 97M EN es un modelo de extracción de preferencias de usuario presentado como research preview. Desarrollado por el autor Berk a partir de Granite Embedding 97M Multilingual R2 de IBM, no genera texto: lee una entrada en inglés (texto libre, lista o log) y devuelve qué preferencias de un catálogo fijo de 106 aparecen, con una puntuación de confianza y las palabras concretas que justifican cada detección. La tarea declarada en el pipeline es token-classification y el problema que aborda es la personalización y explicabilidad en sistemas de recomendación: identificar gustos y aversiones sin necesidad de un LLM generativo.

Con 97 millones de parámetros y pesos almacenados en int8 (115 MB en el repositorio), es la variante pequeña de una familia cuyo modelo por defecto es PrefSlate 311M, aproximadamente tres veces mayor. La ventana de entrada admitida es de hasta 8192 tokens, aunque el consumo de memoria crece de forma cuadrática con la longitud del texto. El modelo se distribuye en formato ONNX con un script Python de inferencia incluido, y su licencia es Apache 2.0.

Es relevante ahora por su enfoque en transparencia: cada detección puede auditarse hasta las palabras exactas del texto original, algo que los clasificadores de caja negra basados en embeddings o en LLMs no ofrecen de forma nativa. Además, la arquitectura permite sustituir el catálogo de 106 preferencias entrenando cabezas nuevas por preferencia, lo que facilita adaptarlo a dominios concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ModernBERT derivado de Granite Embedding 97M Multilingual R2; cabezas de clasificación independientes por preferencia (106 cabezas) |
| Parametros totales | 97M en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8192 tokens (memoria cuadrática respecto a la longitud) |
| Tipos de cuantizacion | int8 (almacenamiento de pesos en 8 bits, 115 MB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0.1 GB); librería onnxruntime |
| Tarea (pipeline) | token-classification |
| Tamaño en disco | 115 MB con pesos en 8 bits |
| Modelo base | ibm-granite/granite-embedding-97m-multilingual-r2 |

## Arquitectura y entrenamiento

El modelo parte de Granite Embedding 97M Multilingual R2, un encoder de la familia ModernBERT publicado por IBM bajo Apache 2.0, cuyo tokenizador deriva de GPT-OSS (también Apache 2.0). Sobre ese encoder se han añadido 106 cabezas pequeñas, una por cada preferencia del catálogo (definido en `preferences.json`), de forma que cada cabeza se entrena de manera independiente para detectar si un texto muestra como favorito o no una preferencia concreta, y qué tokens lo evidencian. No es un modelo generativo: produce etiquetas, polaridad, confianza y texto de soporte.

El entrenamiento combina textos sintéticos generados con plantillas específicas del proyecto y autodescripciones de PersonaChat (Zhang et al., 2018), extraídas de ParlAI bajo licencia CC-BY 4.0, a las que se añadieron etiquetas manuales. Todos los pesos del modelo base pueden haber cambiado durante el fine-tuning, según advierte la propia model card. No se documenta número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO, algo impropio en un encoder de clasificación. La innovación destacable es arquitectónica: el diseño con cabezas separadas permite reentrenar el modelo para otras preferencias sin rehacer todo el sistema, ya que cada preferencia se gestiona con su propio pequeño head.

## Capacidades

- Extracción de preferencias: identifica cuáles de las 106 preferencias fijas de `preferences.json` aparecen en un texto en inglés, lista o log.
- Polaridad: distingue si la preferencia detectada es un gusto o una aversión.
- Explicabilidad: devuelve las palabras concretas del texto que justifican cada detección.
- Puntuación de confianza: cada detección lleva su confidence, aunque sin calibrar.
- Salida estructurada por token (pipeline de token-classification).
- No genera texto; no es un LLM, no admite instrucciones ni tool calling.
- Reentrenable para catálogos propios mediante cabezas individuales por preferencia.
- Inferencia en entorno local vía onnxruntime, tokenizers, numpy y huggingface_hub.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Perfiles de usuario en sistemas de recomendación: el modelo lee reseñas, cuestionarios o historiales de chat de un usuario y devuelve un vector de 106 preferencias con su polaridad, que puede usarse como semilla para personalizar recomendaciones de productos, gastronomía o viajes sin exponer un LLM generativo a la conversación.
- Análisis de feedback de cliente: sobre logs o transcripciones en inglés de atención al cliente, extrae los gustos y fricciones recurrentes; la salida con palabras de soporte permite agrupar por temas y auditar por qué se ha etiquetado cada caso.
- Investigación sobre personalización: al ser un research preview con salida explicable, permite estudios académicos sobre extracción de preferencias y evaluación de sesgos en la detección, por ejemplo comparándola con keyword matching en textos reales.
- Moderación o segmentación de contenidos: en corpus en inglés, etiquetar automáticamente documentos según gustos y aversiones para construir conjuntos de datos equilibrados o filtrar según intereses declarados.
- Curación de datasets: al procesar autodescripciones similares a las de PersonaChat, el modelo puede anotar corpus de personajes o agentes conversacionales con preferencias estructuradas y trazables.
- Despliegue en entornos con recursos limitados: con 115 MB en int8 y ONNX, puede ejecutarse en portátiles, contenedores pequeños o incluso edge para tareas de clasificación de preferencias sin GPU.
- Construcción de explicaciones hacia usuarios finales: la combinación de polaridad, confianza y palabras de soporte permite mostrar al usuario por qué el recomendador cree que no le gusta algo, mejorando la transparencia del sistema.

## Benchmarks y rendimiento

La model card reporta una comparación sobre textos reales de 100 personas no vistas durante el entrenamiento, etiquetados por dos modelos de IA de distinto fabricante (sin revisión humana) y contando solo las etiquetas coincidentes. Los resultados corresponden a la clase "likes":

| Sistema | Acierto | Cobertura (found) | F1 |
|---|---|---|---|
| PrefSlate 97M EN | 84% | 83% | 0.84 |
| Keyword matching | 86% | 80% | 0.83 |

El modelo está aproximadamente a la par con la coincidencia de palabras clave en esos textos reales. La model card señala que en frases sintéticas "look-alike" generadas por el equipo, el modelo PrefSlate más grande superó ampliamente a keywords, pero esta variante de 97M no se ha medido ahí. Además, los textos reales solo contienen 22 aversiones, insuficientes para extraer conclusiones sobre la clase dislikes. No se ha ejecutado una prueba final independiente y no hay datos de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica un valor concreto. Con pesos int8 de 115 MB, la inferencia cabe sobradamente en menos de 1 GB en entradas cortas. El consumo real está dominado por la activación: la model card advierte que la memoria crece con el cuadrado de la longitud del texto, y que textos largos requieren varios GB.
- GPU recomendadas: por tamaño, cualquier GPU con al menos 1-2 GB libres para entradas cortas; una A100 o H100 no es necesaria y no se reporta uso en GPU específica. No se documentan GPU probadas.
- Cabe en consumer GPU: sí, por tamaño; una RTX 4090, RTX 3090 e incluso una GPU integrada o portátil con algunos GB disponibles pueden ejecutarlo en entradas cortas. Para entradas cerca de 8192 tokens, varias de GB pueden ser necesarias según la longitud.
- Opciones de despliegue: el repositorio funciona vía onnxruntime en Python con tokenizers, numpy y huggingface_hub; el script `prefslate.py` permite CLI y la clase `PrefSlate` API Python. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Naturalidad/disponibilidad |
|---|---|---|---|---|
| PrefSlate 97M EN | 97M (int8, 115 MB) | 8192 tokens | Apache 2.0 | Research preview, ONNX, sin descargas publicadas en la ficha |
| PrefSlate 311M EN | ~311M | no disponible | Apache 2.0 | Versión por defecto de la familia, ~3x mayor y más lenta |
| Granite Embedding 97M Multilingual R2 (base) | 97M | no disponible | Apache 2.0 | Modelo de embeddings multilingüe de IBM; útil para similitud, no extrae preferencias con explicación |
| Keyword matching | no aplica | no aplica | no aplica | Baseline comparada por el autor; 0.83 F1, similar en textos reales |

No se han identificado otros clasificadores de extracción de preferencias con catálogo fijo y explicabilidad por palabras en la información proporcionada, por lo que la comparativa se limita a estos elementos.

## Limitaciones y advertencias

- Solo inglés, aunque el modelo base conoce más idiomas: no debe usarse en otros idiomas sin reentrenamiento o validación.
- Catálogo cerrado: solo detecta las 106 preferencias de `preferences.json`. Preferencias fuera de esa lista no se detectan, y los test con textos reales son mayoritariamente sobre comidas, viajes y autodescripciones.
- Confusión entre términos parecidos: la model card menciona ejemplos como confundir "red grapes" con vino, o interpretar una enfermedad o un precio como aversión.
- Confianza sin calibrar: un 80% de confianza no implica que el modelo acierte el 80% de las veces.
- Rendimiento moderado: en textos reales está a la par de una línea base de keyword matching (F1 0,84 frente a 0,83), sin ventaja demostrada en esta variante pequeña; no se ha probado en las frases look-alike propias del proyecto.
- Evaluación parcial: solo 22 aversiones en los textos reales, y las etiquetas provienen de dos modelos de IA sin verificación humana, dos proveedores distintos, contando solo coincidencias.
- Memoria cuadrática con la longitud: textos cercanos a 8192 tokens pueden consumir varios GB de RAM/VRAM.
- Uso no recomendado: decisiones sobre crédito, empleo, vivienda, seguros o salud, ni perfilado de personas sin su conocimiento.
- Número de descargas y likes actuales (0) y fecha de publicación reciente (2026-12-27) indican que es un modelo nuevo sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Berk/prefslate-97m-en
- Modelo hermano (prefslate-311m-en): https://huggingface.co/Berk/prefslate-311m-en
- Demo en navegador: https://berkgokden.com/prefslate-demo/
- Modelo base Granite Embedding 97M Multilingual R2: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Paper PersonaChat (Zhang et al., 2018): https://arxiv.org/abs/1801.07243
- ParlAI (Meta AI): https://github.com/facebookresearch/ParlAI
