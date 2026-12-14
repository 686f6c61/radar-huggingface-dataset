# APLUX-Pandora/Qwen3-VL-2B

## Resumen

Qwen3-VL-2B de APLUX-Pandora es una adaptación del modelo multimodal Qwen3-VL-2B-Instruct de Alibaba Qwen, empaquetada en el formato propietario AIDEM y distribuida junto con un SDK específico para ejecución sobre NPU de Qualcomm. El modelo responde a preguntas sobre texto, imágenes, vídeos offline y flujos de vídeo decodificados por hardware en tiempo real, con una ventana de contexto de 8192 tokens y un codificador visual de 5 buckets de relación de aspecto con inyección visual DeepStack de 3 capas.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas distribuciones de Qwen3-VL optimizadas para aceleradores NPU de Qualcomm (QCS8550, QCS8625, QCS8275 y QCS9075), orientadas a dispositivos de borde y sistemas embebidos con capacidades de visión por computador. Por otro, advierte de que los pesos no están en formato estándar (safetensors o GGUF), sino en AIDEM, y de que la licencia es una adaptación propia de APLUX-Pandora que convive con la Apache-2.0 original del modelo base.

El repositorio, de 6,0 GB, no registra descargas ni interacciones en el momento de la consulta, y la model card no publica datos de benchmarks ni lista de idiomas soportados. Se trata, por tanto, de una adaptación de nicho cuyo interés principal es el despliegue en hardware Qualcomm con el SDK de Pandora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3-VL-2B-Instruct); codificador visual con 5 buckets de relación de aspecto e inyección DeepStack de 3 capas |
| Parametros totales | 2B (heredados del modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (Multi-CL) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en formato AIDEM precompilado por target de SoC |
| Idiomas soportados | no disponible |
| Licencia | `aplux-pandora-model-adaptations` (modelo base, tokenizer y configuración original bajo Apache-2.0) |
| Formato de pesos | AIDEM (cargado por el SDK `pandora_qwen3_vl`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una adaptación del Qwen3-VL-2B-Instruct de Alibaba Qwen, un transformer multimodal de 2B parámetros que combina un codificador visual con un modelo de lenguaje. La adaptación de APLUX-Pandora conserva la arquitectura del modelo base pero reorganiza los pesos en el formato AIDEM y los compila por target de SoC (QCS8550, QCS8625, QCS8275 y QCS9075) para su ejecución sobre la NPU de Qualcomm mediante el runtime QNN 2.48 y el SDK de Pandora. La model card menciona explícitamente un codificador visual con 5 buckets de relación de aspecto y una inyección visual DeepStack de 3 capas, así como una ventana de contexto Multi-CL de 8192 tokens.

No se dispone de información sobre el proceso de entrenamiento o ajuste fino aplicado por APLUX-Pandora: la model card no detalla número de tokens, composición del dataset, ni si hubo RLHF, DPO u otra fase de alineación adicional sobre el modelo base. Tampoco se documentan innovaciones de decodificación (especulativa, atención lineal, etc.) más allá de las heredadas del Qwen3-VL original. La adaptación parece centrarse en el empaquetado y la optimización para NPU más que en un reentrenamiento sustancial.

## Capacidades

- Generación de texto y respuesta a preguntas sobre imágenes, vídeos offline y flujos de vídeo decodificados por hardware en tiempo real.
- Procesamiento de vídeo con opciones de muestreo configurables (`sampling: fps`, `fps`, `max_frames`), tal como muestra el ejemplo de la model card.
- Comprensión visual multi-imagen y multi-frame dentro de la ventana de 8192 tokens.
- Generación de texto multimodal con parámetros de muestreo ajustables (temperatura, top-p, top-k, repetition penalty, presence penalty).
- Ejecución sobre NPU de Qualcomm con el runtime QNN 2.48 y el SDK `pandora_qwen3_vl`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no lista idiomas.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible en la información proporcionada (solo se confirma visión y vídeo).

## Casos de uso

- Videovigilancia y análisis de seguridad en el borde: el modelo puede resumir lo que ocurre en un flujo de vídeo de una NVR (el ejemplo de la model card usa `home_security_nvr.mp4`), procesando frames muestreados a 1 fps y hasta 8 frames por consulta, lo que encaja en dispositivos con NPU Qualcomm de bajo consumo.
- Asistentes visuales en dispositivos embebidos: integración en cámaras inteligentes, wearables o terminales industriales con SoC QCS8550/QCS9075 para responder preguntas sobre lo que ve la cámara sin depender de la nube.
- Inspección visual de calidad en línea de producción: el modelo puede describir defectos o anomalías en imágenes capturadas por la cámara del dispositivo, ejecutándose localmente en la NPU y evitando el envío de imágenes a servidores externos.
- Accesibilidad en tiempo real: descripción de escenas o vídeo en directo para personas con discapacidad visual, aprovechando la decodificación por hardware y la ventana de 8192 tokens para mantener contexto conversacional.
- Análisis de vídeo bajo demanda en el borde: resumen de grabaciones cortas (por ejemplo, clips de 8 frames) en aplicaciones de domótica o automoción, donde la latencia y la privacidad son críticas.
- Prototipado de aplicaciones multimodales con el SDK de Pandora: uso del ejemplo Python (`LanguageModel.from_pretrained`) y del demo web para validar pipelines image-text-to-text antes de desplegar en producción sobre hardware Qualcomm.
- Automatización de tareas de descripción y etiquetado de imágenes en dispositivos sin conectividad, gracias a la ejecución totalmente local sobre NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, MMMU ni de ningún otro conjunto de evaluación, ni comparaciones con el modelo base Qwen3-VL-2B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo se ejecuta sobre NPU de Qualcomm, no sobre GPU. El repositorio ocupa 6,0 GB e incluye pesos por target de SoC.
- GPU recomendadas: no disponible; la distribución está pensada para NPU Qualcomm (QCS8550, QCS8625, QCS8275, QCS9075), no para GPU NVIDIA o AMD.
- ¿Cabe en GPU de consumo? No es el caso de uso documentado; la ejecución está orientada a SoC con NPU y runtime QNN 2.48.
- Opciones de despliegue: SDK `pandora_qwen3_vl` (Python) y demo web del repositorio `APLUX-Pandora/qwen3-vl-2b-demo`; requiere Aidlux LMS (`sudo lms check` debe devolver true). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-VL-2B | 2B | 8192 tokens | AIDEM (NPU Qualcomm) | `aplux-pandora-model-adaptations` | Hugging Face, 0 descargas |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible en esta ficha | safetensors (habitual) | Apache-2.0 | Hugging Face (modelo base) |
| Otros VL de ~2B (p. ej. variantes de la familia Qwen2-VL-2B o PaliGemma) | ~2B | variable | safetensors / GGUF | variable | Hugging Face |

La comparación directa con alternativas de la misma categoría (VL de ~2B parámetros) no está disponible en la información proporcionada más allá del propio modelo base. La diferencia clave frente a Qwen3-VL-2B-Instruct es el empaquetado AIDEM y la optimización para NPU Qualcomm, no un cambio sustancial de arquitectura o de tamaño.

## Limitaciones y advertencias

- La licencia `aplux-pandora-model-adaptations` es una licencia propia de APLUX-Pandora; el uso comercial requiere revisar el acuerdo en `LICENSES/Pandora-Model-SDK.en.txt`, ya que no es Apache-2.0 para las contribuciones de APLUX (aunque el modelo base, tokenizer y configuración original conservan Apache-2.0).
- Los pesos no están en safetensors ni GGUF, sino en formato AIDEM, lo que limita su uso a dispositivos Qualcomm compatibles y al SDK de Pandora; no se puede cargar directamente con transformers, vLLM o llama.cpp.
- Requiere Aidlux LMS y el runtime QNN 2.48; la compatibilidad está restringida a los SoC listados (QCS8550, QCS8625, QCS8275, QCS9075).
- La model card no documenta sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas; al ser una adaptación del Qwen3-VL-2B-Instruct, hereda los sesgos y limitaciones del modelo base, que no se detallan aquí.
- Ventana de contexto de 8192 tokens, inferior a la de modelos de mayor tamaño; puede limitar conversaciones multi-turno largas o vídeos con muchos frames.
- El repositorio no registra descargas ni interacciones, y la demo grabada está "reservada para una grabación posterior al lanzamiento", lo que reduce la evidencia pública de funcionamiento.
- No se publican benchmarks ni métricas de latencia/throughput, lo que dificulta evaluar su rendimiento real frente al modelo base.
- La fecha de creación del repositorio (2026-12-11) es posterior a la fecha habitual de consulta; verificar la vigencia de los enlaces y del SDK antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-VL-2B
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/qwen3-vl-2b-demo
- Instalación del SDK: https://github.com/APLUX-Pandora/qwen3-vl-2b-demo#1-install
- Demo web: https://github.com/APLUX-Pandora/qwen3-vl-2b-demo#3-run-the-web-demo
- API de Python: https://github.com/APLUX-Pandora/qwen3-vl-2b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-vl-2b-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/Qwen3-VL-2B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Licencia Apache-2.0 del modelo base: https://huggingface.co/APLUX-Pandora/Qwen3-VL-2B/blob/main/LICENSES/Apache-2.0.txt
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
