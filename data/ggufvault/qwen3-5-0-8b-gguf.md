# ggufvault/Qwen3.5-0.8B-GGUF

## Resumen
Qwen3.5-0.8B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Qwen3.5-0.8B, publicado por el usuario ggufvault a partir del checkpoint oficial Qwen/Qwen3.5-0.8B. El modelo base pertenece a la familia Qwen3.5 y emplea la arquitectura Qwen3_5ForConditionalGeneration, con capacidad de entrada imagen-texto (pipeline image-text-to-text) y un total de aproximadamente 873 millones de parametros segun la model card (772.845.888 segun los metadatos del Hub). Resuelve el problema de desplegar localmente un modelo de vision-lenguaje pequeno en hardware modesto, algo relevante ahora porque permite inferencia multimodal en CPU o GPU de consumo sin depender de APIs externas.

La distribucion incluye cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) generadas con llama.cpp y un proyector multimodal (mmproj) para el procesamiento de imagenes. El repositorio ocupa 3,0 GB e incluye la plantilla de chat ChatML de Qwen lista para modo thinking y tool calling, con soporte de --jinja. La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 873M segun model card; 772.845.888 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); variantes IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal disenado para tareas de image-text-to-text. El checkpoint original fue entrenado por el equipo Qwen (Alibaba) y esta disponible como Qwen/Qwen3.5-0.8B, con linaje upstream Qwen/Qwen3.5-0.8B-Base. La distribucion GGUF no reentrena el modelo, solo aplica cuantizacion estatica mediante llama.cpp con un proyector multimodal separado (mmproj) que permite alimentar imagenes al modelo.

La calibracion de las cuantizaciones se realizo con el corpus "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La configuracion de calibracion empleo 40 chunks de 512 tokens (~20.480 tokens totales), lo que produce cuantizaciones balanceadas para chat multi-turno, tool calling, razonamiento matematico y codigo. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades
- Generacion de texto y conversacion multi-turno mediante plantilla ChatML.
- Procesamiento de imagenes (image-text-to-text) con marcadores `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` en la plantilla.
- Soporte de video segun la plantilla Jinja (marcador `<|video_pad|>`), aunque la model card no detalla el alcance real de video.
- Tool calling y function calling mediante el formato `<tool_call>` con parametros estructurados.
- Modo thinking (razonamiento extendido) mediante etiquetas think en la plantilla de chat.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatible con endpoints y despliegue en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Casos de uso
- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto del usuario y responder en conversaciones multi-turno, con la ventaja de ejecutarse localmente sin enviar datos sensibles a terceros.
- Clasificacion y extraccion de informacion de documentos escaneados: al aceptar imagenes, se puede usar para extraer campos de facturas, tickets o formularios en pipelines internos, con cuantizacion Q4_K_M para minimizar recursos.
- Asistente de accesibilidad: describir imagenes o generar texto alternativo en tiempo real en aplicaciones de escritorio, aprovechando el bajo consumo de un modelo de 0,8B.
- Automatizacion con tool calling: integrar el modelo en agentes ligeros que invocan funciones (consultas a APIs, busquedas) mediante el formato `<tool_call>`, adecuado para flujos de automatizacion de bajo coste.
- Prototipado rapido en investigacion: validar pipelines multimodales en portatiles o equipos sin GPU dedicada antes de escalar a modelos mayores, gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Generacion asistida de codigo y matematica basica: el corpus de calibracion incluye codigo Python y GSM8K, por lo que el modelo es util para tareas sencillas de programacion y aritmetica en entornos educativos o de scripting.
- Despliegue en edge y dispositivos con recursos limitados: al caber en CPU con cuantizacion Q4_K_M, es viable en Raspberry Pi o mini-PCs para tareas de vision basicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta eval-results, pero no incluye tablas ni cifras concretas de MMLU, HumanEval, GSM8K u otras metricas.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,0 GB en Q4_K_M, 1,2 GB en Q5_K_M, 1,4 GB en Q6_K y 1,6 GB en Q8_0 para los pesos, mas overhead del contexto y del proyector multimodal (mmproj).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problemas, aunque el modelo esta sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con GGUF; el repo incluye la plantilla Jinja lista para `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (GGUF, este repo) | ~873M | no disponible | Si (imagen-texto) | Apache 2.0 | Hugging Face (ggufvault) |
| Qwen/Qwen3.5-0.8B (original) | ~873M | no disponible | Si | Apache 2.0 | Hugging Face |
| ggufvault/Qwen3.5-0.8B-i1-GGUF | ~873M | no disponible | Si | Apache 2.0 | Hugging Face (cuantizaciones IQ) |
| Modelos similares de 0,5-1B (p. ej. familias Qwen2.5-VL o Llama 3.2 Vision en versiones pequenas) | no disponible | no disponible | Si | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo pequeno de 0,8B, es esperable un sesgo mayor que en modelos de mayor tamano.
- Riesgo de alucinacion: elevado por el tamano reducido; conviene validar salidas en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible, por lo que no se puede garantizar un rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: el modelo es una cuantizacion, por lo que puede perder precision respecto al checkpoint original; el proyector multimodal (mmproj) debe cargarse junto con el modelo; la plantilla de chat requiere `--jinja` en llama.cpp para el manejo correcto de imagenes y tool calling.
- El repositorio tiene 0 likes y 1.671 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio de cuantizaciones IQ: https://huggingface.co/ggufvault/Qwen3.5-0.8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
