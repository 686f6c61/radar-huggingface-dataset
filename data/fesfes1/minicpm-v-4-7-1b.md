# fesfes1/MiniCPM-V-4.7-1B

## Resumen

MiniCPM-V 4.7 1B es un modelo multimodal de tipo image-text-to-text de la serie MiniCPM-V, desarrollado por OpenBMB (la variante publicada en este repositorio pertenece al usuario `fesfes1`, que redistribuye los pesos). Está disenado para comprensión de imagen única, múltiples imágenes y vídeo, con un enfoque explícito en eficiencia y despliegue en dispositivo (on-device). Con 1.554.476.272 parámetros, se posiciona como un MLLM ligero orientado a móviles y placas embebidas.

La relevancia de esta versión radica en su arquitectura de compresión temprana de tokens visuales dentro del codificador de visión (técnica heredada de LLaVA-UHD v4) y en el soporte de compresión mixta de tokens visuales 4x/16x, que permite ajustar el equilibrio entre detalle visual y coste de inferencia. El modelo se distribuye bajo licencia Apache 2.0 y con soporte declarado para iOS, Android, HarmonyOS y plataformas de chips de Rockchip, Houmo, Intel, AMD y Arm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de visión + LLM); compresión temprana de tokens visuales intra-ViT |
| Parametros totales | 1.554.476.272 (~1,55 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF, BNB, AWQ, GPTQ y FP8 (según la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

MiniCPM-V 4.7 1B es un modelo multimodal que combina un codificador de visión con un modelo de lenguaje de ~1,5 B de parámetros totales. La innovación arquitectónica destacada es la compresión temprana de tokens visuales dentro del ViT, basada en la técnica intra-ViT de LLaVA-UHD v4, que reduce el cómputo en las capas posteriores del codificador. Además, admite compresión mixta de tokens visuales 4x y 16x, lo que permite al desarrollador elegir entre mayor detalle visual y menor coste de inferencia según la tarea.

No se han proporcionado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona Self-Replay Fine-Tuning (SRFT) como método de ajuste fino que facilita extender capacidades reduciendo el olvido de habilidades previas, pero no detalla el proceso de entrenamiento base del modelo.

## Capacidades

- Comprensión de imagen única, múltiples imágenes y vídeo (pipeline `image-text-to-text`).
- Generación de texto conversacional multimodal.
- Compresión configurable de tokens visuales (4x/16x) para equilibrar detalle y coste.
- Despliegue on-device en iOS, Android y HarmonyOS.
- Compatibilidad con frameworks de inferencia: SGLang, vLLM, llama.cpp y Ollama.
- Compatibilidad con frameworks de ajuste fino: SWIFT y LLaMA-Factory.
- Variantes cuantizadas GGUF, BNB, AWQ, GPTQ y FP8.
- No se especifican en la información disponible capacidades de tool calling, agentes, modo de razonamiento (etiquetas think) ni audio.

## Casos de uso

- Asistente visual en móvil: el modelo puede ejecutarse en iOS, Android y HarmonyOS para describir imágenes o responder preguntas sobre capturas del usuario, aprovechando su tamaño de ~1,5 B y las variantes cuantizadas para caber en memoria de dispositivo.
- Accesibilidad para personas con discapacidad visual: descripción de escenas en tiempo real desde la cámara del teléfono, con compresión 16x para reducir latencia en dispositivos de gama media.
- Procesamiento de documentos en el borde: extracción de texto y estructura de facturas o formularios mediante el pipeline image-text-to-text, con compresión 4x cuando se requiere precisión de detalle.
- Análisis de vídeo corto en local: resumen de clips grabados en el dispositivo sin enviar datos a la nube, útil por privacidad en entornos sanitarios o corporativos.
- Verificación de calidad en línea de producción: inspección visual de piezas mediante inferencia en placas Rockchip o Arm, con cuantización GGUF o FP8 para integrarse en hardware embebido.
- Prototipado rápido de aplicaciones multimodales: uso con `transformers` (>=5.18.0) y el live demo de Hugging Face Spaces para validar flujos de imagen-texto antes de optimizar con vLLM o llama.cpp.
- Ajuste fino específico de dominio: personalización con SWIFT o LLaMA-Factory y SRFT para tareas como clasificación de imágenes médicas o agrícolas, manteniendo las capacidades base.

## Benchmarks y rendimiento

La model card incluye gráficas de rendimiento (frontera de Pareto rendimiento-eficiencia y comparativa global en modo Instruct) pero no tablas con valores numéricos de benchmarks concretos (MMLU, HumanEval, GSM8K, etc.). La única afirmación cuantitativa explícita es que la variante 1B "supera sustancialmente a Qwen3.5 0.8B tanto en puntuación global como en eficiencia de inferencia" en modo Instruct, sin cifras publicadas en la información disponible.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~1,55 B de parámetros, en FP16 rondaría ~3,1 GB de pesos, y en cuantizaciones de 4 bits (GGUF/AWQ/GPTQ) aproximadamente ~0,8-1 GB, aunque estos cálculos no están confirmados en la model card.
- GPU recomendadas: no especificadas en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño; la model card enfatiza despliegue on-device en móviles y placas embebidas (Rockchip, Houmo, Intel, AMD, Arm), lo que implica compatibilidad con hardware de gama baja.
- Opciones de despliegue: SGLang, vLLM, llama.cpp, Ollama, `transformers` (>=5.18.0 con torchvision y torchcodec).
- Latencia y throughput: no disponibles numéricamente; la model card muestra gráficas de tiempo de inferencia frente a rendimiento sin cifras en el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B | ~1,55 B | No disponible | Supera a Qwen3.5 0.8B en puntuación global y eficiencia (según model card) | Apache 2.0 | Hugging Face, GitHub OpenBMB |
| Qwen3.5 0.8B | ~0,8 B | No disponible | Referencia de comparación citada por el autor | No disponible en la información | No disponible en la información |
| MiniCPM-V 4.6 | No disponible | No disponible | Base de MiniCPM-OCR 1.0; el 1B de 4.7 mejora capacidades base según la model card | No disponible en la información | GitHub OpenBMB |

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; como todo MLLM de ~1,5 B, es previsible una fiabilidad limitada en tareas de razonamiento complejo, pero no hay datos que lo confirmen.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con entradas largas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene verificar los términos de los componentes de terceros (ViT, tokenizador) si se redistribuye.
- El repositorio `fesfes1/MiniCPM-V-4.7-1B` es una redistribución con 0 descargas y 0 likes; para producción se recomienda contrastar con los pesos oficiales de OpenBMB.
- La model card menciona requisitos de versión (`transformers>=5.18.0`) y posibles incompatibilidades de `torchcodec` con ciertas versiones de CUDA, lo que puede afectar a la decodificación de vídeo.
- No se especifican capacidades de tool calling ni de agentes; no asumirlas en producción sin validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fesfes1/MiniCPM-V-4.7-1B
- GitHub MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- Documentación MiniCPM-V 4.7: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/minicpm_v4dot7_en.md
- Documentación de despliegue: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/deployment_en.md
- Demo en vivo: https://huggingface.co/spaces/openbmb/MiniCPM-V-4.7-Demo
- API: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/api.md
- Cookbook: https://github.com/OpenSQZ/MiniCPM-V-CookBook
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
- Suite MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- Blog SRFT: https://openbmb.cn/en/blog/self-replay-fine-tuning
