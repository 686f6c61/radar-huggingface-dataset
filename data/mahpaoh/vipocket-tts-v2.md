# mahpaoh/ViPocket-TTS-v2

## Resumen

ViPocket-TTS-v2 es un modelo de síntesis de voz (text-to-speech) ligero, bilingüe vietnamita-inglés y multi-hablante, desarrollado por el usuario mahpaoh y publicado en Hugging Face bajo licencia Apache-2.0. Está pensado para la generación de audiolibros en dispositivos, con inferencia rápida en CPU mediante ONNX Runtime. El modelo combina una arquitectura Matcha-TTS condicionada por hablante con un vocoder Vocos-512 congelado que produce audio mono a 24 kHz.

El modelo ocupa apenas 0,1 GB en el repositorio y ofrece dos variantes ONNX (FP16 de 44,70 MB y FP32 de 88,97 MB), lo que lo hace apto para despliegue en móvil y sistemas embebidos. En un dispositivo objetivo de referencia (SM-T505, 4 hilos de CPU) alcanza un RTF de 0,1266, un TTFA de 228 ms y un pico de RAM de 121,9 MB.

Su relevancia actual radica en que cubre un nicho poco atendido: TTS vietnamita de calidad con soporte bilingüe inglés, exportado a ONNX con cero operaciones prohibidas o complejas, lo que simplifica la integración en runtimes ligeros sin dependencias de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Matcha-TTS condicionada por hablante (U-Net 1D OT-CFM de 4 pasos + inyección de hablante en capa intermedia + prior FiLM) + vocoder Vocos-512 congelado (Conv1dISTFT) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por fonemas; vocabulario de 84 tokens, add_blank = true) |
| Tipos de cuantización | FP16 (pesos) y FP32 de referencia; exportación ONNX opset 17 |
| Idiomas soportados | vietnamita (vi) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo sigue un esquema en dos etapas. La primera es un Matcha-TTS condicionado por hablante que genera representaciones acústicas mediante un U-Net 1D con flow matching de transporte óptimo (OT-CFM) en 4 pasos, con inyección del identificador de hablante en una capa intermedia y un prior FiLM. La segunda etapa es un vocoder Vocos-512 congelado que convierte las representaciones en audio mono a 24 kHz mediante Conv1dISTFT, sin operaciones ONNX prohibidas ni complejas.

El checkpoint de origen es `ckpt_swa_30_40_50k.pt`, resultado de promediar con SWA (Stochastic Weight Averaging) los pasos 30k, 40k y 50k de un entrenamiento DDP en frío de 0 a 70k pasos. El frontend utiliza `vipocket-frontend-v2.1.3` con `vipocket-phonemizer v0.4.0` y un vocabulario congelado de 84 tokens (`add_blank = true`). Los corpus de entrenamiento son sintéticos y se generaron con VieNeu-TTS-v3-Turbo (VI/BI), Kokoro-82M (EN), qwen-tts-ngoc-huyen-voice (femenino BI) y Seed-VC offline (GPL-3.0, no redistribuido). No se dispone de datos sobre número total de tokens de entrenamiento ni sobre uso de RLHF o DPO.

## Capacidades

- Síntesis de voz multi-hablante con dos voces: `sid=0` (Ngọc Huyền, femenina, narradora principal de audiolibros, 13,01 h de entrenamiento) y `sid=1` (Thiền Tâm Đức, masculina, 5,98 h de entrenamiento).
- Soporte bilingüe vietnamita e inglés en el mismo modelo.
- Control de velocidad mediante `length_scale` (valor por defecto 1,00 para la voz femenina y 0,85 para la masculina, equivalente a unas 1,18x de velocidad preservando tono y timbre).
- Control fino de la generación mediante el vector `scales` de tres componentes (`noise_scale`, `length_scale`, `noise_scale_w`), con valores recomendados `[0.667, default_length_scale, 0.45]`.
- Inferencia en CPU mediante ONNX Runtime, con variante FP16 recomendada para reducir peso y latencia.
- Salida de audio mono a 24 kHz en formato float32.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Generación de audiolibros en vietnamita: el modelo está entrenado específicamente con corpus de narración (13,01 h para la voz femenina) y permite ajustar la velocidad con `length_scale` para adaptar el ritmo de lectura, lo que lo hace adecuado para producción de audiolibros en dispositivos sin GPU.
- Lectura de noticias o artículos en aplicaciones móviles: con un pico de RAM de 121,9 MB y RTF de 0,1266 en CPU de 4 hilos, puede ejecutarse en segundo plano en un teléfono mientras el usuario consume contenido.
- Asistentes de voz bilingües vietnamita-inglés: el soporte de ambos idiomas en un único modelo permite alternar entre ellos sin cargar dos sistemas, útil en aplicaciones de atención al cliente o navegación para usuarios vietnamitas.
- Accesibilidad para personas con discapacidad visual: la baja huella de memoria y la inferencia en CPU facilitan integrar la síntesis en lectores de pantalla o dispositivos de bajo coste.
- Aprendizaje de idiomas: la posibilidad de generar frases en vietnamita e inglés con dos voces distintas (femenina y masculina) permite crear ejercicios de escucha y práctica de pronunciación.
- Sistemas embebidos y kioscos interactivos: la exportación a ONNX con cero operaciones prohibidas simplifica el despliegue en runtimes ligeros (por ejemplo, ONNX Runtime Mobile) sin necesidad de GPU ni de dependencias complejas.
- Prototipado rápido de interfaces de voz: el tamaño reducido del modelo (44,70 MB en FP16) permite incluirlo en imágenes de contenedor pequeñas o en aplicaciones de escritorio con requisitos mínimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, MMLU, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de inferencia en el dispositivo objetivo SM-T505 (CPU de 4 hilos):

| Métrica | Valor |
|---|---|
| RTF (SM-T505, CPU 4t) | 0,1266 |
| TTFA (SM-T505, CPU 4t) | 228 ms |
| Pico de RAM (SM-T505) | 121,9 MB |
| RTF en escritorio (CPU 4t, variante FP16) | 0,0358 |
| RTF en escritorio (CPU 4t, variante FP32) | 0,0497 |

| Variante ONNX | Tamaño | Nodos | RTF en escritorio (CPU 4t) |
|---|---:|---:|---:|
| Weight-FP16 (recomendada) | 44,70 MB | 1.823 | 0,0358 |
| FP32 de referencia | 88,97 MB | 1.538 | 0,0497 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado, que usa CPU mediante ONNX Runtime; el pico de RAM medido es de 121,9 MB en el dispositivo objetivo.
- GPU recomendadas: no se documentan requisitos de GPU; el modelo está orientado a inferencia en CPU.
- Cabe en GPU de consumo: no disponible (no se proporcionan datos de ejecución en GPU).
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider documentado), con variantes FP16 y FP32 en formato ONNX opset 17; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: RTF de 0,1266 y TTFA de 228 ms en SM-T505 con CPU de 4 hilos; RTF de 0,0358 (FP16) y 0,0497 (FP32) en escritorio con CPU de 4 hilos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas directas en la información proporcionada. Como referencia estructural, el modelo se apoya en Matcha-TTS y Vocos, y en el entrenamiento se emplearon Kokoro-82M y VieNeu-TTS-v3-Turbo como generadores de corpus sintéticos, pero no se han publicado métricas comparativas entre ellos y ViPocket-TTS-v2.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViPocket-TTS-v2 | no disponible | no disponible | RTF 0,1266 en SM-T505; RTF 0,0358 en escritorio (FP16) | Apache-2.0 | Hugging Face (ONNX) |
| Kokoro-82M | 82M (según el nombre del modelo) | no disponible | no disponible | no disponible en la información | usado como generador de corpus EN |
| VieNeu-TTS-v3-Turbo | no disponible | no disponible | no disponible | no disponible en la información | usado como generador de corpus VI/BI |
| Matcha-TTS | no disponible | no disponible | no disponible | no disponible en la información | arquitectura base citada |
| Vocos-512 | no disponible | no disponible | no disponible | no disponible en la información | vocoder congelado citado (`charactr/vocos-mel-24khz`) |

## Limitaciones y advertencias

- Los corpus de entrenamiento son sintéticos, generados con otros modelos TTS, lo que puede introducir artefactos o sesgos heredados de esos sistemas.
- La similitud de voz con voces públicas o comunitarias concretas conlleva consideraciones adicionales de derechos de voz; el autor recomienda revisarlas antes de una redistribución comercial.
- El modelo solo cubre vietnamita e inglés; no hay soporte documentado para otros idiomas.
- No se han publicado métricas de calidad subjetiva (MOS) ni evaluaciones de inteligibilidad, por lo que el rendimiento perceptual no está verificado en la información disponible.
- El número de parámetros totales no está documentado, lo que dificulta comparar su huella con otros modelos TTS.
- La licencia Apache-2.0 cubre el modelo, pero uno de los componentes del pipeline de entrenamiento (Seed-VC) es GPL-3.0 y no se redistribuye; conviene revisar la cadena de licencias antes de uso comercial.
- El modelo está orientado a inferencia en CPU mediante ONNX Runtime; no se documentan requisitos ni rendimiento en GPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/mahpaoh/ViPocket-TTS-v2
- Repositorio de `vipocket-phonemizer`: https://github.com/HoaPham98/vipocket-phonemizer
- Vocos (`charactr/vocos-mel-24khz`): citado en la model card, sin URL directa proporcionada
