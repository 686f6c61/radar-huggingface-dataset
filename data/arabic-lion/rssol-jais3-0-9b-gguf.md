# arabic-lion/rssol-jais3-0.9b-GGUF

## Resumen

RSSol Jais 3 0.9B (GGUF) es un ajuste fino del modelo base Jais-3-0.9B de Inception42, publicado por el usuario arabic-lion. Se trata de una variante especializada en el procesamiento de noticias en árabe para su ejecución en dispositivos móviles, desarrollada para cubrir las funciones de la aplicación de lectura de noticias RSSol: resumir artículos en árabe estándar moderno, traducir-resumir noticias en inglés al árabe y responder preguntas del lector sobre el contenido de una noticia.

El modelo conserva la arquitectura y el tamaño del base (1.078.285.824 parámetros, aproximadamente 0,9B), pero ha sido ajustado mediante LoRA en todas las capas de atención y MLP, con una época de entrenamiento y posterior fusión en los pesos base. La distribución se realiza exclusivamente en formato GGUF cuantizado, lo que permite su despliegue en teléfonos y dispositivos con recursos limitados mediante llama.cpp.

Su relevancia actual radica en la combinación de tres factores: un tamaño reducido que cabe en memoria de dispositivos de gama media, una especialización clara en tareas de resumen y pregunta-respuesta sobre noticias, y una licencia Apache 2.0 que facilita su integración comercial. El modelo está pensado para trabajar sobre el texto que recibe, no como un asistente de conocimiento general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Jais-3-0.9B) |
| Parámetros totales | 1.078.285.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (1,15 GB) y Q4_K_M (0,67 GB) |
| Idiomas soportados | árabe (ar), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Jais-3-0.9B, un transformer decoder-only de aproximadamente 0,9B parámetros. Sobre esta base se aplicó un ajuste fino mediante LoRA en todas las capas de atención y MLP durante una época, tras lo cual los adaptadores se fusionaron en los pesos base y el resultado se convirtió a GGUF. No se especifican en la información disponible detalles sobre el número de tokens de entrenamiento del modelo base ni sobre su composición.

El conjunto de datos de ajuste consta de aproximadamente 18.000 ejemplos sintéticos. Se emparejaron artículos de noticias públicos con resúmenes y pares de pregunta-respuesta generados por un modelo de mayor tamaño, y posteriormente se filtraron mediante comprobaciones automáticas de formato, idioma, longitud y ausencia de cifras inventadas. Se mezcló un pequeño conjunto de peticiones generales para preservar el comportamiento general del modelo. El dataset no se ha publicado. La pérdida de validación reportada es de 0,689 (0,664 en resúmenes, 0,712 en preguntas y 1,196 en peticiones generales).

## Capacidades

- Generación de resúmenes de noticias en árabe estándar moderno, con control del tono y la longitud solicitados.
- Traducción-resumen de noticias en inglés al árabe, manteniendo los nombres de marca en alfabeto latino.
- Respuesta a preguntas del lector sobre el contenido de una noticia.
- Declaración explícita de que la respuesta no está en el texto cuando la información no aparece, en lugar de inventarla.
- Conversación multi-turno mediante la plantilla de chat del modelo base incluida en el GGUF.
- Ejecución en dispositivo (on-device) gracias a su tamaño reducido y a las cuantizaciones disponibles.
- Capacidades multilingües limitadas al par árabe-inglés.

## Casos de uso

- Resumen de noticias en aplicaciones móviles: el modelo puede generar un resumen en árabe estándar de un artículo recibido por RSS, con el tono y la longitud que solicite el usuario, ejecutándose localmente en el teléfono sin conexión.
- Traducción-resumen de fuentes en inglés: para lectores arabófonos que consumen medios internacionales, el modelo produce un resumen en árabe de la noticia original, conservando los nombres de marca en latín.
- Pregunta-respuesta sobre una noticia concreta: el lector puede preguntar quién, qué, cuándo o por qué sobre el artículo cargado, y el modelo responde a partir del texto proporcionado.
- Verificación de cobertura informativa: cuando el lector pregunta por un dato que no aparece en la noticia, el modelo indica que no está en el texto, lo que resulta útil para evitar respuestas inventadas en interfaces de lectura.
- Asistente de lectura sin conexión: en entornos con conectividad limitada o por privacidad, el modelo procesa el artículo íntegramente en el dispositivo, sin enviar el texto a servidores externos.
- Filtrado y clasificación de feeds RSS: el modelo puede generar resúmenes breves de cada entrada de un feed para presentarlos en una vista previa antes de que el usuario decida abrir la noticia completa.

## Benchmarks y rendimiento

Evaluación sobre 50 artículos publicados después del entrenamiento, con comprobación automática de formato, idioma, longitud y cifras no presentes en la fuente:

| Tarea | Jais 0.9B base | Este modelo |
|---|---|---|
| Resúmenes | 0% | 74% |
| Cadenas de preguntas | 6% | 58% |
| Indica "no está en la noticia" cuando no lo está | 24% | 98% |
| Responde preguntas que la noticia sí responde | 43% | 71% |
| Peticiones generales | 77% | 73% |
| Total | 18% | 67% |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB para Q8_0 y 0,8 GB para Q4_K_M, incluyendo overhead de contexto.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con al menos 2 GB de memoria libre es suficiente (por ejemplo, GTX 1650, RTX 3050 o superiores).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en iGPU y SoC móviles.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF. El repositorio incluye la plantilla de chat del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| RSSol Jais 3 0.9B (GGUF) | ~0,9B | no disponible | ar, en | Apache 2.0 | GGUF |
| Jais-3-0.9B (base) | ~0,9B | no disponible | ar, en | Apache 2.0 | safetensors |
| Otros modelos árabes pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas especializadas en árabe de tamaño similar no está disponible en la información proporcionada. El principal punto de referencia es el modelo base, sobre el que este ajuste mejora de forma sustancial en las tareas de resumen y pregunta-respuesta (del 18% al 67% en la evaluación conjunta), a costa de una ligera pérdida en peticiones generales (del 77% al 73%).

## Limitaciones y advertencias

- La traducción de árabe a inglés es débil: los nombres pueden deformarse y el significado puede invertirse. Se recomienda priorizar la salida en árabe.
- En ocasiones responde "no mencionado" cuando la noticia sí lo menciona, especialmente en preguntas del tipo "quién está involucrado".
- El conocimiento general y la aritmética son pobres, como en el modelo base. Está diseñado para trabajar sobre el texto que recibe, no desde memoria.
- Un modelo de 0,9B puede distorsionar el significado. Los resúmenes deben tratarse como una lectura rápida y conviene verificar la fuente para cualquier asunto importante.
- El dataset de entrenamiento no se ha publicado, lo que limita la reproducibilidad y el análisis de sesgos.
- No se dispone de información sobre la longitud de contexto soportada, lo que dificulta planificar su uso con artículos muy largos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Jais-3-0.9B por si existieran requisitos adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arabic-lion/rssol-jais3-0.9b-GGUF
- Modelo base: https://huggingface.co/inception42/Jais-3-0.9B
- llama.cpp: https://github.com/ggerganov/llama.cpp
