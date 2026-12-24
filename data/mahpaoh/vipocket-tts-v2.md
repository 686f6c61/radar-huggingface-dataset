# mahpaoh/ViPocket-TTS-v2

## Resumen

ViPocket-TTS v2.1 es un modelo ligero de síntesis de voz (text-to-speech) bilingüe vietnamita-inglés desarrollado por el usuario mahpaoh, pensado para narración de audiolibros y exportado a ONNX para inferencia rápida en CPU en dispositivos móviles. Se construye sobre una arquitectura Matcha-TTS condicionada por hablante (U-Net 1D con OT-CFM de 4 pasos, inyección de hablante en capa intermedia y prior FiLM) acoplada a un vocoder Vocos-512 con fine-tuning GAN a 24 kHz.

La versión 2.1 corrige colisiones de IPA entre homógrafos vietnamitas e inglesas mediante un marcador explícito de tono nivelado (`ngang`, ID 17) y añade un parche para siglas deletreadas en contexto bilingüe (PDF, LLM, HTML, etc.). El modelo pesa 44,70 MB en FP16 y 88,97 MB en FP32, con un RTF de 0,0292 en CPU de escritorio de 4 hilos, lo que lo hace adecuado para despliegue en entornos con recursos muy limitados.

Su relevancia actual radica en la combinación de tamaño mínimo, licencia Apache 2.0, soporte multi-hablante y ejecución exclusiva en CPU sin operadores prohibidos en ONNX, lo que facilita su integración en aplicaciones móviles y aplicaciones de lectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (OT-CFM 1D U-Net, 4 pasos) + Vocos-512 GAN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | FP16 (recomendado, 44,70 MB) y FP32 de referencia (88,97 MB) |
| Idiomas soportados | vietnamita (vi) e ingles (en), bilingüe con cambio de codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (Opset 17, sin operadores prohibidos) |
| Frecuencia de muestreo | 24 kHz, mono |
| Hablantes | 2 (sid 0 Ngoc Huyen, femenino; sid 1 Thien Tam Duc, masculino) |
| Vocabulario | 84 tokens congelados (`add_blank=true`), frontend vipocket-phonemizer v0.6.0 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo combina un generador Matcha-TTS basado en OT-CFM (flow matching) con un U-Net 1D de 4 pasos de muestreo, condicionado por hablante mediante inyección en capa intermedia y prior FiLM. La salida mel se convierte a audio con un Vocos-512 GAN ajustado (`ckpt_step_0024000.pt`) que emplea Conv1dISTFT y no contiene operadores complejos ni prohibidos en la exportación ONNX. El checkpoint fuente es `ckpt_step_0006000.pt` (`acr_6k`), resultado de un entrenamiento DDP de 0 a 50k pasos con cold-start y SWA (`cs_swa_345`) seguido de un fine-tuning de 6k pasos del parche de siglas sobre `m3_sid01_4h_v31_acr`.

Según la model card, el entrenamiento utilizó corpus sintéticos generados con VieNeu-TTS-v3-Turbo (VI/BI), Kokoro-82M (EN), qwen-tts-ngoc-huyen-voice (BI femenino) y Seed-VC offline (GPL-3.0, no redistribuido). No se especifica el número total de tokens, horas de audio ni si hubo etapas de RLHF o DPO. La innovación principal de la v2.1 es el marcador IPA explícito de tono nivelado vietnamita (`ngang`, ID 17) que elimina colisiones entre homógrafos vietnamitas e inglesas (`em`, `long`, `men`, `xong`, `in`, `kim`, `ba`, `ma`) y un parche de 160 clips para siglas deletreadas bilingües.

## Capacidades

- Generación de voz bilingüe vietnamita-inglés con cambio de código (code-switching) dentro de una misma frase.
- Síntesis multi-hablante con dos voces predefinidas (femenina y masculina) seleccionables mediante `sid`.
- Control de velocidad mediante `length_scale` (por defecto 1.00 para la voz femenina y 0.85 para la masculina, con ~1,18x velocidad sin alterar tono ni timbre).
- Control de variabilidad prosódica y ruido mediante los parámetros `noise_scale` y `noise_scale_w`.
- Pronunciación correcta de siglas deletreadas en contexto bilingüe (PDF, LLM, HTML, CSS, XML, DOM, DNA, CPU, GPU, SQL, URL, HTTP/S, ASCII, etc.).
- Manejo correcto de homógrafos VI-EN mediante el marcador de tono nivelado.
- No incluye tool calling, agentes, razonamiento multi-paso ni modalidades distintas del texto entrante (audio saliente).
- Diarización o emociones explícitas: no disponibles.

## Casos de uso

- Narración de audiolibros en dispositivos móviles: el modelo corre en CPU con RTF de 0,0292 sobre 4 hilos, lo que permite sintetizar horas de audio sin GPU y con dos voces narradoras (femenina y masculina) alternables por capítulo.
- Lectores de pantalla bilingües para usuarios vietnamitas: la ventana de contexto es nativa del frontend (no autoregresiva), por lo que puede procesar párrafos largos y mezclar inglés dentro del texto vietnamita sin errores de homógrafos.
- Aplicaciones de aprendizaje de idiomas: la corrección del parche de siglas y la distinción de tonos permiten generar ejercicios de pronunciación precisos con terminología técnica en inglés.
- Integración en apps sin backend: la exportación ONNX (44,70 MB) y la ausencia de operadores prohibidos permiten ejecutar inferencia íntegramente en el dispositivo, eliminando costes de servidor y problemas de privacidad.
- Audiolibros técnicos o documentación hablada: el parche de siglas cubre términos como PDF, HTML, SQL o URL, habituales en tutoriales y manuales.
- Sistemas de accesibilidad offline: el bajo consumo de CPU facilita la síntesis en dispositivos embebidos o sin conectividad, con latencia adecuada para interfaz conversacional.
- Generación de voces para contenido en vídeo (doblaje ligero, podcasts): la velocidad ajustable (`length_scale` 0,85 en voz masculina) acelera la producción sin alterar el timbre.

## Benchmarks y rendimiento

| Benchmark | Metrica | v2_live_fp32 | v2.1 (FP16 ONNX) | Delta |
|---|---|---:|---:|---:|
| eval_oov_en_60 (62 palabras EN) | Pass rate (Whisper large-v3-turbo) | 35/62 (56,5 %) | 46/62 (74,2 %) | +17,7 pp |
| eval_codeswitch (60 frases BI) | CER medio (PhoWhisper, menor mejor) | 5,48 % | 4,81 % | -0,67 pp |
| eval_vi_fn_words (18 frases VI) | CER medio (PhoWhisper, menor mejor) | 1,68 % | 1,03 % | -0,65 pp |
| Gate A (sid=0, Vocos-GAN 24k) | CPP / H/L / dBin | 0,1671 / -20,02 / 0,5433 | 0,1708 / -19,69 / 0,5501 | PASS |
| Gate B (em/long/men/open) | Hit count (sid=0+1, 3 seeds) | 36/36 / 9/12 / 2/12 / 16/24 | 36/36 / 9/12 / 9/12 / 17/24 | 0 errores sin corchetes |

Rendimiento en inferencia: RTF de 0,0292 (FP16) y 0,0335 (FP32) en CPU de escritorio de 4 hilos.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU.
- Memoria RAM: inferior a 1 GB (peso FP16 de 44,70 MB más buffers de inferencia).
- GPU recomendadas: ninguna requerida; puede ejecutarse en GPU mediante `onnxruntime-gpu`, pero no es su caso objetivo.
- Cabe en cualquier dispositivo con CPU moderna, incluidos móviles, Raspberry Pi y portátiles sin GPU.
- Despliegue: ONNX Runtime (`CPUExecutionProvider` o `CUDAExecutionProvider`), pipeline de frontend `vipocket-phonemizer v0.6.0`.
- Latencia y throughput: RTF 0,0292 en CPU de escritorio de 4 hilos (FP16), es decir, aproximadamente 34 s de audio por segundo de CPU.
- No requiere vLLM, llama.cpp, Ollama ni TGI (no es un modelo autoregresivo de texto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue | Notas |
|---|---|---:|---|---|---|---|
| ViPocket-TTS v2.1 | no disponible (44,70 MB ONNX FP16) | no disponible | vi, en | Apache 2.0 | ONNX Runtime, CPU | Enfocado en móvil y audiolibros, 2 hablantes |
| Kokoro-82M | 82 M | no disponible | multiples | Apache 2.0 | ONNX / CPU | Usado como generador de datos inglés en este modelo |
| VieNeu-TTS-v3-Turbo | no disponible | no disponible | vi, en | no disponible | no disponible | Usado como generador de datos VI/BI |
| qwen-tts-ngoc-huyen-voice | no disponible | no disponible | vi, en | no disponible | no disponible | Voz femenina BI usada para datos |

No se dispone de benchmarks comparativos directos publicados frente a Kokoro-82M o VieNeu-TTS en la información proporcionada.

## Limitaciones y advertencias

- No se han documentado sesgos concretos, pero al entrenarse sobre corpus sintéticos generados por otros TTS, puede heredar artefactos y sesgos de esos modelos.
- Riesgo de alucinación: en TTS se manifiesta como pronunciaciones incorrectas en palabras fuera del vocabulario (OOV), con una tasa de acierto de 74,2 % en el benchmark de 62 palabras inglesas (26 % de fallos restantes).
- Cobertura limitada a vietnamita e inglés; cualquier otro idioma producirá pronunciación incorrecta.
- Requiere fijar exactamente `vipocket-phonemizer v0.6.0` (frontend `vipocket-frontend-v3.1.0`); los modelos legacy v1 y v2 deben usar la versión 0.5.0, por lo que mezclar versiones rompe la inferencia.
- Licencia Apache 2.0 en el modelo, pero la semejanza vocal con voces comunitarias concretas puede conllevar derechos adicionales sobre la voz; revisar antes de redistribución comercial.
- Uno de los corpus de entrenamiento (Seed-VC) es GPL-3.0 y no se redistribuye, aunque las implicaciones derivadas del entrenamiento conviene revisarlas legalmente.
- Solo dos hablantes predefinidos; no soporta clonación de voz ni emociones explícitas.
- La salida es audio monocanal a 24 kHz; para aplicaciones musicales o estéreo de alta fidelidad no es adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahpaoh/ViPocket-TTS-v2
- Frontend vipocket-phonemizer: https://github.com/HoaPham98/vipocket-phonemizer
- Referencias de arquitectura (en la model card): Matcha-TTS, Vocos (`charactr/vocos-mel-24khz`), sea-g2p.
- No se han encontrado papers, demos ni blogs adicionales en la información disponible.
