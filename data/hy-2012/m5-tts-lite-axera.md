# HY-2012/M5-TTS-Lite.AXERA

## Resumen

M5-TTS-Lite.AXERA es un modelo de síntesis de voz (text-to-speech) con clonación de voz zero-shot, desarrollado por el usuario HY-2012 como destilación del modelo ASLP-lab/M5-TTS-50M-VoiceClone. Su particularidad no es solo la reducción de tamaño, sino su orientación explícita a la inferencia en hardware NPU de borde: los seis submodelos que lo componen se han convertido al formato propietario `axmodel` de Axera y se ejecutan íntegramente en la NPU de las placas AX650N y AX8850, con un runtime en C++.

El modelo reduce el decodificador de profundidad (depth decoder) del profesor de 19,01 M a 6,69 M de parámetros, manteniendo 3 capas de depth y un FFN de 1024. Se ha entrenado sobre 812,3 horas efectivas extraídas de un corpus total de 930,3 horas (AISHELL-1, THCHS-30, LibriTTS, Emilia-YODAS y AISHELL-3), lo que le permite cubrir chino, inglés y lectura mixta chino-inglés con clonación de timbre a partir de una referencia de hasta 4,8 segundos.

Su relevancia actual reside en la combinación de latencia baja en dispositivo (TTFT de 0,06 s, TTFA de 0,32 s, RTF de 0,45) con un pipeline C++ listo para placa, algo poco habitual en modelos TTS zero-shot, que suelen requerir GPU. Es, por tanto, una pieza pensada para asistentes de voz embebidos y dispositivos sin conexión más que para servir TTS de alta calidad en cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS autorregresivo con depth decoder (3 capas depth, FFN 1024); codec de audio Qwen3-TTS 12 Hz Tokenizer |
| Parametros totales | no disponible (el depth decoder suma 6,69 M; el total del modelo no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; referencia de audio de entrada ≤ 4,8 s y generación de hasta 20 s de audio por petición |
| Tipos de cuantizacion | pesos convertidos a formato `axmodel` para NPU Axera (niveles de cuantización no especificados) |
| Idiomas soportados | chino (zh), inglés (en) y lectura mixta chino-inglés |
| Licencia | Apache-2.0 (con licencias upstream de M5-TTS y Qwen3-TTS en `NOTICE`) |
| Formato de pesos | `safetensors` (repo) y `axmodel` (despliegue en NPU); runtime C++ |
| Frecuencia de muestreo de audio | 24 kHz |
| Tamaño del repositorio | 2,4 GB |
| Hardware objetivo | AX650N / AX8850 (M4N-Dock, AI Pyramid, tarjeta M.2) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de M5-TTS: un generador autorregresivo que produce tokens de audio discretos a 12 Hz mediante el tokenizador de Qwen3-TTS, con un decodificador de profundidad que expande cada paso. La variante Lite recorta ese decodificador a 3 capas y 6,69 M de parámetros (frente a 19,01 M del profesor), lo que reduce el coste del bucle autorregresivo de 0,900 s a 0,715 s manteniendo el TTFT en 0,06 s. La destilación se realizó sobre 812,3 horas de audio efectivas de un corpus de 930,3 horas con fuentes mayoritariamente chinas (AISHELL-1, AISHELL-3, THCHS-30) y angloparlantes (LibriTTS, Emilia-YODAS).

La innovación técnica principal es la cadena de conversión a NPU: los seis submodelos se compilan con Pulsar2 a `axmodel` y se ejecutan de forma serial en un único núcleo NPU (NPU1), con el códec y el bucle autorregresivo integrados en un binario C++. No se documentan en la información disponible detalles sobre RLHF, DPO ni composición exacta del dataset más allá de las fuentes listadas.

## Capacidades

- Síntesis de voz a partir de texto con salida a 24 kHz.
- Clonación de voz zero-shot: el timbre se toma de un audio de referencia de hasta 4,8 s, cuya transcripción exacta debe aportarse como `prompt-text`.
- Generación en chino, inglés y lectura mixta chino-inglés dentro de una misma frase.
- Salida en streaming (`--stream`), con TTFA de 0,32 s.
- Generación de hasta 20 s de audio por petición.
- Ejecución íntegra en NPU de borde mediante runtime C++ (`bin/m5tts_ax650`).
- No se documentan tool calling, capacidades de agente, visión ni modo de razonamiento; es un modelo exclusivamente TTS.

## Casos de uso

- Asistentes de voz embebidos sin conexión: el modelo corre en una AX650N con RTF 0,45, por lo que puede sintetizar respuestas en tiempo real en dispositivos sin GPU ni acceso a cloud.
- Clonación de timbre para interfaces personalizadas: con una referencia de 4,8 s y su transcripción se obtiene una voz consistente para un asistente concreto, útil en productos de marca o accesibilidad.
- Lectura de notificaciones y textos mixtos chino-inglés: soporta frases como "请连接 Wi-Fi，然后打开蓝牙", adecuado para dispositivos domésticos con terminología técnica en inglés.
- Audioguías y terminales de información pública: la generación de hasta 20 s por petición encaja en mensajes cortos pregrabados al vuelo en kioscos o paneles.
- Prototipado de interfaces de voz en borde: el repositorio incluye binario, scripts `setup.sh` y `run_ax650.sh` y muestras, lo que permite validar un producto de voz en placa en pocos pasos.
- Sustitución del profesor en despliegues con restricciones de cómputo: al reducir el depth decoder de 19,01 M a 6,69 M y bajar el RTF de 0,52 a 0,45, permite mantener el pipeline TTS en placas donde el modelo original no cabría con holgura.
- Evaluación de pipelines TTS en NPU para investigación: sirve como referencia reproducible de conversión Pulsar2 y ejecución C++ de un TTS autorregresivo en Axera.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de velocidad en placa AX650N (C++ / NPU1 / un núcleo serial, misma referencia y texto, seed=42, caché de referencia activa):

| Metrica | Teacher (M5-TTS 50M VoiceClone) | M5-TTS-Lite.AXERA |
|---|---:|---:|
| RTF | 0,52 | 0,45 |
| Bucle autorregresivo (AR loop) | 0,900 s | 0,715 s |
| TTFT | 0,06 s | 0,06 s |
| TTFA | 0,36 s | 0,32 s |
| Parametros del depth decoder | 19,01 M | 6,69 M |

No se han publicado resultados de benchmarks de calidad (MOS, SIM, WER, MMLU u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Axera AX650N o AX8850; placas validadas: M4N-Dock (爱芯派 Pro), AI Pyramid y tarjeta aceleradora M.2; placa de demostración verificada: AX650N DEMO Board.
- No se especifica VRAM ni memoria del sistema requerida; el despliegue es en NPU, no en GPU.
- No cabe en GPU de consumo en el sentido habitual: los pesos se distribuyen como `axmodel`, no como pesos PyTorch listos para CUDA; el repositorio incluye un directorio `pytorch/` pero no se documenta su uso en GPU.
- Opciones de despliegue: runtime C++ incluido (`bin/m5tts_ax650`), scripts `setup.sh` y `run_ax650.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: TTFT 0,06 s, TTFA 0,32 s, RTF 0,45 y bucle autorregresivo de 0,715 s en un solo núcleo NPU; no se documenta throughput agregado ni concurrencia.
- Restricciones operativas: referencia de audio ≤ 4,8 s, salida ≤ 20 s por petición y `prompt-text` debe ser la transcripción exacta de la referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limites | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5-TTS-Lite.AXERA | Depth decoder 6,69 M (total no disponible) | Ref. ≤ 4,8 s; salida ≤ 20 s | RTF 0,45; TTFA 0,32 s en AX650N | Apache-2.0 | Hugging Face + GitHub |
| ASLP-lab/M5-TTS-50M-VoiceClone (profesor) | 50 M; depth decoder 19,01 M | no disponible | RTF 0,52; TTFA 0,36 s en AX650N | no disponible en la información | Hugging Face |
| AXERA-TECH/M5-TTS.AXERA (profesor cuantizado) | no disponible | no disponible | no disponible | no disponible | Hugging Face + GitHub |

No se dispone de datos de otros modelos TTS zero-shot comparables (p. ej. XTTS, CosyVoice) en la información proporcionada.

## Limitaciones y advertencias

- Cobertura lingüística limitada a chino e inglés; no se documenta soporte de castellano ni de otras lenguas.
- La clonación exige la transcripción exacta del audio de referencia; un `prompt-text` incorrecto degrada la salida.
- Límites operativos estrictos: referencia ≤ 4,8 s y salida ≤ 20 s por generación, lo que obliga a trocear textos largos.
- El modelo está empaquetado para NPU Axera; no es portable directamente a GPU sin reconvertir pesos, y el repositorio no documenta ese camino.
- No se han publicado métricas de calidad de voz (MOS, similitud de hablante, WER) ni evaluaciones de sesgo; el riesgo de alucinación se manifiesta como prosodia o pronunciación incorrecta, no como texto inventado.
- La licencia del modelo es Apache-2.0, pero las licencias upstream de M5-TTS (ASLP-lab) y del códec Qwen3-TTS (Apache-2.0) aplican según el `NOTICE`; conviene revisarlo antes de uso comercial.
- El proyecto tiene tracción muy baja (49 descargas, 1 like) y un único autor; no hay garantía de mantenimiento ni de soporte.
- El rendimiento reportado se midió en una placa concreta (AX650N DEMO Board) con un solo núcleo NPU; en otros equipos AX8850 puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/HY-2012/M5-TTS-Lite.AXERA
- GitHub (código, scripts de conversión y C++): https://github.com/ZY-2012/M5-TTS-Lite.AXERA
- Modelo profesor: https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone
- Profesor cuantizado (Axera): https://huggingface.co/AXERA-TECH/M5-TTS.AXERA
- GitHub del profesor cuantizado: https://github.com/ZY-2012/M5-TTS.AXERA
- Códec de audio: https://huggingface.co/ASLP-lab/M5-TTS-Audio-Tokenizer
- Código de M5-TTS: https://github.com/ASLP-lab/M5-TTS
- Documentación de Pulsar2: https://pulsar2-docs.readthedocs.io
