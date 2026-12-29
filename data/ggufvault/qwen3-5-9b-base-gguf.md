# ggufvault/Qwen3.5-9B-Base-GGUF

## Resumen

`ggufvault/Qwen3.5-9B-Base-GGUF` es una cuantización estática en formato GGUF (Q8_0) del modelo base `Qwen/Qwen3.5-9B-Base`, publicada por el usuario ggufvault. El modelo original es un modelo multimodal de tipo image-text-to-text de aproximadamente 9,65B de parámetros y arquitectura `Qwen3_5ForConditionalGeneration`, pensado para inferencia local mediante llama.cpp y sus derivados (Ollama, LM Studio, Jan, Open WebUI).

Su relevancia radica en que permite ejecutar en hardware local un modelo de 9,65B con capacidades de visión (requiere el proyector multimodal `mmproj` en formato GGUF) y plantilla de chat ChatML preparada para etiquetas think. La cuantización se realizó con un corpus de calibración híbrido (chat, tool calling, código y cadena de pensamiento), orientado a preservar calidad en tareas mixtas.

El repositorio ocupa 10,4 GB y se publica bajo licencia Apache 2.0. Los idiomas soportados no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal image-text-to-text, etiquetas vision) |
| Parametros totales | 9,65B (9.197.093.888 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (K-quants estáticos); variantes ponderadas IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado `ggufvault/Qwen3.5-9B-Base-i1-GGUF` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal `mmproj` en GGUF |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un modelo condicional multimodal que procesa entradas de texto e imagen (y, según la plantilla Jinja, también vídeo mediante marcadores `<|vision_start|><|video_pad|><|vision_end|>`). No se documentan en la información proporcionada detalles sobre número de capas, dimensión de atención, tipo de mecanismo de atención ni innovaciones técnicas específicas del modelo base.

La cuantización la realizó ggufvault con llama.cpp usando un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio que combine chat multiturno, function/tool calling, matemáticas con cadena de pensamiento y fragmentos de código. No se informa de RLHF, DPO ni de otros detalles del entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional con plantilla ChatML (Qwen / Thinking-Ready), con etiquetas think.
- Capacidad multimodal imagen-texto (pipeline `image-text-to-text`), soporte de imágenes y, en la plantilla Jinja, de vídeo.
- Soporte de tool calling / function calling mediante bloques `<tools>` y `<tool_call>` con parámetros en formato XML.
- Integración lista para inferencia local vía llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatible con endpoints (`endpoints_compatible` según tags) y con `--jinja` para plantillas.
- Capacidades multilingües: no documentadas en la información disponible.
- Modo thinking: la plantilla se describe como Thinking-Ready, está preparada para razonamiento con etiquetas think.

## Casos de uso

- Asistente de visión por computadora en local: clasificación o descripción de imágenes en entornos sin conexión, aprovechando el proyector multimodal incluido en el repositorio.
- Chatbot de atención al cliente en producción ligera: conversaciones multiturno con plantilla ChatML y tool calling para consultar APIs internas, desplegado con Ollama o LM Studio en un único servidor.
- Automatización de extracción de información de documentos escaneados: recibir imagen y texto para generar respuestas estructuradas dentro de un pipeline de datos.
- Asistencia de programación en el IDE: usar el formato `<tool_call>` para invocar herramientas de análisis de código y generar fragmentos de Python (se calibró con `python_code_instructions_18k_alpaca`).
- Razonamiento matemático paso a paso: aplicar la plantilla Thinking-Ready para problemas tipo GSM8K (presente en el corpus de calibración), útil en asistentes educativos.
- Prototipado de agentes locales multi-paso: combinación de tool calling + ventana de chat en un entorno air-gapped con llama.cpp, sin dependencia de APIs externas.
- Investigación académica con modelos cuantizados: comparar Q8_0 frente a variantes IQ en el repositorio `i1-GGUF` para evaluar impacto de la cuantización en calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta el corpus de calibración, sin puntuaciones asociadas.

## Requisitos de hardware

- VRAM estimada para Q8_0 de 9,65B: aproximadamente 10–11 GB de pesos en memoria; añadir overhead de contexto y KV cache. El tamaño del repositorio es de 10,4 GB, por lo que una GPU con 12 GB o más es recomendable.
- GPU recomendadas: A100, H100, L40S, RTX 4090, RTX 4080, RTX 3090 (24 GB) como opciones holgadas; RTX 4070 Ti / 3080 (12 GB) en el límite para Q8_0 con contexto reducido.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o superior con Q8_0; para tarjetas de 8 GB se recomienda usar cuantizaciones más bajas del repositorio `i1-GGUF` (IQ4_XS, IQ3_M, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, con soporte de `mmproj` para la parte multimodal.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-Base-GGUF | 9,65B | No disponible | Apache 2.0 | GGUF Q8_0 en HF | Cuantización del base Qwen3.5-9B-Base |
| Qwen/Qwen3.5-9B-Base | 9,197B (metadatos) | No disponible | Apache 2.0 | Pesos originales en HF | Modelo base sin cuantizar |
| ggufvault/Qwen3.5-9B-Base-i1-GGUF | 9,65B (aprox.) | No disponible | Apache 2.0 | GGUF IQ (iQuants ponderadas) | Variantes IQ4_NL, IQ4_XS, IQ3_M |

No se dispone de datos de rendimiento comparado con alternativas de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base (sufijo `Base`), no una versión instruct/chat afinada; la plantilla ChatML está incluida, pero la calidad de las respuestas conversacionales sin fine-tuning instruct puede ser limitada.
- No hay benchmarks publicados para esta cuantización Q8_0 ni para el modelo base, por lo que no se puede garantizar el nivel de rendimiento en tareas específicas.
- La cuantización Q8_0 introduce pérdidas menores frente a los pesos originales; para entornos con menos VRAM las variantes IQ pueden degradar más el rendimiento.
- La parte visión requiere cargar el archivo `mmproj`; sin él, las capacidades de imagen y vídeo no estarán disponibles.
- Los idiomas soportados no están documentados, por lo que no se puede garantizar cobertura multilingüe.
- No se documentan sesgos conocidos del modelo base en la información disponible.
- Riesgo de alucinación inherente a modelos de 9B sin datos de entrenamiento detallados; validar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0 (permite uso comercial con atribución y sin restricciones de campo de uso).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variantes iQuants: https://huggingface.co/ggufvault/Qwen3.5-9B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
