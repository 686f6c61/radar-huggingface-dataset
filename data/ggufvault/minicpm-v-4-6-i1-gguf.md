# ggufvault/MiniCPM-V-4.6-i1-GGUF

## Resumen

MiniCPM-V-4.6-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal MiniCPM-V-4.6, desarrollado originalmente por OpenBMB y empaquetado por ggufvault. Se trata de un modelo de vision y lenguaje (image-text-to-text) disenado para ejecucion en dispositivos locales, con 1.300 millones de parametros (los metadatos del Hub registran 752.161.600 parametros de pesos completos) y una arquitectura denominada MiniCPMV4_6ForConditionalGeneration.

El modelo resuelve el problema de desplegar capacidades multimodales en hardware modesto: procesa imagenes y video junto con texto conversacional, y se distribuye en cuantizaciones de bajo bit (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp e iMatrix, pensadas para reducir el consumo de memoria manteniendo la calidad. Es relevante ahora porque permite integrar un asistente visual en portatiles, mini-PCs o GPUs de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin depender de APIs en la nube.

La ficha describe el artefacto cuantizado y, cuando procede, hace referencia a las cifras del modelo base openbmb/MiniCPM-V-4.6 publicadas en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPMV4_6ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 1.300 millones (badge de la model card); metadatos del Hub: 752.161.600 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); los K-Quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en el repo ggufvault/MiniCPM-V-4.6-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj |

Otros datos del artefacto: tamano del repositorio de 1,7 GB; plantilla de chat ChatML compatible con el modo thinking de Qwen, de 7.300 caracteres, embebida en `tokenizer.chat_template` y preparada para `--jinja`; tokens de parada `<|im_end|>` e `<|im_start|>`; valores por defecto de generacion `temperature=0.7`, `top_p=1.0`, `top_k=0`, `repetition_penalty=1.0`.

## Arquitectura y entrenamiento

La arquitectura es `MiniCPMV4_6ForConditionalGeneration`, un modelo multimodal de tipo image-text-to-text que combina un codificador visual con un modelo de lenguaje; la plantilla de chat reserva los marcadores `<|image_pad|>` y `<|video_pad|>` para intercalar entradas de imagen y video en la secuencia de texto, lo que confirma soporte de multiples imagenes y video por conversacion. El chat template prohibe imagenes o video dentro del mensaje de sistema y exige al menos un mensaje en la conversacion. Los detalles internos del codificador visual, el numero de capas y la ventana de contexto no se especifican en la informacion disponible.

El entrenamiento del modelo base no se documenta en esta model card. El proceso que si se describe es la cuantizacion: ggufvault genera los GGUF con llama.cpp usando iMatrix (perfil `vlm_mmproj_sota`, con proteccion de tensores y corpus de referencia `bartowski_v6`). El corpus de calibracion es un hibrido v6 de chat, herramientas, codigo y cadena de pensamiento, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La cuantizacion conserva un proyector multimodal `mmproj` separado, necesario para que llama.cpp procese imagenes y video.

## Capacidades

- Generacion de texto conversacional multi-turno con entradas de imagen y video intercaladas en el mensaje.
- Comprension de imagen unica y de multiples imagenes por turno (marcador `<|image_pad|>`).
- Comprension de video (marcador `<|video_pad|>`).
- Modo thinking opcional, controlado por la variable `enable_thinking` de la plantilla ChatML, heredada del diseno Qwen.
- Soporte de tool calling y function calling mediante el bloque `<tools>` con JSON y respuestas `<tool_call>`; la plantilla incluye una seccion especifica para herramientas.
- Conversacion con prompt de sistema y mensajes estructurados por partes (texto, imagen, video).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente visual en portatil o mini-PC: con cuantizacion IQ4_XS o IQ3_M el modelo cabe en equipos sin GPU dedicada y permite describir capturas, diagramas o fotos en local mediante Ollama o LM Studio, sin enviar imagenes a servicios externos.
- Accesibilidad: lectura en voz alta de documentos escaneados o imagenes de pantalla, integrando el modelo con un motor TTS para convertir la descripcion generada en audio; el tamano de 1,3B reduce la latencia por turno en hardware de consumo.
- Automatizacion de soporte tecnico con capturas: un chatbot recibe una captura de error del usuario, la interpreta y, mediante tool calling, consulta una base de conocimientos o abre un ticket estructurado con el JSON devuelto en `<tool_call>`.
- Analisis de video corto en local: transcripcion descriptiva de clips o tutoriales grabados, util en flujos de revision de contenido o indexacion de archivos multimedia; el marcador `<|video_pad|>` permite pasar el video en la misma conversacion.
- Extraccion de datos de imagenes en pipelines de back-office: lectura de tickets, albaranes o etiquetas fotografiadas y salida en JSON, ejecutandose en un servidor sin GPU o en una GPU pequena por el reducido footprint del GGUF.
- Percepcion para agentes locales: integrar el modelo como modulo visual en un agente que opera con herramientas (lectura de pantalla, control de escritorio) y decide acciones a partir de lo que ve, aprovechando el soporte nativo de function calling.
- Prototipado e investigacion en edge computing: banco de pruebas para comparar cuantizaciones IQ4_NL, IQ4_XS e IQ3_M sobre el mismo modelo y medir la perdida de calidad en tareas visuales antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

La model card enlaza tres graficas del modelo base (evaluacion en modo instruct, evaluacion en modo thinking y throughput) procedentes del repositorio openbmb/MiniCPM-V, pero no incluye cifras numericas en texto. No se han publicado resultados de benchmarks numericos en la informacion disponible. Las cifras de rendimiento de las versiones cuantizadas IQ4_NL, IQ4_XS e IQ3_M frente al modelo base tampoco se proporcionan.

## Requisitos de hardware

- VRAM estimada: con 1.300 millones de parametros, una cuantizacion de 4 bits ocupa aproximadamente 0,8-1,0 GB de pesos del modelo de lenguaje; hay que sumar el proyector mmproj y la cache KV, por lo que una asignacion practica de 2-3 GB de VRAM es suficiente para inferencia conversacional. La cuantizacion IQ3_M reduce aun mas el footprint; el repositorio completo ocupa 1,7 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 3060, GTX 1660 Super); en gamas superiores (RTX 4090, A100, H100) el modelo no satura el hardware y el cuello de botella sera la latencia de turno, no la memoria.
- GPU de consumo: si, el modelo cabe en practicamente cualquier GPU de consumo de los ultimos anos y tambien en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun indica la model card; el formato GGUF es compatible con todos ellos. El repo tiene la etiqueta `endpoints_compatible` y `transformers` como libreria declarada, aunque la inferencia prevista es via llama.cpp.
- Latencia y throughput: no disponibles como cifras concretas; la model card enlaza una grafica de throughput del modelo base sin valores numericos en el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| MiniCPM-V-4.6-i1-GGUF (este) | 1,3B | no disponible | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M), llama.cpp / Ollama |
| openbmb/MiniCPM-V-4.6 (modelo base) | 1,3B | no disponible | apache-2.0 | Pesos originales completos; referencia de calidad |
| ggufvault/MiniCPM-V-4.6-GGUF | 1,3B | no disponible | apache-2.0 | GGUF con K-Quants estaticos Q8_0, Q6_K, Q5_K_M, Q4_K_M |

La comparativa con otros modelos multimodales de tamano similar no esta disponible en la informacion proporcionada; no se han aportado datos de alternativas como LLaVA, Qwen2-VL ni otros modelos vision-lenguaje.

## Limitaciones y advertencias

- La cuantizacion de 3-4 bits (IQ3_M, IQ4_XS, IQ4_NL) introduce degradacion respecto al modelo base, especialmente en OCR de texto pequeno, conteo de objetos y razonamiento visual; la model card no cuantifica esta perdida, por lo que conviene validar en el caso de uso concreto.
- Riesgo de alucinacion: como todo modelo generativo vision-lenguaje, puede describir contenido inexistente en la imagen o malinterpretar elementos ambiguos; no debe usarse como unico criterio en tareas criticas.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento en castellano frente a ingles o chino, lo que exige pruebas previas antes de un despliegue en produccion en espanol.
- Longitud de contexto no disponible: no hay dato oficial en esta ficha sobre el maximo de tokens, relevante para documentos largos o videos extensos.
- Conviene usar siempre el `mmproj` correspondiente a la cuantizacion elegida; mezclar versiones de proyector y pesos puede degradar la calidad o romper la inferencia.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificacion sin restricciones de atribucion especiales mas alla de las del propio estandar; aun asi, deben revisarse las condiciones del modelo base openbmb/MiniCPM-V-4.6.
- El chat template exige al menos un mensaje y rechaza imagenes o video en el mensaje de sistema; los clientes que envien contenido visual en system prompting fallaran.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-29; es un artefacto reciente sin validacion comunitaria.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/ggufvault/MiniCPM-V-4.6-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.6
- Repo de cuantizaciones K-Quants: https://huggingface.co/ggufvault/MiniCPM-V-4.6-GGUF
- Pagina del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio MiniCPM-V (graficas de evaluacion y throughput): https://github.com/openbmb/MiniCPM-V
- Calibracion openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Calibracion teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Calibracion iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
