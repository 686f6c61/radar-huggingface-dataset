# FastFlowLM/MiniCPM-V-4.7-1B-BF16-NPU2

## Resumen

MiniCPM-V 4.7 es un modelo multimodal (image-text-to-text) desarrollado por OpenBMB, distribuido en este repositorio por FastFlowLM en su variante de 1B parámetros cuantizada en BF16 y optimizada para NPU (tag NPU2). Forma parte de la familia MiniCPM-V, orientada a comprensión de imagen única, múltiples imágenes y vídeo en dispositivos con recursos limitados. Esta variante concreta está pensada para inferencia on-device en plataformas móviles y de borde.

El modelo incorpora una arquitectura eficiente basada en la técnica de compresión temprana intra-ViT de LLaVA-UHD v4, que reduce el coste computacional en las capas posteriores del codificador visual. Además, soporta compresión mixta de tokens visuales 4x/16x, lo que permite a los desarrolladores equilibrar detalle visual y coste de inferencia según la tarea.

Su relevancia actual radica en la búsqueda de la frontera de Pareto entre rendimiento y eficiencia: según la model card, la variante 1B supera a Qwen3.5 0.8B tanto en puntuación global como en eficiencia de inferencia en modo Instruct. El modelo se distribuye bajo licencia Apache 2.0 y ofrece soporte day-0 para plataformas de chips de Rockchip, Houmo, Intel, AMD y Arm, además de iOS, Android y HarmonyOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT con compresion intra-ViT temprana + LLM), basada en LLaVA-UHD v4 |
| Parametros totales | 1B (variante 1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta variante), GGUF, BNB, AWQ, GPTQ, FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3.2 GB, libreria transformers); tambien GGUF en otras variantes |

## Arquitectura y entrenamiento

MiniCPM-V 4.7 emplea una arquitectura multimodal compuesta por un codificador visual (ViT) y un modelo de lenguaje. La innovación principal es la compresión temprana de tokens visuales dentro del propio ViT (intra-ViT early compression, heredada de LLaVA-UHD v4), que reduce el cómputo en las capas posteriores del encoder. Adicionalmente soporta compresión mixta de tokens visuales 4x/16x, permitiendo ajustar el número de tokens visuales que llegan al LLM según la necesidad de detalle.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona la existencia de Self-Replay Fine-Tuning (SRFT), un método de ajuste fino que permite extender capacidades del modelo con bajo coste y reduciendo el olvido de capacidades previas. También se anuncia la suite MiniCPM-OCR (basada en MiniCPM-V 4.6) para parsing y verificación de resultados.

## Capacidades

- Comprensión de imagen única, múltiples imágenes y vídeo (pipeline image-text-to-text).
- Generación de texto conversacional multimodal.
- Compresión configurable de tokens visuales (4x/16x) para equilibrar detalle y coste.
- Inferencia on-device en iOS, Android y HarmonyOS.
- Soporte day-0 para plataformas de chips Rockchip, Houmo, Intel, AMD y Arm.
- Compatibilidad con frameworks de inferencia: SGLang, vLLM, llama.cpp y Ollama.
- Compatibilidad con frameworks de ajuste fino: SWIFT y LLaMA-Factory.
- Endpoints compatibles (tag endpoints_compatible).
- Capacidades de OCR y parsing de documentos (a través de la suite MiniCPM-OCR relacionada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en movilidad: el modelo puede ejecutarse en iPhone, Android y HarmonyOS para describir imágenes o responder preguntas sobre fotos capturadas por el usuario, gracias a su tamaño de 1B y su optimización on-device.
- Digitalización de documentos en el dispositivo: con la compresión de tokens visuales 4x/16x y las capacidades OCR de la familia, puede extraer texto de facturas o formularios sin enviar datos a la nube, preservando privacidad.
- Accesibilidad para personas con discapacidad visual: descripción de escenas en tiempo real desde la cámara del móvil, aprovechando la baja latencia de un modelo de 1B en NPU.
- Análisis de vídeo ligero en el borde: comprensión de clips cortos en dispositivos con recursos limitados (Rockchip, Arm) para aplicaciones de vigilancia o monitorización industrial.
- Moderación de contenido visual: clasificación y descripción de imágenes en pipelines locales antes de subirlas a un servidor, reduciendo ancho de banda y coste.
- Prototipado rápido de aplicaciones multimodales: gracias a la compatibilidad con transformers, llama.cpp, Ollama y vLLM, un equipo puede integrar el modelo en un pipeline de desarrollo con mínima fricción.
- Ajuste fino específico de dominio: mediante SRFT o LLaMA-Factory/SWIFT, adaptar el modelo a un vertical concreto (por ejemplo, inspección de calidad) sin perder capacidades generales.

## Benchmarks y rendimiento

La model card incluye gráficas comparativas (frontera de Pareto rendimiento-eficiencia y comparación global en modo Instruct) pero no presenta los valores numéricos en texto. Según la información, la variante 1B "supera sustancialmente a Qwen3.5 0.8B en puntuación global y eficiencia de inferencia en modo Instruct". No se dispone de cifras concretas de MMLU, HumanEval, GSM8K ni otros benchmarks en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 1B en BF16, aproximadamente 2 GB de pesos; en cuantizaciones de 4 bits (GGUF/AWQ/GPTQ), en torno a 0.7-1 GB.
- GPU recomendadas: no se especifican en la información; por tamaño, cabe en GPUs consumer (RTX 3060, RTX 4060, RTX 4090) y en aceleradores de borde.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 1B.
- Despliegue: transformers (>=5.18.0), SGLang, vLLM, llama.cpp, Ollama; también en NPU y plataformas móviles (iOS, Android, HarmonyOS) y chips Rockchip, Houmo, Intel, AMD y Arm.
- Latencia y throughput: no disponibles numéricamente; la model card afirma ventaja en eficiencia de inferencia frente a Qwen3.5 0.8B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B (este) | 1B | no disponible | Supera a Qwen3.5 0.8B en score global y eficiencia (segun model card) | Apache 2.0 | Hugging Face, on-device |
| Qwen3.5 0.8B | 0.8B | no disponible | Referencia de comparacion en la model card | no disponible | no disponible |
| MiniCPM-V 4.6 (base de MiniCPM-OCR) | no disponible | no disponible | SOTA en Real5-OmniDocBench y OCRBench v2 (segun model card) | no disponible | Hugging Face |

No se dispone de datos numéricos suficientes para una comparativa cuantitativa detallada más allá de la referencia cualitativa a Qwen3.5 0.8B incluida por el autor.

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la información proporcionada.
- Riesgo de alucinación inherente a modelos de lenguaje; no cuantificado en la model card.
- Longitud de contexto no especificada, lo que dificulta planificar casos de uso con documentos largos.
- Idiomas soportados no declarados; conviene validar el rendimiento en castellano antes de producción.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene revisar las licencias de los componentes y datasets subyacentes.
- Esta variante concreta (BF16-NPU2) está optimizada para NPU; el rendimiento en otras plataformas puede diferir.
- El repositorio tiene pocas descargas (38) y ningún like en el momento de la consulta, lo que sugiere adopción temprana y poca validación comunitaria.
- No se confirma soporte de tool calling ni modo thinking en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/MiniCPM-V-4.7-1B-BF16-NPU2
- GitHub OpenBMB MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- GitHub OpenBMB MiniCPM-o (docs v4.7): https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/minicpm_v4dot7_en.md
- Documentación de despliegue: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/deployment_en.md
- Documentación API: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/api.md
- Demo en vivo: https://huggingface.co/spaces/openbmb/MiniCPM-V-4.7-Demo
- Cookbook: https://github.com/OpenSQZ/MiniCPM-V-CookBook
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
- Suite MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- Blog Self-Replay Fine-Tuning: https://openbmb.cn/en/blog/self-replay-fine-tuning
