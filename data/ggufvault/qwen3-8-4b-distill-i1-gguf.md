# ggufvault/Qwen3.8-4B-Distill-i1-GGUF

## Resumen

Qwen3.8-4B-Distill-i1-GGUF es la versión cuantizada en formato GGUF del modelo empero-ai/Qwen3.8-4B-Distill, un modelo de 4.326 millones de parámetros (4,66B según la model card) derivado de la línea Qwen3.5-4B de Alibaba. Lo publica ggufvault, un repositorio especializado en cuantizaciones GGUF optimizadas con iMatrix, pensadas para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo está orientado a generación de texto con soporte de razonamiento (etiquetas think), function calling y plantilla ChatML, y su arquitectura declarada es Qwen3_5ForConditionalGeneration. La cuantización emplea el esquema no lineal IQ4_XS con protección de tensores de salida y embeddings en Q8_0, calibrada sobre un corpus híbrido de chat, herramientas, código y cadena de pensamiento (bartowski_v6).

Es relevante porque permite desplegar un modelo de 4B con capacidades de razonamiento y tool calling en hardware de consumo, con un tamaño de repositorio de 2,8 GB y licencia Apache 2.0, lo que facilita su integración en pipelines locales sin dependencia de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, arquitectura Qwen3.5) |
| Parametros totales | 4.326.350.848 (4,66B según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix), con tensores de salida y embeddings en Q8_0; el repositorio hermano ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es empero-ai/Qwen3.8-4B-Distill, un destilado de la familia Qwen3.5-4B de Alibaba. La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer con plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con soporte de visión según la plantilla Jinja2 embebida (que incluye marcadores `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`), aunque los tags del Hub incluyen `image-text-to-text`.

El entrenamiento del modelo base incluye SFT (supervised fine-tuning) y destilación, según los tags del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización IQ4_XS se realizó con llama.cpp usando calibración iMatrix sobre el corpus bartowski_v6 (combinación de Bartowski calibration_datav5.txt, OpenHermes-2.5, GSM8K y Python code instructions), con el perfil de protección de tensores `kaggle_27b_q8`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con cadena de pensamiento (modo thinking, etiquetas think).
- Function calling y tool calling mediante bloques `<tool_call>` con JSON.
- Razonamiento matemático (evaluado en GSM8K CoT).
- Conocimiento general multitema (evaluado en MMLU CoT, 57 asignaturas).
- Soporte de agentes y razonamiento multi-paso, según los tags del repositorio.
- Capacidad de visión y vídeo según la plantilla Jinja2 embebida (marcadores de imagen y vídeo), aunque no se documenta el modelo de visión asociado.
- Multilingüe limitado: el repositorio declara únicamente inglés (`en`).

## Casos de uso

- Asistente local de razonamiento: el modelo puede ejecutarse en un portátil con GPU de consumo gracias a su cuantización IQ4_XS de ~2,8 GB, ofreciendo modo thinking para problemas de lógica y matemáticas sin enviar datos a la nube.
- Atención al cliente automatizada: la plantilla ChatML y el soporte de tool calling permiten gestionar conversaciones multi-turno e invocar APIs de consulta de pedidos o tickets directamente desde el modelo.
- Generación de código en pipelines locales: el modelo fue calibrado con instrucciones de código Python y soporta function calling, por lo que puede integrarse en asistentes de edición de código o scripts de automatización.
- Agentes autónomos de escritorio: mediante Ollama o LM Studio, el modelo puede actuar como cerebro de agentes locales que invocan herramientas del sistema operativo mediante el formato `<tool_call>`.
- Procesamiento de documentos con imágenes: la plantilla embebida admite marcadores de imagen y vídeo, lo que habilita prototipos de análisis multimodal en local si se dispone de un proyector de visión compatible con llama.cpp.
- Educación y tutoría matemática: los resultados en GSM8K CoT (0,785 exact match) lo hacen adecuado para explicar paso a paso problemas aritméticos en aplicaciones educativas offline.
- Evaluación y benchmarking de cuantizaciones: al ser una cuantización IQ4_XS con protección de tensores, sirve como referencia para comparar calidad frente a Q4_K_M o Q8_0 en el repositorio hermano.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (cifras previas a la cuantización):

| Tarea | Metrica | Qwen3.5-4B (base) | Qwen3.8-4B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,850 | 0,785 | −0,065 |
| gsm8k_cot | exact_match (strict) | 0,850 | 0,785 | −0,065 |
| mmlu (CoT, 57 subjects) | acc (flexible-extract) | 0,354 | 0,553 | +0,199 |
| mmlu (CoT, 57 subjects) | acc (strict-match) | 0,071 | 0,233 | +0,162 |

No se han publicado resultados de benchmarks específicos para la versión cuantizada IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,8 GB para el archivo IQ4_XS, más overhead de contexto (aproximadamente 3-4 GB en total con contexto moderado).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque el modelo está claramente orientado a consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio indica compatibilidad con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-4B-Distill-i1-GGUF (este) | 4,66B | no disponible | Apache 2.0 | GGUF IQ4_XS | Destilado de Qwen3.5-4B, calibración iMatrix |
| empero-ai/Qwen3.8-4B-Distill | ~4,66B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| ggufvault/Qwen3.8-4B-Distill-GGUF | ~4,66B | no disponible | Apache 2.0 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | Cuantizaciones estáticas K-quants del mismo modelo |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Apache 2.0 | safetensors | Modelo original de Alibaba del que deriva |

## Limitaciones y advertencias

- El repositorio declara únicamente inglés (`en`); el rendimiento en castellano no está garantizado.
- La cuantización IQ4_XS introduce pérdida de precisión frente al modelo base; los benchmarks mostrados corresponden al modelo sin cuantizar.
- El modelo base muestra una caída de 0,065 en GSM8K respecto a Qwen3.5-4B, por lo que el razonamiento matemático puede ser inferior al del modelo original.
- Los resultados en MMLU CoT son bajos en términos absolutos (0,553 flexible, 0,233 strict), lo que sugiere conocimiento general limitado.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas de conocimiento factual.
- Aunque la plantilla Jinja2 incluye marcadores de visión, no se documenta el componente de visión ni su calidad; el uso multimodal debe considerarse experimental.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base empero-ai/Qwen3.8-4B-Distill.
- El repositorio no proporciona información sobre longitud de contexto, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-i1-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-GGUF
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
