# lightbyte/z-image-turbo-litert-int4

## Resumen

Z-Image Turbo LiteRT INT4 es una conversión no oficial del modelo de generación de imágenes Z-Image Turbo, desarrollado originalmente por Alibaba Tongyi Lab, empaquetada por el usuario lightbyte para su ejecución en dispositivos móviles mediante LiteRT (el runtime de TensorFlow Lite de Google). El paquete reduce los pesos del modelo a 4 bits con cuantización GPTQ y los convierte al formato LiteRT, incluyendo el codificador de texto Qwen3 de 4.000 millones de parámetros y el decodificador TAEF1. El objetivo es claro: llevar un modelo de difusión de alta calidad a teléfonos y dispositivos con recursos limitados, donde un modelo en precisión completa no cabría ni en memoria ni en cómputo.

La relevancia de esta ficha es doble. Por un lado, ilustra el patrón creciente de destilación de modelos de imagen de gran escala hacia formatos móviles mediante cuantización agresiva (4 bits) y runtimes específicos. Por otro, conviene subrayar que se trata de una modificación no oficial: el autor no es el desarrollador original, no hay métricas de calidad publicadas para esta conversión concreta y el rendimiento real puede degradarse respecto al modelo base. Cualquier evaluación en producción debe hacerse contra el original.

La información disponible es escasa: la model card se limita a una descripción de tres líneas. No hay datos sobre arquitectura interna del difusor, número de parámetros del UNet/DiT, contexto del codificador de texto, composición del dataset de entrenamiento ni benchmarks. Esta ficha refleja fielmente lo que se sabe y marca como "no disponible" todo lo que no consta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión text-to-image (base Z-Image Turbo de Tongyi-MAI) + codificador de texto Qwen3 4B + decodificador TAEF1; convertido a LiteRT |
| Parámetros totales | no disponible (el codificador de texto Qwen3 tiene 4.000 millones; el difusor no se especifica) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del codificador Qwen3; no se documenta el límite efectivo de prompt) |
| Tipos de cuantización | INT4 con GPTQ (pesos a 4 bits) |
| Idiomas soportados | no disponible (el prompt se procesa vía Qwen3, multilingüe, pero no se documenta) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Z-Image Turbo es un generador de imágenes por difusión de Alibaba Tongyi Lab, pensado para inferencia rápida (de ahí el sufijo "Turbo", que en la práctica suele implicar destilación por destilación de pasos o destilación adversaria, aunque la model card no lo detalla). El paquete de lightbyte combina tres componentes: el difusor principal, un codificador de texto Qwen3 de 4.000 millones de parámetros y el decodificador/encoder TAEF1 (licencia MIT). Todo el conjunto se cuantiza a 4 bits con GPTQ y se convierte a LiteRT para ejecución en móvil.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del difusor original. La model card tampoco documenta el número de pasos de muestreo, el scheduler ni la resolución nativa del modelo base (el título menciona "320 px", presumiblemente la resolución de trabajo de esta conversión). La conversión a LiteRT implica delegación de operadores a GPU/NPU móvil, lo que condiciona el rendimiento según el chip.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con prompts en lenguaje natural.
- Resolución de trabajo de 320 px según el título de la model card (resolución superior no documentada).
- Codificador de texto Qwen3 4B, lo que en teoría permite prompts relativamente complejos y multilingües, aunque no se documenta el comportamiento real.
- Ejecución en dispositivos móviles mediante LiteRT (delegación a GPU/NPU según hardware).
- No se documenta soporte de image-to-image, inpainting, controlnet, tool calling ni agentes.
- No se documenta modo "thinking" ni capacidades multimodales de entrada.

## Casos de uso

- Generación de imágenes offline en aplicaciones móviles: el paquete LiteRT está pensado para integrarse en apps Android/iOS que generen ilustraciones o avatares sin conexión, aprovechando la cuantización INT4 para caber en memoria de teléfono.
- Prototipado rápido en dispositivos de borde: desarrolladores que quieran validar flujos de generación de imágenes en hardware limitado (Raspberry Pi, tablets) antes de migrar a un servidor.
- Filtros y stickers personalizados en apps de mensajería: generación de stickers a 320 px a partir de texto, adecuada para el tamaño típico de estos recursos.
- Demos educativas de difusión cuantizada: útil para enseñar cómo funciona la cuantización GPTQ y la conversión a LiteRT en un caso real de modelo de imagen.
- Generación de fondos o texturas de baja resolución para interfaces: 320 px es suficiente para thumbnails y fondos de tarjetas en apps móviles.
- Investigación sobre degradación por cuantización: comparar la salida de esta conversión INT4 con el Z-Image Turbo original para medir la pérdida de calidad a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye FID, CLIP score, métricas de alineación prompt-imagen ni comparaciones con el modelo base. Tampoco se documentan latencia ni throughput en dispositivos concretos.

## Requisitos de hardware

- VRAM/RAM estimada: el repo pesa 5,4 GB; en ejecución en móvil, la memoria necesaria depende del runtime LiteRT y de la delegación, pero un presupuesto de 4-6 GB de RAM es razonable para un modelo de este tamaño en INT4 (estimación, no dato del autor).
- GPU recomendadas: no aplica en el sentido de GPU de servidor; el target son GPUs/NPUs móviles (Adreno, Mali, Apple Neural Engine) vía delegados LiteRT.
- Cabe en GPU de consumo: sí, en teoría cualquier GPU con 6 GB o más podría ejecutar una conversión equivalente, pero este paquete concreto está orientado a LiteRT, no a CUDA.
- Opciones de despliegue: LiteRT / TensorFlow Lite (runtime nativo). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son runtimes para LLM, no para este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resolución | Licencia | Formato |
|---|---|---|---|---|---|
| Z-Image Turbo LiteRT INT4 (este) | no disponible (Qwen3 4B como encoder) | no disponible | 320 px | Apache 2.0 | LiteRT/TFLite |
| Tongyi-MAI/Z-Image-Turbo (base) | no disponible | no disponible | no disponible | Apache 2.0 (según tag) | safetensors (presumible) |
| Stable Diffusion 1.5 (referencia) | ~0,86B (UNet) + encoder | 77 tokens | 512 px | CreativeML OpenRAIL-M | safetensors, GGUF, etc. |
| SDXL Turbo (referencia) | ~2,6B (UNet) + encoder | 77 tokens | 1024 px | OpenRAIL++-M | safetensors |

La comparación es aproximada: no hay datos públicos del difusor de Z-Image Turbo en la información disponible, y las alternativas se incluyen solo como referencia de categoría. La ventaja de este paquete es el formato móvil y la cuantización INT4; la desventaja, la falta de métricas y la resolución reducida.

## Limitaciones y advertencias

- Conversión no oficial: el autor (lightbyte) no es el desarrollador original; no hay garantía de fidelidad respecto a Z-Image Turbo.
- Sin benchmarks: no se puede afirmar que la calidad se mantenga tras la cuantización GPTQ a 4 bits ni la conversión a LiteRT.
- Resolución limitada a 320 px según el título; no apta para imágenes de alta calidad.
- Idiomas no documentados: aunque el encoder Qwen3 es multilingüe, no se especifica qué idiomas funcionan bien en la práctica.
- Riesgo de alucinación visual y sesgos: inherente a los modelos de difusión; no se documentan sesgos específicos ni filtros de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar el NOTICE.txt y la licencia del modelo base y del decoder TAEF1 (MIT) antes de redistribuir.
- Dependencia de LiteRT: no es portable a otros runtimes sin reconversión; el ecosistema de herramientas es más limitado que el de safetensors/GGUF.
- Sin soporte documentado de image-to-image, controlnet ni edición.

## Enlaces

- Hugging Face: https://huggingface.co/lightbyte/z-image-turbo-litert-int4
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- LiteRT (documentación de Google): https://ai.google.dev/edge/litert
- Repositorio LiteRT en GitHub: https://github.com/google-ai-edge/LiteRT
