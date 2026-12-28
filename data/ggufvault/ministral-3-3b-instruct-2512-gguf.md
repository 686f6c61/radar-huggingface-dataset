# ggufvault/Ministral-3-3B-Instruct-2512-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-GGUF es la version cuantizada en formato GGUF del modelo multimodal Ministral-3-3B-Instruct-2512 de Mistral AI, preparada por el usuario ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo original combina procesamiento de texto e imagen (pipeline image-text-to-text) y esta orientado a tareas conversacionales con soporte de llamadas a herramientas en un tamano compacto de 3,85B de parametros.

La relevancia de esta publicacion radica en que ofrece conversiones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) de un modelo multimodal de Mistral con licencia Apache 2.0, lo que permite ejecutar inferencia texto-imagen en hardware de consumo sin depender de la nube. El repositorio incluye el proyector multimodal (mmproj) y la plantilla de chat Jinja de Mistral lista para `--jinja`, ademas de un corpus de calibracion hibrido (chat, herramientas, codigo y razonamiento).

El modelo cubre ocho idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino) y declara compatibilidad con vLLM y mistral-common, lo que facilita tanto el uso en portatil como su integracion en servidores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (multimodal texto-imagen) |
| Parametros totales | 3,85B (3.429.006.336 pesos en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision); repositorio de 11,9 GB |

## Arquitectura y entrenamiento

El modelo subyacente emplea la arquitectura Mistral3ForConditionalGeneration, que combina un decoder transformer de Mistral 3 con un proyector multimodal para entrada de imagenes, dando lugar a un pipeline image-text-to-text. El repositorio GGUF ha sido generado mediante conversion estatica K-Quant con llama.cpp a partir de mistralai/Ministral-3-3B-Instruct-2512, cuya ascendencia es mistralai/Ministral-3-3B-Base-2512.

El proceso de cuantizacion utiliza el corpus de calibracion `bartowski_v6` de GGUFVault (hibrido de chat, herramientas, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar la precision en conversacion multi-turno, llamadas a funciones, matematicas y generacion de codigo tras la cuantizacion. No se detallan en la informacion disponible el numero total de tokens de entrenamiento del modelo original, la composicion exacta del dataset base ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Mistral (`<s>[INST]...[/INST]`) y soporte `--jinja`.
- Comprension de imagenes y respuestas texto-imagen (pipeline image-text-to-text, archivo mmproj incluido).
- Soporte de tool calling y function calling mediante bloque `[AVAILABLE_TOOLS]` y salida `[TOOL_CALLS]`.
- Razonamiento matemático y de cadena de pensamiento, reforzado por la mezcla de calibracion con GSM8K.
- Generacion y edicion de codigo (influencia del dataset python_code_instructions_18k_alpaca en calibracion).
- Multilingue en ocho idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Compatibilidad con vLLM y mistral-common para despliegue en servidor.
- Plantilla de sistema por defecto con fecha actual y reglas de uso de herramientas embebidas en el chat template.
- Capacidad de resolucion de fechas relativas ("ayer") mediante logica en la plantilla Jinja.

## Casos de uso

- Atencion al cliente automatizada con soporte de imagenes: un asistente puede recibir capturas de pantalla o fotos del usuario y responder citando elementos visuales, aprovechando el pipeline image-text-to-text y la ventana de contexto del modelo.
- Asistente local para analisis de documentos escaneados: combinando el mmproj para extraccion visual con el modelo de texto se pueden procesar facturas, tickets o formularios en un portatil sin conexion.
- Integracion de agentes con function calling: el formato `[TOOL_CALLS]` permite orquestar APIs externas (calendario, busqueda, bases de datos) desde aplicaciones de escritorio con Ollama.
- Generacion y revision de codigo en IDE local: el modelo puede autocompletar y explicar fragmentos en un editor con LM Studio o llama.cpp, manteniendo el codigo en local.
- Traduccion multilingue en tiempo real: al cubrir en, fr, es, de, it, pt, nl y zh se puede usar como motor de traduccion offline en aplicaciones de comunicacion.
- Prototipado de asistentes con vision en Raspberry Pi o mini-PC: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo completo con vision en 4-6 GB de VRAM o RAM unificada.
- Clasificacion y resumen de imagenes medicas o industriales anonimizadas: al ejecutarse localmente, el modelo permite tratar fotografias sensibles sin enviarlas a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion utilizado para la cuantizacion, pero no aporta metricas como MMLU, HumanEval o GSM8K del modelo base ni de las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia del conjunto (LLM + mmproj):
  - Q8_0: aproximadamente 4,2 GB.
  - Q6_K: aproximadamente 3,3 GB.
  - Q5_K_M: aproximadamente 2,8 GB.
  - Q4_K_M: aproximadamente 2,5 GB.
  - A estas cifras debe sumarse el espacio del proyector multimodal y el overhead del contexto activo.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4 o superiores; en CPU, un equipo con 16 GB de RAM puede ejecutar Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB de VRAM o mas (RTX 2060 6 GB, GTX 1660 Super, RTX 3050, Apple Silicon con 16 GB unificados, etc.).
- Opciones de despliegue: llama.cpp (con `--mmproj` para vision), Ollama, LM Studio, Jan, Open WebUI y vLLM para servidor.
- Latencia y throughput estimados: no disponibles; dependen de la GPU y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-GGUF (este) | 3,85B | No disponible | Si (mmproj) | Apache 2.0 | Cuantizaciones K-Quant estaticas; 8 idiomas |
| Ministral-3-3B-Instruct-2512 (original) | 3,85B | No disponible | Si | Apache 2.0 | Pesos safetensors, requiere GPU con mas VRAM |
| Ministral-3-3B-Instruct-2512 i1-GGUF (ggufvault) | 3,85B | No disponible | Si | Apache 2.0 | Variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M |
| Modelos GGUF similares de la categoria 3B multimodal | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a un modelo de 3,85B; la plantilla por defecto pide al modelo consultar herramientas antes de responder, pero puede inventar datos si no hay acceso a herramientas.
- La cuantizacion introduce perdida de precision; Q4_K_M puede degradar tareas de razonamiento matematico y codigo frente a Q8_0.
- Conocimiento base del modelo congelado a 2023-10-01 segun la plantilla del sistema; no sirve para consultas de actualidad sin herramientas externas.
- Longitud de contexto no documentada en la informacion disponible; no debe asumirse cobertura de conversaciones muy largas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del repositorio original de Mistral AI por si hubiera condiciones adicionales.
- El soporte de vision depende de usar correctamente el archivo mmproj junto con el GGUF; su omision desactiva la parte multimodal.
- El modelo ha sido cuantizado por un tercero (ggufvault), no por Mistral AI, por lo que su comportamiento puede diferir del original.
- No se publican benchmarks verificables en el repositorio; la calidad debe validarse en el caso de uso concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-GGUF
- Repositorio de variantes iMatrix: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF
- Modelo original Instruct: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca`
