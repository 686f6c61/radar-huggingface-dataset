# APLUX-Pandora/Qwen3-VL-4B

## Resumen

Qwen3-VL-4B es una adaptación del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, publicada por APLUX-Pandora. El modelo original combina un codificador visual con un modelo de lenguaje de 4.000 millones de parámetros para tareas de imagen-a-texto (image-text-to-text). Esta versión concreta no es un fine-tune convencional en safetensors, sino un paquete empaquetado en el formato propietario AIDEM, pensado para ejecutarse sobre NPU de Qualcomm (SoCs QCS8550, QCS8625, QCS8275 y QCS9075) mediante el SDK Pandora y el runtime Aidlux LMS, sin necesidad de instalar QNN por separado.

La propuesta de valor es el despliegue en el borde (edge): el modelo responde a preguntas sobre texto, imágenes, vídeos offline y flujos de vídeo decodificados por hardware en una NPU de Qualcomm, con una ventana de contexto Multi-CL de 8192 tokens, un codificador visual de 5 buckets de relación de aspecto y una inyección visual DeepStack de 3 capas. Es relevante para quienes necesitan visión-lenguaje local en dispositivos embebidos con requisitos de privacidad o latencia, aunque el ecosistema cerrado y la licencia específica limitan su uso fuera de ese entorno.

El repositorio ocupa 25,6 GB e incluye pesos por target de dispositivo. La licencia es "other", bajo el acuerdo Pandora-Model-SDK, que se aplica solo a las contribuciones que APLUX puede licenciar; los ficheros originales de modelo, tokenizer y configuración conservan sus derechos Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + LLM); inyección visual DeepStack de 3 capas; codificador visual de 5 buckets de relación de aspecto |
| Parametros totales | 4B (heredados del modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (Multi-CL) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato AIDEM por target de NPU, no en cuantizaciones estándar) |
| Idiomas soportados | no disponible |
| Licencia | other (aplux-pandora-model-adaptations); ficheros originales bajo Apache-2.0 |
| Formato de pesos | AIDEM (cargado por el SDK Pandora); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal que empareja un codificador visual con un modelo de lenguaje de 4B parámetros. Esta adaptación mantiene esa arquitectura y añade un pipeline de despliegue específico: codificador visual con 5 buckets de relación de aspecto, inyección visual DeepStack en 3 capas y contexto Multi-CL de 8192 tokens. El procesamiento de vídeo se realiza mediante muestreo por FPS con límite de frames (por ejemplo, `fps: 1.0`, `max_frames: 8` en el ejemplo de la model card), y la decodificación de vídeo en directo se delega al hardware de la NPU.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo RLHF o DPO en esta adaptación. La model card no documenta ningún proceso de fine-tune adicional sobre el modelo base; el trabajo de APLUX-Pandora se centra en el empaquetado, la conversión al formato AIDEM y la integración con el runtime Aidlux LMS y el SDK Pandora (`pandora_qwen3_vl`). No se mencionan innovaciones de decodificación especulativa ni atención lineal más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto y respuesta a preguntas sobre imágenes (image-text-to-text).
- Comprensión de vídeo offline y de flujos de vídeo en directo decodificados por hardware en NPU Qualcomm.
- Resumen y descripción de contenido audiovisual (el ejemplo de la model card resume un vídeo de seguridad).
- Procesamiento conjunto de texto, imagen y vídeo en una misma conversación con estructura de roles (`user`, `content` con bloques `text`, `video`, etc.).
- Ventana de contexto de 8192 tokens para conversaciones multi-turno y contextos largos.
- Ejecución local en dispositivo (edge) sin dependencia de la nube.
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la información proporcionada (no se documenta en esta adaptación).
- Capacidades multilingües: no disponible.

## Casos de uso

- Videovigilancia y seguridad en el borde: el modelo procesa flujos de vídeo decodificados por hardware en la NPU y resume eventos (el ejemplo oficial usa un vídeo de NVR de seguridad doméstica). Es adecuado porque la inferencia ocurre en el dispositivo, sin enviar vídeo a la nube.
- Asistencia visual en dispositivos embebidos: respuesta a preguntas sobre imágenes capturadas localmente en SoCs QCS8550/QCS8625/QCS8275/QCS9075, útil en kioscos, wearables industriales o terminales de campo.
- Análisis de vídeo offline en lotes: resumen de grabaciones almacenadas con muestreo por FPS y límite de frames, integrándose en pipelines de post-proceso en el propio dispositivo.
- Privacidad de datos en entornos regulados: al ejecutarse en NPU local con Aidlux LMS, permite procesar imágenes y vídeo sensibles (sanitario, legal, industrial) sin salida de datos.
- Automatización industrial con inspección visual: descripción y respuesta a preguntas sobre capturas de cámaras en líneas de producción, con latencia local y sin conexión.
- Prototipado de aplicaciones visión-lenguaje en Qualcomm: el SDK Python (`pandora_qwen3_vl`) y la demo web permiten validar casos de uso antes de portar a producción en el dispositivo.
- Documentación y accesibilidad: generación de descripciones textuales de imágenes o vídeos para personas con discapacidad visual en terminales locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Qualcomm en SoCs QCS8550, QCS8625, QCS8275 y QCS9075 (targets `qcs8550_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248`, `qcs9075_qnn248`).
- Requiere Aidlux LMS instalado y operativo (`sudo lms check` debe devolver true); no se necesita instalación separada de QNN.
- VRAM estimada: no disponible (el modelo se ejecuta en NPU, no en GPU; el repo de 25,6 GB incluye pesos para múltiples targets).
- GPU recomendadas: no aplica; el despliegue documentado es en NPU Qualcomm, no en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No disponible; el formato AIDEM está pensado para NPU, no para CUDA.
- Opciones de despliegue: SDK Pandora (`pandora_qwen3_vl`), demo web del repositorio GitHub y runtime Aidlux LMS. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-VL-4B | 4B | 8192 | AIDEM | other (Pandora-Model-SDK) | NPU Qualcomm (QCS8550 y otros) |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | 4B | no disponible en esta ficha | safetensors (previsible) | Apache-2.0 | GPU/CPU estándar |
| Otros VLM de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría (VLM de ~4B para edge) no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el empaquetado para NPU Qualcomm y la licencia específica de la adaptación.

## Limitaciones y advertencias

- Ecosistema cerrado: los pesos en formato AIDEM solo se cargan con el SDK Pandora y el runtime Aidlux LMS, lo que ata el modelo al hardware Qualcomm listado.
- Licencia "other" con acuerdo Pandora-Model-SDK: es necesario revisar los términos antes de uso comercial; la licencia Apache-2.0 solo cubre los ficheros originales de modelo, tokenizer y configuración.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe ni el comportamiento en castellano.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en esta adaptación.
- Sin información sobre sesgos, alucinación o robustez del fine-tune; se heredan los riesgos del modelo base Qwen3-VL-4B-Instruct.
- Capacidades de tool calling, agentes y modo thinking no documentadas en esta adaptación.
- Contexto limitado a 8192 tokens, inferior al de modelos de mayor tamaño.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria muy limitados.
- El procesamiento de vídeo depende de opciones de muestreo (FPS, max_frames) que afectan a la calidad del resumen.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-VL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio demo en GitHub: https://github.com/APLUX-Pandora/qwen3-vl-4b-demo
- API Python del SDK: https://github.com/APLUX-Pandora/qwen3-vl-4b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-vl-4b-demo/blob/main/examples/README.md
- Licencia Pandora-Model-SDK: https://huggingface.co/APLUX-Pandora/Qwen3-VL-4B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Licencia Apache-2.0 (ficheros originales): https://huggingface.co/APLUX-Pandora/Qwen3-VL-4B/blob/main/LICENSES/Apache-2.0.txt
