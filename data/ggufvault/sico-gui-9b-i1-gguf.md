# ggufvault/Sico-GUI-9B-i1-GGUF

## Resumen

Sico-GUI-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo microsoft/Sico-GUI-9B, un modelo multimodal de vision-lenguaje especializado en agentes de interfaz grafica (GUI agents) para entornos de escritorio y moviles, con enfasis en Android. Lo publica el repositorio ggufvault, que aplica cuantizacion con iMatrix (perfiles IQ4_NL e IQ4_XS) para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base deriva de Qwen/Qwen3.5-9B y emplea la arquitectura Qwen3_5ForConditionalGeneration con aproximadamente 9.410 millones de parametros (8.953.803.264 parametros de pesos completos segun metadatos del Hub). Su tarea principal es la automatizacion de interfaces: interpretar capturas de pantalla y decidir acciones sobre elementos de la UI. Es relevante ahora porque permite ejecutar agentes GUI de forma local en hardware de consumo, sin depender de APIs externas, con licencia MIT.

Esta ficha describe la version cuantizada i1-GGUF; los datos de arquitectura y entrenamiento provienen del modelo base microsoft/Sico-GUI-9B y de la informacion publicada en la model card del repositorio de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 9.41B (8.953.803.264 parametros de pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 12.8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina codificacion de texto y vision para procesar capturas de pantalla junto con instrucciones en lenguaje natural. La plantilla de chat integrada en el GGUF (7.756 caracteres) soporta contenido multimodal con marcadores `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>` y el formato de tool calling con etiquetas `<tool_call>`. El modelo base fue entrenado por Microsoft mediante rondas iterativas de aprendizaje por refuerzo, segun refleja la grafica de tasa de exito en AndroidWorld por ronda de entrenamiento incluida en la model card.

La cuantizacion i1-GGUF aplica cuantizacion no lineal compacta IQ con proteccion de tensores de salida y embeddings a Q8_0 (perfil `sota_protect`). La calibracion usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico y codigo. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion completa del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada de imagenes y video (marcadores de vision en la plantilla de chat).
- Agentes GUI: interpretacion de capturas de pantalla y decision de acciones sobre interfaces de escritorio y moviles (Android).
- Tool calling y function calling en formato ChatML con bloques `<tool_call>`.
- Razonamiento multi-paso orientado a tareas de automatizacion (computer-use).
- Modo thinking listo mediante la plantilla ChatML (Qwen / Thinking-Ready).
- Capacidades de codigo y matematicas derivadas del modelo base Qwen3.5 y del corpus de calibracion.
- Conversacion multi-turno con plantilla ChatML.
- Soporte de ingles unicamente en la model card (el modelo base Qwen3.5 puede tener mas idiomas, pero no esta documentado en esta ficha).

## Casos de uso

- Automatizacion de tareas en Android: el modelo puede analizar capturas de pantalla de un dispositivo y generar las acciones necesarias para completar tareas en aplicaciones, con una tasa de exito del 61.5% en AndroidWorld segun la model card del modelo base.
- Agentes de computer-use en escritorio: integrado en un bucle de agente que captura la pantalla, invoca al modelo y ejecuta acciones (clics, teclado) mediante tool calling, gracias a la plantilla ChatML con soporte de `<tool_call>`.
- Testing automatizado de interfaces: el modelo puede recorrer flujos de una aplicacion movil o web y verificar estados de la UI, reduciendo la necesidad de scripts de test fragiles.
- Asistentes de accesibilidad: interpretar la pantalla y guiar a usuarios mediante instrucciones paso a paso, ejecutandose localmente con llama.cpp u Ollama para preservar la privacidad.
- Prototipado de agentes en local: desarrolladores que quieran experimentar con agentes GUI sin coste de API pueden desplegar la cuantizacion IQ4_NL en un portatil con GPU de consumo.
- Investigacion en vision-lenguaje para GUI: el modelo sirve como punto de partida para fine-tuning o evaluacion en tareas de grounding de elementos de interfaz.
- Despliegue en entornos sin conexion: al ser GGUF con licencia MIT, puede distribuirse en aplicaciones de escritorio con LM Studio, Jan u Open WebUI sin dependencias de red.

## Benchmarks y rendimiento

Los unicos datos de benchmarks publicados en la informacion disponible corresponden al modelo base en AndroidWorld (tasa de exito, %), antes de la cuantizacion:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12.4 | 29.0 | +16.7 |
| Sico-GUI-2B | 12.1 | 41.1 | +29.0 |
| Sico-GUI-4B | 37.4 | 54.3 | +17.0 |
| Sico-GUI-9B | 45.4 | 61.5 | +16.1 |

No se han publicado resultados de benchmarks especificos para la version cuantizada IQ4_NL o IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4_NL/IQ4_XS de un modelo de 9.41B, el peso ronda los 5-6 GB; el repositorio completo ocupa 12.8 GB porque incluye varias cuantizaciones. La VRAM total necesaria depende del contexto y de la cache KV, no disponible en la informacion.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion; por tamano, el modelo cabe en GPUs de consumo con 8-12 GB de VRAM (RTX 3060 12GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en consumer GPU: si, en GPUs con al menos 8 GB de VRAM usando IQ4_XS/IQ4_NL; la cuantizacion Q8_0 o Q6_K del repositorio separado requiere mas memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); tambien es compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AndroidWorld) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B (base) | 9.41B | no disponible | 61.5% | MIT | Hugging Face (microsoft) |
| Sico-GUI-4B (base) | ~4B | no disponible | 54.3% | MIT | Hugging Face (microsoft) |
| Sico-GUI-2B (base) | ~2B | no disponible | 41.1% | MIT | Hugging Face (microsoft) |
| Qwen3.5-9B (base sin fine-tuning) | 9B | no disponible | 45.4% | no disponible | Hugging Face (Qwen) |

La comparativa se limita a la familia Sico-GUI y su base Qwen3.5, que son los unicos modelos con datos en la informacion proporcionada. No se dispone de datos de otros agentes GUI comparables (por ejemplo, modelos especializados en computer-use de otros fabricantes) para incluir en la tabla.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no disponible; no se puede garantizar el manejo de conversaciones o historiales de pantalla extensos.
- Riesgo de alucinacion: como modelo de lenguaje, puede generar acciones o descripciones incorrectas de la UI; en agentes GUI esto puede provocar clics erroneos, por lo que se recomienda validacion y limites de seguridad en produccion.
- Cuantizacion: las versiones IQ4_NL/IQ4_XS introducen perdida de precision respecto al modelo base; no hay benchmarks publicados que cuantifiquen esa perdida.
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion.
- La model card del repositorio de cuantizacion esta truncada en la informacion proporcionada (la plantilla Jinja2 aparece cortada), por lo que pueden faltar detalles operativos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-9B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones K-Quants estandar: https://huggingface.co/ggufvault/Sico-GUI-9B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python code instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
