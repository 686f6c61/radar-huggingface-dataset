# ggufvault/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es la version cuantizada en formato GGUF de Inkling-2-Mini, un modelo multimodal de tipo imagen-texto a texto desarrollado por Thinking Machines y distribuido en cuantizaciones estaticas K-Quant por el usuario ggufvault. El modelo base cuenta con aproximadamente 26.000 millones de parametros segun los metadatos del Hub (26,39B en la documentacion del cuantizador) y emplea una arquitectura MoE denominada `Inkling2LoopForConditionalGeneration`, implementada en llama.cpp como `inkling2_loop`.

El repositorio ofrece pesos en Q8_0 y Q6_K (con mencion adicional a Q5_K_M y Q4_K_M en la model card) pensados para despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Incluye ademas el archivo mmproj necesario para procesar imagenes y una plantilla de chat Jinja2 embebida en cada GGUF que gestiona tool calling, roles de mensaje y un parametro `reasoning_effort` con niveles de esfuerzo de razonamiento de `none` a `max`.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de aproximadamente 26B con soporte de herramientas y razonamiento configurable en infraestructura local, sin depender de APIs propietarias, bajo licencia Apache 2.0. El repositorio ocupa 51,9 GB e incluye resultados de evaluacion y calibracion con un corpus hibrido de chat, tool calling, codigo y cadena de pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE, `Inkling2LoopForConditionalGeneration` (`inkling2_loop`) |
| Parametros totales | 26.070.385.152 (~26B; 26,39B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K (la model card cita tambien Q5_K_M y Q4_K_M como metodo de cuantizacion K-Quant estatico) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); includes mmproj para vision |
| Pipeline | image-text-to-text (multimodal, vision) |
| Tamano del repositorio | 51,9 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Linea ascendente | thinkingmachines/Inkling-2-Mini-Base |
| Token EOS | `<|content_model_end_sampling|>` |
| Temperatura por defecto | 1.0 (`generation_config.json`) |
| Metodo de cuantizacion | K-Quant estatico con llama.cpp, calibracion imatrix (`bartowski_v6`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) identificada como `Inkling2LoopForConditionalGeneration`, con un identificador de arquitectura `inkling2_loop` en llama.cpp. Es un modelo multimodal de tipo imagen-texto a texto que requiere el proyector `mmproj` para el procesamiento de imagenes. La model card no detalla el numero de expertos, los parametros activos por token ni el mecanismo concreto del "loop" que da nombre a la arquitectura.

En cuanto al entrenamiento, la informacion disponible corresponde al proceso de cuantizacion, no al preentrenamiento: la calibracion se realizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, combinando chat, herramientas, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset original ni el uso de RLHF o DPO.

La plantilla de chat Jinja2 embebida (6.868 caracteres, copiada del modelo base) define un protocolo propio con tokens como `<|message_user|>`, `<|message_model|>`, `<|message_system|>` y `<|message_tool|>`, declaracion de herramientas en XML/JSON, y un parametro `reasoning_effort` con valores `none` (0.0), `minimal` (0.1), `low` (0.2), `medium` (0.7), `high` (0.9), `xhigh` (0.99) y `max` (0.99), por defecto 0.9. Requiere `--jinja` en llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia embebida.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`) mediante el proyector `mmproj`.
- Tool calling / function calling nativo: la plantilla declara funciones con nombre, descripcion y parametros en JSON, y soporta mensajes de rol `tool` con `tool_call_id` y nombre.
- Razonamiento configurable mediante `reasoning_effort`, con niveles de esfuerzo de razonamiento ajustables (etiquetas think gestionadas por la plantilla).
- Cadena de pensamiento y matematicas: el corpus de calibracion incluye `gsm8k`, lo que sugiere capacidad de razonamiento matematico.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python (`python_code_instructions_18k_alpaca`).
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Compatible con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Asistente multimodal local: procesar capturas de pantalla, documentos escaneados o fotografias e integrar la imagen junto con preguntas de texto, usando el archivo `mmproj` en llama.cpp u Ollama para mantener los datos en local.
- Agentes con herramientas en produccion: aprovechar la plantilla de tool calling embebida (declaracion de funciones en JSON y mensajes `tool`) para conectar el modelo a APIs, bases de datos o busquedas, con control del esfuerzo de razonamiento segun la latencia tolerada.
- Atencion al cliente automatizada: conversaciones multi-turno con acceso a funciones de consulta de pedidos o estado, gestionando la temperatura recomendada de 1.0 y el token EOS propio.
- Generacion y revision de codigo en pipelines internos: el modelo se calibro con codigo Python y soporta chat estructurado, lo que permite integrarlo en flujos de revision o generacion de pruebas sin salida a la nube.
- Razonamiento matematico asistido: usar el nivel `high` o `max` de `reasoning_effort` para problemas que requieren cadena de pensamiento, y `none` o `low` para respuestas rapidas.
- Despliegue en estaciones de trabajo con LM Studio u Open WebUI: ejecutar el modelo Q6_K o Q8_0 en local para prototipado, investigacion o evaluacion comparativa de cuantizaciones con la metrica de calidad del cuantizador.
- Evaluacion de cuantizaciones: el repositorio incluye etiqueta `eval-results`, util para comparar Q8_0 frente a Q6_K en tareas de chat, herramientas y codigo antes de fijar una version de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El repositorio incluye la etiqueta `eval-results` y menciona una calibracion con `gsm8k` y datos de codigo, pero no se aportan cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa a partir de los 26.070.385.152 parametros, Q8_0 requeriria del orden de 26 GB de pesos mas el `mmproj` y la cache KV; Q6_K del orden de 20-22 GB. Cifras estimadas, no publicadas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, el despliegue completo en Q8_0 encaja en GPUs de datacenter con 40-80 GB (A100, H100) y, con reservas, en GPUs de 48 GB; Q6_K podria encajar en GPUs de 24-32 GB segun la longitud de contexto y la cache.
- GPU de consumo: no hay confirmacion para RTX 4090 (24 GB); Q6_K podria ser viable con contexto corto y offload parcial a CPU, pero es una estimacion no verificada.
- Opciones de despliegue: llama.cpp con `--jinja`, Ollama, LM Studio, Jan, Open WebUI; el formato GGUF tambien es compatible con otros entornos que lo soporten.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica comparacion posible se limita a las cuantizaciones del propio repositorio y a su modelo base:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|
| ggufvault/Inkling-2-Mini-GGUF | ~26B (MoE) | no disponible | GGUF Q8_0, Q6_K | Apache 2.0 |
| thinkingmachines/Inkling-2-Mini | ~26B (MoE) | no disponible | pesos completos (formato no indicado) | Apache 2.0 |
| thinkingmachines/Inkling-2-Mini-Base | no disponible | no disponible | no disponible | Apache 2.0 (segun linea ascendente) |

No se conocen alternativas de la misma categoria con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- No hay informacion sobre sesgos, idiomas ni datos de entrenamiento originales; la evaluacion de sesgo queda pendiente.
- Riesgo de alucinacion no cuantificado: no se han publicado benchmarks de fidelidad.
- La cuantizacion introduce perdida de calidad frente al modelo base; el autor no publica una comparativa numerica entre Q8_0, Q6_K y pesos completos.
- La plantilla de chat exige `--jinja` y tokens especiales propios; errores en la configuracion del runtime pueden degradar la calidad de las respuestas y del tool calling.
- La temperatura por defecto es 1.0; en tareas deterministas de codigo o datos puede requerir ajuste.
- El repositorio ocupa 51,9 GB, lo que exige espacio en disco y puede complicar el despliegue en entornos con almacenamiento limitado.
- El autor del repositorio (ggufvault) es un cuantizador tercero, no el desarrollador del modelo base; conviene contrastar con la model card original de thinkingmachines/Inkling-2-Mini.
- La licencia Apache 2.0 permite uso comercial, pero no hay informacion sobre terminos adicionales del modelo base ni sobre restricciones de uso de la vision o del tool calling.
- No se dispone de datos sobre longitud de contexto ni idiomas soportados, lo que limita la planificacion de casos de uso de contexto largo o multilingues.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Linea ascendente: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
