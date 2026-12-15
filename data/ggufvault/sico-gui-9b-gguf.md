# ggufvault/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal microsoft/Sico-GUI-9B, un modelo vision-language de 9.410 millones de parametros orientado a la interaccion con interfaces graficas (GUI agents), con enfasis en entornos Android. La cuantizacion la realiza el usuario ggufvault mediante llama.cpp con cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La arquitectura declarada es Qwen3_5ForConditionalGeneration y la linea ascendente del modelo base es Qwen/Qwen3.5-9B.

El modelo resuelve el problema de automatizar tareas en interfaces moviles mediante agentes que interpretan capturas de pantalla y deciden acciones sobre la UI. Su relevancia radica en que el modelo base reporta una tasa de exito del 61,5 % en AndroidWorld frente al 45,4 % de su base Qwen3.5, una mejora de 16,1 puntos, lo que lo convierte en una opcion practica para computer-use en local sin depender de APIs en la nube.

Esta ficha se centra en la distribucion GGUF, que conserva el modelo base y el chat template ChatML de Qwen con soporte de razonamiento y tool calling, anadiendo archivos de proyeccion multimodal (mmproj) para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-language) |
| Parametros totales | 9.410 millones (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo vision-language que procesa texto e imagenes y genera texto, con soporte de plantilla ChatML de Qwen preparada para modo razonamiento (etiquetas think) y para tool calling. El modelo base microsoft/Sico-GUI-9B deriva de Qwen/Qwen3.5-9B y ha sido ajustado para tareas de agente GUI, en particular AndroidWorld, segun la curva de tasa de exito por ronda de entrenamiento incluida en la model card.

La cuantizacion se realizo con llama.cpp mediante K-Quants estaticos. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid, con mezcla de chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset de ajuste GUI ni si se emplearon tecnicas de RLHF o DPO; todos estos datos figuran como no disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Agente de interfaz grafica (GUI agent): interpretacion de capturas de pantalla y decision de acciones sobre la UI, con foco en Android y computer-use.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON en la plantilla ChatML.
- Modo razonamiento (thinking-ready) a traves de la plantilla Qwen con etiquetas think.
- Soporte de agentes multi-paso: la plantilla admite multiples imagenes y videos en los mensajes de usuario, con marcadores `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`.
- Capacidades multilingues limitadas al ingles (idioma declarado: en).
- Compatibilidad con endpoints y despliegue conversacional en runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Automatizacion de tareas en Android: el modelo puede recibir una captura de pantalla y decidir la siguiente accion (toque, deslizamiento, introduccion de texto) en un bucle de agente; su tasa de exito del 61,5 % en AndroidWorld lo hace adecuado para prototipos de agentes moviles en local.
- Soporte remoto y accesibilidad: interpretar la pantalla de un dispositivo y guiar al usuario o ejecutar acciones asistidas, aprovechando la entrada multimodal image-text-to-text.
- Testing automatizado de aplicaciones moviles: generar y ejecutar secuencias de interaccion sobre emuladores Android en pipelines de QA, con la ventaja de que la cuantizacion Q4_K_M reduce los requisitos de VRAM.
- Agentes de computer-use en escritorio: extender el modelo a tareas de escritorio mediante capturas de pantalla y tool calling para invocar acciones del sistema.
- Asistentes conversacionales con contexto visual: atender consultas sobre imagenes o pantallas en entornos sin conexion, desplegando los GGUF en Ollama o LM Studio.
- Investigacion en agentes GUI: usar el modelo como referencia reproducible en experimentos de planificacion multi-paso, comparando cuantizaciones Q8_0 frente a Q4_K_M para medir el impacto de la cuantizacion en la tasa de exito.
- Integracion en pipelines de automatizacion con function calling: el formato `<tool_call>` permite conectar el modelo a herramientas externas (APIs, scripts) en flujos de trabajo multi-paso.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden del modelo base microsoft/Sico-GUI-9B (cifras previas a la cuantizacion) y miden la tasa de exito en AndroidWorld:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|:---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks especificos para las versiones GGUF cuantizadas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en la informacion disponible. Tampoco hay datos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un modelo de 9,41B parametros en Q4_K_M ocupa del orden de 5-6 GB de pesos y en Q8_0 del orden de 10 GB, mas la memoria del proyector multimodal (mmproj) y la cache KV, cuyo tamano depende de una longitud de contexto no disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria en GPUs consumer de 8-16 GB en cuantizaciones bajas y en GPUs de datacenter (A100, H100) para Q8_0 con contexto largo.
- Cabe en GPU consumer: previsiblemente si en Q4_K_M y Q5_K_M en tarjetas de 8-12 GB, y en Q8_0 en tarjetas de 16 GB o superiores; sin cifras oficiales confirmadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el repositorio incluye mmproj para vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento AndroidWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B (GGUF) | 9,41B | no disponible | 61,5 (base, pre-cuantizacion) | MIT | GGUF en HF |
| Sico-GUI-4B | no disponible | no disponible | 54,3 | no disponible | modelo base en HF |
| Sico-GUI-2B | no disponible | no disponible | 41,1 | no disponible | modelo base en HF |
| Sico-GUI-0.8B | no disponible | no disponible | 29,0 | no disponible | modelo base en HF |
| Qwen3.5-9B (base) | no disponible | no disponible | 45,4 | no disponible | modelo base en HF |

La comparativa se limita a la familia Sico-GUI y a su base Qwen3.5, ya que no se proporcionan datos de otros modelos de agentes GUI comparables.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (en); el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; en tareas de agente GUI, una accion erronea sobre la interfaz puede tener consecuencias reales en el dispositivo.
- Contexto: la longitud de contexto no esta disponible, lo que dificulta planificar tareas de agente de muchos pasos o conversaciones largas.
- Cuantizacion: las cifras de rendimiento corresponden al modelo base sin cuantizar; las versiones Q4_K_M y Q5_K_M pueden degradar la precision en tareas de percepcion visual y decision de acciones.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base microsoft/Sico-GUI-9B y de Qwen3.5-9B.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; la cuantizacion es de un tercero (ggufvault) y no cuenta con validacion oficial de Microsoft.
- Multimodalidad: la plantilla rechaza imagenes o videos en mensajes de sistema; el uso de vision requiere cargar el mmproj correspondiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Linea ascendente: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/Sico-GUI-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
