# ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF

## Resumen

Qwen3.5-0.8B-weight-space-programming-GGUF es la version cuantizada en formato GGUF del modelo RikiyaT/Qwen3.5-0.8B-weight-space-programming, un ajuste fino derivado de Qwen/Qwen3.5-0.8B orientado a tareas de "weight-space programming" y flujos de trabajo con agentes (tag ml-intern). La cuantizacion la realiza el usuario ggufvault mediante llama.cpp con metodos estaticos K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo tiene unos 873 millones de parametros (772.845.888 segun metadatos del Hub, 873M segun la model card) y una arquitectura Qwen3_5ForConditionalGeneration con soporte multimodal de vision (pipeline image-text-to-text, con archivos mmproj para el proyector de vision). Su relevancia reside en ofrecer un modelo pequeno, con licencia Apache 2.0 y con cuantizaciones listas para ejecutar en hardware de consumo, manteniendo capacidades de conversacion, tool calling y procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con vision) |
| Parametros totales | 873M (772.845.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |
| Pipeline | image-text-to-text |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.755 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

El modelo base subyacente es Qwen/Qwen3.5-0.8B, sobre el que RikiyaT aplico un ajuste fino de "weight-space programming" (tag ml-intern). La arquitectura es Qwen3_5ForConditionalGeneration, una familia de transformers con soporte multimodal que incluye un proyector de vision (mmproj) para entrada de imagenes y video, segun se deduce de los tokens especiales de la plantilla de chat (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`).

La cuantizacion realizada por ggufvault emplea el corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid, combinando chat, tool, codigo y CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este mix estratificado busca preservar calidad en conversacion multi-turno, function calling, razonamiento matematico y generacion de codigo tras la cuantizacion. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de ajuste fino de RikiyaT.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo "thinking-ready" (la plantilla de chat admite etiquetas think).
- Tool calling / function calling mediante formato estructurado `<tool_call>` con JSON.
- Procesamiento de imagenes y video (pipeline image-text-to-text, con mmproj).
- Capacidades de codigo (el corpus de calibracion incluye instrucciones de Python).
- Razonamiento matematico (corpus de calibracion con GSM8K).
- Orientado a flujos de agentes y "weight-space programming" segun los tags del modelo.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con plantilla ChatML en equipos de consumo gracias a su tamano de 873M parametros y cuantizaciones Q4_K_M/Q5_K_M.
- Agente con tool calling en local: integrable en pipelines que requieran function calling estructurado via `<tool_call>`, por ejemplo para consultar APIs o ejecutar acciones en un entorno de escritorio con Ollama.
- Analisis de imagenes en el borde: al incluir mmproj y soporte image-text-to-text, puede usarse para descripcion de imagenes o extraccion de informacion de capturas en aplicaciones locales.
- Generacion asistida de codigo: su calibracion con instrucciones de Python y su tamano lo hacen adecuado para autocompletado o generacion de fragmentos de codigo en editores con integracion llama.cpp.
- Prototipado de agentes "ml-intern": el ajuste fino esta orientado a weight-space programming, por lo que puede emplearse en experimentos de manipulacion de pesos o tareas de investigacion de IA.
- Educacion y demostraciones: modelo ligero para ensenar conceptos de cuantizacion, plantillas de chat y despliegue GGUF en talleres o cursos sin requerir GPU dedicada.
- Razonamiento matematico basico: la inclusion de GSM8K en la calibracion sugiere utilidad en problemas aritmeticos sencillos dentro de asistentes educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q4_K_M y hasta unos 1,2-1,5 GB en Q8_0, considerando 873M parametros mas el proyector de vision mmproj.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-weight-space-programming-GGUF (este) | 873M | no disponible | Apache 2.0 | GGUF | Multimodal con vision, tool calling, calibracion hibrida |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache 2.0 | safetensors | Modelo base sin el ajuste fino de weight-space programming |
| RikiyaT/Qwen3.5-0.8B-weight-space-programming | 873M | no disponible | Apache 2.0 | safetensors | Version sin cuantizar del mismo ajuste fino |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de 0,8B, el riesgo de alucinacion es elevado, especialmente en tareas de razonamiento complejo o generacion de codigo extenso.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la model card; el modelo base Qwen suele estar orientado a chino e ingles, pero no se confirma.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, conviene revisar las condiciones del modelo base Qwen y del ajuste fino RikiyaT.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que su validacion en produccion es limitada; la cuantizacion IQ (i1-GGUF) se distribuye en un repositorio separado.
- El tag "weight-space programming" y "ml-intern" sugiere un ajuste fino experimental orientado a investigacion, no a uso general en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF
- Modelo base (ajuste fino): https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de cuantizaciones IQ: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
