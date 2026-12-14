# dekthedev/Qwen3-VL-2B-Instruct-RK3588

## Resumen

Qwen3-VL-2B-Instruct-RK3588 es una conversión cuantizada del modelo vision-language Qwen/Qwen3-VL-2B-Instruct de Alibaba Qwen, preparada por el desarrollador dekthedev para ejecutarse sobre la NPU del SoC Rockchip RK3588 (placas como Orange Pi 5 o Rock 5). El paquete incluye dos artefactos: el modelo de lenguaje en formato `.rkllm` (cuantización w8a8, 2,38 GB) y el codificador de visión en formato `.rknn` (fp16, entrada 448x448, 0,85 GB), junto con un script de inferencia de un solo archivo.

El objetivo es habilitar inferencia multimodal (imagen + texto) completamente local en hardware edge de bajo consumo, sin GPU dedicada. Según las mediciones del autor sobre 100 fotos con preguntas habladas en vietnamita, el modelo alcanza una mediana de 3,76 s desde el fin de la pregunta hasta la primera palabra hablada, con 13,8 tokens/s de decodificación y un pico de 5,1 GB de RAM, lo que lo sitúa como una de las opciones más rápidas y equilibradas para RK3588 en la comparativa publicada.

El modelo base tiene 2B parámetros, soporta los idiomas vietnamita e inglés y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque demuestra que modelos VLM de 2B pueden ejecutarse con latencia interactiva en NPUs de placas SBC, abriendo casos de uso de asistencia visual offline en dispositivos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL: torre de visión + merger con 3 capas DeepStack + modelo de lenguaje) |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w8a8 para el modelo de lenguaje (.rkllm); fp16 para el codificador de visión (.rknn) |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKLLM (.rkllm) y RKNN (.rknn); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión del Qwen3-VL-2B-Instruct oficial, no un entrenamiento propio. La arquitectura combina un codificador de visión (torre de visión de Qwen3-VL más merger, con 3 capas de características DeepStack que producen 4 salidas de 196x2048 por imagen, intercaladas por token de imagen) y un modelo de lenguaje transformer de 2B parámetros. El codificador de visión se compila a RKNN con RKNN-Toolkit2 2.5.0 (runtime RKNN 2.3.2 o superior) y el modelo de lenguaje se convierte a RKLLM con cuantización w8a8 para el runtime RKLLM 1.3.1.

El preprocesado de imagen consiste en rellenar a cuadrado con gris (127,127,127), redimensionar a 448x448 con interpolación bilineal y alimentar RGB uint8 en formato NHWC; la normalización media/desviación estándar va dentro del `.rknn`. El formato de prompt es ChatML, con etiquetas de visión `<|vision_start|>`, `<|vision_end|>` e `<|image_pad|>` para insertar la imagen. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y respuesta a preguntas sobre imágenes (image-text-to-text).
- Descripción y comprensión visual: el modelo responde preguntas sobre el contenido de una fotografía.
- Razonamiento multimodal de un solo turno con streaming de la respuesta.
- Capacidades multilingües limitadas a vietnamita e inglés.
- Integración con pipeline de voz en el ejemplo del autor (speech-to-text + TTS Piper), aunque el modelo en sí no procesa audio.
- No se documenta soporte de tool calling, function calling ni modo agente multi-paso en la información disponible.

## Casos de uso

- Asistencia visual offline en placas SBC: el modelo permite responder preguntas sobre una foto en tiempo real en una Orange Pi 5 o Rock 5, con latencia mediana de 3,76 s hasta la primera palabra, adecuado para dispositivos sin conexión a internet.
- Accesibilidad para personas con discapacidad visual: combinado con speech-to-text y TTS, el modelo describe el entorno a partir de una foto y responde preguntas habladas en vietnamita o inglés, con pico de 5,1 GB de RAM que cabe en una placa de 8 GB.
- Inspección visual en campo: en entornos industriales o agrícolas con conectividad limitada, el modelo puede responder preguntas sobre fotos capturadas por una cámara embebida para verificar estado de equipos o cultivos.
- Kioscos interactivos en vietnamita: atención en puntos de información con reconocimiento de imagen y preguntas en vietnamita, aprovechando el soporte nativo de ese idioma.
- Prototipado de VLM en edge: como referencia para desarrolladores que quieran medir latencia y calidad de un VLM de 2B en NPU RK3588 antes de desplegar en producción.
- Educación y demos: el script `inference.py` de un solo archivo facilita demostraciones de visión por computador en placas Rockchip en aulas o talleres.
- Evaluación comparativa de hardware: el benchmark ViVQA-RK3588-Bench permite comparar builds y cuantizaciones sobre el mismo conjunto de 100 fotos.

## Benchmarks y rendimiento

Resultados del autor sobre ViVQA-RK3588-Bench (100 fotos, preguntas habladas en vietnamita, Orange Pi 5 con RK3588 8 GB, relojes fijados a NPU 1 GHz y DDR 2112 MHz, decodificación greedy):

| Modelo | Build | Puntuación | Correctas / parciales / erróneas | Primer sonido (mediana) | Decodificación | RAM pico |
|---|---|---|---|---|---|---|
| Qwen3.5-2B | dekthedev | 64,8% | 41 / 36 / 14 | 5,67 s | 13,4 tok/s | 5,0 GB |
| Qwen3.5-4B | dekthedev | 63,7% | 42 / 32 / 17 | 11,07 s | 5,3 tok/s | 7,5 GB |
| Qwen3-VL-2B-Instruct (este repo) | dekthedev | 60,4% | 38 / 34 / 19 | 3,76 s | 13,8 tok/s | 5,1 GB |
| Qwen3-VL-4B-Instruct | HanzoHuang | 60,4% | 36 / 38 / 17 | 6,47 s | 6,3 tok/s | 7,6 GB |
| Qwen3-VL-2B-Instruct | HanzoHuang | 58,8% | 36 / 35 / 20 | 3,76 s | 14,2 tok/s | 5,1 GB |
| Vintern-3B-beta | dekthedev | 48,9% | 29 / 31 / 31 | 6,13 s | 8,7 tok/s | 6,1 GB |
| InternVL3.5-2B | Qengineering | 48,4% | 29 / 30 / 32 | 5,44 s | 14,1 tok/s | 4,9 GB |
| InternVL3.5-4B | Qengineering | 47,3% | 28 / 30 / 33 | 11,16 s | 6,5 tok/s | 7,0 GB |

Desglose de latencias del pipeline completo (100 fotos):

| Medida | Mediana |
|---|---|
| Codificador de visión (448x448 a 196 tokens) | 1,63 s |
| Prefill (~210 tokens con imagen) | 0,85 s |
| Decodificación | 13,8 tokens/s |
| Fin de pregunta a primera palabra hablada | 3,76 s (p90 4,55 s; 0 de 100 por encima de 7 s) |
| RAM pico del proceso completo | 5,1 GB |

Con el codificador de visión arrancado al capturar la foto y cuatro núcleos Cortex-A76 dedicados a RKLLM, el primer sonido baja a 2,16 s de mediana (p90 2,90 s) con respuestas idénticas en 100 de 100 preguntas. El autor advierte que con 100 fotos las diferencias inferiores a unos 8 puntos están dentro del ruido.

## Requisitos de hardware

- NPU Rockchip RK3588 (Orange Pi 5, Rock 5 y placas similares), con RKLLM runtime 1.3.1 y RKNN runtime 2.3.2 o superior.
- RAM: pico de 5,1 GB en el proceso completo, por lo que se recomienda una placa de 8 GB.
- Almacenamiento: 3,2 GB para el repositorio (2,38 GB del `.rkllm` + 0,85 GB del `.rknn`).
- No cabe en GPU consumer; está diseñado exclusivamente para la NPU del RK3588.
- Despliegue mediante `rknn-toolkit-lite2==2.3.2`, `librkllmrt.so` (RKLLM 1.3.1) y `librknnrt.so` (RKNN 2.3.2). No se soportan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 13,8 tokens/s de decodificación, 3,76 s hasta el primer sonido (2,16 s con solapamiento de codificación de imagen y relojes fijados).
- Fijar relojes con `fix_freq_rk3588.sh` (NPU 1 GHz, DDR 2112 MHz); sin fijar se pierde aproximadamente un 30% de velocidad de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Puntuación ViVQA | Primer sonido | Decodificación | RAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct (este repo) | 2B | 60,4% | 3,76 s | 13,8 tok/s | 5,1 GB | Apache 2.0 | Hugging Face (rkllm/rknn) |
| Qwen3-VL-2B-Instruct (HanzoHuang) | 2B | 58,8% | 3,76 s | 14,2 tok/s | 5,1 GB | no disponible | Hugging Face |
| Qwen3-VL-4B-Instruct (HanzoHuang) | 4B | 60,4% | 6,47 s | 6,3 tok/s | 7,6 GB | no disponible | Hugging Face |
| Qwen3.5-2B (dekthedev) | 2B | 64,8% | 5,67 s | 13,4 tok/s | 5,0 GB | no disponible | Hugging Face |
| InternVL3.5-2B (Qengineering) | 2B | 48,4% | 5,44 s | 14,1 tok/s | 4,9 GB | no disponible | Hugging Face |

Frente a las alternativas, este build ofrece la menor latencia hasta el primer sonido (3,76 s) junto con la mayor tasa de decodificación entre los modelos de 2B, a costa de una puntuación ligeramente inferior a Qwen3.5-2B (60,4% frente a 64,8%, diferencia dentro del ruido según el autor).

## Limitaciones y advertencias

- El modelo base solo declara soporte de vietnamita e inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: en 9 fotos no legibles, el modelo admitió no poder leerlas en 7 casos y se inventó la respuesta en 2.
- Requiere versiones exactas de runtime (RKLLM 1.3.1 y RKNN 2.3.2 o superior); otras versiones pueden no cargar el modelo.
- Dependencia de hardware específico: no funciona en GPU ni CPU convencionales, solo en NPU RK3588.
- El benchmark se realizó con preguntas habladas en vietnamita y 100 fotos; los resultados pueden no generalizar a otros dominios o idiomas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-VL-2B-Instruct y de los runtimes de Rockchip.
- No se documenta longitud de contexto máxima ni soporte de tool calling o agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dekthedev/Qwen3-VL-2B-Instruct-RK3588
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de benchmark: https://huggingface.co/datasets/dekthedev/ViVQA-RK3588-Bench
- Perfil del autor: https://huggingface.co/dekthedev
- GitHub del autor: https://github.com/hoanghero125
- Demo multimodal rknn-llm: https://github.com/airockchip/rknn-llm/tree/release-v1.3.1/examples/multimodal_model_demo
- Script de fijado de relojes: https://github.com/airockchip/rknn-llm/blob/release-v1.3.1/scripts/fix_freq_rk3588.sh
- Runtime RKLLM: https://github.com/airockchip/rknn-llm/raw/release-v1.3.1/rkllm-runtime/Linux/librkllm_api/aarch64/librkllmrt.so
- Runtime RKNN: https://github.com/airockchip/rknn-toolkit2/raw/v2.3.2/rknpu2/runtime/Linux/librknn_api/aarch64/librknnrt.so
- Paquetes rknn-toolkit-lite2: https://github.com/airockchip/rknn-toolkit2/tree/v2.3.2/rknn-toolkit-lite2/packages
