# ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF

## Resumen
`ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF` es una cuantización en formato GGUF del modelo `MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2`, un derivado ajustado y "descensurado" (etiquetas *uncensored*, *abliterated*, *heretic*) del base `Qwen/Qwen3.5-4B` de Alibaba. El modelo original usa la arquitectura `Qwen3_5ForConditionalGeneration` con aproximadamente 4,54 mil millones de parámetros y admite entradas de texto e imagen. Este repositorio, publicado por ggufvault, ofrece una variante `IQ4_XS` calibrada con imatrix para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de 4B con licencia Apache 2.0 en hardware de consumo (el repositorio pesa 2,7 GB) y sin las restricciones de alineación típicas del modelo original. La cuantización emplea protección de tensores de salida y embedding a `Q8_0` y un perfil calibrado sobre un corpus híbrido (chat, tool calling, código y cadena de pensamiento), lo que hace que esta variante sea interesante para entornos donde se requiere un modelo pequeño, permisivo y ejecutable localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal, `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | ~4,54 B (metadatos del Hub: 4.205.751.296 en el checkpoint base) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con imatrix); versiones Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo estándar `ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `Qwen3_5ForConditionalGeneration` de Qwen3.5, una familia de transformadores multimodales de Alibaba diseñada para procesar texto e imágenes (la plantilla Jinja de chat deja explícitamente el soporte de imagen y vídeo mediante tokens `vision_start`, `image_pad`, `vision_end` y sus equivalentes de vídeo). Sobre el modelo `Qwen/Qwen3.5-4B` original, MuXodious aplicó un proceso de "abliteration" y ajuste fino orientado a eliminar rechazos, de ahí las etiquetas *heretic*, *uncensored* y *decensored*.

No hay información pública en esta ficha sobre el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO. La cuantización de ggufvault sí está documentada: usa cuantizaciones no lineales `IQ*` con protección de tensores de salida y embedding a `Q8_0`, y un corpus de calibración `bartowski_v6` compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat (ChatML con preparación para modo *thinking*) se copió del modelo base, con etiquetas think y soporte para llamadas a herramientas mediante bloques `<tool_call>`.

## Capacidades
- Generación de texto y conversación multi-turno en formato ChatML.
- Procesamiento de entradas multimodales: texto, imagen y vídeo (según la plantilla de chat embebida).
- Llamada a herramientas / function calling con salida estructurada en `<tool_call>`.
- Modo "thinking" (cadena de pensamiento) heredado de Qwen3.5.
- Razonamiento matemático y código: la calibración incluye GSM8K y Python code instructions, aunque no se garantiza que el ajuste heretic preserve intactas estas capacidades.
- Soporte en tiempo de ejecución para llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Respuestas sin rechazos de contenido (perfil descensurado), orientado a usos sin moderación integrada.

## Casos de uso
- Despliegue local en portátiles con GPU de 6-8 GB: el archivo `IQ4_XS` ocupa aproximadamente 2,7 GB, por lo que encaja en tarjetas como RTX 3060, RTX 4060 o Apple Silicon M1/M2 mediante llama.cpp u Ollama.
- Asistente de escritorio sin filtros en LM Studio o Jan: ideal para flujos creativos, escritura de ficción o análisis de contenido sensible que los modelos alineados rechazan sistemáticamente.
- Pruebas de ingeniería de seguridad y red-teaming: disponer de una versión abliterated permite evaluar cómo se comportan modelos sin alineación frente a prompts maliciosos, útil para investigación sobre guardrails.
- Generación de código sin moderación en pipelines de desarrollo: la calibración incorpora código y tool calling, por lo que puede actuar como copiloto local en entornos sin red y sin restricciones de contenido.
- Análisis de imágenes y documentos: aunque es una cuantización de conversacional, la plantilla soporta entradas `image_url`, aunque llama.cpp exige proyectores multimodales adicionales que el repo no documenta.
- Prototipado rápido de agentes: el formato ChatML con `<tool_call>` permite integrarlo con frameworks de agentes sin necesidad de infraestructura en la nube.
- Evaluación comparativa de cuantizaciones IQ4_XS frente a Q4_K_M estándar: útil para decidir qué perfil desplegar en producción local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card enlaza la gráfica de resultados de Qwen3.5 de tamaño pequeño publicada por Alibaba, pero no incluye cifras numéricas de MMLU, HumanEval, GSM8K ni de otras tareas, ni comparativas con modelos similares.

## Requisitos de hardware
- VRAM estimada: aproximadamente 2,7-3,5 GB para IQ4_XS a 4 bits con contexto moderado (4K-8K tokens); el modelo base en fp16 requeriría ~9 GB.
- GPU recomendadas: RTX 4060 8 GB, RTX 3060 12 GB, RTX 4070, Apple Silicon M1/M2 con 8 GB o superior.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más; también en CPU con suficiente RAM (~4-6 GB).
- Opciones de despliegue: llama.cpp (`--jinja` para la plantilla de chat), Ollama, LM Studio, Jan y Open WebUI. No está documentado el soporte en vLLM/TGI, que requeriría el checkpoint original en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF | ~4,54 B | no disponible | Apache 2.0 | GGUF (IQ4_XS) | Variante descensurada con imatrix |
| MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2 | ~4,54 B | no disponible | Apache 2.0 | Checkpoint de transformers | Modelo base de esta cuantización |
| Qwen/Qwen3.5-4B | ~4,54 B | no disponible | Apache 2.0 | Checkpoint original | Alineado, con rechazos de contenido |
| ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF | ~4,54 B | no disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones estáticas K-quants del mismo base |

## Limitaciones y advertencias
- Modelo descensurado: no aplica filtros de seguridad, puede generar contenido sensible sin aviso. No recomendado para productos orientados a público general sin guardrails propios.
- Riesgo de alucinación: al ser un modelo de 4B, la tasa de alucinación es mayor que en modelos de mayor tamaño; el ajuste heretic puede degradar las capacidades matemáticas y de código heredadas.
- Idiomas soportados no documentados: aunque el base Qwen3.5 es multilingüe, no hay confirmación de qué idiomas preserva el ajuste.
- Longitud de contexto no especificada en la ficha; conviene consultarla en el repo base antes de desplegar casos con ventanas largas.
- El soporte multimodal de imágenes y vídeo depende del proyector y del runtime empleado; llama.cpp requiere el archivo de proyector correspondiente, no incluido en este repositorio.
- Calibración imatrix orientada a chat y código puede penalizar tareas de visión.
- Licencia Apache 2.0 declarada, pero el proceso de abliteration plantea dudas jurídicas y éticas sobre la responsabilidad del uso.
- Los perfiles Q4_Q4_K_M y superior están en un repositorio distinto; este solo publica IQ4_XS.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repo estándar de cuantizaciones K-quants: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python code instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Gráfica de benchmarks publicada por Alibaba: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
