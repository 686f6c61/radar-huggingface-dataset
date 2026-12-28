# ggufvault/OpenSkydive-9B-preview-i1-GGUF

## Resumen

OpenSkydive-9B-preview-i1-GGUF es la edicion cuantizada en formato GGUF del modelo OpenSkydive-9B-preview, desarrollado por approximatelabs. Se trata de un modelo de generacion de texto con arquitectura Qwen3_5ForConditionalGeneration, orientado a tareas de computer-use y control de escritorio, con capacidades de vision y lenguaje (VLM) segun las etiquetas de la model card. El paquete de pesos alcanza los 9.197.093.888 parametros (etiqueta de la card: 9.41B).

La publicacion corre a cargo de ggufvault, que distribuye una cuantizacion IQ4_XS generada con llama.cpp e iMatrix, con proteccion de tensores de salida/embedding en Q8_0. El objetivo es facilitar el despliegue local del modelo en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de infraestructura de GPU de gran escala. Es relevante porque permite probar un modelo de agentes GUI en hardware de consumo con un perfil de cuantizacion calibrado con un corpus mixto de chat, tool calling, codigo y cadena de pensamiento.

El modelo se distribuye como research preview y hereda la licencia "other" del modelo base, por lo que su uso comercial requiere revisar los terminos del modelo original. El repositorio tiene 6.2 GB de tamano y 1271 descargas registradas en el Hub a la fecha de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parametros totales | 9.197.093.888 (etiquetado 9.41B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix); K-quants estaticos Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un modelo multimodal de tipo vision-lenguaje capaz de procesar imagenes y video segun el template de chat embebido. El formato de prompt es ChatML (Qwen / Thinking-Ready) heredado del modelo base, con `--jinja` listo para llama.cpp y tokens EOS `<|im_end|>` y `<|im_start|>`. El template incluye soporte explicito de marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion se genero con llama.cpp usando iMatrix y un corpus de calibracion "bartowski_v6 Hybrid" compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que busca preservar calidad en chat multi-turno, tool calling, matematicas y codigo.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Capacidades vision-lenguaje (etiqueta vision-language-model) con soporte de imagenes y video en el template.
- Computer-use y control de escritorio: etiquetas gui-agent, desktop-control y motor-policy.
- Procesamiento en tiempo real (etiquetas real-time, lumine2).
- Soporte de tool calling / function calling segun el template ChatML con bloque `<tools>` y `<tool_call>`.
- Compatible con modo "thinking" (el template es Thinking-Ready; no se usa prefijo de pensamiento implicito en este checkpoint).
- Razago de cadena de pensamiento, matematicas y generacion de codigo (segun la calibracion y las etiquetas de la card).

## Casos de uso

- Agente de control de escritorio: el modelo puede interpretar capturas de pantalla y emitir acciones sobre interfaz grafica, adecuado para automatizacion de tareas repetitivas en entornos locales.
- Automatizacion de pruebas GUI: combinado con llama.cpp u Ollama, sirve para ejecutar scripts de prueba sobre aplicaciones de escritorio y validar estados visuales.
- Asistente multimodal local: su soporte de imagenes y video en el formato ChatML permite consultas sobre capturas, documentos escaneados o clips en equipos de gama media.
- Tool calling en pipelines de datos: la compatibilidad con bloques `<tools>` y `<tool_call>` permite integrar el modelo en flujos de agentes que invocan APIs como paso intermedio.
- Prototipado de agentes de navegador o escritorio en investigacion: al ser research preview permite validar politicas motoras antes de pasar a produccion.
- Despliegue offline en estaciones de trabajo: al caber en stacks de consumo con cuantizacion IQ4_XS, es viable en entornos sin conexion con privacidad local.
- Asistente de codigo y matematicas: la calibracion con gsm8k y Python permite tareas de resolucion de problemas y generacion de snippets, aunque sin garantias de calidad de un modelo especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card remite a las figuras del modelo base LumineResearch/Lumine2 (imagenes de evaluacion sobre 35 juegos), sin cifras explicitas en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con IQ4_XS para 9.2B parametros (4 bits por peso mas overhead de KV cache y tensores Q8_0 protegidos).
- GPU recomendadas: tarjetas con 8 GB o mas de VRAM permiten ejecutar la cuantizacion IQ4_XS; A100/H100 no son necesarias para este perfil.
- Cabe en GPU de consumo: si, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070/4080/4090 y GPUs de 8 GB con cuidado en contexto largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los K-quants estaticos (Q4_K_M, Q5_K_M, Q6_K, Q8_0) estan en repositorio separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/OpenSkydive-9B-preview-i1-GGUF | 9.2B | no disponible | si (segun tags) | other | GGUF en HF |
| approximatelabs/OpenSkydive-9B-preview | 9.2B aprox. | no disponible | si (modelo base) | other | HF |
| ggufvault/OpenSkydive-9B-preview-GGUF | 9.2B aprox. | no disponible | si | other | GGUF K-quants en HF |

No se dispone de benchmarks comparativos publicados en la informacion proporcionada para contrastar rendimiento frente a otras alternativas de agentes GUI.

## Limitaciones y advertencias

- Es una research preview: el comportamiento en produccion no esta garantizado y puede requerir ajustes de prompt.
- Etiqueta de licencia "other": es imprescindible revisar los terminos del modelo base aproximatelabs/OpenSkydive-9B-preview antes de uso comercial.
- La cuantizacion IQ4_XS introduce perdida de precision frente a pesos completos; tareas sensibles (GUI, vision) pueden degradarse respecto al modelo base.
- Riesgo de alucinacion en tareas de control de escritorio: las acciones sugeridas deben ejecutarse en entornos aislados o supervisados.
- Idiomas soportados no disponibles; no hay garantia de cobertura multilingue.
- Longitud de contexto no disponible; conviene validar el limite efectivo con el runtime elegido.
- Sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/OpenSkydive-9B-preview-i1-GGUF
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/OpenSkydive-9B-preview-GGUF
- Modelo base: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Linaje Lumine2: https://huggingface.co/LumineResearch/Lumine2
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
