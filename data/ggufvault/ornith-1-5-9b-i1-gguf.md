# ggufvault/Ornith-1.5-9B-i1-GGUF

## Resumen

Ornith-1.5-9B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Ornith-1.5-9B, publicada por el usuario ggufvault a partir del modelo base ornith-ai/Ornith-1.5-9B. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Qwen3_5ForConditionalGeneration y aproximadamente 9,65 mil millones de parámetros, orientado a generación de texto conversacional y razonamiento con soporte de visión y de llamada a herramientas.

La relevancia de esta publicación radica en que ofrece una cuantización IQ4_XS generada con llama.cpp mediante cuantización ponderada por matriz de importancia (imatrix), lo que permite ejecutar un modelo de casi 10B en hardware de consumo con pérdida de calidad reducida. El repositorio incluye el fichero de calibración imatrix.dat y un chat template compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La licencia MIT y la disponibilidad de pesos GGUF listos para usar lo convierten en una opción práctica para despliegue local de un modelo multimodal de tamaño medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 9,65B (9.197.093.888 pesos según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix); cuantizaciones K-quant estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal con capacidad de procesar entradas de imagen, vídeo y texto, tal como se deduce del chat template incluido en el GGUF, que gestiona marcadores `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`. El pipeline declarado en el Hub combina text-generation e image-text-to-text.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La cuantización de esta publicación se realizó con llama.cpp usando una matriz de importancia calibrada con el corpus bartowski_v6, descrito como mezcla híbrida de chat multi-turno, llamada a funciones, razonamiento matemático y código (Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). El chat template es ChatML compatible con modo de razonamiento (etiquetas think) y con tool calling mediante bloques `<tool_call>`.

## Capacidades

- Generación de texto conversacional multi-turno con formato ChatML.
- Procesamiento de imágenes y vídeo como entrada (pipeline image-text-to-text, marcadores de visión en el chat template).
- Llamada a herramientas y funciones mediante bloques `<tool_call>` con argumentos en JSON.
- Modo de razonamiento tipo thinking (etiquetas think), según el chat template "Thinking-Ready".
- Razonamiento matemático y generación de código, evidenciados por la composición del corpus de calibración (GSM8K y Python code instructions).
- Integración con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de agentes multi-paso: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistente local de escritorio con visión: el modelo puede recibir capturas de pantalla o imágenes junto a texto y responder en conversación multi-turno, desplegado en LM Studio u Ollama con el GGUF IQ4_XS.
- Automatización de atención al cliente en local: el chat template ChatML y el soporte de tool calling permiten gestionar diálogos con consulta a funciones externas (pedidos, estado de cuenta) sin depender de API en la nube.
- Generación y revisión de código en flujos de desarrollo: el corpus de calibración incluye instrucciones de Python, y el formato `<tool_call>` permite integrar el modelo en pipelines que invocan herramientas de compilación o tests.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto, es adecuado para extraer información de capturas, diagramas o formularios en un flujo local.
- Prototipado de agentes con razonamiento: el modo thinking (etiquetas think) permite obtener cadenas de razonamiento antes de la respuesta final en tareas de matemáticas y planificación.
- Evaluación e investigación de cuantizaciones: el repositorio incluye imatrix.dat y una descripción detallada del corpus de calibración, útil para reproducir y comparar el impacto de IQ4_XS frente a K-quants estáticas.
- Despliegue en entornos sin conexión: al ser un GGUF MIT con runtime llama.cpp, puede ejecutarse en máquinas aisladas con GPU de consumo.

## Benchmarks y rendimiento

La model card referencia una imagen de resultados de evaluación del modelo base (ornith_9b_eval.png) copiada de ornith-ai/Ornith-1.5-9B, pero no se incluyen los valores numéricos en el texto proporcionado.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 6,2 GB, por lo que la cuantización IQ4_XS requiere aproximadamente 6-7 GB de VRAM o memoria unificada, más overhead de contexto KV.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPU de consumo con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, con cuantización IQ4_XS en GPUs de 8 GB o superiores; las K-quants Q8_0 y Q6_K requieren más memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-i1-GGUF (IQ4_XS) | 9,65B | no disponible | Sí (imagen y vídeo) | MIT | GGUF en Hugging Face |
| Ornith-1.5-9B (base) | 9,65B | no disponible | Sí | MIT | Safetensors en Hugging Face |
| ggufvault/Ornith-1.5-9B-GGUF (K-quants) | 9,65B | no disponible | Sí | MIT | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo base no documenta sesgos en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo de 9B, puede producir contenido incorrecto, especialmente tras cuantización IQ4_XS.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; no obstante, conviene verificar la licencia del modelo base ornith-ai/Ornith-1.5-9B.
- Caveats para producción: la cuantización IQ4_XS introduce pérdida de precisión frente a los pesos originales; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria pública. El chat template requiere `--jinja` en llama.cpp para funcionar correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ornith-1.5-9B-i1-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Cuantizaciones K-quant estáticas: https://huggingface.co/ggufvault/Ornith-1.5-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibración imatrix.dat: https://huggingface.co/ggufvault/Ornith-1.5-9B-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
