# litert-community/LFM3-VL-2B-LiteRT

## Resumen

LFM3-VL-2B-LiteRT es la conversión a LiteRT-LM del modelo vision-language LFM3-VL-2B de Liquid AI, publicada por la comunidad litert-community. El modelo original es un VLM de 1,92B parámetros diseñado para comprensión visual on-device, compuesto por un decodificador de lenguaje LFM3 de 1,73B parámetros (arquitectura híbrida con convoluciones cortas con compuerta y atención), un codificador de visión de 164M parámetros y un proyector de 25M parámetros.

La conversión a LiteRT-LM permite ejecutar el modelo en dispositivos móviles y edge mediante el runtime LiteRT de Google (sucesor de TensorFlow Lite), con archivos `.litertlm` cuantizados en int4 que ocupan 2,07 GB frente a los 4,44 GB de la versión fp16. Según la model card, en una GPU Galaxy S26 el archivo int4 decodifica 37,88 tokens/s tras un prefill de 1.024 tokens, frente a 14,96 tokens/s del fp16.

Es relevante porque demuestra la viabilidad de VLMs de ~2B parámetros en smartphones con cuantización agresiva, manteniendo capacidades de razonamiento visual con modo thinking y contexto de hasta 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: decodificador de lenguaje LFM3 (13 convoluciones cortas con compuerta, 5 atención de ventana deslizante, 6 atención global, 24 capas) + codificador de visión (14 capas: 8 convoluciones depthwise 2D con compuerta, 6 atención bidireccional) + proyector |
| Parametros totales | 1,92B (1,73B lenguaje + 164M visión + 25M proyector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (archivos int4 y f16 base); 4.096 tokens en la variante `int4_ctx4096` |
| Tipos de cuantizacion | int4 (bloques de 32, proyección de salida int8) y fp16; tabla de embeddings en int8 en ambos casos |
| Idiomas soportados | Inglés (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | `.litertlm` (LiteRT-LM); existen GGUF y MLX del modelo original en el repo de LiquidAI |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina convoluciones cortas con compuerta (gated short convolutions) y atención de ventana deslizante con atención global en el decodificador de lenguaje. El codificador de visión usa convoluciones depthwise 2D con compuerta y atención bidireccional. El modo thinking está activado por defecto: el modelo genera etiquetas think antes de responder.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La conversión a LiteRT-LM se realizó con litert-torch (release 0.10.0 para el codificador de visión, commit f61d0b7 para el decodificador) y litert-lm-builder 0.18.1, con un archivo adicional para LiteRT-LM 0.21 en GPU (composite ops). Una imagen de 512 × 512 se convierte en 256 tokens.

## Capacidades

- Comprensión de imagen y texto (pipeline image-text-to-text); el modelo original soporta también vídeo, pero los archivos LiteRT aquí publicados solo incluyen texto e imagen.
- Modo thinking activado por defecto (etiquetas think) para razonamiento previo a la respuesta.
- Generación de texto y razonamiento visual (responder preguntas sobre imágenes).
- Capacidades multilingües limitadas al inglés.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta soporte de audio.

## Casos de uso

- Asistente visual en smartphone: responder preguntas sobre fotos tomadas con la cámara del dispositivo, ejecutando el archivo int4 (2,07 GB) en la GPU del móvil con 37,88 tokens/s en Galaxy S26.
- Accesibilidad: describir imágenes o leer texto en imágenes para usuarios con discapacidad visual, con inferencia local sin conexión.
- Clasificación y moderación de imágenes en edge: analizar contenido visual en el dispositivo antes de subirlo, reduciendo latencia y preservando privacidad.
- Razonamiento visual con contexto extendido: usar `LFM3-VL-2B_int4_ctx4096.litertlm` cuando el pensamiento y la respuesta puedan superar 2.048 tokens (la model card reporta 21/30 aciertos frente a 17/30 del archivo de 2.048 tokens en una tarea de posicionamiento de objetos).
- Aplicaciones de campo sin conectividad: inspección visual en entornos industriales o agrícolas con hardware edge.
- Prototipado de VLMs en dispositivos: evaluar capacidades multimodales antes de desplegar modelos mayores, usando los paquetes AOT NPU precompilados para Tensor G6 y Qualcomm SM8850.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento reportados son de velocidad de decodificación y precisión en pruebas internas:

| Metrica | `int4.litertlm` | `int4_ctx4096.litertlm` | `f16.litertlm` |
|---|---|---|---|
| Decodificación (Galaxy S26 GPU, tras prefill de 1.024 tokens) | 37,88 tokens/s | 34,35 tokens/s | 14,96 tokens/s |
| Precisión en tarea de posicionamiento de objetos (30 peticiones, thinking on, Mac GPU) | 17/30 (7 sin respuesta por fin de contexto) | 21/30 (0 sin respuesta) | no disponible |
| Memoria disponible mínima (Pixel 8a) | >1,4 GB por encima de fp16 | no disponible | en el límite de memoria del dispositivo |

## Requisitos de hardware

- VRAM/RAM estimada: 2,07 GB para los archivos int4; 4,44 GB para el archivo fp16; más memoria para el contexto y las activaciones.
- GPU recomendadas: GPU de smartphone (Galaxy S26, Pixel 8a), GPU de Mac; el archivo `int4_gpu_composite_v0210.litertlm` requiere LiteRT-LM 0.21.0 o superior para GPU.
- Cabe en dispositivos consumer: sí, en smartphones de gama alta (Pixel 8a, Galaxy S26) y en Mac; no se especifican requisitos para GPUs de escritorio dedicadas.
- Opciones de despliegue: LiteRT-LM (runtime principal), con paquetes AOT NPU precompilados para Google Tensor G6 y Qualcomm SM8850, y paquete CPU dynamic-int8. El modelo original está disponible también en GGUF y MLX.
- Latencia y throughput: 37,88 tokens/s en Galaxy S26 GPU (int4) y 14,96 tokens/s (fp16); el archivo ctx4096 decodifica un 9 % más lento en Galaxy S26 GPU y un 11 % más lento en Mac GPU que el int4 de 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia |
|---|---|---|---|---|
| LFM3-VL-2B-LiteRT (este) | 1,92B | 2.048 / 4.096 | `.litertlm` | lfm1.0 |
| LiquidAI/LFM3-VL-2B (original) | 1,92B | no disponible | safetensors, GGUF, MLX | lfm1.0 |
| LFM3-VL-2B-GGUF | 1,92B | no disponible | GGUF | lfm1.0 |
| LFM3-VL-2B-MLX | 1,92B | no disponible | MLX | lfm1.0 |

No se dispone de datos de benchmarks comparativos con otros VLMs de ~2B en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no hay soporte documentado de otros idiomas.
- Los archivos LiteRT publicados no incluyen vídeo, aunque el modelo original sí lo soporta.
- Riesgo de alucinación visual no cuantificado en la información disponible.
- Con contexto de 2.048 tokens y thinking activado, el pensamiento puede agotar el contexto antes de responder (7 de 30 casos en la prueba reportada); usar `ctx4096` en esos escenarios.
- La cuantización int4 reduce la fidelidad al texto exacto del modelo original frente a fp16.
- Licencia lfm1.0 con restricciones de uso comercial no detalladas en la información disponible; consultar el archivo LICENSE del repositorio antes de uso en producción.
- Tamaño del repositorio: 39,4 GB (incluye múltiples variantes y paquetes AOT).
- El archivo `int4_gpu_composite_v0210.litertlm` requiere LiteRT-LM 0.21.0 o superior; verificar compatibilidad del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF del modelo original: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- MLX del modelo original: https://huggingface.co/LiquidAI/LFM3-VL-2B (referenciado en la model card)
- LiteRT-LM Overview: https://developers.google.com/edge/litert-lm/overview
- LiteRT (Google AI Edge): https://developers.google.com/edge/litert
- GitHub LiteRT: https://github.com/google-ai-edge/litert
- LiteRT.org: https://litert.org/
- Comunidad LiteRT en Hugging Face: https://huggingface.co/litert-community
