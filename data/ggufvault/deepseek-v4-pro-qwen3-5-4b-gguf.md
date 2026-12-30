# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-GGUF es un repositorio de cuantizaciones GGUF publicadas por ggufvault a partir del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, que a su vez deriva de unsloth/Qwen3.5-4B. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Qwen3_5ForConditionalGeneration, pensado para razonamiento, generacion de codigo y conversacion, y distribuido en formatos listos para ejecutar en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El atractivo principal es su tamano: alrededor de 4,66 millones de parametros (segun la model card; los metadatos del Hub indican 4.326.350.848 parametros de pesos completos) lo colocan en el rango de 4B, lo que permite ejecutarlo en GPU de consumo con cuantizaciones Q4_K_M o Q5_K_M. Al ser multimodal, incluye proyector de vision (mmproj) y admite entradas de imagen y video junto con texto.

El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) calibradas con un corpus hibrido de chat, herramientas, codigo y cadena de pensamiento. La licencia Apache 2.0 facilita el uso comercial, y el formato GGUF lo hace directamente desplegable en entornos sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 4,66B (model card); 4.326.350.848 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes i1 con iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es de tipo Qwen3_5ForConditionalGeneration, una arquitectura transformer multimodal con soporte de imagenes y video mediante tokens especiales de vision (`|vision_start|`, `|image_pad|`, `|vision_end|`, `|video_pad|`) y un proyector de vision separado (mmproj) para los GGUF. La linea de ascendencia es unsloth/Qwen3.5-4B, sobre la que Jackrong aplico un proceso de destilacion y SFT (supervised fine-tuning) para obtener la variante "DeepSeek-V4-Pro".

Las etiquetas del repositorio indican tecnicas de destilacion, razonamiento y SFT, aunque no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon RLHF o DPO. La plantilla de chat es ChatML con soporte de modo razonamiento (etiquetas think) y function calling.

La cuantizacion se realizo con llama.cpp usando cuantizaciones estaticas K-Quant calibradas con el corpus `bartowski_v6`, una mezcla hibrida de chat multi-turno, tool calling, matematicas con cadena de pensamiento y codigo (Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y Python code instructions).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think en la plantilla de chat).
- Generacion y analisis de codigo.
- Razonamiento matematico (el corpus de calibracion incluye GSM8K).
- Vision: interpretacion de imagenes (image-text-to-text) con tokens especiales de vision.
- Soporte de video en la plantilla de chat (tokens `video_pad`).
- Function calling y tool calling con formato `<tool_call>`.
- Soporte de agentes y razonamiento multi-paso.
- Multilingue limitado a ingles y chino (en, zh).
- Compatible con endpoints y con la plantilla Jinja2 embebida en el GGUF (`--jinja`).

## Casos de uso

- Asistente local de vision por computador: el modelo acepta imagenes y puede describir, resumir o responder preguntas sobre contenido visual, ejecutable en un portatil con llama.cpp u Ollama.
- Generacion de codigo en produccion: el soporte de tool calling y la plantilla ChatML permiten integrarlo en pipelines de agentes que ejecutan funciones y editan codigo.
- Chatbot de atencion al cliente multilingue (en/zh): con soporte de conversation multi-turno y function calling para consultar APIs internas.
- Analisis de documentos con imagenes: transcripcion de capturas, graficos o diagramas en entornos de escritorio sin conexion.
- Prototipado de agentes de razonamiento: el modo de pensamiento y la destilacion orientada a CoT lo hacen util para tareas de planificacion multi-paso.
- Despliegue en entornos con recursos limitados: al ser un 4B cuantizado a Q4_K_M, cabe en GPU de consumo de 6-8 GB de VRAM para asistentes personales.
- Evaluacion de modelos: util como referencia para comparar cuantizaciones K-Quant frente a iQuants en tareas de chat, codigo y matematicas.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card remite a una imagen de resultados de unsloth/Qwen3.5-4B que no incluye cifras textuales, por lo que no se presentan valores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en Q4_K_M, 3-3,5 GB en Q5_K_M y 4-5 GB en Q6_K, sumando el proyector de vision (mmproj) y el contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100/H100 para despliegues concurrentes.
- Cabe en GPU de consumo de 8-12 GB de VRAM (Incluyendo contexto y proyector de vision).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien es compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-GGUF (este) | 4,66B | no disponible | apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (unsloth) | 4B | no disponible | no disponible | safetensors/GGUF en Hugging Face |
| DeepSeek-V4-Pro-Qwen3.5-4B (Jackrong) | 4B | no disponible | no disponible | safetensors en Hugging Face |
| DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF (iQuants) | 4,66B | no disponible | apache-2.0 | GGUF iQuants en Hugging Face |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta validado.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de razonamiento largo.
- No se publican datos de contexto maximo ni metricas de benchmarks en la informacion disponible.
- La informacion de entrenamiento (datos, RLHF/DPO) no esta detallada; la trazabilidad del proceso de destilacion es limitada.
- El modo de razonamiento depende de la plantilla ChatML con etiquetas think; los clientes deben respetar el formato.
- Las cuantizaciones K-Quant de 4 bits pueden degradar tareas de razonamiento y codigo complejo respecto al modelo base.
- Licencia Apache 2.0: uso comercial permitido, pero se recomienda revisar los terminos del modelo base y del dataset de calibracion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Linea upstream: https://huggingface.co/unsloth/Qwen3.5-4B
- Variantes iQuants: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
