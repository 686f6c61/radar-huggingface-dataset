# HY-2012/euphon-vad-r.AXERA

## Resumen

euphon-vad-r.AXERA es una conversión y empaquetado para la NPU AX650N de Axera del modelo de detección de actividad de voz (VAD) y detección de fin de turno euphon-vad-r, desarrollado originalmente por tetiai. El modelo procesa audio en streaming en ventanas de 20 ms y emite por cada ventana 10 salidas de probabilidad junto con eventos discretos: inicio y fin de habla, fin de turno, barge-in (interrupción del usuario mientras el agente habla) y backchannel o filler (señales de escucha activa).

La relevancia de esta variante es de despliegue: el modelo original se ha compilado a formato axmodel (15,17 MiB) para ejecutarse en la NPU del SoC AX650N mediante el SDK de Python basado en numpy y pyaxengine, sin dependencias de ONNX Runtime ni de torch. En placa, con el SDK de Python, se mide un RTF de 0,44 (unos 8,9 ms por ventana de 20 ms), lo que deja margen dentro del presupuesto de tiempo real y permite usarlo como componente de un pipeline de voz conversacional en dispositivos de borde.

El paquete incluye el binario compilado, el fichero de configuración con umbrales de decisión, el SDK de Python, un demo de línea de comandos y audios de validación. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para VAD y turn-taking en streaming; arquitectura interna del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesamiento en streaming con ventanas de 20 ms |
| Tipos de cuantizacion | AX650 / NPU1: activaciones U16, pesos S8, salidas U16; MinMax + SmoothQuant; front-end de 106 nodos en FP32 |
| Idiomas soportados | no disponible (el modelo es independiente del idioma; no se declaran idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | axmodel (15,17 MiB), compilado con Pulsar2; el modelo base está en Hugging Face en formato no especificado |

## Arquitectura y entrenamiento

El modelo base euphon-vad-r es un detector de actividad de voz y de turn-taking diseñado para audio en streaming. En esta variante se ha convertido a axmodel mediante Pulsar2, con transformaciones específicas documentadas en el repositorio de conversión: conversión de operaciones Einsum a Conv2d, compresión de rango dinámico del front-end log-mel y calibración con flujos de voz reales en streaming. La compilación usa precisión mixta con activaciones U16 y pesos S8, y deja el front-end (106 nodos) en FP32.

No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens de audio procesados ni si se aplicaron técnicas de ajuste fino con preferencias. El modelo base declara el pipeline voice-activity-detection y no publica detalles de entrenamiento en la información disponible. La innovación técnica destacable de esta variante es exclusivamente de despliegue: la ejecución íntegra en NPU con un SDK de Python ligero y una fidelidad numérica alta frente a la referencia FP32 en host (cosine ≥ 0,998 en el escenario de usuario solo y ≥ 0,988 en conversación).

## Capacidades

- Detección de actividad de voz (VAD) en streaming con resolución de 20 ms por ventana.
- Detección de fin de turno (end-of-turn) con probabilidad asociada; en el ejemplo publicado se reporta `end_of_turn` con p = 0,985.
- Detección de barge-in: identifica cuándo el usuario interrumpe mientras el agente está hablando, usando como entrada tanto el audio del micrófono como el audio reproducido por el agente.
- Detección de backchannel / filler: reconoce señales de escucha activa del usuario durante el turno del agente.
- Salida de 10 vías de probabilidad por cada ventana de 20 ms, más eventos discretos en formato JSON lines.
- Procesamiento conjunto de dos flujos de audio (usuario y agente) para separar la voz del usuario de la reproducción del sistema y evitar activaciones espurias por el audio del agente.
- Entrada de audio a 16 kHz mono PCM16; otras frecuencias de muestreo se remuestrean linealmente de forma automática.
- No se declaran capacidades de generación de texto, razonamiento, código, visión ni tool calling; es un modelo exclusivamente de audio.

## Casos de uso

- Asistentes de voz en dispositivos de borde: el modelo se ejecuta en la NPU del AX650N con un RTF de 0,44, de modo que la detección de habla y de fin de turno consume menos de la mitad del tiempo real disponible y deja margen para el resto del pipeline (ASR, LLM, TTS) en el mismo SoC.
- Gestión de turnos en agentes conversacionales: la salida `end_of_turn` con probabilidad permite al orquestador decidir cuándo cerrar la escucha del usuario y lanzar la respuesta, reduciendo la latencia percibida frente a umbrales fijos de silencio.
- Interrupción por barge-in en altavoces inteligentes: al recibir en paralelo el audio del micrófono y el audio que reproduce el agente, el modelo detecta cuándo el usuario empieza a hablar por encima de la respuesta y permite cortar la reproducción del TTS.
- Detección de escucha activa (backchannel): en aplicaciones de atención al cliente o tutoring por voz, los eventos `filler` permiten distinguir "ajá", "sí" y similares de una intervención real, evitando que el agente se detenga o responda de forma prematura.
- Segmentación de audio para ASR: los eventos `speech_start` y `speech_end` delimitan los fragmentos que se envían al reconocedor de voz, reduciendo el consumo de cómputo y las transcripciones de silencio.
- Kioscos y terminales industriales con AX650N: el paquete incluye binario, SDK de Python y scripts de despliegue para M4N-Dock, AI Pyramid y tarjetas aceleradoras M.2, lo que facilita integrar VAD local sin depender de la nube.
- Validación y monitorización de calidad de audio en campo: la salida de 10 probabilidades por ventana y el volcado a NPZ permiten analizar grabaciones y depurar umbrales de decisión sin recompilar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no es de texto y no aplica esa batería. Se publican, en cambio, medidas de fidelidad numérica y de velocidad en placa AX650N con el SDK de Python:

| Metrica | Valor |
|---|---|
| RTF (input_user.wav, 3,54 s, 177 frames) | 0,449 |
| RTF (input_agent.wav, 6,00 s, 300 frames) | 0,443 |
| RTF (conversation, 11,38 s, 569 frames) | 0,442 |
| Tiempo por ventana de 20 ms | 8,84 - 8,98 ms |
| Margen dentro del presupuesto de 20 ms | ~11 ms |
| Desglose por ventana | RunSyncV2 ~3,1 ms + escritura de estado ~2,7 ms + mantenimiento de cache ~1,9 ms + lógica Python ~1 ms |
| Tamaño del axmodel | 15,17 MiB |
| Tiempo de carga (NFS, frío / caliente) | 4,19 s / 0,65 s |
| Cosine frente a FP32 ONNX en host (user_only) | 0,9997 (vad) / 0,9987 (eot) / 0,9992 (barge_in) |
| Cosine frente a FP32 ONNX en host (conversation) | 0,9998 (vad) / 0,9998 (eot) / 0,9992 (barge_in) |
| Repetibilidad | 569 frames con max abs diff = 0; eventos idénticos entre ejecuciones |

En el escenario `agent_only` el modelo no emite eventos de usuario: la probabilidad máxima de VAD es 0,001 y el MAE frente a la referencia es 0,0004 (el cosine de 0,971 se explica por la insensibilidad de la métrica ante secuencias casi nulas).

## Requisitos de hardware

- Plataforma de ejecución: NPU del SoC AX650N de Axera. No se ha validado en otras plataformas según la información disponible.
- Dispositivos soportados: M4N-Dock (爱芯派 Pro), AI Pyramid y M.2 Accelerator Card. El equipo verificado es una AX650N DEMO Board.
- VRAM / memoria: el axmodel ocupa 15,17 MiB; no se especifica el consumo total de memoria del runtime.
- GPU de escritorio: el paquete no está pensado para GPU consumer; la ejecución es en NPU. No se publican requisitos para RTX 4090, A100 ni H100.
- Despliegue: runtime propietario axengine (pyaxengine) sobre Python 3.10, con numpy. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Dependencias: `axengine` (wheel `axengine-x.x.x-py3-none-any.whl`) y `python/requirements.txt`; sin onnxruntime ni torch.
- Latencia y throughput: ~8,9 ms por ventana de 20 ms, RTF ~0,44 en placa; el modelo se ejecuta en tiempo real con margen de ~11 ms por ventana.
- Almacenamiento: conviene copiar el modelo a almacenamiento local; la carga desde NFS en frío tarda 4,19 s frente a 0,65 s en caliente.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Tipo | Formato / plataforma | Contexto o ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| euphon-vad-r.AXERA | VAD + turn-taking en streaming | axmodel para NPU AX650N | Ventanas de 20 ms | Apache-2.0 | Hugging Face (HY-2012) y GitHub |
| euphon-vad-r (tetiai) | VAD + turn-taking en streaming | Modelo base en Hugging Face; formato no disponible | no disponible | Apache-2.0 (heredada) | Hugging Face (tetiai) |
| Silero VAD | VAD en streaming | ONNX / PyTorch, CPU y GPU | Ventanas de 30 ms aprox. | MIT | Hugging Face / GitHub |
| WebRTC VAD | VAD clásico | C/C++, CPU | Tramas de 10/20/30 ms | BSD | Repositorio WebRTC |

La diferencia principal de euphon-vad-r.AXERA frente a detectores de voz genéricos es que no solo emite actividad de voz, sino también fin de turno, barge-in y backchannel, y que está compilado para ejecutarse en la NPU de un SoC concreto. No hay datos públicos en la información disponible que permitan comparar precisión o latencia con Silero VAD o WebRTC VAD.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la información disponible; al ser un detector de voz, su comportamiento puede variar según idioma, acento, ruido de fondo y calidad del micrófono, pero no se aportan evaluaciones al respecto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es la clasificación errónea de voz como ruido o de ruido como voz, y no se publican tasas de error.
- Dependencia de plataforma: el binario axmodel está compilado específicamente para AX650N / NPU1; no es portable a otras NPU ni a GPU sin recompilación con Pulsar2.
- Dependencia de software propietario: requiere el wheel `axengine` de AXERA-TECH y Python 3.10; no funciona con runtimes estándar como ONNX Runtime.
- Restricciones de licencia: el modelo y la lógica de eventos heredan Apache-2.0, que permite uso comercial con atribución y aviso de cambios; el código de conversión y despliegue de este repositorio tiene su propia licencia, cuyo texto no está completo en la información disponible.
- Caveat de producción: la carga desde NFS en frío tarda 4,19 s; en arranques de dispositivo conviene precargar el modelo o copiarlo a almacenamiento local. El margen de ~11 ms por ventana es ajustado si se añaden etapas adicionales en el mismo hilo de Python.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; no hay historial de uso ni validación por terceros.
- No se declaran idiomas soportados ni se publican métricas de precisión (por ejemplo, tasa de falsos positivos y falsos negativos) sobre conjuntos de evaluación estándar.

## Enlaces

- Hugging Face: https://huggingface.co/HY-2012/euphon-vad-r.AXERA
- Modelo base (tetiai/euphon-vad-r): https://huggingface.co/tetiai/euphon-vad-r
- GitHub del proyecto (código y scripts de conversión): https://github.com/ZY-2012/euphon-vad-r.AXERA
- Scripts de conversión: https://github.com/ZY-2012/euphon-vad-r.AXERA/tree/main/model_convert
- AXERA Platform: https://github.com/AXERA-TECH
- pyaxengine (releases): https://github.com/AXERA-TECH/pyaxengine/releases/latest
- Documentación de Pulsar2: https://pulsar2-docs.readthedocs.io/en/latest/pulsar2/introduction.html
- Audios de ejemplo: https://huggingface.co/HY-2012/euphon-vad-r.AXERA/resolve/main/samples/input_user.wav , https://huggingface.co/HY-2012/euphon-vad-r.AXERA/resolve/main/samples/input_agent.wav , https://huggingface.co/HY-2012/euphon-vad-r.AXERA/resolve/main/samples/conversation_user.wav , https://huggingface.co/HY-2012/euphon-vad-r.AXERA/resolve/main/samples/conversation_agent.wav , https://huggingface.co/HY-2012/euphon-vad-r.AXERA/resolve/main/samples/silence_6s.wav
