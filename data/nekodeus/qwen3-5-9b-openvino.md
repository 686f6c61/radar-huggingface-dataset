# Nekodeus/qwen3.5-9b-openvino

## Resumen

Qwen3.5-9B OpenVINO (INT4) es una conversión del modelo multimodal Qwen/Qwen3.5-9B al formato OpenVINO IR con cuantización de pesos a INT4, publicada por el usuario Nekodeus. El modelo base es un vision-language model de 9.000 millones de parámetros de la familia Qwen3.5, desarrollado por Alibaba Qwen, y esta conversión tiene como objetivo permitir la inferencia sobre CPU mediante el runtime de OpenVINO y el stack optimum-intel.

La relevancia de esta ficha reside en que demuestra el flujo de exportación de un VLM de 9B a OpenVINO con cuantización INT4 usando exclusivamente CPU (un kernel de Kaggle sin GPU), lo que reduce el peso total del artefacto a aproximadamente 6,24 GB. Esto abre la puerta a desplegar tareas de image-text-to-text en hardware sin acelerador dedicado, un escenario habitual en entornos de borde y estaciones de trabajo sin GPU.

La conversión se realizó con optimum-intel 2.4.0, openvino 2026.5.1 y transformers 5.15.1, y genera seis submodelos IR (lenguaje, MTP, embeddings de texto, embeddings de visión con posición y merger, tokenizer y detokenizer). No se dispone de información publicada sobre el entrenamiento del modelo base ni sobre benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), vision-language model |
| Parametros totales | 9B (según model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 weight-only (NNCF); activaciones según el trazado original |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (6 submodelos: language, MTP, text embeddings, vision embeddings +pos +merger, tokenizer, detokenizer); tamano total ~6,24 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un modelo de la clase Qwen3_5ForConditionalGeneration con arquitectura transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text). La conversión separa el grafo en seis submodelos IR: el modelo de lenguaje, un submodelo MTP, los embeddings de texto, los embeddings de visión (con posición y merger), el tokenizer y el detokenizer. La cuantización aplicada es weight-only INT4 mediante NNCF, manteniendo las activaciones tal y como se trazaron durante la exportación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas del modelo base (como decodificación especulativa o atención lineal) en la información proporcionada. La única innovación documentada en esta ficha es el propio proceso de exportación: conversión a OpenVINO IR con cuantización INT4 realizada íntegramente en CPU con optimum-cli.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Procesamiento multimodal: el pipeline acepta imágenes junto con prompts de texto mediante el processor y la plantilla de chat incluida (chat_template.jinja).
- Conversación multi-turno: la model card incluye plantilla de chat y ejemplo con mensajes estructurados por rol.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara lista de idiomas.
- Capacidades especiales (thinking mode, audio, etc.): no disponible. Se menciona un submodelo MTP, pero no se detalla su función.

## Casos de uso

- Descripción automática de imágenes en catálogos de producto: el modelo recibe la imagen y un prompt de texto y genera una descripción; su formato OpenVINO INT4 permite ejecutarlo en servidores sin GPU para procesar lotes de imágenes de e-commerce.
- Accesibilidad: generación de texto alternativo para imágenes en aplicaciones web, usando el pipeline image-text-to-text sobre CPU en el propio servidor de aplicaciones.
- Moderación de contenido visual asistida: clasificación y descripción de imágenes subidas por usuarios, con el modelo ejecutándose en CPU para reducir costes de infraestructura.
- Extracción de información de documentos escaneados: preguntas sobre capturas o fotos de documentos, aprovechando la entrada multimodal y la plantilla de chat para formatear la consulta.
- Prototipado e investigación en entornos sin GPU: validación de pipelines VLM en portátiles o estaciones de trabajo CPU-only, gracias al tamaño de ~6,24 GB y al soporte de optimum-intel.
- Despliegue en borde con OpenVINO GenAI: integración mediante VLMPipeline en C++ sobre dispositivo CPU para aplicaciones de visión en entornos con recursos limitados.
- Asistente visual conversacional: diálogo multi-turno sobre una o varias imágenes usando la plantilla de chat incluida en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente, ya que la conversión está pensada para CPU; el artefacto pesa ~6,24 GB en INT4.
- GPU recomendadas: no disponible; la model card no documenta despliegue en GPU para esta conversión.
- ¿Cabe en GPU de consumo? No disponible; el formato OpenVINO IR con INT4 podría caber en GPUs con 8 GB o más, pero no se confirma en la información proporcionada.
- Opciones de despliegue: optimum-intel (OVModelForImageTextToText), OpenVINO GenAI (VLMPipeline en C++ sobre CPU), y el flujo de reproducción con optimum-cli export openvino.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nekodeus/qwen3.5-9b-openvino | 9B | no disponible | OpenVINO IR INT4 | apache-2.0 | Conversión CPU-only, VLM |
| Qwen/Qwen3.5-9B | 9B | no disponible | safetensors (original) | no disponible en la información | Modelo base del que deriva esta conversión |
| Alternativas VLM de ~9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de la misma categoría más allá del modelo base.

## Limitaciones y advertencias

- La cuantización INT4 weight-only puede degradar la calidad de las respuestas frente al modelo base en FP16/BF16; no se documenta la magnitud de esa degradación.
- No se especifican sesgos conocidos del modelo base ni de la conversión.
- Riesgo de alucinación inherente a los modelos generativos multimodales; no se documenta mitigación específica.
- No se declara la longitud de contexto soportada, lo que impide planificar cargas con prompts largos.
- No se declara la lista de idiomas soportados; el rendimiento en castellano no está verificado.
- La licencia es apache-2.0 según la model card, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por la comunidad.
- La conversión se generó en un kernel de Kaggle CPU-only; no se documentan pruebas de latencia ni de estabilidad en producción.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse para pipelines que dependan de esas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nekodeus/qwen3.5-9b-openvino
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- optimum-intel: no disponible en la información proporcionada
- OpenVINO GenAI: no disponible en la información proporcionada
- Papers, blogs o demos adicionales: no disponible en la información proporcionada
