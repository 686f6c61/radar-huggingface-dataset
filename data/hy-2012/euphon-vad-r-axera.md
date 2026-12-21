# HY-2012/euphon-vad-r.AXERA

## Resumen

`euphon-vad-r.AXERA` es la conversión al formato `axmodel` de la NPU AX650N del modelo de detección de actividad de voz y gestión de turnos `tetiai/euphon-vad-r`. Lo publica el usuario HY-2012 y su propósito es ejecutar en hardware de borde AXERA (AX650N/AX8850) un detector de voz en streaming con resolución de 20 ms que, además de VAD clásico, identifica el final de turno (`end_of_turn`), la interrupción del usuario sobre el agente (`barge_in`) y los sonidos de apoyo o relleno (`backchannel`/`filler`).

El artefacto pesa 15,50 MiB en la variante NPU3 y 15,17 MiB en NPU1, y se distribuye junto a un binario C++ de inferencia y un SDK Python basado en `numpy` y `pyaxengine`. La relevancia práctica es que permite desplegar turn-taking en tiempo real sobre placas de bajo consumo (M4N-Dock/AI Pyramid) sin GPU, con un RTF de 0,342 a 0,354 en C++ y 0,389 a 0,393 en Python sobre la placa AX650N.

La ficha describe únicamente la variante convertida; los datos de entrenamiento, arquitectura interna y benchmarks del modelo base no aparecen en la información disponible y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `tetiai/euphon-vad-r`, convertido a `axmodel` para NPU AX650N/AX8850) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible; procesa audio en streaming con tramas de 20 ms |
| Tipos de cuantización | no disponible (pesos en formato `axmodel`; variantes NPU3 y NPU1) |
| Idiomas soportados | no disponible (el modelo base está orientado a audio/voz; no se especifican idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `axmodel` (AXERA NPU); el modelo base upstream se distribuye en formato no especificado |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `tetiai/euphon-vad-r` ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o datos de etiquetado de eventos). Lo que sí documenta la model card es el pipeline de conversión: el modelo se exporta a ONNX y se compila a `axmodel` mediante Pulsar2, con dos variantes (NPU3 y NPU1) de tamaño casi idéntico (15,50 MiB y 15,17 MiB).

La innovación técnica destacable es la salida multi-evento en streaming a 20 ms por trama: el modelo no solo emite `speech_start`/`speech_end`, sino también `end_of_turn` con probabilidad asociada (por ejemplo, `p=0.985`), `barge_in` cuando el usuario interrumpe al agente y `filler` cuando la espera de respuesta supera 700 ms. La conversión mantiene una fidelidad alta respecto al ONNX FP32: coseno ≥ 0,988 en el escenario general y 0,998-0,999 en el escenario de usuario solo, con coincidencia en los instantes de evento.

## Capacidades

- Detección de actividad de voz (VAD) en streaming con tramas de 20 ms sobre audio PCM16 mono a 16 kHz.
- Detección de final de turno (`end_of_turn`) con probabilidad asociada.
- Detección de interrupción del usuario sobre el agente (`barge_in`) en escenarios de diálogo full-duplex.
- Detección de `backchannel`/`filler` (sonidos de apoyo y relleno) cuando la espera de respuesta supera 700 ms.
- Discriminación entre la voz del usuario y la voz del agente: si solo habla el agente, no se emiten eventos de usuario.
- Entrada opcional de una segunda pista (`--agent agent.wav`) para modelar el audio del agente en paralelo.
- Salida en formato JSON lines con marcas de tiempo de cada evento.
- Ejecución en NPU AX650N/AX8850 con dos variantes (NPU3 y NPU1) de precisión equivalente.
- SDK Python (`numpy` + `pyaxengine`) y binario C++ sin dependencia de Python.

## Casos de uso

- Asistentes de voz en dispositivos de borde: integrar el modelo en una placa AX650N (M4N-Dock, AI Pyramid) para detectar cuándo el usuario empieza y termina de hablar a 20 ms de resolución, sin GPU ni servidor.
- Gestión de turnos en diálogo full-duplex: usar `end_of_turn` para decidir cuándo el agente debe responder y evitar respuestas prematuras o silencios largos.
- Detección de barge-in: cuando el usuario interrumpe al agente, el evento `barge_in` permite cortar la reproducción del TTS del agente de forma inmediata.
- Atención al cliente telefónica o por voz: el modelo discrimina la voz del agente de la del usuario (escenario "solo agent" sin eventos de usuario), lo que evita falsos positivos en llamadas con reproducción de audio.
- Robots e interfaces de voz embebidas: con un RTF de 0,342-0,354 en C++ sobre AX650N, el modelo consume menos de un 35 % del tiempo real de audio, dejando margen para ASR y TTS en la misma placa.
- Análisis y depuración de conversaciones: la salida JSON lines con marcas de tiempo permite reconstruir la línea temporal de turnos, interrupciones y rellenos para evaluar la calidad de un sistema de voz.
- Detección de espera prolongada: el evento `filler` al superar 700 ms de espera permite disparar sonidos de relleno o mensajes de "sigo aquí" en el agente.
- Validación en placa antes de producción: los scripts `setup.sh` y `run_ax650.sh` permiten ejecutar los audios de muestra (`samples/`) y comparar NPU3 frente a NPU1 en el propio hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (F1, AUC, tasa de error de turno) en la información disponible. Los únicos datos cuantitativos son de fidelidad de la conversión y de velocidad en placa AX650N:

| Escenario | Audio | Modelo (NPU3/NPU1) | C++ NPU3 (ms/frame, RTF) | C++ NPU1 (ms/frame, RTF) | Python NPU3 (ms/frame, RTF) | Python NPU1 (ms/frame, RTF) |
|---|---:|---:|---:|---:|---:|---:|
| `input_user.wav` | 3,54 s | 15,50 / 15,17 MiB | 6,83 (0,342) | 7,88 (0,394) | 7,86 (0,393) | 8,81 (0,441) |
| `input_agent.wav` | 6,00 s | 15,50 / 15,17 MiB | 7,07 (0,354) | 7,91 (0,396) | 7,78 (0,389) | 8,86 (0,443) |
| `conversation` | 11,38 s | 15,50 / 15,17 MiB | 6,92 (0,346) | 7,54 (0,377) | 7,79 (0,389) | 8,80 (0,440) |

Fidelidad frente al ONNX FP32: coseno ≥ 0,988 en el escenario general y 0,998-0,999 en el escenario de usuario solo, con instantes de evento coincidentes. NPU3 y NPU1 presentan la misma precisión según la model card.

## Requisitos de hardware

- NPU objetivo: AX650N y AX8850 (AXERA). Placas y módulos soportados: M4N-Dock (爱芯派Pro), AI Pyramid y M.2 Accelerator card (LLM-8850 Card).
- Tamaño del modelo en NPU: 15,50 MiB (NPU3) y 15,17 MiB (NPU1).
- VRAM: no aplica; el modelo se ejecuta en NPU, no en GPU.
- GPU recomendadas: no aplica (no es un modelo para GPU; la ejecución verificada es sobre AX650N DEMO Board).
- Despliegue: binario C++ (`bin/euphon_ax650`) sin Python, o SDK Python (`python/euphon_vadr_ax`) con `axengine` y `numpy` sobre Python 3.10.
- Latencia y throughput: 6,83-7,07 ms por trama en C++ NPU3 (RTF 0,342-0,354) y 7,78-7,86 ms por trama en Python NPU3 (RTF 0,389-0,393) sobre AX650N.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato `axmodel` es específico de la plataforma AXERA.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni parámetros, ni benchmarks de precisión, ni contexto del modelo base). La única referencia directa es el modelo upstream `tetiai/euphon-vad-r`, del que esta ficha es la conversión a `axmodel`; no se conocen cifras de parámetros ni de rendimiento del upstream en la información disponible.

| Modelo | Plataforma | Tamaño | Licencia | Notas |
|---|---|---|---|---|
| `HY-2012/euphon-vad-r.AXERA` | NPU AX650N/AX8850 | 15,50 MiB (NPU3) / 15,17 MiB (NPU1) | Apache-2.0 | Conversión a `axmodel` con C++ y Python SDK |
| `tetiai/euphon-vad-r` | no disponible | no disponible | no disponible | Modelo base upstream |
| Otros modelos VAD | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- No se documentan sesgos del modelo base ni del proceso de conversión.
- Riesgo de alucinación de eventos: la model card no reporta tasas de falsos positivos/negativos; las probabilidades de `end_of_turn` (por ejemplo, `p=0.985`) son salidas del modelo y no están calibradas según la información disponible.
- La ejecución está restringida al hardware AXERA (AX650N/AX8850); no se indica soporte para GPU, CPU genérica ni otros aceleradores.
- El formato de entrada está fijado a WAV PCM16 mono a 16 kHz; no se documenta soporte para otras frecuencias de muestreo o formatos.
- Los idiomas soportados no están especificados; el modelo se describe como detector de voz/turnos, no como modelo de reconocimiento de habla.
- No se publican benchmarks de precisión (F1, AUC, tasa de error de turno) ni comparativas con otros VAD; la evaluación se limita a tres audios de muestra en placa.
- El repositorio tiene un tamaño de 0,0 GB y 37 descargas en el momento de la consulta; la madurez y el soporte de la conversión no están garantizados más allá de la placa AX650N DEMO Board verificada.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse `LICENSE`, `NOTICE` y `THIRD_PARTY_NOTICES.md` del repositorio; la licencia del modelo base upstream no se detalla en la información disponible.
- El modelo base se distribuye bajo el identificador `tetiai/euphon-vad-r`; cualquier cambio en el upstream no se refleja automáticamente en esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HY-2012/euphon-vad-r.AXERA
- Modelo base upstream: https://huggingface.co/tetiai/euphon-vad-r
- GitHub (código fuente, scripts de conversión y C++): https://github.com/ZY-2012/euphon-vad-r.AXERA
- Scripts de conversión: https://github.com/ZY-2012/euphon-vad-r.AXERA/tree/main/model_convert
- AXERA Platform: https://github.com/AXERA-TECH
- Documentación de Pulsar2 (conversión ONNX a `axmodel`): https://pulsar2-docs.readthedocs.io/en/latest/pulsar2/introduction.html
- `pyaxengine`: https://github.com/AXERA-TECH/pyaxengine/releases/latest
- M4N-Dock (爱芯派Pro): https://wiki.sipeed.com/hardware/zh/maixIV/m4ndock/m4ndock.html
- AI Pyramid: https://docs.m5stack.com/zh_CN/ai_hardware/AI_Pyramid-Pro
- M.2 Accelerator card (LLM-8850 Card): https://docs.m5stack.com/en/ai_hardware/LLM-8850_Card
- Línea temporal de conversación (imagen de muestra): https://huggingface.co/HY-2012/euphon-vad-r.AXERA/resolve/main/samples/conversation_timeline.png
