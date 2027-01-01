# ggufvault/clef-flash-GGUF

## Resumen

`ggufvault/clef-flash-GGUF` es el repositorio de cuantizaciones GGUF estáticas del modelo `Cloudflare/clef-flash`, un modelo multimodal de tipo imagen-texto-a-texto orientado a la toma de decisiones en flujos automatizados (facturación, atención al cliente, incidentes de seguridad y observabilidad de agentes). La cuantización la firma el usuario `ggufvault` mediante `llama.cpp` y está pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base declara 9,41B de parámetros según la model card (los metadatos del Hub informan de 9.075.566.084 parámetros de pesos completos), arquitectura `Qwen3_5ForConditionalGeneration` y linaje ascendente en `Qwen/Qwen3.5-9B`. El repositorio ocupa 22,2 GB e incluye pesos en cuantizaciones K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) más el proyector multimodal `mmproj` necesario para las capacidades de visión.

Es relevante ahora porque demuestra un patrón de post-entrenamiento especializado en decisiones accionables (salida tipo "exact actions" o "primary action") sobre una base multimodal de ~9B, y porque el ecosistema GGUF permite ejecutarlo en hardware de consumo con licencia Apache 2.0. El repositorio fue creado el 29 de diciembre de 2026 y registra 967 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal con torre de visión y proyector `mmproj`); MoE activo: no disponible |
| Parámetros totales | 9,41B según el model card del autor; 9.075.566.084 según metadatos del Hub |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (K-Quants estáticos); variantes iMatrix `IQ4_NL`, `IQ4_XS`, `IQ3_M` disponibles en repositorio separado |
| Idiomas soportados | no disponible (el campo de idiomas del Hub figura como no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con plantilla de chat ChatML embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `Qwen3_5ForConditionalGeneration`, es decir, una arquitectura condicional de generación con entrada de texto e imagen, heredada del linaje `Qwen/Qwen3.5-9B`. El checkpoint incorpora una torre de visión y marcadores especiales de contenido multimodal (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) además de marcadores de vídeo (`<|video_pad|>`), que la plantilla Jinja2 gestiona contando imágenes y vídeos y rechazando contenido visual dentro de mensajes de sistema. La plantilla usa ChatML con tokens de parada `<|im_end|>` y `<|im_start|>` y es compatible con `--jinja` en llama.cpp.

Respecto al entrenamiento, solo se documenta la fase de post-entrenamiento del modelo base `Cloudflare/clef-flash`, etiquetado como "decision-model" y asociado a "systemone". No se informa del número de tokens, composición del corpus, ni de si se aplicó RLHF o DPO. La cuantización sí documenta su corpus de calibración: "bartowski_v6" o GGUFVault v6 Hybrid, una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, que cubre chat multi-turno, tool calling, razonamiento matemático tipo cadena de pensamiento y código.

## Capacidades

- Generación de texto y razonamiento conversacional en plantilla ChatML "thinking-ready".
- Comprensión de imágenes (pipeline imagen-texto-a-texto) integrada vía `mmproj`; la plantilla contempla también entrada de vídeo a nivel de marcadores.
- Tool calling y function calling con formato `<tool_call>{"name": "...", "arguments": {...}}</tool_call>` y bloque `<tools>` en el mensaje de sistema.
- Toma de decisiones orientada a agentes: el modelo base se evalúa por acciones exactas y acción primaria en flujos de trabajo, no solo por calidad de texto.
- Soporte de modo "thinking" mediante etiquetas think en la plantilla del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad de despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Automatización de facturación y cuentas por pagar: usar el modelo como clasificador de acciones sobre texto e imágenes de factura; el modelo base obtiene 64,7 en "exact actions" y 86,2 en "primary action" en el flujo de procesamiento de facturas, superando a Clef-flash (57,1 y 73,3) y a Jev (61,8 y 83,1).
- Atención al cliente automatizada: gestión de conversaciones multi-turno con tool calling para consultar bases de datos o sistemas de tickets; en el flujo de servicio al cliente registra 77,0 en acciones exactas, el mejor valor frente a Clef (76,3) y Jev (76,0).
- Triaje de incidentes de seguridad: ingestión de alertas y obtención de acciones concretas; en el flujo de incidentes de seguridad obtiene 62,9 en acciones exactas frente a 61,7 de Clef y Jev.
- Observabilidad de trazas de agentes: clasificación de la acción primaria que debe tomar un agente ante una traza; registra 68,5 frente a 69,8 de Clef-flash y 71,6 de Jev, siendo adecuado en modo local cuando se prioriza privacidad sobre el máximo rendimiento.
- Despliegue en estación de trabajo o servidor sin GPU dedicada de gama alta: al ser GGUF K-Quant cuantizado, permite ejecutar un multimodal de ~9B con llama.cpp u Ollama y consumir salidas estructuradas de action picking sin depender de servicios externos.
- Asistente de código con razonamiento matemático: el corpus de calibración incluye `gsm8k` y `python_code_instructions_18k_alpaca`, por lo que el modelo es utilizable en generación asistida de código y problemas aritméticos de varios pasos junto con tool calling.
- Procesamiento documental mixto (texto e imagen): la torre de visión permite analizar capturas de pantalla o documentos escaneados antes de decidir una acción, lo que encaja en flujos de revisión de comprobantes y adjuntos.

## Benchmarks y rendimiento

Los únicos datos disponibles son métricas del modelo base (antes de cuantizar), copiadas por el autor de `Cloudflare/clef-flash`:

| Flujo de trabajo | Métrica | Clef | Clef-flash | Jev |
|---|---|---:|---:|---:|
| Procesamiento de facturas | Acciones exactas | 64,7 | 57,1 | 61,8 |
| Procesamiento de facturas | Acción primaria | 86,2 | 73,3 | 83,1 |
| Atención al cliente | Acciones exactas | 76,3 | 77,0 | 76,0 |
| Incidentes de seguridad | Acciones exactas | 62,9 | 61,7 | 61,7 |
| Observabilidad de trazas de agentes | Acción primaria | 68,5 | 69,8 | 71,6 |

No se han publicado resultados de benchmarks en la información disponible para el repositorio cuantizado; no hay datos de MMLU, HumanEval, GSM8K ni de la degradación introducida por cada nivel de cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa según el tamaño del checkpoint, no publicada por el autor): alrededor de 10 GB con `Q8_0`, 8 GB con `Q6_K`, 6-7 GB con `Q5_K_M` y 5-6 GB con `Q4_K_M`, más el proyector `mmproj` y la caché KV para las imágenes.
- GPU recomendadas: NVIDIA A100 o H100 para servidores y lotes concurrentes; RTX 4090 (24 GB) para trabajo individual con margen amplio en cualquier cuantización.
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB con `Q4_K_M` o `Q5_K_M`; en 16 GB es viable `Q6_K` sin problemas. Con menos de 8 GB conviene considerar las variantes iMatrix del repositorio separado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; todas soportadas por el formato GGUF con plantilla ChatML `--jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El repositorio ocupa 22,2 GB en total, ya que contiene varias cuantizaciones descargables de forma independiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en decisiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/clef-flash-GGUF` (este) | 9,41B (9,075B en metadatos) | no disponible | Ver tabla de benchmarks del modelo base | apache-2.0 | GGUF en Hugging Face, 967 descargas |
| `Cloudflare/clef-flash` (base) | 9,41B | no disponible | Mejor en cliente (77,0) y agentes (69,8); peor en facturas (57,1 / 73,3) | apache-2.0 | Pesos completos en Hugging Face |
| `Qwen/Qwen3.5-9B` (linaje) | ~9B | no disponible | no disponible | no disponible | Hugging Face |
| Clef | no disponible | no disponible | Mejor en facturas (64,7 / 86,2) y seguridad (62,9) | no disponible | no disponible en la información |
| Jev | no disponible | no disponible | Mejor en agentes (71,6); peor en facturas | no disponible | no disponible en la información |

La comparativa de rendimiento se limita a las cinco métricas del model card; no hay datos de contexto, cuantizaciones alternativas ni licencias de los modelos citados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluación de sesgos ni de toxicidad.
- Riesgo de alucinación: el modelo está diseñado para emitir acciones sobre catálogos cerrados, pero en producción conviene validar la salida contra un esquema estricto, ya que la model card no reporta tasas de fallo de formato.
- Contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados, lo que impide garantizar cobertura fuera del inglés en ausencia de pruebas propias.
- Compatibilidad de cuantización: las métricas publicadas corresponden al modelo base sin cuantizar; no hay medición de la pérdida de precisión con `Q4_K_M`, `Q5_K_M` ni `Q6_K`, por lo que conviene validar el nivel elegido sobre el conjunto de decisión propio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución, pero el modelo derivado hereda también las obligaciones de la licencia del modelo base `Cloudflare/clef-flash`, que debe verificarse.
- Multimodalidad parcial: la plantilla lista marcadores de vídeo, pero no se documenta si el proyector `mmproj` incluido procesa vídeo real; trátese como capacidad no verificada.
- Tokens de control: el prompt debe respetar ChatML y los tokens de parada `<|im_end|>` y `<|im_start|>`; una plantilla incorrecta degrada la detección de tool calls.
- Uso de etiquetas think: el modelo base es "thinking-ready"; si se activa el razonamiento extendido, aumentan la latencia y el consumo de tokens de salida.

## Enlaces

- Hugging Face (cuantizado GGUF): https://huggingface.co/ggufvault/clef-flash-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Linaje Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes iMatrix del cuantizador: https://huggingface.co/ggufvault/clef-flash-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración citados: https://huggingface.co/datasets/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
