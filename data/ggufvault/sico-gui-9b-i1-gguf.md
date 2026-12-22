# ggufvault/Sico-GUI-9B-i1-GGUF

## Resumen

Sico-GUI-9B es un modelo multimodal de tipo vision-language orientado a agentes que operan interfaces graficas (GUI agents), desarrollado por Microsoft sobre la base de Qwen3.5-9B. Resuelve el problema de automatizar la interaccion con interfaces moviles, en particular Android, interpretando capturas de pantalla y generando acciones sobre la UI. Su relevancia actual radica en que los agentes de computer-use estan pasando de prototipos a despliegues reales, y un modelo de ~9B parametros puede ejecutarse en hardware local.

Este repositorio concreto, `ggufvault/Sico-GUI-9B-i1-GGUF`, no es el modelo original sino una cuantizacion GGUF en formato iMatrix (IQ4_NL e IQ4_XS) producida por ggufvault con llama.cpp, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La cuantizacion protege las tensores de salida y embedding en Q8_0 y usa el corpus de calibracion `bartowski_v6` (mezcla de chat, tool calling, codigo y chain-of-thought). La arquitectura declarada es `Qwen3_5ForConditionalGeneration` con 9.41B parametros y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 9.41B (8.953.803.264 en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0/Q6_K/Q5_K_M/Q4_K_M en repo separado |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | microsoft/Sico-GUI-9B (lineage: Qwen/Qwen3.5-9B) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con `--jinja` |
| Tokens EOS/stop | `<|im_end|>`, `<|im_start|>` |
| Tamano del repo | 12.8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal con torre de vision que procesa imagenes y video mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), segun se deduce de la plantilla Jinja2 embebida en el GGUF. El modelo base Sico-GUI-9B parte de Qwen3.5-9B y se ha afinado especificamente para tareas de agente GUI en Android. La model card menciona un entrenamiento iterativo por rondas (figura `tsr_loop1_7.png`, "AndroidWorld success rate by training round"), lo que sugiere un bucle de mejora con datos de interaccion.

Este repositorio no aporta datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO del modelo base. Lo que si documenta es el proceso de cuantizacion: calibracion con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), con perfil `sota_protect` y proteccion de tensores de salida/embedding en Q8_0. El uso de iMatrix (quantizacion no lineal con importancia por tensor) busca reducir la perdida de calidad frente a K-quants estandar a igualdad de bits.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML de Qwen.
- Comprension de imagenes y video (vision-language), con marcadores de vision en la plantilla de chat.
- Agente GUI para Android: interpretacion de capturas de pantalla y generacion de acciones sobre la interfaz.
- Soporte de tool calling / function calling mediante el bloque `<tool_call>` con argumentos JSON.
- Razonamiento multi-paso orientado a tareas de agente (la plantilla se declara "Thinking-Ready", con etiquetas think).
- Modo de razonamiento extendido compatible con el ecosistema Qwen3.5.
- Capacidades multilingues limitadas al ingles (`language: en`).

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe capturas de pantalla y emite acciones (toques, texto, navegacion) para completar flujos como configurar ajustes o rellenar formularios, aprovechando su entrenamiento especifico en AndroidWorld.
- Testing de aplicaciones moviles: integrado en pipelines de QA, puede recorrer pantallas y detectar regresiones de UI de forma autonoma sin scripts fragiles basados en coordenadas fijas.
- Agente de computer-use en escritorio remoto: con soporte de vision y tool calling, puede operar sobre entornos virtualizados donde se exponga una captura de pantalla como herramienta.
- Asistente de accesibilidad: interpreta la pantalla y guia al usuario paso a paso, o ejecuta acciones en su nombre mediante function calling.
- RPA ligero en local: al ser GGUF cuantizado, puede desplegarse en un portatil o mini-PC con Ollama para automatizar tareas repetitivas sin enviar capturas a la nube, relevante por privacidad.
- Extraccion estructurada de informacion de pantallas: dado un screenshot, devuelve JSON con campos detectados (precios, formularios, estados) usando el formato de tool call.
- Prototipado de agentes multi-paso: combinado con un orquestador, el modelo planifica y ejecuta secuencias de acciones con verificacion intermedia mediante nuevas capturas.

## Benchmarks y rendimiento

La model card incluye cifras del modelo base (pre-cuantizacion) en AndroidWorld, tasa de exito (%):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12.4 | 29.0 | +16.7 |
| Sico-GUI-2B | 12.1 | 41.1 | +29.0 |
| Sico-GUI-4B | 37.4 | 54.3 | +17.0 |
| Sico-GUI-9B | 45.4 | 61.5 | +16.1 |

No se han publicado en la informacion disponible resultados de benchmarks para la version cuantizada IQ4_NL/IQ4_XS; las cifras anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: con IQ4_XS/IQ4_NL, aproximadamente 5-6 GB de pesos mas overhead de contexto y vision; el repo completo ocupa 12.8 GB porque incluye varias cuantizaciones.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080/4070 Ti para ejecucion comoda con contexto amplio; A100/H100 solo si se sirve en produccion con batching.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con IQ4 (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070). En 8 GB puede requerir contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo se declara `endpoints_compatible`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota: al ser un modelo multimodal, el soporte de vision en llama.cpp/Ollama depende de la version y del proyector multimodal; conviene verificar compatibilidad antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B (este, cuantizado) | 9.41B | no disponible | Agente GUI Android, vision-language | MIT | GGUF en HF |
| Sico-GUI-4B | ~4B | no disponible | Agente GUI Android | MIT (segun modelo base) | HF (modelo base) |
| Sico-GUI-2B | ~2B | no disponible | Agente GUI Android | MIT (segun modelo base) | HF (modelo base) |
| Qwen3.5-9B (lineage) | ~9B | no disponible | LLM multimodal generalista | no disponible | HF |

La comparativa mas directa es con la propia familia Sico-GUI: el 9B obtiene 61.5 en AndroidWorld frente a 54.3 del 4B y 41.1 del 2B, con un coste de ~2.3x y ~4.7x mas parametros respectivamente. Frente a Qwen3.5-9B base, el afinado aporta +16.1 puntos en la tarea de agente GUI. No se dispone de datos de otros modelos de computer-use en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre AndroidWorld y datos de UI, puede generalizar peor a interfaces no representadas.
- Riesgo de alucinacion: como todo modelo generativo en tareas de agente, puede emitir acciones sobre elementos inexistentes o mal localizados; se recomienda verificacion con captura posterior.
- Idioma: solo ingles (`en`); el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no se especifica en la ficha; en despliegues con vision el consumo de tokens por imagen es alto.
- Cuantizacion: IQ4_NL/IQ4_XS introducen perdida de precision frente al modelo original; para tareas criticas de agente conviene validar la tasa de exito real tras cuantizar.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base microsoft/Sico-GUI-9B y de Qwen3.5-9B, ya que la cuantizacion hereda restricciones del upstream.
- Soporte multimodal en runtime: llama.cpp y Ollama pueden no soportar el proyector de vision de este modelo en todas sus versiones; verificar antes de produccion.
- El repositorio incluye varias cuantizaciones (12.8 GB totales); descargar solo el archivo IQ4 deseado para no consumir disco innecesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-9B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Lineage upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- K-quants estandar del mismo autor: https://huggingface.co/ggufvault/Sico-GUI-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
