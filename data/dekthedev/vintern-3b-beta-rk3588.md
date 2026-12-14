# dekthedev/Vintern-3B-beta-RK3588

## Resumen

Vintern-3B-beta-RK3588 es una conversión del modelo vision-lenguaje Vintern-3B-beta (desarrollado originalmente por 5CD-AI) para ejecutarse sobre la NPU del SoC Rockchip RK3588, presente en placas como Orange Pi 5 o Rock 5. La conversión la firma el usuario dekthedev y utiliza las herramientas RKLLM 1.3.1 para el modelo de lenguaje y RKNN 2.3.2 para el codificador visual. El modelo base combina un codificador InternViT-300M con un decodificador Qwen2.5-3B, y está afinado específicamente para vietnamita e inglés.

El interés de esta ficha es doble: por un lado, demuestra que es viable llevar un modelo multimodal de 3B parámetros a hardware de borde con NPU de bajo consumo; por otro, documenta con métricas concretas el rendimiento real en una Orange Pi 5 de 8 GB. El repositorio incluye los pesos cuantizados (w8a8 para el LM, fp16 para el encoder), un script de inferencia y una evaluación sobre 100 fotografías con preguntas en vietnamita.

La licencia es qwen-research, no comercial, lo que limita su uso en producción comercial. El modelo está pensado para el proyecto XEye, una cámara asistiva que responde preguntas habladas de personas ciegas sobre su entorno.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: codificador InternViT-300M + proyector MLP + decodificador Qwen2.5-3B (transformer) |
| Parámetros totales | 3B (aproximado, según modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | LM en w8a8 (RKLLM); encoder visual en fp16 (RKNN) |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | qwen-research (other, no comercial) |
| Formato de pesos | `.rkllm` (LM, 3.76 GB) y `.rknn` (encoder, 0.67 GB) |

## Arquitectura y entrenamiento

El modelo base Vintern-3B-beta es un vision-lenguaje de tipo InternVL: un codificador visual InternViT-300M procesa la imagen y un proyector MLP traduce las características visuales al espacio del decodificador de lenguaje Qwen2.5-3B. En esta conversión, el encoder se exporta a ONNX a 448x448 y se compila a RKNN en fp16 para la NPU, mientras que el LM se cuantiza a w8a8 con el algoritmo `normal`, `optimization_level=1` y `num_npu_core=3` mediante rkllm-toolkit 1.3.1. La calibración se realizó con 20 muestras de imagen y texto incluidas en la demo de rknn-llm.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La conversión no reentrena el modelo, solo lo cuantiza y lo adapta al runtime de Rockchip. Una innovación destacable es el uso de decodificación greedy y un pipeline multimodal completo (encoder + prefill + decode) sobre NPU, con la normalización media/std integrada dentro del propio `.rknn`.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto: responde preguntas sobre el contenido de una imagen.
- Lectura de texto en imágenes (OCR visual), con especial énfasis en vietnamita (letreros, señales).
- Comprensión de escenas y descripción de objetos presentes en la fotografía.
- Respuesta a preguntas en vietnamita e inglés.
- Formato de prompt ChatML con soporte de system prompt, prefijo y postfijo.
- Entrada de imagen mediante etiquetas de imagen (`<img>`, `</img>`, `<IMG_CONTEXT>`) y un token `<image>` en el texto del usuario.
- Inferencia en streaming: la respuesta se emite token a token a stdout.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Asistencia a personas ciegas: el modelo responde preguntas habladas en vietnamita sobre lo que hay delante de la cámara, integrado en el proyecto XEye con STT y TTS, sobre una Orange Pi 5 de bajo consumo.
- Lectura de letreros y señales en vietnamita: identificación de texto en carteles o rótulos en escenas callejeras, aprovechando el ajuste específico del modelo base a ese idioma.
- Dispositivos de borde sin conectividad: al ejecutarse íntegramente en la NPU del RK3588, permite inferencia local sin enviar imágenes a la nube, útil en entornos con red limitada.
- Prototipado de visión artificial embebida: sirve como referencia para convertir otros modelos InternVL a RKNN/RKLLM y medir latencias reales en placas Rockchip.
- Kioscos o terminales interactivos con cámara: atención visual básica en puntos de información donde el usuario muestra un objeto o documento y formula una pregunta.
- Educación y accesibilidad de bajo coste: despliegue en hardware de menos de 100 euros para demostraciones de IA multimodal en aulas o laboratorios.
- Investigación en eficiencia de inferencia: comparación de latencia, RAM y precisión entre distintas builds cuantizadas sobre el mismo SoC.

## Benchmarks y rendimiento

Evaluación sobre 100 fotos (50 de VizWiz, tomadas por personas ciegas; 50 de OpenViVQA, escenas callejeras vietnamitas), una pregunta en vietnamita por foto, con calificación ciega por parte de evaluadores IA. Puntuación: correcto = 1, parcial = 0.5, sobre 91 fotos respondibles. Relojes fijados (NPU a 1 GHz), decodificación greedy.

| Modelo (build RK3588) | Puntuación | Correcto / parcial / fallo | Primer sonido (mediana) | Decodificación | RAM pico |
|---|---|---|---|---|---|
| Qwen3.5-4B | 65.9% | 42 / 36 / 13 | 13.14 s | 5.2 tok/s | 7.5 GB |
| Qwen3.5-2B | 62.6% | 42 / 30 / 19 | 6.20 s | 12.7 tok/s | 4.9 GB |
| Qwen3-VL-4B | 60.4% | 36 / 38 / 17 | 6.47 s | 6.3 tok/s | 7.6 GB |
| Qwen3-VL-2B | 58.8% | 36 / 35 / 20 | 3.76 s | 14.2 tok/s | 5.1 GB |
| InternVL3.5-2B | 48.4% | 29 / 30 / 32 | 5.44 s | 14.1 tok/s | 4.9 GB |
| **Vintern-3B-beta (este repo)** | 48.4% | 30 / 28 / 33 | 6.98 s | 8.2 tok/s | 6.0 GB |
| InternVL3.5-4B | 47.3% | 28 / 30 / 33 | 11.16 s | 6.5 tok/s | 7.0 GB |

Desglose de latencia del pipeline completo en Orange Pi 5 (8 GB):

| Medida | Mediana |
|---|---|
| Encoder visual (448x448 a 256 tokens) | 2.53 s |
| Prefill (~270 tokens con imagen) | 1.67 s |
| Decodificación | 8.2 tok/s |
| Pregunta hasta primera palabra hablada | 6.98 s (p90 7.92 s; 49 de 100 por encima de 7 s) |
| RAM pico del proceso completo | 6.0 GB |

En las 9 fotos ilegibles, el modelo indicó que no podía leerlas en 8 ocasiones y se inventó la respuesta en 1. El autor advierte que con 100 fotos las diferencias de menos de 8 puntos están dentro del ruido.

## Requisitos de hardware

- SoC objetivo: Rockchip RK3588 (Orange Pi 5, Rock 5 y similares), con NPU a 1 GHz recomendada mediante `fix_freq_rk3588.sh`.
- RAM: 6.0 GB de pico para el proceso completo; se recomienda una placa de 8 GB.
- Almacenamiento: 4.4 GB de repositorio (3.76 GB del LM + 0.67 GB del encoder).
- Runtime: RKLLM 1.3.1 exacto para el modelo de lenguaje y RKNN 2.3.2 para el encoder; `librknnrt.so` debe copiarse a `/usr/lib/`.
- Dependencias Python: numpy, pillow, huggingface_hub y rknn-toolkit-lite2 2.3.2 (Python 3.10+).
- No cabe en GPU de consumo convencional porque los pesos están en formato propietario RKLLM/RKNN, no en safetensors ni GGUF; no es desplegable directamente en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 8.2 tok/s de decodificación, 1.67 s de prefill, 2.53 s de encoder visual y 6.98 s de mediana hasta la primera palabra hablada en el pipeline completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación (100 fotos) | Decodificación | RAM pico | Licencia |
|---|---|---|---|---|---|---|
| Vintern-3B-beta-RK3588 | 3B | no disponible | 48.4% | 8.2 tok/s | 6.0 GB | qwen-research (no comercial) |
| Qwen3-VL-2B | 2B | no disponible | 58.8% | 14.2 tok/s | 5.1 GB | no disponible |
| InternVL3.5-2B | 2B | no disponible | 48.4% | 14.1 tok/s | 4.9 GB | no disponible |
| InternVL3.5-4B | 4B | no disponible | 47.3% | 6.5 tok/s | 7.0 GB | no disponible |

La comparativa se limita a las builds RK3588 evaluadas por el autor; no se dispone de datos de contexto ni de licencias de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: uso no comercial; revisar el archivo LICENSE antes de cualquier despliegue productivo.
- El modelo recibe una sola tesela de 448x448, mientras que el original se entrenó y evaluó con hasta 4 teselas, por lo que la lectura de texto es peor que sus puntuaciones publicadas.
- Con una sola vista de 448x448, el texto pequeño (números de teléfono, direcciones, fechas de caducidad) se lee mal con frecuencia.
- Riesgo de alucinación: en 1 de 9 fotos ilegibles el modelo inventó una respuesta en lugar de indicar que no podía leerla.
- Idiomas limitados a vietnamita e inglés; no se documenta soporte de castellano.
- Las mediciones se hicieron con preguntas en vietnamita sobre un conjunto de prueba propio; no hay garantías de generalización a otros idiomas o dominios.
- Los pesos en formato RKLLM/RKNN atan el modelo al ecosistema Rockchip; no son portables a otras plataformas sin reconversión.
- El modelo base puede arrastrar sesgos de sus datos de entrenamiento, no documentados en la información disponible.
- Diferencias de puntuación inferiores a 8 puntos entre builds están dentro del ruido estadístico con 100 fotos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dekthedev/Vintern-3B-beta-RK3588
- Modelo base: https://huggingface.co/5CD-AI/Vintern-3B-beta
- Proyecto XEye: https://github.com/hoanghero125/XEye
- Script de conversión: https://github.com/hoanghero125/XEye/blob/re-act/scripts/convert_vintern.sh
- Informe de evaluación: https://github.com/hoanghero125/XEye/blob/re-act/docs/re-act/eval/README.md
- Runtime RKLLM 1.3.1: https://github.com/airockchip/rknn-llm/raw/release-v1.3.1/rkllm-runtime/Linux/librkllm_api/aarch64/librkllmrt.so
- Runtime RKNN 2.3.2: https://github.com/airockchip/rknn-toolkit2/raw/v2.3.2/rknpu2/runtime/Linux/librknn_api/aarch64/librknnrt.so
- Script de fijado de frecuencias: https://github.com/airockchip/rknn-llm/blob/release-v1.3.1/scripts/fix_freq_rk3588.sh
- Paquetes rknn-toolkit-lite2: https://github.com/airockchip/rknn-toolkit2/tree/v2.3.2/rknn-toolkit-lite2/packages
