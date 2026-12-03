# Hansda/Julia-2-Flash-GGUF

## Resumen

Julia-2-Flash es un modelo de decisión multimodal desarrollado por Supersonic Labs, diseñado para responder preguntas estructuradas sobre texto, JSON, imágenes, audio y llamadas en streaming. A diferencia de un LLM generativo convencional, el modelo emite una lectura de decisión sobre un conjunto de opciones predefinidas, lo que lo orienta a tareas de clasificación zero-shot y enrutamiento. El paquete que nos ocupa, publicado por el usuario Hansda, es una conversión a formato GGUF del modelo original, preservando los tensores cuantizados y las tablas de escala del publicado por el autor.

El modelo base cuenta con aproximadamente 613,9 millones de parámetros, lo que lo sitúa en la gama compacta y permite su ejecución en hardware modesto. La arquitectura combina un tronco de texto de precisión mixta con una torre de imagen y una torre de audio, todo empaquetado en un único fichero GGUF de unos 657,9 MB. La licencia Apache 2.0 facilita su uso comercial.

La relevancia de esta ficha radica en que el paquete GGUF permite ejecutar el modelo localmente mediante un runtime Python específico (no es compatible con llama.cpp ni Ollama), manteniendo la fidelidad numérica del original con una tolerancia de 1e-6 en las pruebas de humo. Es, por tanto, una opción para pipelines de decisión multimodal on-premise con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con tronco de texto de precisión mixta, torre de imagen y torre de audio |
| Parametros totales | 613.904.644 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta nativa (los pesos originales ya vienen cuantizados; el GGUF preserva esa precisión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único Julia-2-Flash-Native.gguf, 657.884.512 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con tres componentes diferenciados: un tronco de texto de precisión mixta, una torre de visión para procesar imágenes y una torre de audio que permite tanto el procesamiento offline como la captura en streaming mediante `open_live()`. El modelo no genera texto libre, sino que produce una lectura de decisión (decision readout) sobre un conjunto de preguntas estructuradas con opciones predefinidas, lo que lo asemeja a un clasificador zero-shot multimodal.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El paquete GGUF no introduce cambios en los pesos: los tensores cuantizados y las tablas de escala se preservan byte a byte respecto al modelo original de Supersonic Labs. La validación realizada por el autor del paquete compara cada tensor del GGUF con su shard original y reporta coincidencias de probabilidad dentro de 1e-6 en pruebas de humo de texto, imagen, audio offline y audio en vivo, aunque el alcance de la validación se limita a esas entradas de prueba.

## Capacidades

- Clasificación zero-shot sobre texto y JSON mediante preguntas estructuradas con opciones.
- Procesamiento de imágenes a través de la torre de visión (preguntas sobre contenido visual).
- Procesamiento de audio offline y en streaming en vivo mediante `open_live()`.
- Respuesta a preguntas de opción múltiple en dominios como biología, negocios, química, informática, matemáticas o humanidades (según los benchmarks reportados).
- Razonamiento sobre gráficos y figuras (evaluado en CharXiv).
- Tareas de interacción web y selección de elementos en capturas de pantalla (evaluado en Mind2Web).
- Carga en modo solo texto mediante `modalities=("text",)` para reducir requisitos de memoria.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM generativos.

## Casos de uso

- Clasificación de documentos empresariales: el modelo puede recibir un texto o JSON y responder preguntas de decisión tipo "¿está pagada la factura?" con opciones predefinidas, integrándose en flujos de validación documental.
- Enrutamiento de tickets de soporte: dado un mensaje de cliente, el modelo decide entre categorías predefinidas sin necesidad de generar texto, lo que reduce latencia y coste frente a un LLM generativo.
- Verificación de formularios y extracción de decisiones: sobre entradas JSON, permite responder preguntas booleanas o de elección múltiple para validar campos antes de enviarlos a un sistema posterior.
- Análisis de capturas de pantalla en automatización web: la torre de visión permite seleccionar el siguiente elemento de una interfaz a partir de una captura, útil en pruebas E2E y agentes de navegación.
- Moderación y triaje de audio en streaming: con `open_live()`, el modelo puede clasificar llamadas o fragmentos de audio en tiempo real para detectar categorías predefinidas.
- Respuesta a preguntas sobre gráficos y figuras: en informes financieros o dashboards, el modelo puede decidir entre opciones sobre tendencias y valores representados visualmente.
- Evaluación de calidad en pipelines de datos: clasificación zero-shot de muestras de texto o imagen según criterios definidos por el equipo, sin entrenamiento adicional.

## Benchmarks y rendimiento

Resultados reportados por el autor del paquete GGUF sobre el build nativo de precisión mixta, evaluados con Jev Decision Index 0.3 (15.771 casos de opción múltiple):

| Benchmark | Casos | Precisión (Native) |
|---|---|---|
| MMLU-Pro | 12.032 | 26,13% |
| GPQA Diamond | 196 | 24,49% |
| CV-Bench | 2.038 | 66,68% |
| Mind2Web | 973 | 41,73% |
| CharXiv | 532 | 54,89% |

Desglose parcial por materia en MMLU-Pro: Biología 50,91% (717 casos), Negocios 25,60% (789), Química 21,11% (1.132), Informática (datos truncados en la información disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa aproximadamente 658 MB, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más; en CPU también es viable dado el tamaño.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). No requiere aceleradores de gama alta.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales con 4 GB o más.
- Opciones de despliegue: exclusivamente mediante el runtime Python propio del paquete (`runtime/julia2.py` con la clase `Runtime`). No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que el modelo no es un LLM generativo estándar y requiere el tokenizador, preprocesado y formato de pregunta originales.
- Dependencias: `gguf`, `torch`, `safetensors`, `tokenizers`, `numpy`, `pillow`, `soundfile`, `scipy`. Es necesario descomprimir `tokenizer/tokenizer.json.gz` antes de ejecutar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión multimodal con torres de texto, imagen y audio) en la documentación consultada. Los benchmarks reportados (MMLU-Pro 26,13%, GPQA Diamond 24,49%) corresponden a un modelo de 614M de parámetros y no son directamente comparables con LLM generativos de mayor tamaño. Se indica "no disponible" para una comparativa rigurosa.

## Limitaciones y advertencias

- El modelo no es un LLM generativo: no produce texto libre, sino lecturas de decisión sobre opciones predefinidas. No debe emplearse para generación de texto, código o diálogo abierto.
- El rendimiento en MMLU-Pro (26,13%) y GPQA Diamond (24,49%) es bajo en términos absolutos, coherente con su tamaño de 614M de parámetros; no es adecuado para tareas de razonamiento complejo.
- La validación del paquete GGUF se limita a pruebas de humo; no se ha validado exhaustivamente sobre todos los casos posibles.
- No se documentan los idiomas soportados; no hay garantía de comportamiento correcto en castellano ni en otros idiomas distintos del inglés.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinación: al tratarse de un modelo de decisión, el riesgo se manifiesta como selección de opciones incorrectas, especialmente en dominios fuera de su distribución de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base pertenece a Supersonic Labs y se recomienda verificar los términos del modelo original.
- El despliegue requiere el runtime Python específico del paquete; no es compatible con herramientas estándar de inferencia como llama.cpp u Ollama, lo que limita su integración en infraestructuras existentes.
- El repositorio tiene 317 descargas y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hansda/Julia-2-Flash-GGUF
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-2-Flash
- Descarga directa del GGUF nativo: https://huggingface.co/Hansda/Julia-2-Flash-GGUF/resolve/main/Julia-2-Flash-Native.gguf?download=true
- Kit de evaluación Jev Decision Index: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
- Repositorio GPQA: https://github.com/idavidrein/gpqa
- Dataset CV-Bench: https://huggingface.co/datasets/nyu-visionx/CV-Bench/tree/bc284db50d036958861cb60cdd7b77612052ce0d
- Dataset Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web/tree/1b4c6a8cf9f77b7a5e0d641959935c80c4a05889
- Dataset CharXiv: https://huggingface.co/datasets/princeton-nlp/CharXiv/tree/f441eb632fc62f6f777830a0f47619e6e86459b0
