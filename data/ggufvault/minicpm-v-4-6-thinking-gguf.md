# ggufvault/MiniCPM-V-4.6-Thinking-GGUF

## Resumen

MiniCPM-V-4.6-Thinking-GGUF es la version cuantizada en formato GGUF del modelo multimodal openbmb/MiniCPM-V-4.6-Thinking, publicada por el usuario ggufvault. Se trata de un modelo de vision-lenguaje (image-text-to-text) orientado a despliegue en dispositivo, con una arquitectura denominada MiniCPMV4_6ForConditionalGeneration y un total de 1.300 millones de parametros segun la model card (aunque los metadatos del Hub registran 752.161.600 parametros de pesos completos, cifra que conviene verificar en el repositorio original).

El modelo esta disenado para tareas conversacionales multimodales que combinan imagenes, video y texto, e incluye un modo de razonamiento ("thinking") integrado en su plantilla de chat. Su interes principal reside en que, en cuantizaciones Q4_K_M o Q5_K_M, ofrece capacidades de vision-lenguaje en un tamano de archivo del orden de 1-2 GB, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama o LM Studio.

Este repositorio concreto no es el modelo original, sino una redistribucion cuantizada estatica con calibracion mixta (chat, herramientas, codigo y cadena de pensamiento), pensada para inferencia local con el runtime de llama.cpp y el proyector multimodal mmproj. La licencia declarada es Apache 2.0, lo que facilita su uso comercial con las obligaciones habituales de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPMV4_6ForConditionalGeneration (transformer multimodal con proyector vision-lenguaje) |
| Parametros totales | 1,30B segun la model card; 752.161.600 en metadatos del Hub (dato discrepante, no disponible una cifra unica confirmada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); existen variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en el repositorio ggufvault/MiniCPM-V-4.6-Thinking-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con proyector multimodal mmproj |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MiniCPMV4_6ForConditionalGeneration, un diseno multimodal de tipo transformer para entrada image-text-to-text que incorpora un proyector visual (archivo mmproj) para alinear representaciones de imagen y video con el espacio de tokens del modelo de lenguaje. La model card no detalla el numero de capas, dimensiones ocultas ni el codificador visual empleado, por lo que estos datos figuran como no disponibles.

La version GGUF ha sido producida con llama.cpp mediante cuantizacion estatica K-Quants y una calibracion mixta denominada bartowski_v6 (GGUFVault v6 Hybrid: chat, herramientas, codigo y cadena de pensamiento), compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla busca preservar determinados sesgos de calidad de la cuantizacion en dominios de conversacion multi-turno, function calling, matematicas con razonamiento y codigo. No se informa en la informacion disponible sobre el proceso de entrenamiento del modelo original, el volumen de tokens, el dataset base ni el uso de RLHF o DPO.

La plantilla de chat es ChatML con soporte de etiquetas think, copiada del modelo original, de 7.299 caracteres y compatible con `--jinja`. Los tokens de parada son `<|im_start|>` y `<|im_end|>`. Los valores por defecto de muestreo extraidos de `generation_config.json` son temperature=0,7, top_p=1,0, top_k=0 y repetition_penalty=1,0.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato ChatML.
- Comprension de imagenes y video como entrada multimodal (image-text-to-text), admitida mediante tokens de relleno de imagen y video en la plantilla.
- Modo de razonamiento explicito ("thinking"), activado por defecto en la plantilla de chat y configurable con `enable_thinking`.
- Soporte de function calling y tool calling mediante herramientas declaradas en JSON dentro de la seccion `<tools>` del mensaje de sistema y salida en formato `<tool_call>`.
- Capacidades de codigo y matematicas potenciadas, segun el dataset de calibracion y las figura de evaluacion del modelo original.
- Uso en razonamiento multi-paso y agentes, al combinar tool calling con cadena de pensamiento.
- Capacidad de ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis documental en local: el archivo mmproj permite alimentar capturas de facturas, recibos o formularios y extraer campos estructurados mediante el mensaje de usuario con imagen, sin enviar datos a la nube. Adecuado por su tamano reducido y su licencia Apache 2.0.
- Soporte tecnico con capturas de pantalla: el modelo puede recibir una imagen de error y mantener una conversacion multi-turno para diagnosticar el fallo, usando la plantilla ChatML y el modo de razonamiento para explicar el diagnostico paso a paso.
- Asistente de accesibilidad para describir imagenes: generacion de descripciones de contenido visual en dispositivos con recursos limitados, aprovechando el identificador "On-Device Model" y las cuantizaciones Q4_K_M o Q5_K_M.
- Agente local con herramientas: combinando tool calling (declaracion de funciones en JSON en el mensaje de sistema) con gestion de imagenes, se pueden construir flujos multi-paso como "mira esta captura, consulta la API y devuelve un resumen", utiles en prototipos de agentes sobre escritorio.
- Revision de codigo a partir de diagramas o capturas: el modelo puede recibir una imagen de un ampolla de error o de un editor y producir una propuesta de correccion, apoyandose en el dataset de codigo de la calibracion.
- Deteccion visual de razonamiento guiado en educacion: ejercicios donde el alumno envía una foto de un problema (por ejemplo, de matematicas) y el modelo responde con razonamiento paso a paso, gracias al modo thinking y a la calibracion con gsm8k.
- Clasificacion y resumen de fotogramas de video en local: la plantilla admite tokens de video, por lo que puede usarse para resumir clips cortos o describir escenas en herramientas de gestion de medios desplegadas en estaciones de trabajo sin GPU dedicada.

## Benchmarks y rendimiento

La model card incluye figuras de evaluacion copiadas del modelo original (openbmb/MiniCPM-V-4.6-Thinking) para las variantes thinking e instruct, ademas de una figura de throughput, pero los valores numericos no estan presentes en la informacion proporcionada, ya que solo se referencian como imagenes externas.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, aproximada segun cuantizacion): Q8_0 en torno a 1,4 GB; Q6_K en torno a 1,1 GB; Q5_K_M en torno a 0,95 GB; Q4_K_M en torno a 0,85 GB. Debe anadirse aparte la memoria del proyector mmproj y la cache KV, cuyo tamano exacto no se detalla.
- Tamano del repositorio: 3,5 GB, lo que incluye todas las cuantizaciones y el proyector.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM libre; modelos como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU modernas con memoria unificada pueden ejecutarlo. En GPU de centro de datos (A100, H100) es innecesario por tamano, pero funcional.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM, y tambien en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La model card indica compatibilidad con `--jinja` para aplicar la plantilla.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo enlaza una figura de throughput del modelo original sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| ggufvault/MiniCPM-V-4.6-Thinking-GGUF | 1,30B (card) / 752M (metadatos) | no disponible | Apache 2.0 | Si (Q8_0 a Q4_K_M) | Multimodal imagen y video, modo thinking, tool calling |
| openbmb/MiniCPM-V-4.6-Thinking | no disponible en esta ficha | no disponible | Apache 2.0 | No indicado (formato original safetensors) | Modelo base sin cuantizar |
| Otros modelos VLM de ~1-3B (p. ej. familias Qwen2.5-VL o SmolVLM) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; solo se ha podido contrastar el modelo original con su derivado cuantizado.

## Limitaciones y advertencias

- Existe una discrepancia de parametros entre la model card (1,30B) y los metadatos del Hub (752.161.600), por lo que conviene verificar el modelo base antes de dimensionar infraestructura.
- La informacion de contexto, idiomas soportados y composicion del dataset original no esta disponible, lo que impide valorar su calidad multilingue o el contexto maximo real.
- La cuantizacion introduce degradacion de precision, especialmente en Q4_K_M, que puede afectar a tareas de razonamiento o de lectura precisa de texto en imagenes.
- No se han publicado resultados numericos de benchmarks en la informacion disponible, por lo que no se pueden dar cifras objetivas de calidad frente a alternativas.
- Riesgo de alucinacion inherente a modelos de vision-lenguaje de este tamano, especialmente en OCR de documentos densos y en razonamiento matemático largo.
- La plantilla desactiva las imagenes en el mensaje de sistema (raise_exception si se incluyen), por lo que los flujos deben enviar siempre imagenes en turnos de usuario.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y aviso de licencia; no hay restricciones adicionales conocidas, pero conviene revisar la licencia del modelo base original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no existe validacion de la comunidad sobre la calidad de estas cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiniCPM-V-4.6-Thinking-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.6-Thinking
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/MiniCPM-V-4.6-Thinking-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio oficial del proyecto MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de evaluacion thinking: https://raw.githubusercontent.com/openbmb/MiniCPM-V/main/assets/minicpmv4.6/thinking.png
- Figura de evaluacion instruct: https://raw.githubusercontent.com/openbmb/MiniCPM-V/main/assets/minicpmv4.6/instruct.png
- Figura de throughput: https://raw.githubusercontent.com/openbmb/MiniCPM-V/main/assets/minicpmv4.6/throughput.png
