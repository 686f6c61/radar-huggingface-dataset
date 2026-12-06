# HY-2012/M5-TTS.AXERA

## Resumen

M5-TTS.AXERA es una adaptación del modelo de síntesis de voz M5-TTS-50M-VoiceClone (ASLP-lab) para su ejecución sobre aceleradores NPU AX650N y AX8850 de AXERA. Lo publica el usuario HY-2012 y resuelve el problema de llevar un TTS zero-shot de clonación de voz a hardware embebido de bajo consumo, mediante la conversión de los grafos a formato axmodel y la cuantización de las tablas host a int8 con codebooks fp16.

El modelo base tiene 50 millones de parámetros y genera audio a 24 kHz con capacidad de clonación de voz zero-shot a partir de una referencia de hasta 4,8 segundos. Soporta seis idiomas declarados (chino, inglés, alemán, francés, japonés y coreano), aunque solo chino e inglés están verificados en placa. La inferencia se ofrece en C++ y Python, con modos de streaming (paquetes de 0,64 s) y no streaming.

Su relevancia actual está en el rendimiento en dispositivo: RTF de 0,55 a 0,66 en C++ y TTFA de 0,41 s con caché de referencia, con un paquete de solo 443 MB (284 MB de axmodels más 159 MB de tablas host int8/fp16). La licencia MIT facilita su integración comercial en productos de voz embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en M5-TTS (modelo base ASLP-lab/M5-TTS-50M-VoiceClone); 6 subgrafos axmodel + tablas host int8/fp16; codec RVQ decodificado dentro del axmodel |
| Parametros totales | 50 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; referencia de audio ≤ 4,8 s y generación ≤ 20 s por petición |
| Tipos de cuantizacion | axmodel convertidos con Pulsar2; tablas host int8 (escala por fila) y codebooks fp16; rama v1-fp32 disponible |
| Idiomas soportados | zh, en, de, fr, ja, ko (zh y en verificados en placa) |
| Licencia | MIT |
| Formato de pesos | axmodel (NPU) + tablas host int8/fp16; conversión desde ONNX vía Pulsar2 |
| Muestreo de audio | 24 kHz |
| Tamano del paquete | 443 MB (284 MB axmodels + 159 MB tablas host) |
| Hardware objetivo | AX650N, AX8850 |
| Libreria | axera |

## Arquitectura y entrenamiento

El modelo es una adaptación del M5-TTS-50M-VoiceClone de ASLP-lab, un TTS de 50 M de parámetros orientado a clonación de voz zero-shot. La adaptación consiste en exportar los grafos a ONNX y convertirlos con Pulsar2 a seis subgrafos axmodel que se ejecutan en la NPU, dejando en CPU las tablas de embedding, heads y el tokenizador de audio. Las tablas host se cuantizan a int8 con escala por fila y los codebooks del codec a fp16, con desquantización en carga; la decodificación RVQ del codec se ejecuta dentro del axmodel.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO). Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal. La innovación principal de esta ficha es el pipeline de conversión y despliegue: scripts de exportación ONNX, calibración con voz real y configuración Pulsar2, publicados en el repositorio de GitHub del autor.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz con salida en streaming (paquetes de 0,64 s) y no streaming.
- Clonación de voz zero-shot a partir de una referencia de hasta 4,8 s, con caché de la huella de voz para reducir la latencia en usos repetidos.
- Multilingüe declarado en seis idiomas: chino, inglés, alemán, francés, japonés y coreano; solo zh y en validados en placa.
- Generación de hasta 20 s de audio por petición, con control de semilla y de número máximo de frames (1 frame ≈ 80 ms).
- SDK en Python basado únicamente en numpy, además de ejecutable C++.
- No se documentan tool calling, capacidades de agente, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Asistentes de voz embebidos: el modelo corre en AX650N/AX8850 con RTF inferior a 1, lo que permite síntesis en tiempo real en dispositivos de borde sin GPU dedicada, útil para altavoces inteligentes y electrodomésticos conectados.
- Clonación de voz personalizada en dispositivo: con una referencia de hasta 4,8 s y caché de huella, se puede ofrecer una voz de marca o de usuario con TTFA de 0,41 s en peticiones sucesivas.
- Lectura de notificaciones y textos largos: el modo streaming con paquetes de 0,64 s permite empezar a reproducir antes de completar la síntesis, adecuado para avisos y contenido dinámico.
- Interfaces de accesibilidad: conversión de texto a voz para personas con discapacidad visual en hardware de bajo coste, con seis idiomas declarados y latencia de primera trama de 0,07 s.
- Integración en kioscos y terminales de atención al público: el ejecutable C++ y el script de arranque permiten desplegar un servicio de voz local sin depender de la nube.
- Prototipado e investigación en TTS: el repositorio incluye scripts de conversión ONNX y configuración Pulsar2, lo que facilita experimentar con cuantización y calibración sobre NPU.
- Generación de audio para contenido multilingüe: útil para doblaje o locución de pruebas en zh, en, de, fr, ja y ko, con la advertencia de que solo zh y en están verificados en placa.

## Benchmarks y rendimiento

Los datos publicados son de latencia y velocidad en placa AX650, no de calidad perceptual (MOS, WER) ni de benchmarks estándar de TTS.

| Modo | Implementacion | Audio | TTFT | TTFA | Total | RTF | Intervalo de paquete |
|---|---|---|---|---|---|---|---|
| Streaming | C++ | 3,52 s | 0,07–0,41 s | 0,41–0,76 s | 1,96–2,33 s | 0,55–0,66 | 0,64 s (primero 0,40 s) |
| Streaming | Python | 3,04 s | 0,17–0,40 s | 0,67–1,05 s | 2,57–2,97 s | 0,85–0,98 | 0,64 s (primero 0,72 s) |
| No streaming | C++ | 3,52 s | 0,07–0,43 s | — | 2,08–2,35 s | 0,59–0,66 | — |
| No streaming | Python | 3,04 s | 0,17–0,40 s | — | 2,57–2,97 s | 0,85–0,98 | — |

En frase larga (8,72 s de audio, C++ con caché): TTFA 0,41 s, tiempo total 4,77 s, RTF 0,55. La rama v1-fp32 (899 MB) reporta RTF de 0,48 a 0,58. No se han publicado resultados de MMLU, HumanEval, GSM8K ni métricas equivalentes, al no ser un modelo de lenguaje.

## Requisitos de hardware

- NPU objetivo: AX650N o AX8850 (placas M4N-Dock / MaixIV, AI Pyramid, tarjeta aceleradora M.2 LLM-8850).
- No requiere VRAM de GPU; el modelo se ejecuta en la NPU con tablas host en CPU.
- Espacio en disco: 443 MB para el paquete int8/fp16; 899 MB para la rama v1-fp32.
- Memoria de referencia de audio: caché de huella en `cache/ref` (C++) o `cache/py_ref` (Python).
- Despliegue: ejecutable C++ `bin/m5tts_ax650`, SDK Python numpy-only, scripts `setup.sh` y `run_ax650.sh`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: ver tabla de benchmarks (RTF 0,55–0,66 en C++, 0,85–0,98 en Python).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| M5-TTS.AXERA (esta ficha) | 50 M | zh, en, de, fr, ja, ko | MIT | NPU AX650N/AX8850 | RTF 0,55–0,66 en C++; TTFA 0,41 s con caché |
| ASLP-lab/M5-TTS-50M-VoiceClone | 50 M | no disponible | no disponible | GPU/CPU | Modelo base original; sin conversión a NPU |
| ASLP-lab/M5-TTS-Audio-Tokenizer | no disponible | no disponible | no disponible | GPU/CPU | Codec de audio asociado al modelo base |

No se dispone en la información proporcionada de comparativas con otros TTS zero-shot de tamaño similar (por ejemplo, variantes de XTTS o Kokoro) en términos de MOS, WER o latencia en el mismo hardware.

## Limitaciones y advertencias

- Solo chino e inglés están verificados en placa; el resto de idiomas declarados (de, fr, ja, ko) no tienen validación publicada.
- La referencia de audio debe ser de 4,8 s o menos y el texto de prompt debe ser su transcripción exacta; un prompt incorrecto degrada la clonación.
- Generación limitada a 20 s de audio por petición, lo que obliga a trocear textos largos.
- El paquete int8/fp16 puede introducir pérdida de calidad frente a la rama fp32; no se publican métricas de MOS que lo cuantifiquen.
- No se documentan sesgos del modelo base ni tasas de alucinación o errores de pronunciación.
- Dependencia de hardware específico (AX650N/AX8850); no es desplegable en GPU estándar sin reconvertir desde el modelo base.
- La licencia MIT del paquete no exime de verificar la licencia del modelo base ASLP-lab/M5-TTS-50M-VoiceClone para uso comercial.
- El uso de clonación de voz exige consentimiento explícito de la persona cuya voz se replica y cumplimiento de la normativa aplicable sobre deepfakes y datos biométricos.

## Enlaces

- Hugging Face: https://huggingface.co/HY-2012/M5-TTS.AXERA
- GitHub (código, conversión y C++): https://github.com/ZY-2012/M5-TTS.AXERA
- Modelo base: https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone
- Codec de audio: https://huggingface.co/ASLP-lab/M5-TTS-Audio-Tokenizer
- Rama fp32: https://huggingface.co/HY-2012/M5-TTS.AXERA/tree/v1-fp32
- Scripts de conversión: https://github.com/ZY-2012/M5-TTS.AXERA/tree/main/model_convert
- AXERA Platform: https://github.com/AXERA-TECH
- Documentación Pulsar2: https://pulsar2-docs.readthedocs.io/en/latest/pulsar2/introduction.html
- Placa M4N-Dock: https://wiki.sipeed.com/hardware/zh/maixIV/m4ndock/m4ndock.html
- AI Pyramid: https://docs.m5stack.com/zh_CN/ai_hardware/AI_Pyramid-Pro
- Tarjeta M.2 LLM-8850: https://docs.m5stack.com/zh_CN/ai_hardware/LLM-8850_Card
