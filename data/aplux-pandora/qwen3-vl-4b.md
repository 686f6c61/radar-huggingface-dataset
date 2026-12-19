# APLUX-Pandora/Qwen3-VL-4B

## Resumen

Qwen3-VL-4B de APLUX-Pandora es una adaptación del modelo Qwen/Qwen3-VL-4B-Instruct de Alibaba, empaquetada en el formato propietario AIDEM y distribuida junto con un SDK Python (pandora_qwen3_vl) para ejecutarse sobre aceleradores NPU de Qualcomm. El modelo resuelve tareas de imagen-texto-a-texto, incluyendo preguntas sobre texto, imágenes, vídeos offline y flujos de vídeo decodificados por hardware en tiempo real.

La adaptación se centra en el despliegue en el borde: ventana de contexto Multi-CL de 8192 tokens, codificador visual con 5 cubos de relación de aspecto e inyección visual DeepStack de 3 capas. Los archivos se organizan por objetivo de SoC (QCS8550, QCS8625, QCS8275 y QCS9075), lo que permite ejecutar el modelo en plataformas Qualcomm concretas sin instalar QNN por separado.

Su relevancia radica en ofrecer un VLM de 4B parámetros ejecutable en NPU de dispositivos embebidos con soporte de vídeo en streaming, algo poco habitual en el ecosistema open source. La licencia es personalizada (aplux-pandora-model-adaptations) y el repositorio ocupa 27,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) con codificador visual de 5 cubos de relación de aspecto e inyección DeepStack de 3 capas |
| Parametros totales | 4B (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (Multi-CL) |
| Tipos de cuantizacion | No disponible (formato AIDEM específico para NPU Qualcomm) |
| Idiomas soportados | No disponible |
| Licencia | aplux-pandora-model-adaptations (los archivos originales conservan Apache-2.0) |
| Formato de pesos | AIDEM (cargado por SDK pandora_qwen3_vl); objetivos por SoC: qcs8550_qnn248, qcs8625_qnn248, qcs8275_qnn248, qcs9075_qnn248 |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-VL-4B-Instruct, un VLM de tipo transformer con codificador visual y modelo de lenguaje acoplados. La adaptación de APLUX añade un codificador visual con 5 cubos de relación de aspecto (para cubrir distintas proporciones de imagen sin recortes agresivos) y una inyección visual DeepStack de 3 capas, que introduce características visuales en varias profundidades del modelo de lenguaje. La ventana de contexto es de 8192 tokens en configuración Multi-CL.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la adaptación. El modelo se distribuye en formato AIDEM, compilado por objetivo de SoC Qualcomm (QNN 2.48), y se ejecuta mediante el SDK pandora_qwen3_vl sobre Aidlux LMS. No se han publicado detalles sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y texto.
- Comprensión de vídeo offline y de flujos de vídeo decodificados por hardware en tiempo real (con opciones de muestreo por FPS y número máximo de fotogramas).
- Respuesta a preguntas sobre contenido textual presente en imágenes.
- Procesamiento de imágenes con distintas relaciones de aspecto gracias al codificador de 5 cubos.
- Ejecución en NPU Qualcomm con el SDK pandora_qwen3_vl (API Python: LanguageModel.from_pretrained y generate).
- Parámetros de generación configurables: max_new_tokens, do_sample, temperature, top_p, top_k, repetition_penalty, presence_penalty.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Videovigilancia y análisis de NVR en el borde: el modelo acepta flujos de vídeo decodificados por hardware y permite resumir eventos (por ejemplo, "Summarize what happens in this video concisely") con muestreo configurable por FPS y número máximo de fotogramas, lo que encaja en dispositivos con NPU Qualcomm y cámara conectada.
- Asistencia en dispositivos embebidos con cámara: preguntas y respuestas sobre imágenes capturadas localmente, con contexto de 8192 tokens para incluir descripciones previas o metadatos.
- Inspección visual en línea de producción: análisis de imágenes de piezas o etiquetas para detectar defectos o leer texto, ejecutándose en SoC como QCS8550 o QCS9075 sin depender de la nube.
- Digitalización de documentos y lectura de texto en imagen: el pipeline image-text-to-text permite extraer y resumir texto visible en capturas o fotografías.
- Análisis de vídeo offline en kioscos o terminales: resumen de grabaciones almacenadas localmente con el SDK Python, útil en entornos sin conectividad.
- Prototipado de aplicaciones multimodales en NPU: el repositorio de demo incluye una demo web y ejemplos, lo que facilita integrar el modelo en aplicaciones Aidlux LMS para pruebas de concepto.
- Automatización de tareas de descripción visual en asistentes de accesibilidad: generación de descripciones concisas de imágenes o vídeos en dispositivos de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo está pensado para NPU Qualcomm, no para GPU convencional.
- GPU recomendadas: no aplica; el despliegue se realiza sobre NPU integrada en SoC Qualcomm.
- SoC compatibles: QCS8550, QCS8625, QCS8275 y QCS9075, cada uno con su carpeta de objetivo (qcs8550_qnn248, qcs8625_qnn248, qcs8275_qnn248, qcs9075_qnn248).
- Requisito de software: Aidlux LMS activo (sudo lms check debe devolver true); no se requiere instalación separada de QNN.
- Opciones de despliegue: SDK pandora_qwen3_vl (Python) y demo web del repositorio qwen3-vl-4b-demo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio: 27,9 GB (incluye archivos compartidos y objetivos por SoC; la descarga recomienda excluir targets/* y media/* salvo el objetivo deseado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-VL-4B | 4B | 8192 tokens | AIDEM sobre NPU Qualcomm (SDK pandora_qwen3_vl) | aplux-pandora-model-adaptations | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-VL-4B-Instruct | 4B | No disponible en la información | Pesos estándar de Hugging Face | Apache-2.0 (según la model card del modelo base) | Hugging Face |
| Otros VLM de 4B (p. ej. familia Qwen2.5-VL-3B) | 3B | No disponible | Pesos estándar (safetensors, GGUF en variantes comunitarias) | Apache-2.0 | Hugging Face |

La comparativa se limita a los datos disponibles; no se han encontrado benchmarks ni especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- La licencia aplux-pandora-model-adaptations es personalizada y restringe el uso; es necesario revisar LICENSES/Pandora-Model-SDK.en.txt antes de un uso comercial. Los archivos originales del modelo base conservan Apache-2.0.
- El modelo solo se distribuye en formato AIDEM y depende del SDK pandora_qwen3_vl y de Aidlux LMS; no es directamente ejecutable con vLLM, llama.cpp, Ollama ni TGI.
- La ejecución está limitada a los SoC Qualcomm listados (QCS8550, QCS8625, QCS8275, QCS9075); no hay soporte documentado para GPU o CPU genéricas.
- La ventana de contexto es de 8192 tokens, inferior a la de muchos VLM actuales, lo que limita conversaciones largas o vídeos con muchos fotogramas.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni evaluaciones de calidad; deben asumirse los del modelo base Qwen3-VL-4B-Instruct.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la grabación de demo está reservada para una publicación posterior; la madurez del proyecto es baja.
- El tamaño del repositorio (27,9 GB) obliga a descargar selectivamente el objetivo de SoC y excluir media/* y targets/* no necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-VL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/qwen3-vl-4b-demo
- API Python del SDK: https://github.com/APLUX-Pandora/qwen3-vl-4b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-vl-4b-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/Qwen3-VL-4B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
