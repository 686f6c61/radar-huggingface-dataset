# ggufvault/Fara1.5-9B-i1-GGUF

## Resumen

Fara1.5-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo microsoft/Fara1.5-9B, un modelo vision-lenguaje orientado a agentes de uso de ordenador (computer-use) y automatizacion de navegador web, desarrollado originalmente por Microsoft sobre la base de Qwen3.5-9B. La cuantizacion la ha realizado ggufvault con el metodo i1-GGUF (cuantizacion no lineal con protección de tensores de salida y embeddings), pensada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar localmente agentes CUA (computer-use agents) capaces de interactuar con interfaces web y escritorios mediante llamadas a herramientas, en un tamano de 9.41B parametros que cabe en hardware de consumo con cuantizaciones de 4 bits. Su relevancia inmediata radica en que permite automatizacion de navegador y tareas agenticas multi-paso sin depender de APIs remotas, manteniendo un rendimiento cercano al modelo original en benchmarks de agentes web.

La arquitectura subyacente es Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML compatible con modo thinking y tool calling mediante etiquetas tool_call. El repositorio publica principalmente IQ4_XS y el tamano total del repo es de 6.1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, multimodal vision-language) |
| Parametros totales | 9.41B segun model card (8.953.803.264 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con protección de tensores); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI); repositorio base en formato transformers |

## Arquitectura y entrenamiento

El modelo base Fara1.5-9B deriva de la familia Qwen3.5 de Qwen, con arquitectura Qwen3_5ForConditionalGeneration, un modelo multimodal de vision-lenguaje que acepta imagenes y video (plantilla con tokens vision_start, image_pad y vision_end). La plantilla de chat es ChatML, con etiquetas de thinking opcionales y soporte de tool calling mediante el esquema tools en el mensaje de sistema y etiquetas tool_call en la respuesta.

Sobre el proceso de entrenamiento del modelo base no se detallan en la informacion proporcionada los volumenes de tokens, la composicion del dataset ni si hubo RLHF/DPO. La cuantizacion i1-GGUF si documenta su proceso: calibracion con el corpus bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat multi-turno, tool calling, cadena de pensamiento matemático y codigo), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El perfil de cuantizacion usa protección de tensores de salida y embeddings en Q8_0 (perfil kaggle_27b_q8, referencia bartowski_v6).

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Vision-lenguaje: acepta imagenes y video como entrada, con marcado de imagenes y conteo de las mismas en la plantilla.
- Computer-use (CUA): interactua con interfaces de ordenador y escritorio.
- Agente de navegador web (web-agent): automatizacion de navegacion y acciones en paginas.
- Tool calling y function calling mediante esquema tools y etiquetas tool_call.
- Razonamiento multi-paso y modo thinking mediante etiquetas think en la plantilla ChatML.
- Integracion con flujos Magentic (agentes orquestados).
- Compatibilidad con endpoints (endpoints_compatible) y conversacion multi-turno.

## Casos de uso

- Automatizacion de tareas web repetitivas: el agente navega, rellena formularios y extrae datos de paginas, aprovechando sus capacidades de web-agent y tool calling entrenadas sobre benchmarks como WebVoyager y Online-Mind2Web.
- Testing end-to-end de interfaces web: el modelo actua como agente de QA que ejecuta flujos de usuario en un navegador y valida resultados visuales, gracias a su entrada multimodal (capturas de pantalla como imagenes).
- Asistente de escritorio con computer-use: control de aplicaciones de escritorio mediante acciones y llamadas a herramientas, desplegado localmente con llama.cpp u Ollama por privacidad de datos.
- Automatizacion de compras o reservas en navegador: razonamiento multi-paso con modo thinking para descomponer objetivos en acciones y ejecutarlas con tool calling.
- Investigacion de mercado y scraping asistido: el modelo interpreta capturas de paginas renderizadas y decide que clics o campos rellenar, robusto ante interfaces cambiantes.
- Agentes orquestados con Magentic: como subagente especializado en navegacion dentro de una arquitectura multi-agente que delega tareas web.
- Prototipado academico de agentes CUA: investigacion local sin coste de API con cuantizacion IQ4_XS en GPUs de consumo.

## Benchmarks y rendimiento

Resultados copiados del modelo base microsoft/Fara1.5-9B (cifras de referencia antes de cuantizar):

| Modelo | WebVoyager | Online-Mind2Web | WebTailBench |
|---|---:|---:|---:|
| Fara1.5-4B | 80.8 | 57.3 | 27.4 |
| Fara1.5-9B | 86.6 | 63.4 | 32.3 |
| Fara1.5-27B | 89.3 | 72.3 | 40.2 |

No se han publicado resultados de benchmarks especificos de la version cuantizada IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con IQ4_XS (4 bits) alrededor de 5 a 6 GB de pesos; con overhead de vision y contexto, aproximadamente 6 a 8 GB de VRAM.
- GPU recomendadas para despliegue comodo: RTX 4090 (24 GB), RTX 4080, RTX 3090; para batch grande, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB (RTX 3060 Ti, RTX 2070, RTX 4060) con cuantizacion IQ4_XS y contexto moderado; en 6 GB justo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien compatible con endpoints (endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agentico web | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fara1.5-9B (i1-GGUF, este) | 9.41B | no disponible | WebVoyager 86.6 | MIT | GGUF via ggufvault |
| Fara1.5-4B | 4B | no disponible | WebVoyager 80.8 | no disponible en la informacion | Hugging Face (microsoft) |
| Fara1.5-27B | 27B | no disponible | WebVoyager 89.3 | no disponible en la informacion | Hugging Face (microsoft) |
| Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

El modelo se situa entre Fara1.5-4B y Fara1.5-27B, con un salto claro en WebVoyager y WebTailBench frente al 4B, a un coste de VRAM mucho menor que el 27B.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de 9B cuantizados; el uso de cuantizacion IQ4_XS puede degradar ligeramente la precision frente al modelo en transformers.
- Soporte de idiomas limitado a ingles; no se garantiza comportamiento en castellano.
- Capacidad de vision puede verse afectada por la cuantizacion de tensores de proyeccion, no documentada especificamente.
- Contexto maximo no publicado en el repositorio; planificar despliegue con margen conservador.
- Licencia MIT permite uso comercial y modificacion, pero el modelo base es de Microsoft y puede haber condiciones adicionales en su model card no recogidas aqui.
- El modelo esta disenado para computer-use y navegador; no se documentan garantias de seguridad de las acciones que ejecuta en entornos reales.
- Repositorio recien creado (0 descargas, 0 likes) sin validacion comunitaria; conviene evaluar antes de produccion.
- La plantilla de chat usa etiquetas think y tool_call; los clientes deben configurarse correctamente para evitar parseo incorrecto de respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Fara1.5-9B-i1-GGUF
- Modelo base microsoft/Fara1.5-9B: https://huggingface.co/microsoft/Fara1.5-9B
- Linea Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de cuantizaciones estandar: https://huggingface.co/ggufvault/Fara1.5-9B-GGUF
- Perfil ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- WebVoyager: https://github.com/MinorJerry/WebVoyager
- Online-Mind2Web: https://huggingface.co/datasets/osunlp/Online-Mind2Web
- WebTailBench: https://huggingface.co/datasets/microsoft/WebTailBench
