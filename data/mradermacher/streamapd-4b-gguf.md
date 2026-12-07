# mradermacher/StreamAPD-4B-GGUF

## Resumen

StreamAPD-4B es un modelo multimodal de vídeo en streaming desarrollado originalmente por Alexislhb, orientado a la interacción proactiva en tiempo real con flujos de vídeo continuos. La versión aquí descrita es una cuantización GGUF realizada por mradermacher sobre el modelo base Alexislhb/StreamAPD-4B, pensada para facilitar el despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo cuenta con 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y se distribuye bajo licencia Apache 2.0.

La propuesta central del modelo es el procesamiento de vídeo en streaming con capacidad de interacción proactiva: en lugar de limitarse a responder ante una pregunta puntual sobre un fotograma, el modelo está diseñado para mantener contexto sobre un flujo de vídeo continuo y decidir cuándo intervenir. Esto lo sitúa en la categoría de los video-LLM orientados a agentes y asistencia en tiempo real, un nicho con pocas alternativas abiertas de este tamaño.

La relevancia de esta ficha radica en que ofrece una vía práctica de despliegue: al estar cuantizado en GGUF con múltiples niveles (desde Q2_K de 2,1 GB hasta f16 de 8,5 GB), permite ejecutar un modelo multimodal de vídeo en GPUs de consumo. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada, por lo que varios apartados de esta ficha se marcan explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de vídeo, video-LLM) |
| Parámetros totales | 4.205.751.296 (~4,2 B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj en f16 y Q8_0 |
| Idiomas soportados | inglés (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Los metadatos y etiquetas indican que se trata de un modelo multimodal de vídeo (video-llm, streaming-video, multimodal) con capacidad de interacción proactiva (proactive-interaction). El repositorio incluye un componente multimodal separado (mmproj) en formato GGUF, lo que confirma la presencia de un codificador visual acoplado al modelo de lenguaje, típico de los video-LLM que combinan un encoder de visión con un LLM de base.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La cuantización realizada por mradermacher es de tipo estático (quantize_version 2, output_tensor_quantised 1, convert_type hf), y el autor señala que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicación. No se han documentado innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) en la información accesible.

## Capacidades

- Procesamiento de vídeo en streaming: el modelo está diseñado para trabajar sobre flujos de vídeo continuos, no solo sobre imágenes o clips aislados.
- Interacción proactiva: puede decidir cuándo intervenir o responder sin una pregunta explícita, según la etiqueta proactive-interaction.
- Comprensión multimodal: combina entrada visual (a través del componente mmproj) con generación de texto.
- Conversación multi-turno: etiquetado como conversational en Hugging Face.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la interacción proactiva sugiere cierto comportamiento tipo agente, pero no se detalla.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Asistencia en directo sobre retransmisiones: el modelo puede analizar un flujo de vídeo continuo (por ejemplo, una emisión en directo) y generar comentarios o alertas proactivas cuando detecta eventos relevantes, aprovechando su naturaleza de streaming-video.
- Vigilancia y monitorización inteligente: integrado en un pipeline de cámaras, puede procesar el vídeo en tiempo real y emitir descripciones o avisos textuales ante situaciones concretas, sin necesidad de un operador que formule preguntas.
- Accesibilidad para personas con discapacidad visual: descripción proactiva y contextualizada de lo que ocurre en un vídeo en directo, gracias a la combinación de encoder visual y LLM.
- Moderación de contenido en plataformas de vídeo: análisis continuo de emisiones para detectar y describir contenido inapropiado, con intervención automática cuando se supera un umbral.
- Asistente para clases o reuniones retransmitidas: seguimiento de una sesión en vídeo y generación de resúmenes o intervenciones puntuales sobre lo expuesto, apoyándose en la conversación multi-turno.
- Prototipado de agentes de vídeo en investigación: al ser un modelo de 4,2 B con cuantizaciones ligeras (Q4_K_M de 2,8 GB), sirve como base accesible para experimentar con interacción proactiva en entornos de laboratorio con GPUs de consumo.
- Análisis de vídeo industrial: supervisión de líneas de producción o procesos donde el modelo describe anomalías en el flujo de vídeo y genera avisos en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~2,1 GB; Q4_K_M ~2,8 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. Añadir aproximadamente 0,5-0,8 GB para el componente mmproj.
- GPU recomendadas: para cuantizaciones Q4-Q5 basta una GPU de consumo con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070). Para Q8_0 o f16 se recomienda 8-12 GB (RTX 4070, RTX 3080) o GPUs de datacenter (A100, H100) si se busca máximo throughput.
- ¿Cabe en GPU de consumo? Sí, en la mayoría de tarjetas con 6 GB o más usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es de transformers, por lo que también puede usarse en su formato original con dicha librería.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StreamAPD-4B (esta ficha) | ~4,2 B | no disponible | Vídeo en streaming, interacción proactiva | Apache 2.0 | GGUF + safetensors |
| Modelos video-LLM abiertos de tamaño similar | no disponible | no disponible | Vídeo general | variable | variable |

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa rigurosa con alternativas concretas de la misma categoría. Se indica "no disponible" para evitar datos no verificados.

## Limitaciones y advertencias

- Idiomas: la model card del modelo base declara únicamente inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide planificar con precisión el procesamiento de secuencias de vídeo largas.
- Sesgos: no se documentan sesgos conocidos, pero al ser un modelo entrenado sobre datos no especificados, es probable que herede sesgos de su corpus; no hay información para cuantificarlos.
- Alucinación: como todo LLM, puede generar descripciones o afirmaciones incorrectas sobre el contenido del vídeo; en aplicaciones críticas (vigilancia, accesibilidad) conviene validar las salidas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento podrían tener restricciones adicionales no detalladas; conviene revisar la ficha del modelo original.
- Producción: la ausencia de benchmarks y de documentación sobre el entrenamiento dificulta evaluar su fiabilidad; se recomienda validación propia antes de desplegarlo.
- Cuantizaciones: las versiones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M como equilibrio velocidad/calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/StreamAPD-4B-GGUF
- Modelo base: https://huggingface.co/Alexislhb/StreamAPD-4B
- Página de descargas del cuantizador: https://hf.tst.eu/model#StreamAPD-4B-GGUF
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
