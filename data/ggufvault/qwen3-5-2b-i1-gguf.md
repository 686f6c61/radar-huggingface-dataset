# ggufvault/Qwen3.5-2B-i1-GGUF

## Resumen

Qwen3.5-2B-i1-GGUF es una recolección de pesos cuantizados en formato GGUF del modelo multimodal Qwen3.5-2B de Alibaba Qwen, publicada por ggufvault el 15 de diciembre de 2026. El modelo base es un image-text-to-text de 2.270 millones de parámetros (según la model card; los metadatos del Hub reportan 1.942.653.248 parámetros de pesos completos) construido sobre la arquitectura Qwen3_5ForConditionalGeneration, con soporte de visión mediante proyector mmproj y plantilla ChatML lista para razonamiento.

La propuesta de esta publicación es ofrecer cuantizaciones iMatrix (IQ4_NL, IQ4_XS e IQ3_M) calibradas con el corpus bartowski_v6, que mezcla chat multi-turno, llamada a herramientas, código y razonamiento matemático. El objetivo es ejecutar un modelo multimodal de 2B en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin depender de GPU de centro de datos.

Su relevancia actual reside en que combina tres elementos poco habituales en un 2B: entrada de imagen y vídeo, plantilla de herramientas integrada y pesos cuantizados con protección de tensores, todo bajo licencia Apache-2.0, lo que facilita su integración comercial y su uso como base para agentes ligeros en local.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de visión mmproj) |
| Parametros totales | 2,27B según model card (1.942.653.248 en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en el repositorio hermano ggufvault/Qwen3.5-2B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) más mmproj para visión |

Otros datos relevantes: plantilla de chat ChatML (Qwen / Thinking-Ready) de 7.755 caracteres, compatible con `--jinja`; tokens de parada `<|im_end|>` y `<|im_start|>`; tamaño del repositorio 4,1 GB; pipeline image-text-to-text; biblioteca transformers.

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto, imágenes y vídeo. La plantilla Jinja2 embebida en el GGUF incluye etiquetas especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, lo que confirma dos torres de entrada visual (imagen y vídeo) canalizadas por un módulo mmproj que acompaña a los ficheros GGUF. El modelo se distribuye con linaje Qwen/Qwen3.5-2B-Base y una variante instruct lista para conversación y herramientas.

Esta publicación no entrena el modelo: cuantiza los pesos mediante llama.cpp con el método iMatrix, que aplica una matriz de importancia ponderada para asignar más precisión a las capas sensibles. El perfil de cuantización es tensor-protected (`sota_protect`) con corpus de referencia `bartowski_v6`, una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibración se ejecutó con `--chunks 40` y `--chunk 512`, unos 20.480 tokens. No se detallan en la información disponible el número de tokens de preentrenamiento, la composición del dataset original ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Comprensión de imágenes (image-text-to-text) mediante proyector mmproj y etiquetas de visión.
- Soporte de entrada de vídeo según la plantilla Jinja2 incluida.
- Llamada a herramientas y funciones con el formato `<tool_call>` documentado en la model card.
- Razonamiento tipo thinking-ready: la plantilla se etiqueta como "Thinking-Ready", aunque la etiqueta concreta de razonamiento no se detalla en la información disponible.
- Generación de código, reforzada parcialmente por la presencia de `python_code_instructions_18k_alpaca` en el corpus de calibración.
- Razonamiento matemático de cadena de pensamiento, con `gsm8k` en el corpus de calibración.
- Despliegue en agentes multi-paso y pipelines con herramientas, gracias a la plantilla de función integrada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal en local: el modelo puede recibir capturas o fotos del cliente junto al texto de la consulta y responder en la misma conversación, ejecutándose en Ollama o LM Studio sin enviar datos a la nube.
- Extracción de información de imágenes: transcripción y estructuración de recibos, etiquetas o formularios mediante prompts ChatML con la etiqueta `<|image_pad|>`, útil en aplicaciones de escritorio para privacidad de datos.
- Agentes ligeros con llamada a funciones: integración con la plantilla `<tool_call>` para consultar calendarios, bases de datos o APIs internas desde un asistente de 2B en un portátil.
- Asistente de programación con contexto de capturas: combinar imagen de un error de interfaz o consola con código Python para generar correcciones, aprovechando el corpus de código de la calibración.
- Educación y tutoría de matemáticas: el modelo puede resolver problemas paso a paso y explicar diagramas o figuras aportadas como imagen, con coste cero de inferencia en GPU de consumo.
- Moderación y descripción de contenido visual en pipelines CI: procesado por lotes de capturas de pantalla de pruebas automatizadas para describir fallos visuales, ejecutando llama.cpp con cuantización IQ4_XS.
- Prototipado de asistentes de vídeo: la plantilla admite `<|video_pad|>`, lo que permite prototipar preguntas sobre clips cortos antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye la etiqueta `eval-results` y cita `gsm8k` como parte del corpus de calibración, pero no se aportan puntuaciones numéricas ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con IQ4_NL o IQ4_XS, el peso ronda 1,2-1,4 GB; con IQ3_M, algo menos de 1 GB. Hay que sumar aproximadamente 0,5-1 GB para el proyector mmproj y la caché KV; se estima un uso total de 2-3 GB en cuantización de 4 bits.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o cualquier GPU con 6 GB o más pueden ejecutar el modelo con margen amplio; en GPU de centro de datos (A100, H100) el modelo queda sobredimensionado y es mejor optar por variantes mayores de Qwen3.5.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o más (GTX 1650 4 GB, RTX 3050, RTX 4060 Laptop), así como en placas Apple Silicon con 8 GB unificados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers; el repositorio se marca como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-i1-GGUF (esta publicación) | 2,27B | no disponible | Sí (imagen y vídeo) | Apache-2.0 | GGUF IQ4_NL/IQ4_XS/IQ3_M |
| Qwen/Qwen3.5-2B | 2,27B | no disponible | Sí | Apache-2.0 | Pesos originales en transformers |
| ggufvault/Qwen3.5-2B-GGUF | 2,27B | no disponible | Sí | Apache-2.0 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Qwen/Qwen3.5-2B-Base | no disponible | no disponible | no disponible | Apache-2.0 | Pesos base pre-instruct |

La diferenciación entre ambos repositorios GGUF es el esquema de cuantización: iMatrix ponderado con protección de tensores frente a K-quants estáticos. No se dispone de datos de rendimiento que permitan comparar la calidad entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un modelo base de Qwen, es previsible heredar los sesgos del dataset original, aunque no están documentados aquí.
- Riesgo de alucinación: inherente a un modelo de 2B; su tamaño limita la fiabilidad en tareas factuales o de razonamiento largo, y conviene validar salidas en producción.
- Limitaciones de contexto e idioma: ni la ventana de contexto ni la lista de idiomas figuran en la información disponible, por lo que no se puede garantizar el comportamiento en conversaciones largas o en idiomas distintos del inglés y el chino.
- Cuantización agresiva: IQ3_M reduce calidad de forma notable y puede degradar el razonamiento y la llamada a funciones; para producción con herramientas se recomienda IQ4_XS o superior.
- Necesidad de mmproj: los ficheros GGUF de texto no procesan imágenes por sí solos; hay que descargar el proyector mmproj del mismo repositorio y cargarlo con la opción correspondiente de llama.cpp u Ollama.
- Trazabilidad del empaquetado: el modelo procede de un cuantizador de terceros (ggufvault), no del propio Qwen; conviene verificar con exponentes frente a los pesos originales antes de uso crítico.
- Licencia Apache-2.0: permite uso comercial y modificación; no obstante, la licencia original y las condiciones de Qwen3.5-2B deben revisarse individualmente.
- Formato de llamada a herramientas: la plantilla incluida en el GGUF puede diferir de la del repositorio oficial de Qwen; si se integra con frameworks que parsean `<tool_call>`, hay que comprobar la compatibilidad del parser.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-2B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio hermano con K-quants estáticos: https://huggingface.co/ggufvault/Qwen3.5-2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración citados: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca`
