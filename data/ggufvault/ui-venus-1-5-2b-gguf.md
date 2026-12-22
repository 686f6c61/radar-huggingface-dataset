# ggufvault/UI-Venus-1.5-2B-GGUF

## Resumen

UI-Venus-1.5-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal UI-Venus-1.5-2B, desarrollado originalmente por inclusionAI y convertido a GGUF por ggufvault. Se trata de un modelo de vision-lenguaje orientado a la comprension de interfaces graficas (GUI), capaz de procesar imagenes y texto para tareas de grounding, reconocimiento de elementos de interfaz y razonamiento visual sobre capturas de pantalla.

El modelo emplea la arquitectura `Qwen3VLForConditionalGeneration` (`qwen3_vl`), con aproximadamente 2.030 millones de parametros en el checkpoint base (2,44B segun la model card del cuantizador). Esta disenado para ejecutarse localmente en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF.

Su relevancia actual radica en que ofrece capacidades de agente GUI y vision multimodal en un tamano que cabe en GPUs de consumo, con licencia Apache 2.0 y multiples niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M, Q4_K_M) para ajustar el equilibrio entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), transformer multimodal vision-lenguaje |
| Parametros totales | 2.031.739.904 (aprox. 2,03B en metadatos del Hub; 2,44B segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3-VL para generacion condicional multimodal, con un codificador visual acoplado a un modelo de lenguaje tipo transformer. La version GGUF conserva esta arquitectura y anade un fichero `mmproj` para el proyector multimodal, necesario en llama.cpp para procesar imagenes y video junto al texto.

La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp, usando el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada cubre chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original ni sobre si se aplicaron tecnicas de RLHF o DPO.

El chat template embebido es ChatML, con tokens de parada `<|im_end|>` y `<|im_start|>`, y soporta el formato de tool calling basado en etiquetas XML `<tool_call>`. Los valores por defecto de muestreo son `temperature=0.7`, `top_p=0.8`, `top_k=20` y `repetition_penalty=1.0`.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto (pipeline `image-text-to-text`).
- Comprension de interfaces graficas (GUI): grounding de elementos, localizacion de controles y descripcion de pantallas.
- Soporte de tool calling / function calling mediante el formato XML `<tool_call>` del chat template.
- Soporte de agentes GUI y razonamiento multi-paso orientado a tareas de interaccion con interfaces.
- Procesamiento de imagenes y video (el template incluye marcadores `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`).
- Capacidades conversacionales multi-turno con el formato ChatML.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de agentes GUI: el modelo puede recibir capturas de pantalla y localizar botones, campos de texto o menus para generar acciones de clic o escritura, integrandose en pipelines de automatizacion de escritorio o navegador.
- Testing de interfaces: analizar capturas de pantalla de aplicaciones para detectar elementos rotos, textos truncados o disposiciones incorrectas en un pipeline de QA visual.
- Asistentes de accesibilidad: describir el contenido de pantallas y controles a usuarios con discapacidad visual, aprovechando la entrada multimodal imagen-texto.
- Extraccion estructurada de informacion desde imagenes: convertir formularios, tablas o paneles de control capturados en pantalla a JSON mediante tool calling.
- Automatizacion RPA asistida por vision: sustituir selectores fragiles de DOM por reconocimiento visual de elementos en flujos de automatizacion de procesos.
- Despliegue local en portatiles o estaciones de trabajo: al estar cuantizado en GGUF y caber en GPUs de consumo, permite ejecutar un modelo multimodal sin depender de APIs en la nube.
- Prototipado rapido de agentes multimodales: usar Ollama o LM Studio para iterar sobre prompts y flujos de razonamiento visual antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en Q4_K_M, 2,8 GB en Q5_K_M, 3,2 GB en Q6_K y 4,2 GB en Q8_0 para los pesos del modelo, mas la memoria del proyector multimodal (`mmproj`) y la cache KV, que dependen del contexto.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM es suficiente para las cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4070 y superiores son adecuadas. En entornos de servidor, A100, H100 o L40S permiten mayor contexto y throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para Q4_K_M y Q5_K_M; 8 GB o mas para Q8_0 con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. No se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| UI-Venus-1.5-2B-GGUF | ~2,03B | no disponible | apache-2.0 | GGUF | Vision-lenguaje orientado a GUI, cuantizado por ggufvault |
| inclusionAI/UI-Venus-1.5-2B | ~2,03B | no disponible | apache-2.0 | safetensors | Modelo base original sin cuantizar |
| Qwen3-VL (familia) | no disponible | no disponible | no disponible | safetensors, GGUF | Arquitectura base sobre la que se construye UI-Venus |
| Otros modelos GUI-agent de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo orientado a GUI, puede tener sesgos hacia interfaces en ingles o disenos de aplicaciones concretas.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar descripciones o coordenadas de elementos inexistentes en la pantalla; conviene validar las salidas en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la informacion disponible y los idiomas soportados no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base inclusionAI/UI-Venus-1.5-2B por si anade condiciones adicionales.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M pueden degradar la precision en tareas de grounding fino (coordenadas exactas); para tareas criticas de localizacion de elementos se recomienda Q8_0 o el modelo base en safetensors. El proyector multimodal (`mmproj`) debe cargarse junto al modelo en llama.cpp para que la entrada de imagen funcione.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-1.5-2B
- Repositorio i1-GGUF (cuantizaciones IQ): https://huggingface.co/ggufvault/UI-Venus-1.5-2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
