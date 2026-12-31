# ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF es un repositorio de cuantizaciones GGUF en formato iMatrix (`IQ4_NL` e `IQ4_XS`) del modelo base `empero-ai/Qwythos-9B-Claude-Mythos-5-1M`, publicado por el usuario `ggufvault`. El modelo subyacente desciende de la línea `Qwen/Qwen3.5-9B` y se presenta con arquitectura `Qwen3_5ForConditionalGeneration`, 9,41 mil millones de parámetros (según la model card; 8.953.803.264 según los metadatos del Hub), ventana de contexto declarada de 1M tokens y soporte de razonamiento, tool calling y uso en agentes.

La relevancia de este repositorio es práctica: ofrece pesos cuantizados para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantizaciones no lineales compactas y protección de tensores de salida/embedding en `Q8_0`, calibradas con un corpus híbrido de chat, herramientas, código y cadena de pensamiento. Está orientado a desarrolladores que quieren desplegar un modelo de razonamiento y function calling de ~9B en hardware de consumo o servidores modestos sin recurrir a los pesos originales en precisión completa.

La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer, linaje Qwen3.5) |
| Parametros totales | 9,41B según la model card; 8.953.803.264 según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens (declarado en el nombre y en los tags `1M-context`) |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS` (iMatrix / i1-GGUF); los K-Quants estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) están en un repo separado |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |
| Modelo base | `empero-ai/Qwythos-9B-Claude-Mythos-5-1M` |
| Linaje upstream | `Qwen/Qwen3.5-9B` |
| Tamano del repo | 12,3 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.950 caracteres, compatible con `--jinja` |
| Tokens EOS | `<|im_end|>`, `<|im_start|>` |
| Metodo de calibracion | Corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), `--chunks 40`, `--chunk 512` (~20.480 tokens) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, dentro de la familia Qwen3.5, con 9,41B parámetros y una ventana de contexto declarada de hasta 1M tokens. La model card del repositorio cuantizado no detalla la composición exacta del dataset de entrenamiento del modelo base, ni si se aplicó RLHF, DPO u otra técnica de alineamiento; únicamente se indica que el modelo fue objeto de un ajuste fino completo (tag `sft`, `full-fine-tune`).

La innovación técnica documentada en este repositorio corresponde al proceso de cuantización: se usan cuantizaciones no lineales compactas `IQ*` con protección de tensores de salida y de embedding en `Q8_0`, bajo un perfil de protección de tensores (`sota_protect`) y un corpus de calibración híbrido (`bartowski_v6`) que mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El propósito declarado es preservar calidad en conversación multi-turno, function/tool calling, razonamiento matemático y código. La plantilla de chat ChatML incluye marcadores de visión (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) en el Jinja2, aunque la model card no confirma capacidades multimodales efectivas en estos pesos.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML y modo "thinking-ready" (etiquetas think en la plantilla).
- Razonamiento y cadena de pensamiento (tags `reasoning`, `long-context`).
- Function calling y tool use, con formato de llamada `<tool_call>{"name": "...", "arguments": {...}}</tool_call>` documentado en la plantilla.
- Soporte para agentes y razonamiento multi-paso (tag `tool-use`, `function-calling`).
- Contexto largo declarado de hasta 1M tokens (tag `1M-context`).
- Modelo marcado como `uncensored` en los tags del repositorio.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades de visión/video: la plantilla Jinja2 incluye marcadores de imagen y vídeo, pero no se documenta en la model card que estos pesos GGUF soporten entrada multimodal de forma efectiva.

## Casos de uso

- Asistente local de razonamiento y código: con 9,41B parámetros y cuantización `IQ4_XS`/`IQ4_NL`, el modelo cabe en GPUs de consumo (por ejemplo, RTX 4090 o 3090) y permite ejecutar tareas de generación de código y depuración con llama.cpp u Ollama sin depender de la nube.
- Atención al cliente automatizada en inglés: la ventana de contexto declarada de 1M tokens permite mantener conversaciones multi-turno con historiales extensos y documentos de soporte adjuntos, siempre que el backend (llama.cpp) gestione correctamente el contexto largo.
- Agentes con tool calling: el formato `<tool_call>` documentado en la plantilla facilita integrar el modelo en pipelines de agentes que invocan APIs, bases de datos o funciones Python, con razonamiento multi-paso intermedio.
- Automatización de tareas de análisis matemático: el corpus de calibración incluye `gsm8k`, lo que sugiere preservación de capacidades aritméticas y de razonamiento paso a paso en las cuantizaciones.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones `IQ4_NL`/`IQ4_XS` reducen el peso del modelo a un rango manejable en RAM de CPU, permitiendo inferencia en portátiles o servidores sin acelerador.
- Integración en LM Studio, Jan u Open WebUI para prototipado rápido: el repositorio incluye la plantilla Jinja2 embebida en el GGUF y es compatible con `--jinja` en llama.cpp, lo que simplifica el arranque en estas interfaces.
- Evaluación comparativa de cuantizaciones iMatrix frente a K-Quants: el repositorio separa las cuantizaciones `IQ*` de las K-Quants estándar, lo que permite medir el impacto de la cuantización no lineal en tareas de chat, código y matemáticas con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de perplejidad para las cuantizaciones `IQ4_NL` e `IQ4_XS`.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizaciones `IQ4_XS`/`IQ4_NL` de un modelo de ~9,4B parámetros, se estima un peso en disco/RAM en torno a 5–6 GB (el repo completo ocupa 12,3 GB porque incluye varias cuantizaciones). No se proporciona una cifra oficial por archivo en la información disponible.
- GPU recomendadas: no disponible en la documentación; por tamaño, cabría en GPUs de consumo con 8–12 GB de VRAM (RTX 3080/4070/4080/4090) y en GPUs de datacenter (A100, H100) para mayor throughput o contextos largos.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más de VRAM usando `IQ4_XS`/`IQ4_NL`; el contexto de 1M tokens requeriría técnicas de atención eficiente y memoria adicional no cuantificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card). Compatible con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF (este) | 9,41B | 1M (declarado) | Apache 2.0 | GGUF iMatrix (`IQ4_NL`, `IQ4_XS`) | Cuantización de `empero-ai/Qwythos-9B-Claude-Mythos-5-1M`; idioma inglés; tags de reasoning y tool-use |
| Qwythos-9B-Claude-Mythos-5-1M-GGUF (mismo autor) | 9,41B | 1M (declarado) | Apache 2.0 | GGUF K-Quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) | Misma base, cuantización estática estándar en lugar de iMatrix |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M (modelo base) | 9,41B | 1M (declarado) | Apache 2.0 | Pesos originales (transformers) | Referencia sin cuantizar; requiere más VRAM |
| Qwen/Qwen3.5-9B (linaje upstream) | ~9B | no disponible | no disponible | Pesos originales | Modelo de la familia Qwen3.5 del que desciende el linaje |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés (`en`); el rendimiento en castellano u otros idiomas no está documentado y puede degradarse.
- Sesgos: no se documentan sesgos específicos en la model card; al tratarse de un ajuste fino sobre Qwen3.5 con corpus de calibración parcialmente sintético (`OpenHermes-2.5`, `gsm8k`, código Python), pueden persistir sesgos de los datos de entrenamiento originales.
- Riesgo de alucinación: no se reportan métricas de fidelidad; como modelo generativo de ~9B, es esperable alucinación en tareas abiertas, especialmente con contexto muy largo.
- Contexto de 1M tokens: el tag `1M-context` es una declaración del modelo base; el rendimiento efectivo en ventanas muy largas depende del backend (llama.cpp) y del hardware, y no está validado en la documentación proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `empero-ai/Qwythos-9B-Claude-Mythos-5-1M` y del linaje `Qwen/Qwen3.5-9B` antes de producción.
- Tag `uncensored`: los modelos marcados como tales pueden producir contenido sensible; se recomienda filtrado adicional en producción.
- Cuantización: las cuantizaciones `IQ4_NL`/`IQ4_XS` introducen pérdida de precisión; no se publican métricas de degradación frente a los pesos originales.
- Capacidades multimodales: la plantilla Jinja2 incluye marcadores de visión, pero no se confirma que los pesos GGUF soporten entrada de imagen o vídeo de forma funcional.
- Repositorio de terceros: `ggufvault` es el cuantizador, no el autor del modelo base; la trazabilidad de la calibración y la reproducibilidad dependen de la documentación del cuantizador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de K-Quants del mismo autor: https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Dataset `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
