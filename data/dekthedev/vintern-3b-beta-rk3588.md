# dekthedev/Vintern-3B-beta-RK3588

## Resumen

Vintern-3B-beta-RK3588 es una conversión cuantizada del modelo vision-language 5CD-AI/Vintern-3B-beta (InternViT-300M + Qwen2.5-3B, ajustado para vietnamita) para ejecutarse sobre la NPU del SoC Rockchip RK3588, presente en placas como Orange Pi 5 o Rock 5. El autor, dekthedev, distribuye dos artefactos: el modelo de lenguaje en formato RKLLM (w8a8, 3,76 GB) y el codificador de visión en RKNN (fp16, 0,67 GB, entrada 448 x 448).

El interés de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo multimodal de 3B parámetros íntegramente en NPU de un SoC de bajo consumo, con un pipeline completo de voz a voz (STT + visión + LLM + TTS) sobre una Orange Pi 5 de 8 GB. El autor publica además un benchmark propio (ViVQA-RK3588-Bench) con 100 fotos y preguntas habladas en vietnamita, con mediciones de latencia y memoria sobre la placa real.

La licencia es `qwen-research` (no comercial), lo que restringe su uso en productos. El modelo está orientado a lectura de carteles y texto en vietnamita, y su rendimiento en el benchmark propio (48,9 %) queda por debajo de otras alternativas RK3588 como Qwen3-VL-2B-Instruct (60,4 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: InternViT-300M (codificador de visión) + proyector MLP + Qwen2.5-3B (modelo de lenguaje) |
| Parametros totales | ~3B (3B del LLM + ~300M del codificador de visión) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LLM: w8a8 (cuantización normal); visión: fp16 |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | qwen-research (no comercial) |
| Formato de pesos | RKLLM (.rkllm) para el LLM; RKNN (.rknn) para el codificador de visión |
| Tamano del repo | 5,1 GB |
| Entrada de imagen | 448 x 448, padding cuadrado en gris (127,127,127), resize bilineal, RGB uint8 NHWC |
| Salida del codificador | 256 x 2048 por tile de 448 x 448 |
| Runtime requerido | RKLLM runtime 1.3.1; RKNN runtime 2.3.2 o superior |
| Hardware objetivo | Rockchip RK3588 (Orange Pi 5, Rock 5, etc.) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de visión InternViT-300M con un proyector MLP y un modelo de lenguaje Qwen2.5-3B, siguiendo el esquema InternVL. El modelo base (5CD-AI/Vintern-3B-beta) está ajustado para vietnamita, con especial énfasis en lectura de texto en carteles y señales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La conversión a RK3588 se realizó en un host x86_64 Linux siguiendo el demo multimodal de rknn-llm `release-v1.3.1`: el codificador de visión y el proyector se exportaron a ONNX a 448 x 448 y se compilaron a RKNN con RKNN-Toolkit2 2.5.0 (fp16, target rk3588); la calibración usó 20 muestras de imagen y texto incluidas en el demo. El LLM se convirtió a RKLLM con rkllm-toolkit 1.3.1 en w8a8 con `quantized_algorithm=normal`. El compilador 2.5.0 produce un codificador entre 0,4 y 0,55 s más rápido que el 2.3.2 con la misma calidad de respuesta.

El formato de prompt es ChatML, configurado con `rkllm_set_chat_template`. La imagen se inserta con la etiqueta `<image>` en el texto del usuario y se pasa como entrada multimodal con las etiquetas de imagen correspondientes.

## Capacidades

- Generación de texto e image-text-to-text: responde preguntas sobre imágenes.
- Lectura de texto en imágenes (OCR), con especial rendimiento en vietnamita según el autor.
- Comprensión visual general: descripción de escenas, objetos y carteles.
- Soporte multilingüe limitado a vietnamita e inglés.
- Integración en pipelines de voz: el autor demuestra un flujo completo STT + visión + LLM + TTS con Piper.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio nativas del modelo.

## Casos de uso

- Asistencia a personas con discapacidad visual en vietnamita: el modelo lee carteles y señales en la imagen y responde a preguntas habladas; el pipeline completo (STT + modelo + TTS) tiene una mediana de 6,13 s hasta la primera palabra hablada, adecuado para uso asistencial en tiempo casi real.
- Lectura de menús y carteles en comercios: integrado en una placa Orange Pi 5 con cámara, el modelo transcribe y traduce texto visible en vietnamita, aprovechando el ajuste específico del modelo base para este idioma.
- Kiosco interactivo en el borde: despliegue en una placa RK3588 sin conexión a internet, con inferencia 100 % local en NPU y un consumo de memoria pico de 6,1 GB, apto para espacios públicos con requisitos de privacidad.
- Prototipado de aplicaciones de visión en embebidos: el repo incluye `inference.py` como ejemplo de un solo archivo que recibe foto y pregunta y emite la respuesta en streaming, útil para validar ideas antes de invertir en hardware mayor.
- Investigación en cuantización y despliegue en NPU: el autor publica el procedimiento de conversión y el benchmark ViVQA-RK3588-Bench, lo que permite reproducir y comparar configuraciones de cuantización w8a8 y fp16 sobre RK3588.
- Automatización de inventario o verificación visual en almacén: con una cámara fija y preguntas predefinidas, el modelo puede describir el contenido de una imagen en una placa de bajo coste, aunque la tasa de acierto del 48,9 % limita su uso a tareas de baja criticidad.

## Benchmarks y rendimiento

El autor publica resultados en ViVQA-RK3588-Bench (100 fotos con preguntas habladas en vietnamita, respuestas evaluadas a ciegas por AI graders con rúbrica). Puntuación: correcto = 1, parcial = 0,5. Sobre 91 fotos respondibles, el modelo obtiene 48,9 % (29 correctas, 31 parciales, 31 incorrectas). En las 9 fotos ilegibles, indicó correctamente que no podía leerlas en 8 ocasiones y alucinó en 1.

| Modelo | Build | Puntuación | C/P/W | Primera palabra (mediana) | Decode | RAM pico |
|---|---|---|---|---|---|---|
| Qwen3.5-2B | dekthedev | 64,8 % | 41 / 36 / 14 | 5,67 s | 13,4 tok/s | 5,0 GB |
| Qwen3.5-4B | dekthedev | 63,7 % | 42 / 32 / 17 | 11,07 s | 5,3 tok/s | 7,5 GB |
| Qwen3-VL-2B-Instruct | dekthedev | 60,4 % | 38 / 34 / 19 | 3,76 s | 13,8 tok/s | 5,1 GB |
| Qwen3-VL-4B-Instruct | HanzoHuang | 60,4 % | 36 / 38 / 17 | 6,47 s | 6,3 tok/s | 7,6 GB |
| Qwen3-VL-2B-Instruct | HanzoHuang | 58,8 % | 36 / 35 / 20 | 3,76 s | 14,2 tok/s | 5,1 GB |
| **Vintern-3B-beta** (este repo) | dekthedev | **48,9 %** | 29 / 31 / 31 | 6,13 s | 8,7 tok/s | 6,1 GB |
| InternVL3.5-2B | Qengineering | 48,4 % | 29 / 30 / 32 | 5,44 s | 14,1 tok/s | 4,9 GB |
| InternVL3.5-4B | Qengineering | 47,3 % | 28 / 30 / 33 | 11,16 s | 6,5 tok/s | 7,0 GB |

El autor advierte que con 100 fotos, diferencias inferiores a ~8 puntos están dentro del ruido. Mediciones de la cadena completa en Orange Pi 5 (RK3588, 8 GB), con relojes bloqueados (NPU 1 GHz, DDR 2112 MHz) y decodificación greedy:

| Medida | Mediana |
|---|---|
| Codificador de visión (448 x 448 a 256 tokens) | 1,97 s |
| Prefill (~270 tokens, incluida la imagen) | 1,60 s |
| Decode | 8,7 tokens/s |
| Pregunta a primera palabra hablada | 6,13 s (p90 7,08 s; 14 de 100 por encima de 7 s) |
| RAM pico del proceso completo | 6,1 GB |

Con relojes sin bloquear, la velocidad de decodificación cae aproximadamente un 30 %.

## Requisitos de hardware

- VRAM/RAM: 6,1 GB de RAM pico en el proceso completo (LLM + visión + TTS) sobre Orange Pi 5 de 8 GB. El repo pesa 5,1 GB en disco (3,76 GB el `.rkllm` + 0,67 GB el `.rknn`).
- GPU recomendadas: no aplica; el modelo está compilado para la NPU del Rockchip RK3588.
- Cabe en consumer GPU: no es su objetivo; está diseñado exclusivamente para NPU RK3588.
- Placas compatibles: Orange Pi 5, Rock 5 y placas similares con RK3588 y al menos 8 GB de RAM.
- Opciones de despliegue: RKLLM runtime 1.3.1 (obligatorio para el `.rkllm`) y RKNN runtime 2.3.2 o superior (para el `.rknn`, que debe estar en `/usr/lib/librknnrt.so`). El repo incluye `inference.py` como ejemplo de inferencia con streaming.
- Latencia y throughput: 8,7 tokens/s en decodificación, 1,97 s de codificador de visión, 1,60 s de prefill, 6,13 s de mediana hasta la primera palabra hablada (con relojes bloqueados). Se recomienda aplicar `fix_freq_rk3588.sh` para bloquear frecuencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación ViVQA-RK3588 | Licencia | Disponibilidad RK3588 |
|---|---|---|---|---|---|
| Vintern-3B-beta-RK3588 (este repo) | ~3B | no disponible | 48,9 % | qwen-research (no comercial) | Sí, por dekthedev |
| Qwen3-VL-2B-Instruct | 2B | no disponible | 58,8-60,4 % | no disponible en esta ficha | Sí, builds de dekthedev y HanzoHuang |
| Qwen3.5-2B | 2B | no disponible | 64,8 % | no disponible en esta ficha | Sí, build de dekthedev |
| InternVL3.5-2B | 2B | no disponible | 48,4 % | no disponible en esta ficha | Sí, build de Qengineering |
| Qwen3-VL-4B-Instruct | 4B | no disponible | 60,4 % | no disponible en esta ficha | Sí, build de HanzoHuang |

En el benchmark del autor, las alternativas Qwen3.5-2B y Qwen3-VL-2B-Instruct superan a este modelo en puntuación (64,8 % y 60,4 % frente a 48,9 %) y en velocidad de decodificación (13,4-14,2 tok/s frente a 8,7 tok/s), con menor consumo de RAM (5,0-5,1 GB frente a 6,1 GB). La ventaja específica de Vintern-3B-beta es su ajuste para vietnamita y la lectura de carteles, aunque el benchmark publicado no refleja una ventaja clara en ese aspecto.

## Limitaciones y advertencias

- Licencia `qwen-research` (no comercial): no se permite uso comercial sin autorización; es un caveat crítico para producción.
- Rendimiento por debajo de alternativas: 48,9 % en el benchmark propio frente a 60-65 % de modelos Qwen de 2B; el autor indica que diferencias menores de ~8 puntos son ruido, pero la brecha con Qwen3.5-2B es de ~16 puntos.
- Riesgo de alucinación: en 9 fotos ilegibles, alucinó en 1 ocasión; en el resto del benchmark, 31 de 91 respuestas fueron incorrectas.
- Idiomas limitados a vietnamita e inglés; no se documenta soporte de español.
- Longitud de contexto no documentada en la información disponible.
- Dependencia estricta de versiones: RKLLM runtime 1.3.1 exacto para el LLM y RKNN runtime 2.3.2 o superior para la visión; mezclar versiones puede romper la inferencia.
- La librería `librknnrt.so` debe residir en `/usr/lib/librknnrt.so` porque RKNNLite la carga desde esa ruta fija.
- Los relojes sin bloquear penalizan ~30 % la velocidad de decodificación; es necesario aplicar `fix_freq_rk3588.sh` tras cada reinicio.
- Sin soporte documentado de tool calling, agentes o razonamiento multi-paso.
- El repo tiene 5 descargas y 0 likes en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dekthedev/Vintern-3B-beta-RK3588
- Modelo base: https://huggingface.co/5CD-AI/Vintern-3B-beta
- Perfil del autor en Hugging Face: https://huggingface.co/dekthedev
- GitHub del autor: https://github.com/hoanghero125
- Dataset de benchmark: https://huggingface.co/datasets/dekthedev/ViVQA-RK3588-Bench
- Demo multimodal de rknn-llm (release-v1.3.1): https://github.com/airockchip/rknn-llm/tree/release-v1.3.1/examples/multimodal_model_demo
- Script de bloqueo de frecuencias: https://github.com/airockchip/rknn-llm/blob/release-v1.3.1/scripts/fix_freq_rk3588.sh
- Runtime RKLLM 1.3.1: https://github.com/airockchip/rknn-llm/raw/release-v1.3.1/rkllm-runtime/Linux/librkllm_api/aarch64/librkllmrt.so
- Runtime RKNN 2.3.2: https://github.com/airockchip/rknn-toolkit2/raw/v2.3.2/rknpu2/runtime/Linux/librknn_api/aarch64/librknnrt.so
- Paquetes rknn-toolkit-lite2: https://github.com/airockchip/rknn-toolkit2/tree/v2.3.2/rknn-toolkit-lite2/packages
