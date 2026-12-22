# ggufvault/OpenSkydive-9B-preview-i1-GGUF

## Resumen

OpenSkydive-9B-preview-i1-GGUF es la version cuantizada en formato GGUF del modelo approximatelabs/OpenSkydive-9B-preview, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje y vision de 9.410 millones de parametros (9.41B) orientado a computer use, control de escritorio y politicas motoras, con arquitectura Qwen3_5ForConditionalGeneration. El modelo base deriva a su vez de LumineResearch/Lumine2, y esta edicion i1-GGUF aplica cuantizacion no lineal IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0, generada con llama.cpp.

La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo de vision-lenguaje especializado en agentes GUI y control de escritorio en hardware de consumo, mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI. El repositorio ocupa 6.2 GB e incluye plantilla de chat ChatML compatible con modo thinking y tool calling. Se etiqueta como research preview y su licencia es "other", por lo que conviene revisar los terminos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (vision-language) |
| Parametros totales | 9.41B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (edicion i1-GGUF con iMatrix); Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo vision-language que acepta imagenes y video ademas de texto, segun se deduce de la plantilla Jinja2 incluida en el GGUF, que define tokens especiales de vision (vision_start, image_pad, video_pad, vision_end). El modelo base es approximatelabs/OpenSkydive-9B-preview, cuya linea upstream es LumineResearch/Lumine2. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion se realizo con llama.cpp usando un perfil de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid), que combina chat multi-turno, tool calling, codigo y chain-of-thought. El corpus de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat es ChatML (Qwen / Thinking-Ready) de 8.106 caracteres, lista para --jinja, con tokens de parada im_end e im_start.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Capacidades de vision: procesamiento de imagenes y video mediante tokens especiales de vision en la plantilla.
- Computer use y control de escritorio: etiquetado como gui-agent, desktop-control y motor-policy.
- Tool calling y function calling mediante el formato tools/tool_call definido en la plantilla.
- Modo thinking (razonamiento extendido) segun la plantilla "Thinking-Ready".
- Razonamiento matematico y generacion de codigo, inferidos del corpus de calibracion (gsm8k, python_code_instructions).
- Ejecucion local en tiempo real (etiqueta real-time) sobre runtimes GGUF.

## Casos de uso

- Automatizacion de escritorio: el modelo puede actuar como agente GUI que interpreta capturas de pantalla y emite acciones sobre la interfaz, gracias a su naturaleza vision-language y a las etiquetas gui-agent y desktop-control.
- Asistentes de computer use en local: integrado en Ollama o LM Studio, permite controlar aplicaciones de escritorio sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Pipelines de agentes con tool calling: la plantilla ChatML con tools permite invocar funciones externas y encadenar pasos multi-turno en flujos automatizados.
- Analisis de imagenes y video en tiempo real: los tokens de vision de la plantilla habilitan tareas de comprension visual sobre capturas o fotogramas.
- Generacion de codigo asistida: el corpus de calibracion incluye instrucciones de codigo Python, lo que lo hace adecuado para asistencia de programacion en local.
- Investigacion en politicas motoras y agentes: al ser un research preview, sirve como base para experimentos de control de escritorio y evaluacion de agentes GUI.
- Despliegue en estaciones de trabajo sin GPU dedicada: el formato GGUF IQ4_XS de 6.2 GB permite inferencia en CPU o GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia imagenes de evaluacion del modelo base (LumineResearch/Lumine2) sobre 35 juegos, pero no incluye cifras textuales.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6-7 GB para el archivo IQ4_XS de 6.2 GB, mas overhead de contexto y vision.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia comoda; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; con 6 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive-9B-preview-i1-GGUF | 9.41B | no disponible | Vision-language / computer use | other | GGUF en HF |
| approximatelabs/OpenSkydive-9B-preview | 9.41B | no disponible | Vision-language / computer use | other | Pesos originales en HF |
| LumineResearch/Lumine2 | no disponible | no disponible | Vision-language / agentes | no disponible | HF |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un research preview: no esta garantizado para produccion sin validacion adicional.
- Licencia "other": revisar los terminos del modelo base antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en tareas de control de escritorio donde una accion erronea puede tener consecuencias.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo original; para tareas sensibles se recomienda usar la version Q8_0 o los pesos sin cuantizar.
- No se especifican idiomas soportados; el rendimiento multilingue no esta garantizado.
- La longitud de contexto no esta documentada en la informacion disponible.
- El control de GUI requiere supervision humana en entornos criticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OpenSkydive-9B-preview-i1-GGUF
- Modelo base: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Linea upstream: https://huggingface.co/LumineResearch/Lumine2
- Version K-Quants: https://huggingface.co/ggufvault/OpenSkydive-9B-preview-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
