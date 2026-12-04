# 1lock/gemma4-31b-l2

## Resumen

1lock/gemma4-31b-l2 es un ajuste fino (finetune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario 1lock en Hugging Face. El modelo se distribuye con la librería transformers en formato safetensors y está etiquetado para la tarea image-text-to-text, es decir, entrada multimodal de imagen y texto con salida de texto. Cuenta con 31.273.088.876 parámetros totales y un repositorio de 62,6 GB, lo que concuerda con pesos en precisión de 16 bits.

La model card es extremadamente escasa: se limita a declarar la licencia apache-2.0, el modelo base y una nota de que se trata de un derivado modificado distribuido bajo la licencia del modelo original. No se documentan datos de entrenamiento, arquitectura interna, idiomas soportados ni resultados de evaluación. Esto limita seriamente la evaluación técnica del modelo y obliga a tratar cualquier dato no confirmado como no disponible.

Por su tamaño (31B) y su naturaleza multimodal, el modelo se sitúa en la categoría de modelos de gran porte que requieren hardware de gama alta para inferencia. Su relevancia es limitada en el ecosistema open source dado el escaso número de descargas (10) y la ausencia de documentación, pero puede interesar a quienes ya trabajen con el modelo base karpo-decision-31B y busquen una variante ajustada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como gemma4; detalles no documentados) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. La etiqueta `gemma4` sugiere una base de la familia Gemma, y la etiqueta de pipeline `image-text-to-text` indica capacidades multimodales de entrada, pero la model card no detalla si se trata de un transformer denso, un modelo con atención multimodal o una arquitectura híbrida. Tampoco se documenta el proceso de ajuste fino: no hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

El modelo base declarado es MachinePulseAI/karpo-decision-31B, y la única información adicional es que se trata de un derivado modificado distribuido bajo la licencia del modelo original. No se especifica qué tipo de modificación se aplicó ni con qué objetivos.

## Capacidades

- Generación de texto a partir de entradas multimodales de imagen y texto (según la etiqueta de pipeline image-text-to-text).
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere despliegue mediante infraestructura de inferencia gestionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): la visión se infiere de la etiqueta de pipeline, pero no está documentada en la model card.

## Casos de uso

- Análisis de documentos con imagen y texto: el modelo puede recibir una imagen (por ejemplo, un formulario escaneado o una captura de pantalla) junto con una pregunta en texto y generar una respuesta, aprovechando su naturaleza image-text-to-text.
- Asistentes conversacionales multimodales: gracias a la etiqueta conversational, puede emplearse en interfaces de chat que combinen imágenes y texto, como soporte técnico que reciba capturas de errores.
- Experimentación sobre el modelo base karpo-decision-31B: útil para investigadores que quieran comparar el comportamiento del finetune frente al modelo original en tareas de decisión o razonamiento.
- Prototipado de pipelines de visión-lenguaje: al estar en formato safetensors y librería transformers, se integra directamente en flujos de trabajo con la API de transformers para tareas de image-to-text.
- Evaluación de derivados comunitarios: sirve como caso de estudio de finetunes publicados sin documentación, para analizar qué información falta y cómo afecta a la reproducibilidad.
- Despliegue en endpoints compatibles: la etiqueta endpoints_compatible permite probar el modelo en servicios de inferencia gestionada sin necesidad de aprovisionar GPU propia, útil para pruebas de concepto rápidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31.273 millones de parámetros, en precisión de 16 bits se requieren aproximadamente 62,5 GB solo para los pesos, más memoria para el contexto y las activaciones. En cuantización de 8 bits, en torno a 31 GB; en 4 bits, en torno a 16 GB, aunque estas cuantizaciones no están documentadas por el autor.
- GPU recomendadas: para 16 bits, A100 80 GB, H100 80 GB o múltiples GPU de 24-48 GB con paralelismo de tensor. Para 8 bits, una A100 40 GB o dos RTX 4090. Para 4 bits, potencialmente una RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: solo con cuantizaciones agresivas (4 bits) y siempre que se genere la cuantización, ya que el repositorio solo publica safetensors.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI si el modelo es compatible con sus implementaciones, llama.cpp/Ollama solo si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 1lock/gemma4-31b-l2 | 31,3B | no disponible | apache-2.0 | Hugging Face, 10 descargas |
| MachinePulseAI/karpo-decision-31B (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Gemma 2 27B (referencia de la familia Gemma) | 27B | 8K | Gemma license | Amplia |
| Qwen2.5-VL 32B (referencia multimodal de tamaño similar) | 32B | 128K | Apache 2.0 | Amplia |

La comparación con alternativas consolidadas es desfavorable en términos de documentación y adopción: tanto Gemma 2 27B como Qwen2.5-VL 32B cuentan con model cards detalladas, benchmarks publicados y amplio soporte en herramientas de inferencia, mientras que este modelo carece de todos esos elementos. Los datos del modelo base y de las alternativas deben verificarse en sus respectivas fichas, ya que aquí solo se incluyen como referencia de categoría.

## Limitaciones y advertencias

- Ausencia total de documentación: no se describen datos de entrenamiento, arquitectura, idiomas ni evaluación, lo que impide valorar su calidad y reproducibilidad.
- Riesgo de sesgos desconocido: al no documentarse la composición del dataset, no es posible identificar sesgos de género, raza, idioma o dominio.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado en este caso por falta de benchmarks.
- Limitaciones de contexto e idioma: no disponibles; no se puede confirmar la ventana de contexto ni qué idiomas maneja con solvencia.
- Licencia apache-2.0: permite uso comercial, pero la model card advierte de que se trata de un derivado modificado del modelo base y remite a la licencia del upstream; conviene verificar la licencia de MachinePulseAI/karpo-decision-31B antes de un uso comercial.
- Adopción muy baja (10 descargas, 0 likes) y fecha de creación futura en los metadatos, lo que sugiere poca validación por parte de la comunidad.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1lock/gemma4-31b-l2
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
