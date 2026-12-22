# ggufvault/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B es un modelo vision-language de 9.000 millones de parametros orientado a la interaccion con interfaces graficas (GUI agents), desarrollado por Microsoft a partir de la familia Qwen3.5. Este repositorio, publicado por ggufvault, contiene la version cuantizada en formato GGUF del modelo original `microsoft/Sico-GUI-9B`, pensada para ejecucion local en llama.cpp, Ollama, LM Studio y runtimes compatibles.

El modelo resuelve la tarea de "computer use" y automatizacion de agentes moviles: dado un par imagen-texto (captura de pantalla de una interfaz Android o escritorio mas una instruccion), genera acciones estructuradas y llamadas a herramientas para completar la tarea. Su relevancia actual radica en que permite desplegar un agente de GUI de 9B en hardware de consumo, sin depender de APIs de terceros, con licencia MIT.

La arquitectura declarada es `Qwen3_5ForConditionalGeneration` (transformer multimodal con proyector de vision), con 9,41B de parametros segun la model card y 8.953.803.264 parametros registrados en los metadatos del Hub. El modelo soporta un unico idioma declarado: ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-language) |
| Parametros totales | 9,41B (model card); 8.953.803.264 en metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (con archivo mmproj para el proyector de vision) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 32,0 GB |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 7.756 caracteres, compatible con `--jinja` |
| Tokens de parada / EOS | `<\|im_end\|>`, `<\|im_start\|>` |

## Arquitectura y entrenamiento

El modelo base es `microsoft/Sico-GUI-9B`, derivado de `Qwen/Qwen3.5-9B`, con arquitectura `Qwen3_5ForConditionalGeneration`. Se trata de un transformer multimodal con un proyector de vision que procesa imagenes y videos mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), segun la plantilla Jinja embebida en el GGUF. La plantilla admite contenido multimodal en mensajes de usuario y asistente, pero rechaza imagenes y videos en mensajes de sistema.

La model card indica que el entrenamiento del modelo base sigue un proceso iterativo por rondas (se referencia una figura de "AndroidWorld success rate by training round"), lo que sugiere un bucle de entrenamiento con datos de trayectorias sobre entornos Android. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones de este repositorio se generaron con llama.cpp mediante conversion K-Quant estatica, calibrada con el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo: `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`).

## Capacidades

- Generacion de texto y razonamiento multimodal: entrada de imagen (y video) junto con texto, con salida de texto.
- Comprension de capturas de pantalla de interfaces graficas: orientado a agentes GUI y agentes moviles Android.
- Tool calling / function calling: la plantilla ChatML incluye una seccion `# Tools` con JSON de herramientas y salida en formato `<tool_call>{"name": ..., "arguments": ...}</tool_call>`.
- Agentes multi-paso: disenado para tareas de computer use con razonamiento encadenado y bucle de accion-observacion.
- Modo thinking: la plantilla se declara "thinking-ready" (etiquetas think), heredada de Qwen3.5.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Soporte de imagen y video en la plantilla de chat (con contador de imagenes y videos y marca opcional `add_vision_id`).

## Casos de uso

- Automatizacion de pruebas en Android: el modelo recibe la captura de pantalla y la instruccion de prueba, y devuelve la accion (tap, swipe, texto) que debe ejecutar el runner, permitiendo validar flujos de UI sin scripts fragiles.
- Agentes de computer use en escritorio: integrado en un bucle de observacion-accion sobre un entorno virtualizado, interpreta la pantalla y emite llamadas a herramientas para mover el raton, teclear o invocar comandos.
- Asistencia a usuarios moviles: un asistente local que, a partir de una captura, explica que hay en pantalla y guia al usuario paso a paso en la resolucion de una tarea concreta.
- RPA de bajo codigo: en lugar de selectores fijos, el modelo decide sobre la interfaz renderizada, lo que reduce el mantenimiento cuando la aplicacion cambia de layout.
- Evaluacion y generacion de datos sinteticos de trayectorias GUI: el modelo puede anotar capturas con la accion esperada para construir datasets de entrenamiento de agentes.
- Despliegue local en portatil o estacion de trabajo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, un agente GUI de 9B puede ejecutarse en una GPU de consumo con llama.cpp, Ollama o LM Studio, sin enviar capturas de pantalla a servicios externos (relevante por privacidad).
- Integracion en pipelines de CI/CD para smoke tests de aplicaciones moviles en emuladores, usando el modelo como oraculo de la siguiente accion a ejecutar.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible proceden de la model card del modelo base y corresponden a la tasa de exito en AndroidWorld (porcentaje de tareas completadas), comparando cada variante con su Qwen3.5 base:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar el proyector de vision ni el KV cache): aproximadamente 9,5 GB en Q8_0, 7,5 GB en Q6_K, 6,5 GB en Q5_K_M y 5,5 GB en Q4_K_M, calculados a partir de los 9,41B de parametros.
- El archivo mmproj del proyector de vision anade un consumo adicional no cuantificado en la informacion disponible; hay que sumarlo al presupuesto de memoria.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue de servidor; RTX 4090 (24 GB) para Q8_0 con margen amplio; RTX 4080/4070 Ti (12-16 GB) para Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: si, en Q4_K_M y Q5_K_M sobre GPU de 8-12 GB, y en Q8_0 sobre GPU de 12 GB o superior (siempre que el KV cache y el proyector de vision quepan en el margen restante).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el repositorio se declara compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento AndroidWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B (este repo, GGUF) | 9,41B | no disponible | 61,5 | MIT | GGUF en Hugging Face |
| Sico-GUI-9B (base, Microsoft) | 9,41B | no disponible | 61,5 | MIT | pesos originales en Hugging Face |
| Sico-GUI-4B | no disponible | no disponible | 54,3 | MIT | Hugging Face |
| Sico-GUI-0.8B | no disponible | no disponible | 29,0 | MIT | Hugging Face |
| Qwen3.5-9B (base sin ajuste GUI) | no disponible | no disponible | 45,4 | no disponible | Hugging Face |

La comparativa se limita a la familia Sico-GUI y a su base Qwen3.5-9B, que son los unicos modelos con datos en la informacion proporcionada. No se dispone de cifras para comparar con otros agentes GUI de la competencia.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que impide planificar tareas que requieran historiales largos de capturas y acciones.
- Riesgo de alucinacion: como modelo generativo de acciones sobre GUI, puede emitir coordenadas o llamadas a herramientas plausibles pero incorrectas; en produccion conviene validar cada accion contra el estado real de la interfaz.
- Sesgos: no se documentan sesgos especificos, pero el entrenamiento esta centrado en Android y no cubre todas las plataformas o idiomas de interfaz.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M introducen perdida de precision que puede degradar tareas de percepcion fina (lectura de texto pequeno en pantalla); para evaluacion se recomienda Q8_0.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero conviene revisar las condiciones del modelo base `microsoft/Sico-GUI-9B` y de `Qwen/Qwen3.5-9B` antes de redistribuir.
- Entrada de video: la plantilla declara soporte de video, pero no hay informacion sobre el rendimiento ni sobre el coste de memoria de esta modalidad.
- El repositorio no incluye datos de calibracion especificos para tareas GUI: la calibracion usa un corpus generico de chat, tool calling, matematicas y codigo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Repositorio i1-GGUF (iQuants ponderados): https://huggingface.co/ggufvault/Sico-GUI-9B-i1-GGUF
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
