# ggufvault/Sage-Decision-1.5-4B-GGUF

## Resumen

Sage-Decision-1.5-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal internlm/Sage-Decision-1.5-4B, publicada por el usuario ggufvault. El modelo base es un modelo de 4.205.751.296 parametros (etiquetado como 4.54B en la model card) orientado a toma de decisiones y prediccion estructurada, con capacidad de vision (pipeline image-text-to-text) y una arquitectura derivada de Qwen3.5 (clase Qwen3_5ForConditionalGeneration).

Esta publicacion resuelve el problema de desplegar el modelo base en entornos locales sin GPU de gran memoria: ofrece conversiones estaticas K-Quant generadas con llama.cpp en tres niveles (Q6_K, Q5_K_M y Q4_K_M), listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La relevancia actual radica en que un modelo de 4B con capacidades de vision y decision estructurada puede correr en hardware de consumo, algo historicamente reservado a modelos mucho mayores.

La ficha se centra en la version GGUF; los datos de arquitectura, entrenamiento y benchmarks proceden de la model card del modelo base, ya que la publicacion cuantizada no aporta informacion adicional propia mas alla del proceso de cuantizacion y la calibracion empleada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, linaje Qwen3.5) |
| Parametros totales | 4.205.751.296 (4.54B segun model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamano del repositorio | 10.1 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con --jinja |
| Proyector multimodal | mmproj incluido (vision) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

La arquitectura corresponde a la clase Qwen3_5ForConditionalGeneration, un transformer multimodal con torre de vision y proyector mmproj que permite entrada image-text-to-text. El modelo base procede del linaje Qwen/Qwen3.5-4B y ha sido ajustado por internlm para tareas de toma de decisiones y prediccion estructurada. La plantilla de chat es ChatML con soporte de modo de razonamiento (etiquetas think) y de llamadas a herramientas mediante bloques `<tool_call>` en JSON.

El proceso de cuantizacion de esta publicacion es una conversion estatica K-Quant mediante llama.cpp (Q8_0 / Q6_K / Q5_K_M / Q4_K_M). La calibracion se realizo con el corpus "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este mix estratificado cubre conversacion multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset original ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y toma de decisiones estructurada, especialidad declarada del modelo (tags decision-making y structured-prediction).
- Vision: entrada image-text-to-text con soporte de imagenes mediante tokens `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`; la plantilla Jinja contempla tambien videos.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Modo de razonamiento (thinking) integrado en la plantilla, con etiquetas think.
- Capacidades de codigo y matematicas evidenciadas por el corpus de calibracion (gsm8k, instrucciones de codigo Python).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints y despliegue local via llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local de toma de decisiones estructuradas: el modelo puede recibir un contexto de negocio y devolver decisiones en formato estructurado (JSON) gracias a su especializacion en structured-prediction y su soporte de tool calling, ejecutandose en un portatil con GPU de consumo en cuantizacion Q4_K_M.
- Atencion al cliente con soporte visual: al aceptar entrada image-text-to-text, puede gestionar conversaciones donde el usuario adjunta capturas o fotos (por ejemplo, incidencias de producto) y responder de forma contextualizada en local, sin enviar datos a la nube.
- Clasificacion y enrutado de tickets con vision: en un pipeline de soporte, el modelo analiza texto e imagenes adjuntas y emite la categoria y prioridad en JSON, integrándose como nodo previo a un sistema de ticketing.
- Agentes multi-paso con herramientas: la plantilla ChatML con bloques `<tool_call>` permite construir agentes que consulten APIs (calendario, bases de datos, busqueda) y encadenen varias llamadas antes de responder, con la ventaja de un modelo de 4B desplegable en local.
- Verificacion de documentos y formularios: extraccion de campos clave a partir de imagenes de recibos, facturas o formularios, devolviendo predicciones estructuradas; adecuado por su combinacion de vision y structured-prediction en un tamano manejable.
- Prototipado rapido en LM Studio u Ollama: para desarrolladores que quieren evaluar un modelo multimodal de decision sin infraestructura, los GGUF Q4_K_M / Q5_K_M permiten arrancar con un solo comando y medir latencia real antes de escalar.
- Automatizacion de QA visual en CI: comparar capturas de interfaz generadas en pruebas con criterios definidos y emitir un veredicto estructurado, aprovechando el soporte de imagenes y la salida controlada.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base (pre-cuantizacion), copiados de la model card de internlm/Sage-Decision-1.5-4B. No se han publicado mediciones especificas de las versiones GGUF en la informacion disponible.

| Modelo | Public Decision Index 0.3 ↑ | Public Vision Decision Index 0.3 ↑ | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (Decisions) | 47.34 | 59.89 | 31.34 | 51.06 | 49.37 | 68.05 | 37.13 |
| Microsoft Decision 1.1 | 60.78 | 68.71 | 50.32 | 63.51 | 65.28 | 75.90 | 44.07 |
| Gemini Decision 1 | 60.82 | 73.34 | 51.06 | 63.50 | 65.93 | 75.87 | 41.37 |
| Jev 1.14 | 60.70 | 74.08 | 57.12 | 61.18 | 63.53 | 73.78 | 39.16 |
| Intern-Decision-0.8B | 8.45 | 38.82 | 6.87 | 9.92 | 1.56 | 16.67 | 7.48 |
| Intern-Decision-2B | 14.99 | 53.40 | 11.50 | 18.98 | 10.81 | 19.33 | 14.17 |
| Intern-Decision-4B | 25.48 | 61.83 | 22.94 | 36.29 | 11.43 | 28.15 | 27.35 |
| Sage-Decision-1.5-0.8B | 50.82 | 58.71 | 26.50 | 53.51 | 66.14 | 71.82 | 37.64 |
| Sage-Decision-1.5-2B | 59.18 | 68.62 | 35.42 | 61.96 | 69.75 | 82.26 | 50.05 |
| **Sage-Decision-1.5-4B** | **68.63** | **75.61** | **51.59** | **71.58** | **74.28** | **88.20** | **58.00** |
| Sage-Decision-1.5-9B | 70.60 | 76.24 | 55.79 | 73.39 | 75.26 | 88.29 | 60.04 |
| Sage-Decision-1.5-27B | 73.76 | 79.35 | 62.99 | 76.03 | 76.14 | 89.01 | 63.11 |

Lectura de los datos: la variante 4B de Sage-Decision-1.5 supera en Decision Index (68.63) y Vision Decision Index (75.61) a los modelos de referencia GPT-6 Luna, Microsoft Decision 1.1, Gemini Decision 1 y Jev 1.14, y mejora de forma marcada a las generaciones anteriores Intern-Decision-4B (25.48 / 61.83). En Tools alcanza 88.20, cerca de la variante 9B (88.29). Las cifras corresponden al modelo base sin cuantizar; la degradacion por cuantizacion K-Quant no esta medida en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para 4.54B parametros, aproximadamente 9-10 GB en Q6_K, 7-8 GB en Q5_K_M y 5,5-6,5 GB en Q4_K_M (estimacion a partir del tamano de pesos; no confirmada por el autor). Hay que sumar la memoria del proyector mmproj cuando se usa vision.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K con vision y contexto amplio; RTX 3090 / 4080 en Q4_K_M o Q5_K_M; A100 y H100 solo si se busca alto throughput en servidor.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en Q4_K_M (sin vision simultanea de alto volumen) y en 12-16 GB con Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja compatible con --jinja y esta marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index 0.3 | Vision Decision Index 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sage-Decision-1.5-4B (este, GGUF) | 4.54B | no disponible | 68.63 | 75.61 | apache-2.0 | GGUF en Hugging Face |
| Sage-Decision-1.5-2B | 2B | no disponible | 59.18 | 68.62 | no disponible | modelo base en Hugging Face |
| Sage-Decision-1.5-9B | 9B | no disponible | 70.60 | 76.24 | no disponible | modelo base en Hugging Face |
| Intern-Decision-4B | 4B | no disponible | 25.48 | 61.83 | no disponible | modelo base en Hugging Face |
| Qwen3.5-4B | 4B | no disponible | no disponible | no disponible | no disponible | modelo base en Hugging Face |

La comparativa con modelos de proposito general (Qwen3.5-4B) no es posible en las metricas de decision porque la model card no reporta resultados de esos modelos en el Decision Index. Frente a las alternativas de la misma familia, el 4B ofrece un equilibrio claro: 68.63 en Decision Index, a 2 puntos del 9B y muy por encima del Intern-Decision-4B de generacion anterior.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: inherente a modelos de 4B; los benchmarks muestran Knowledge de 51.59, el area mas debil, por lo que las respuestas factuales deben verificarse.
- La cuantizacion K-Quant introduce degradacion de precision no medida en esta publicacion; para tareas de structured-prediction sensible conviene evaluar Q6_K frente a Q4_K_M.
- Contexto maximo no documentado: no se conoce la ventana real de tokens, lo que impide planificar cargas de contexto largo sin pruebas previas.
- Idiomas soportados no especificados; la plantilla y los corpus de calibracion sugieren predominio de ingles, por lo que el rendimiento en castellano debe validarse empiricamente.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la ficha no detalla si el modelo base impone condiciones adicionales; conviene revisar la model card de internlm/Sage-Decision-1.5-4B.
- El proyector multimodal (mmproj) consume memoria adicional y requiere configuracion especifica en llama.cpp y Ollama; el despliegue de vision no es tan directo como el de texto.
- La plantilla Jinja incluye logica de conteo de imagenes y videos y lanza excepciones si un mensaje de sistema contiene imagenes; los pipelines deben respetar esa restriccion.
- Repositorio publicado por un tercero (ggufvault) y no por el autor original: la trazabilidad de la conversion debe verificarse antes de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Linaje Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion (OpenHermes-2.5): https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion (GSM8K): https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion (Python code instructions): https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
