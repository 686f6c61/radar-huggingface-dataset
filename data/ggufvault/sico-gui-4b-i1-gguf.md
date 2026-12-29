# ggufvault/Sico-GUI-4B-i1-GGUF

## Resumen

Sico-GUI-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo microsoft/Sico-GUI-4B, realizada por ggufvault con llama.cpp. Sico-GUI-4B es un modelo de lenguaje y vision de 4,54 mil millones de parametros especializado en agentes GUI para entornos moviles, en particular Android, construido sobre la arquitectura Qwen3.5 (clase Qwen3_5ForConditionalGeneration). Su proposito es actuar como agente de uso de ordenador: interpretar capturas de pantalla y ejecutar acciones sobre la interfaz mediante llamadas a herramientas.

Esta version emplea cuantizacion no lineal compacta IQ4_XS con proteccion de tensores de salida y embedding en Q8_0, calibrada con el corpus bartowski_v6 (mezcla de chat, tool calling, codigo y razonamiento). El repositorio ocupa 2,7 GB y esta pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Es relevante ahora porque permite ejecutar un agente GUI multimodal de 4,5B en hardware de consumo, algo practico para automatizacion de dispositivos moviles sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 4.205.751.296 (4,54B segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix); versiones Q8_0, Q6_K, Q5_K_M y Q4_K_M en ggufvault/Sico-GUI-4B-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); repo de 2,7 GB |

## Arquitectura y entrenamiento

El modelo base microsoft/Sico-GUI-4B deriva de Qwen/Qwen3.5-4B y usa la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes (con soporte declarado tambien para video en la plantilla de chat). La plantilla ChatML de Qwen, con etiquetas think y modo de razonamiento, se conserva integra en los metadatos GGUF (tokenizer.chat_template, 7.756 caracteres, compatible con --jinja). El modelo esta especializado en agentes GUI: su entrenamiento esta orientado a tareas de control de interfaz movil, como refleja la grafica de AndroidWorld incluida en su model card.

No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO en la informacion proporcionada. La cuantizacion IQ4_XS de ggufvault se genero con llama.cpp usando una matriz de importancia (imatrix) y corpus de calibracion bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada cubre chat multi-turno, function calling, razonamiento matematico y codigo.

## Capacidades

- Agente GUI y computer-use: interpretacion de capturas de pantalla y ejecucion de acciones sobre la interfaz de Android.
- Modalidad imagen-texto: entrada multimillonaria con imagenes (etiquetas vision_start/image_pad/vision_end) y soporte de video en la plantilla.
- Generacion de texto conversacional con plantilla ChatML.
- Soporte de tool calling / function calling mediante etiquetas tool_call con JSON de nombre y argumentos.
- Capacidades de agente y razonamiento multi-paso, con modo thinking habilitado por la plantilla de Qwen.
- Razonamiento matematico y generacion de codigo (presentes en el corpus de calibracion y en la arquitectura Qwen3.5).
- Multilingue: limitado al ingles segun los metadatos del modelo.

## Casos de uso

- Automatizacion de tareas en Android: el modelo observa la pantalla y propone o ejecuta acciones concretas (pulsaciones, escritura, navegacion entre apps), util para pruebas QA automatizadas o asistencia a usuarios.
- Testing de aplicaciones moviles en CI: puede integrarse como agente que recorre flujos de la app y detecta fallos funcionales a partir de capturas, sin supervision humana.
- Agente de escritorio o movil embebido: con 2,7 GB en IQ4_XS puede ejecutarse localmente en dispositivos con poca memoria o en portatiles, ofreciendo automatizacion offline sin coste por llamada.
- Asistencia a usuarios con discapacidad o accesibilidad: interpretar la pantalla y sugerir acciones sobre la interfaz en tiempo real.
- Extraccion estructurada de informacion de pantallas: leer formularios, notificaciones o dialogos de aplicaciones y devolver datos en JSON via tool calling.
- Orquestacion con function calling en pipelines de agentes: conecta con herramientas externas (APIs, bases de datos) usando el formato tool_call de la plantilla ChatML.

## Benchmarks y rendimiento

Los unicos datos disponibles son las tasas de exito en AndroidWorld del modelo base (copiadas de microsoft/Sico-GUI-4B, previas a la cuantizacion):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| **Sico-GUI-4B** | **37,4** | **54,3** | **+17,0** |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks especificos para esta version cuantizada IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 3-4 GB para inferencia con IQ4_XS (archivo de pesos cerca de 2,5-2,7 GB) mas el overhead de la cache KV y de los tensores multimodales.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; en consumo cabe en RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090 (muy holgada).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB de VRAM util.
- Opciones de despliegue: llama.cpp (recomendado), Ollama, LM Studio, Jan, Open WebUI; los endpoints son compatibles con API estilo OpenAI segun los tags.
- Latencia y throughput: no disponibles. El repo de 2,7 GB y la cuantizacion IQ4_XS sugieren decenas de tokens por segundo en GPUs consumer, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AndroidWorld) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-4B (i1-GGUF) | 4,54B | no disponible | 54,3 (base sin cuantizar) | MIT | GGUF, repo local |
| Sico-GUI-2B | 2B aprox. | no disponible | 41,1 | no disponible | microsoft/Sico-GUI-2B |
| Sico-GUI-9B | 9B aprox. | no disponible | 61,5 | no disponible | microsoft/Sico-GUI-9B |
| Qwen3.5-4B (base) | 4B aprox. | no disponible | 37,4 | no disponible | Hugging Face |

Para el resto de alternativas (otros agentes GUI como modelos especializados de computer-use) no se dispone de datos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados; al estar entrenado solo en ingles, su comportamiento fuera de ese idioma es impredecible.
- Riesgo de alucinacion: presente en generacion de texto y en la planificacion de acciones sobre la interfaz; conviene validar las acciones ejecutadas en produccion.
- La cuantizacion IQ4_XS introduce perdida de precision; el rendimiento de 54,3 en AndroidWorld corresponde al modelo base sin cuantizar y puede degradarse ligeramente.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion, sin garantias.
- Limitaciones de contexto: la longitud maxima no esta documentada en la model card.
- El modelo esta orientado a Android; su uso en escritorio u otros sistemas no esta verificado.
- Requiere plantilla ChatML y --jinja en llama.cpp para el manejo correcto de imagenes, tool calling y modo thinking.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-4B-i1-GGUF
- Version con K-Quants estandar: https://huggingface.co/ggufvault/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Modelo upstream Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
