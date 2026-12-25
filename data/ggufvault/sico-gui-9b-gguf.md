# ggufvault/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B-GGUF es la version cuantizada en formato GGUF de `microsoft/Sico-GUI-9B`, un modelo multimodal vision-lenguaje de 9,41 mil millones de parametros orientado a agentes de interfaz grafica (GUI agents) para escritorio y dispositivos moviles, con enfasis declarado en Android. La cuantizacion la realiza el usuario `ggufvault` mediante `llama.cpp` con el metodo de K-Quants estaticos, generando variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de la automatizacion de interacciones con interfaces visuales: dado un screenshot y una instruccion en lenguaje natural, el modelo genera la accion siguiente (tap, swipe, texto, navegacion) dentro de un bucle de control de agente. Su relevancia actual radica en que permite desplegar un agente GUI local sin depender de APIs en la nube, algo critico cuando se procesan capturas de pantalla que contienen datos sensibles. El modelo base deriva de la linea Qwen3.5 y emplea la arquitectura `Qwen3_5ForConditionalGeneration` con plantilla de chat ChatML.

La ficha se centra en la variante GGUF, si bien la mayoria de los datos de arquitectura y evaluacion proceden del modelo base de Microsoft, ya que la model card de la cuantizacion los replica como referencia previa a la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal vision-lenguaje) |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (mas archivo mmproj para la torre de vision) |
| Modelo base | microsoft/Sico-GUI-9B |
| Linaje upstream | Qwen/Qwen3.5-9B |
| Plantilla de chat | ChatML, con soporte de razonamiento (7.756 caracteres, compatible con `--jinja`) |
| Tokens EOS / stop | `<|im_end|>`, `<|im_start|>` |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 32,0 GB |
| Descargas / likes | 2.952 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura corresponde a `Qwen3_5ForConditionalGeneration`, un transformer multimodal de Qwen3.5 adaptado para entrada imagen-texto: la plantilla Jinja2 incrustada en el GGUF define tokens dedicados `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>` y `<|video_pad|>`, lo que indica soporte de imagenes y de entradas de video (aunque el tag y el pipeline publicados son de imagen-texto). El modelo se ejecuta con un archivo `mmproj` que contiene la torre de vision separada, un detalle relevante para el despliegue en llama.cpp.

El entrenamiento del modelo base es un proceso de ajuste para agentes GUI documentado por Microsoft en una grafica de tasa de exito con respecto a rondas de entrenamiento (figura `tsr_loop1_7.png`). No se especifica en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; solo se dispone de resultados de evaluacion en AndroidWorld antes y despues del ajuste. La cuantizacion de ggufvault emplea un corpus de calibracion propio denominado `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y cadena de pensamiento), compuesto por el archivo de calibracion de Bartowski v5 junto con `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de preservar precision en multiples dominios tras la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa capturas de pantalla junto a instrucciones en lenguaje natural.
- Agentica GUI: generacion de acciones de interfaz (clics, gestos, introduccion de texto, navegacion) en bucles multirronda de control de agente.
- Formato de tool calling explicitamente definido en la plantilla: bloques `<tool_call>` con JSON de nombre y argumentos dentro de ChatML.
- Modo de razonamiento (thinking) soportado por la plantilla ChatML de Qwen, con etiquetas think gestionadas por la plantilla.
- Soporte de entrada de imagen (y tokens de video en la plantilla) con multiples imagenes por conversacion; se prohibe contenido visual en mensajes de sistema segun la plantilla.
- Agentes multi-paso sobre Android, con el foco declarado en entornos moviles y computer use.
- Capacidad conversacional segun el tag `conversational`.
- Multilingue: limitado a ingles segun metadatos (`language: en`).

## Casos de uso

- Automatizacion de pruebas E2E en Android: el modelo puede consumir la captura de pantalla de un emulador y decidir la siguiente accion, permitiendo ejecutar flujos de regresion sobre la interfaz sin frameworks de automatizacion basados en selectores. La tasa de exito declarada de 61,5 en AndroidWorld frente a 45,4 de la base Qwen3.5 legitima este uso.
- Asistentes de accesibilidad para dispositivos moviles: traducir una instruccion hablada ("abre ajustes y activa el ahorro de bateria") en una secuencia de acciones sobre la pantalla, desplegado en local para no enviar capturas fuera del dispositivo.
- Agente de computer use para escritorio: Aplicaciones de automatizacion personal o de oficina que necesitan interactuar con software legado sin API, guiados por un modelo que interpreta la interfaz visual.
- Agentes RPA autoalojados en entornos regulados: al distribuir bajo MIT y ejecutarse en llama.cpp, permite procesar pantallas con informacion medica, financiera o personal sin salida a la nube, cumpliendo requisitos de soberania de datos.
- Soporte remoto de dispositivos: analisis de una captura enviada por un usuario y generacion de instrucciones paso a paso para completar la tarea, con llamadas a herramientas para recuperar guias o datos.
- Evaluacion y benchmarking interno de agentes GUI: replicar o comparar el rendimiento de diferentes runtime (llama.cpp, Ollama, LM Studio) y cuantizaciones sobre el mismo benchmark AndroidWorld o tareas propias, midiendo la perdida de tasa de exito por cuantizacion.
- Orquestacion de aplicaciones moviles en laboratorio: pipelines de CI que instalan APK, toman capturas con adb y consultan al modelo la siguiente accion para detectar regresiones funcionales.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo base antes de la cuantizacion y miden la tasa de exito en AndroidWorld:

| Modelo | Qwen3.5 base | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks para las variantes GGUF cuantizadas en la informacion disponible; los valores anteriores son la linea base de referencia antes de la cuantizacion. Tampoco hay datos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para Q8_0 con pesos de 9,41B: aproximadamente 10-11 GB solo para pesos, sumando la torre de vision `mmproj` (unos cientos de MB) y KV cache; presupuesto realista de 12-16 GB para contexto moderado.
- VRAM estimada para Q4_K_M: aproximadamente 5,5-7 GB con overhead de runtime; presupuesto realista de 8-12 GB segun longitud de contexto.
- GPU recomendadas: A100 40GB, H100 80GB, L40S, RTX A6000 para produccion con concurrencia; RTX 4090, RTX 4080/4070 Ti Super, RTX 3090 para uso individual en Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo en cuantizaciones Q4_K_M y Q5_K_M en GPUs de 12-16 GB; Q8_0 exige 16 GB o mas y parcialmente descarga capas a CPU en tarjetas de 12 GB.
- Despliegue: llama.cpp (con `--jinja` para la plantilla de chat), Ollama, LM Studio, Jan y Open WebUI son los runtime listados en la model card; el repo se etiqueta tambien como `transformers` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.
- Requiere cargar el archivo `mmproj` junto al GGUF para las entradas visuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AndroidWorld, TSR) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Sico-GUI-9B (base, safetensors) | 9,41B | no disponible | 61,5 | MIT | Hugging Face |
| Sico-GUI-9B-GGUF (este) | 9,41B | no disponible | Sin datos post-cuantizacion | MIT | Hugging Face |
| Qwen3.5-9B (base upstream) | ~9B | no disponible | 45,4 | no disponible en la informacion | Hugging Face |
| Sico-GUI-4B | ~4B | no disponible | 54,3 | MIT | Hugging Face |

La comparativa interna de la familia Sico-GUI muestra que 9B supera a 4B en 7,2 puntos de tasa de exito en AndroidWorld, aunque el 4B ofrece un coste de inferencia notablemente menor y cabe en GPUs de 8 GB en Q4_K_M. No hay datos comparativos frente a otros agentes GUI como los de la familia de modelos de computer use de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: el modelo solo esta etiquetado para ingles; el uso en castellano no esta garantizado y podria degradar la precision en la generacion de acciones.
- Alucinacion: como agente GUI que predice acciones sobre capturas, puede generar comandos o coordenadas inexistentes; se requiere un ejecutor con validacion y reintentos.
- Contexto: no se ha publicado la longitud de contexto; modelos de Qwen3.5 tienen contexto largo, pero no hay confirmacion en los datos disponibles. Reducir este parametro es responsabilidad del operador.
- La cuantizacion introduce deriva respecto al modelo base; no hay evaluacion cuantizada que cuantifique la perdida de TSR en AndroidWorld. Conviene validar tareas criticas antes de produccion.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, pero obliga a conservar el aviso de copyright y la licencia.
- La torre de vision se distribuye como `mmproj` separado; olvidarse de cargarla deshabilita por completo la entrada de imagen.
- Restricciones de la plantilla de chat: no se admiten imagenes ni videos en el mensaje de sistema; los mensajes con contenido visual deben respetar el esquema esperado o la plantilla lanza excepcion.
- Uso en dispositivos Android reales implica permisos de accesibilidad y captura de pantalla: revisar implicaciones de seguridad y privacidad antes de produccion.
- El modelo puede replicar sesgos presentes en datos de interfaces de Android, especialmente hacia disenos y flujos de aplicaciones mayoritarios en el dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Sico-GUI-9B-i1-GGUF
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
