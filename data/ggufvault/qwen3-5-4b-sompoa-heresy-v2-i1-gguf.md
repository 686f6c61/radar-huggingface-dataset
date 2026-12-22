# ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF

## Resumen

`ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF` es una cuantización en formato GGUF del modelo `MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2`, un derivado de la familia Qwen3.5-4B de Alibaba (linaje `Qwen/Qwen3.5-4B`). El autor de la cuantización es `ggufvault`, que publica los pesos en formato GGUF con perfil `IQ4_XS` (cuantización no lineal compacta con protección de tensores de salida y embeddings en `Q8_0`), lista para su uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la categoría de modelos "abliterated"/"decensored" (etiquetas `heretic`, `uncensored`, `abliterated`), es decir, variantes con los mecanismos de rechazo parcialmente eliminados mediante técnicas de abliteración. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con aproximadamente 4.205 millones de parámetros según los metadatos del Hub (4,54B según la model card) y capacidad multimodal imagen-texto (etiqueta `image-text-to-text`, plantilla con bloques `<|vision_start|>`/`<|image_pad|>`/`<|vision_end|>`). El repositorio ocupa 2,7 GB y la licencia declarada es Apache 2.0.

Su relevancia práctica reside en que permite ejecutar en hardware de consumo un modelo multimodal de ~4B con plantilla ChatML compatible con tool calling (`--jinja`), cuantización de 4 bits con imatrix y un perfil de calibración multi-dominio (chat, tool calling, código y razonamiento). No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no aporta resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal imagen-texto) |
| Parametros totales | 4.205.751.296 según metadatos del Hub; 4,54B según la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_XS` (perfil i1-GGUF con iMatrix); los K-quants estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican en un repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura corresponde a `Qwen3_5ForConditionalGeneration`, un transformer multimodal de la familia Qwen3.5 orientado a generación de texto y comprensión de imagen (la plantilla Jinja incrustada en el GGUF gestiona bloques de imagen y vídeo con los tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`). El modelo base fue modificado por `MuXodious` mediante técnicas de abliteración/decensurado (etiquetas `heretic`, `abliterated`, `uncensored`), lo que altera el comportamiento de rechazo del modelo original. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La cuantización la realiza `ggufvault` con llama.cpp usando cuantizaciones no lineales `IQ*` y protección de tensores de salida/embeddings en `Q8_0`. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + código + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de tensor es `kaggle_27b_q8` con corpus de referencia `bartowski_v6`. La plantilla de chat es ChatML de Qwen, preparada para modo thinking y compatible con `--jinja` (7.756 caracteres embebidos en `tokenizer.chat_template`).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Comprensión de imagen (pipeline `image-text-to-text`, bloques de visión en la plantilla) y soporte de vídeo en la plantilla Jinja.
- Soporte de tool calling / function calling mediante el bloque `<tools>` y respuestas `<tool_call>` con JSON de argumentos.
- Modo thinking (la plantilla se describe como "Thinking-Ready").
- Razonamiento matemático y generación de código, según el corpus de calibración empleado (GSM8K y Python code instructions).
- Capacidades multilingües: no disponibles (no se declaran idiomas en los metadatos).
- Comportamiento "uncensored"/abliterated: menor tasa de rechazos en consultas sensibles, a costa de posibles degradaciones de calidad y seguridad.

## Casos de uso

- Asistente local en escritorio con Ollama o LM Studio: el GGUF `IQ4_XS` de ~2,7 GB cabe en GPU de consumo de 6-8 GB de VRAM y permite conversaciones multi-turno con plantilla ChatML lista para usar, sin depender de la nube.
- Automatización de agentes con tool calling: la plantilla incluye el bloque `<tools>` y el formato `<tool_call>`, de modo que puede integrarse en flujos con `--jinja` en llama.cpp para invocar funciones (búsqueda, cálculo, APIs) en pipelines locales.
- Procesamiento de documentos con imágenes: al ser un modelo `image-text-to-text`, puede extraer texto o describir capturas y diagramas en un flujo de digitalización local, siempre que el runtime soporte la parte de visión del GGUF.
- Generación de código asistida en IDE o CLI: el corpus de calibración incluye instrucciones de código Python (`python_code_instructions_18k_alpaca`), lo que lo hace adecuado para autocompletado y generación de scripts en entornos con recursos limitados.
- Razonamiento matemático de apoyo: el corpus de calibración incluye `gsm8k`, por lo que puede usarse para resolver problemas aritméticos paso a paso en modo thinking, con verificación posterior.
- Investigación sobre abliteración y seguridad: útil para estudiar cómo afecta la eliminación de rechazos a la calidad y a la tasa de respuestas dañinas, comparando contra el Qwen3.5-4B original.
- Despliegue en entornos air-gapped: al ser un único archivo GGUF con licencia Apache 2.0, puede distribuirse en infraestructura sin conexión para tareas de chat interno.

## Benchmarks y rendimiento

La model card no publica resultados numéricos propios; solo incluye una imagen de referencia copiada del modelo base (`qwen3.5_small_size_score.png`) sin valores textuales.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,7-3,5 GB con `IQ4_XS` (el repo pesa 2,7 GB); el contexto adicional consume VRAM extra según la longitud de secuencia.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8/16 GB, RTX 4070, RTX 4090; en datacenter, A100/H100 solo si se busca throughput alto, no son necesarias.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF | ~4,2B | no disponible | Sí (imagen-texto) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (original) | ~4B | no disponible | Sí | Apache 2.0 | HF |
| MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2 | ~4,2B | no disponible | Sí | Apache 2.0 | HF (pesos base) |
| ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF (K-quants) | ~4,2B | no disponible | Sí | Apache 2.0 | GGUF en HF |

La diferencia principal frente al original es la abliteración (menos rechazos) y la cuantización `IQ4_XS` con imatrix; frente al repo de K-quants del mismo autor, este usa cuantización no lineal más agresiva en tamaño.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: puede producir contenido sensible o inapropiado; no se recomienda en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación propio de un modelo de ~4B, agravado por la cuantización a 4 bits y por la eliminación de rechazos.
- No se declaran idiomas soportados; el rendimiento multilingüe no está verificado.
- Longitud de contexto no disponible; no asumir ventanas largas sin probar.
- La licencia Apache 2.0 se declara en el repo, pero el modelo base modificado puede tener condiciones adicionales no reflejadas; verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes; no hay validación comunitaria ni benchmarks propios.
- La parte de visión depende de que el runtime (llama.cpp/Ollama) soporte el proyector multimodal del GGUF; no está garantizado en todas las versiones.
- Fecha de creación/actualización en 2026-12-22; verificar que el linaje Qwen3.5-4B referenciado sea el correcto antes de confiar en las cifras de parámetros (los metadatos del Hub y la model card discrepan: 4,205B vs 4,54B).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2
- Linaje Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- K-quants del mismo autor: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
