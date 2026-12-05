# AtesiT/osint-stylometry-model

## Resumen

El modelo `AtesiT/osint-stylometry-model` es un encoder basado en la arquitectura Sentence-BERT (red siamesa) desarrollado por el usuario AtesiT, orientado a la atribución de autoría de textos mediante estilometría. Su función no es generar texto ni responder preguntas, sino transformar cualquier fragmento de texto (publicación, comentario, mensaje de chat, intervención en un foro) en un vector denso que representa el "estilo" o idiolecto del autor, de modo que dos textos del mismo individuo presenten alta similitud coseno aunque traten temas completamente distintos.

El modelo está entrenado para ignorar el contenido semántico y centrarse en la forma: hábitos de puntuación, erratas recurrentes, jerga preferida, patrones de uso de emojis, mezcla de idiomas (ruso e inglés, transliteración, leetspeak) y longitud típica de frase. Esto lo hace relevante para tareas de OSINT, threat intelligence, atribución de ciberamenazas y análisis forense, donde el estilo de escritura es un rasgo difícil de ocultar mediante VPN o Tor.

Con 22.713.216 parámetros totales y un repositorio de 8,1 GB (que incluye pesos en safetensors y exportaciones ONNX), la versión actual es la v11.6, actualizada el 8 de octubre de 2026. La model card está redactada en ruso y declara soporte para ruso e inglés, aunque el campo de idiomas de Hugging Face figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sentence-BERT (red siamesa) sobre encoder BERT |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; no se documentan cuantizaciones GGUF ni int8) |
| Idiomas soportados | ruso e inglés (segun la model card); el campo de idiomas de Hugging Face figura como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT adaptado mediante la arquitectura Sentence-BERT con una red siamesa: dos ramas comparten pesos y producen embeddings que se comparan por similitud coseno. El objetivo de entrenamiento declarado es el aprendizaje contrastivo, de forma que los textos del mismo autor se acerquen en el espacio vectorial y los de autores distintos se alejen, independientemente del tema tratado. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación principal reside en el objetivo de entrenamiento centrado en la forma y no en el contenido: el modelo aprende a representar rasgos de idiolecto como puntuación, erratas, jerga, emojis, mezcla de idiomas y longitud de frase. La model card menciona explícitamente la preparación para inferencia en ONNX sobre CPU en milisegundos, lo que sugiere que se ha optimizado la exportación del grafo para despliegues ligeros sin GPU.

## Capacidades

- Generación de embeddings de texto orientados a similitud estilística, no a similitud semántica.
- Atribución de autoría: comparación de un texto anónimo contra un conjunto de perfiles estilísticos conocidos.
- Detección de cuentas vinculadas: agrupación de publicaciones de distintos canales o foros que podrían pertenecer al mismo autor.
- Análisis de idiolecto multilingüe con mezcla de ruso e inglés, incluyendo transliteración y leetspeak.
- Soporte de inferencia en CPU mediante ONNX, con latencias del orden de milisegundos según la model card.
- Integración con la librería sentence-transformers y con Text Embeddings Inference (endpoints compatibles).
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento; es un modelo de representación, no un LLM generativo.
- No soporta visión ni audio.

## Casos de uso

- Desanonimización de canales de Telegram y cuentas de foros: se generan embeddings de los mensajes de cada canal y se comparan entre sí para construir un grafo de similitud que priorice qué cuentas investigar como posibles administradas por la misma persona.
- Atribución de filtraciones y dumps en ciberinteligencia: se mantiene una base de perfiles estilísticos de actores ya atribuidos y se compara cada nuevo anuncio de venta de datos o acceso contra esa base para obtener una puntuación probabilística de pertenencia a un grupo conocido.
- Detección de compromiso de cuenta: si el estilo de los mensajes de una cuenta corporativa cambia bruscamente respecto a su perfil histórico, la baja similitud coseno con los embeddings previos puede señalar una suplantación o un acceso no autorizado.
- Análisis forense de comunicaciones: agrupación de mensajes anónimos recibidos en una investigación para estimar cuántos autores distintos hay detrás y qué mensajes comparten origen.
- Monitorización de comunidades en dark web: procesamiento por lotes de publicaciones de foros para agrupar hilos y usuarios por estilo, reduciendo el volumen que un analista debe revisar manualmente.
- Verificación de autoría en contextos académicos o periodísticos: comparación de textos atribuidos a una firma con su corpus previo para detectar ghostwriting o suplantaciones.
- Enriquecimiento de pipelines de threat intelligence: el modelo actúa como etapa de embeddings dentro de un sistema mayor que indexa y agrupa textos de fuentes abiertas, aprovechando la exportación ONNX para ejecutarse en CPU sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Metrica | Valor |
|---|---|---|
| Author attribution / stylometry | Accuracy | 0,7567 |
| Author attribution / stylometry | F1 Score | 0,7727 |
| Author attribution / stylometry | ROC AUC | 0,9437 |

No se han publicado en la información disponible resultados comparativos con otros modelos en tareas estándar como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22,7 millones de parámetros; el repositorio de 8,1 GB incluye múltiples artefactos (safetensors y ONNX), no solo los pesos del modelo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior permite procesar lotes grandes con holgura. En entornos de servidor, una T4 o A10 bastan para despliegues de alto volumen.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU gracias a la exportación ONNX.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (endpoints compatibles), ONNX Runtime en CPU, y contenedores de Hugging Face Endpoints.
- Latencia y throughput: la model card indica inferencia ONNX en CPU en milisegundos por texto; no se publican cifras concretas de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtesiT/osint-stylometry-model | 22,7 M | no disponible | Estilometría y atribución de autoría | MIT | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Similitud semántica general | Apache 2.0 | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | 118 M | 128 tokens | Similitud semántica multilingüe | Apache 2.0 | Hugging Face |
| Modelos de atribución de autoría clásicos (n-gramas, Burrows' Delta) | no aplica | no aplica | Estilometría estadística | variable | Implementaciones académicas |

La comparación con all-MiniLM-L6-v2 es pertinente por tamaño idéntico de parámetros, pero el objetivo es distinto: aquel mide similitud semántica y este mide similitud estilística. No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El modelo está orientado a ruso e inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- No se especifica la longitud máxima de contexto; textos muy largos pueden truncarse y perder señal estilística.
- Riesgo de falsos positivos en la atribución: autores con estilos similares (mismo registro, misma jerga comunitaria) pueden producir embeddings próximos sin ser la misma persona.
- La estilometría tiene implicaciones de privacidad y puede entrar en conflicto con normativas de protección de datos; su uso para desanonimizar personas sin base legal es problemático.
- Aunque la licencia es MIT y permite uso comercial, la responsabilidad ética y legal del uso forense recae en el implementador.
- La model card está redactada en ruso, lo que puede dificultar la revisión por parte de equipos que no dominen ese idioma.
- No es un modelo generativo: no puede producir explicaciones ni justificar sus puntuaciones de similitud por sí mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtesiT/osint-stylometry-model
- Documentación de sentence-transformers: https://www.sbert.net/
- Repositorio de Sentence Transformers: https://github.com/UKPLab/sentence-transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- ONNX Runtime: https://onnxruntime.ai/
