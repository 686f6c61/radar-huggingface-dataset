# ggufvault/MiniCPM-V-4.6-GGUF

## Resumen

MiniCPM-V-4.6-GGUF es la version cuantizada a formato GGUF del modelo multimodal openbmb/MiniCPM-V-4.6, preparada por el usuario ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) de tipo "on-device", con 1.300 millones de parametros segun la model card y 752.161.600 parametros de pesos completos en los metadatos del Hub, orientado a tareas de conversacion con imagenes y video sobre hardware de consumo.

El modelo base resuelve la necesidad de procesar imagenes y texto de forma conjunta en entornos con recursos limitados: la integracion de un proyector multimodal (archivo mmproj) con un modelo de lenguaje ligero permite mantener conversaciones multi-turno sobre contenido visual sin depender de APIs externas. La cuantizacion estatica en K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) reduce el peso del repositorio a 3,5 GB, lo que lo hace viable en GPU consumer y en CPU.

Es relevante ahora porque combina licencia Apache 2.0, soporte de plantilla ChatML lista para modo thinking y tool calling, y una familia de cuantizaciones IQ adicional (IQ4_NL, IQ4_XS, IQ3_M) publicada en un repositorio hermano, facilitando la adopcion en flujos de trabajo locales de agentes multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPMV4_6ForConditionalGeneration (multimodal vision-lenguaje con proyector mmproj) |
| Parametros totales | 1,30B (model card); 752.161.600 parametros de pesos completos en metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio hermano |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento

La arquitectura es MiniCPMV4_6ForConditionalGeneration, un modelo multimodal que combina un codificador visual con un modelo de lenguaje transformer y un proyector intermedio, empaquetado en GGUF junto con un archivo mmproj para el procesamiento de imagenes y video mediante tokens especiales `<|image_pad|>` y `<|video_pad|>`. La plantilla de chat es ChatML (Qwen, "thinking-ready") copiada del modelo base, con plantilla Jinja2 embebida de 7.300 caracteres y tokens de parada `<|im_end|>` y `<|im_start|>`.

No se dispone de informacion detallada sobre el corpus de entrenamiento del modelo base, el numero de tokens, ni la aplicacion de RLHF o DPO. La informacion disponible sobre calibracion corresponde a la cuantizacion: corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de muestreo por defecto son temperature=0.7, top_p=1.0, top_k=0 y repetition_penalty=1.0.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Comprension de imagenes y video mediante tokens `<|image_pad|>` y `<|video_pad|>` (entrada image-text-to-text).
- Soporte de tool calling / function calling con bloques `<tool_call>` en la plantilla de chat.
- Modo thinking (la plantilla es "thinking-ready" con el flag `enable_thinking`).
- Capacidad conversacional orientada a despliegue on-device y lightweight.
- No se documentan capacidades de audio, ni de generacion de codigo especifica fuera del corpus de calibracion.

## Casos de uso

- Analisis de imagenes en local: el modelo acepta imagenes mediante tokens `<|image_pad|>` y genera descripciones o respuestas sobre ellas, adecuado para privacidad de datos al ejecutarse con llama.cpp u Ollama.
- Asistente multimodal en escritorio: integrable en LM Studio, Jan u Open WebUI para conversaciones sobre imagenes sin conexion a la nube, con un peso de repositorio de 3,5 GB.
- Clasificacion y extraccion de informacion de documentos escaneados: combinando el proyector mmproj con el modelo de 1,30B se pueden procesar capturas y formularios en entornos con GPU consumer.
- Agentes con function calling: la plantilla ChatML soporta herramientas en formato JSON con bloques `<tool_call>`, lo que permite flujos de varios pasos que consultan APIs a partir de una imagen o texto.
- Prototipado de aplicaciones de vision en edge/on-device: el modelo esta etiquetado como "On-Device Model" y "lightweight", pensado para dispositivos con memoria limitada.
- Evaluacion y benchmarking local de modelos multimodales: las cuantizaciones Q8_0 a Q4_K_M permiten comparar precision frente a rendimiento en CPU y GPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card incluye imagenes de evaluacion del modelo base (instruct, thinking y throughput) copiadas de openbmb/MiniCPM-V-4.6, pero no se proporcionan valores numericos en texto en la informacion disponible. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 1,30B de parametros, las cuantizaciones Q4_K_M y Q5_K_M caben en 1-2 GB de VRAM; Q6_K y Q8_0 se situan aproximadamente en 1,5-2,5 GB, mas el proyector mmproj asociado.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090); A100 y H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer y en CPU; los archivos GGUF estaticos permiten ejecucion parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, con soporte de `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles numericamente; la model card enlaza graficas de throughput del modelo base sin valores en texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.6-GGUF (este) | 1,30B | No disponible | No disponible | Apache 2.0 | GGUF via ggufvault; base en openbmb |
| openbmb/MiniCPM-V-4.6 | 1,30B (modelo base) | No disponible | Figuras en model card base | Apache 2.0 | Peso completo en Hugging Face |
| ggufvault/MiniCPM-V-4.6-i1-GGUF | 1,30B | No disponible | No disponible | Apache 2.0 | Cuantizaciones IQ (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de datos de benchmarks ni de modelos comparables de misma tarea adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- No se proporciona informacion sobre sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion inherente a modelos de lenguaje de 1,30B; no se documenta tasa medida.
- La longitud de contexto no esta disponible, lo que dificulta planificar conversaciones largas o documentos extensos.
- Los idiomas soportados no estan documentados; la plantilla ChatML esta en ingles/qwen.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales.
- Las cuantizaciones pueden degradar ligeramente la precision respecto al modelo base; no se publican metricas de degradacion por cuantizacion.
- La plantilla rechaza imagenes o video en mensajes de sistema (`System message cannot contain images`).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM-V-4.6-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.6
- Cuantizaciones IQ: https://huggingface.co/ggufvault/MiniCPM-V-4.6-i1-GGUF
- Autor ggufvault: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio GitHub MiniCPM-V (figuras de evaluacion): https://github.com/openbmb/MiniCPM-V
- Figuras de evaluacion base: https://raw.githubusercontent.com/openbmb/MiniCPM-V/main/assets/minicpmv4.6/instruct.png
- Figuras de thinking: https://raw.githubusercontent.com/openbmb/MiniCPM-V/main/assets/minicpmv4.6/thinking.png
- Figuras de throughput: https://raw.githubusercontent.com/openbmb/MiniCPM-V/main/assets/minicpmv4.6/throughput.png
