# icetomoyo/kvoice-turn-hybrid

## Resumen

`kvoice-turn-hybrid` (v0.2.1) es un detector de fin de turno (end-of-turn) en streaming para asistentes de voz en tiempo real, desarrollado por icetomoyo (KodaX-AI, Wei Zhang). Resuelve el problema de decidir cuando el usuario ha terminado de hablar en conversaciones bilingues chino-ingles, incluyendo cambio de codigo (code-switching), combinando un VAD neuronal (Silero VAD v5), un centinela GRU destilado a 50 Hz y un juez semantico basado en Whisper-Tiny con cuantizacion INT8 selectiva.

El modelo se distribuye como un paquete ONNX autonomo de 17,26 MB sin dependencias de PyTorch ni Transformers, con un coste de CPU de aproximadamente 0,50 CPU-s/min en un nucleo. Es relevante porque aborda un cuello de botella critico en asistentes de voz: la deteccion precisa de pausas sin disparar falsos positivos en silencio ni cortar al usuario durante autocorrecciones, con un rendimiento superior a alternativas como Smart Turn v3.2 o CueLight Nano en pruebas ciegas de 463 pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: VAD neuronal (Silero VAD v5) + GRU destilado a 50 Hz (sentinel) + Whisper-Tiny como juez semantico (selective INT8) |
| Parametros totales | no disponible (pesos distribuidos en tres ONNX; tamano total del bundle 17,26 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 8 s para el juez Whisper-Tiny; alimentacion en tramas de 20 ms (320 muestras float32 a 16 kHz) |
| Tipos de cuantizacion | FP32 (sentinel), INT8 selectivo (juez Whisper-Tiny), ONNX (VAD) |
| Idiomas soportados | Chino mandarin (zh), ingles (en) y cambio de codigo zh-en |
| Licencia | MPL-2.0 (copyleft a nivel de fichero) |
| Formato de pesos | ONNX (silero-vad.onnx, sentinel_b1_fp32.onnx, judge_a1_sel_int8.onnx) + whisper_mel_filters.bin + policy.json |

## Arquitectura y entrenamiento

La arquitectura es un pipeline hibrido en cascada disenado para inferencia en tiempo real. Primero, `silero-vad.onnx` (2,14 MB, MIT) detecta actividad de voz con un coste de 0,082 ms por trama de 32 ms. Sobre esa senal, un centinela GRU destilado a 50 Hz (`sentinel_b1_fp32.onnx`, 3,31 MB) filtra el 64,2% de las pausas antes de invocar al juez semantico. Solo cuando el centinela lo considera necesario se ejecuta `judge_a1_sel_int8.onnx` (11,75 MB), un Whisper-Tiny de 8 s con cuantizacion INT8 selectiva que decide semanticamente si el turno ha terminado, con una latencia mediana de 35,1 ms. Un filtro Mel Slaney exacto (201, 80) en float32 (`whisper_mel_filters.bin`) garantiza la consistencia del preprocesado.

Los datos de entrenamiento citados incluyen AISHELL-4 (Apache-2.0), smart-turn-data-v3.2-train (CC-BY-4.0) y AMI (CC-BY-4.0), sin datos ShareAlike, NonCommercial ni grabaciones privadas de usuarios. No se especifica el numero total de tokens ni si hubo RLHF o DPO; el modelo no es generativo, sino un clasificador de decision de turno. La innovacion tecnica principal es la cascada selectiva: el centinela evita ejecutar el juez en la mayoria de pausas, reduciendo el coste computacional a aproximadamente 0,50 CPU-s/min en un solo nucleo.

## Capacidades

- Deteccion de fin de turno (end-of-turn) en streaming con alimentacion de tramas de 20 ms a 16 kHz.
- Deteccion de actividad de voz (VAD) integrada mediante Silero VAD v5.
- Clasificacion semantica de pausas mediante juez Whisper-Tiny.
- Soporte bilingue chino-ingles y cambio de codigo (zh-en).
- Dos perfiles de politica configurables: `balanced` y `snappy_assistant` (para conversaciones 1 a 1 cercanas).
- Verificacion de integridad SHA-256 del bundle.
- Inferencia sin PyTorch ni Transformers (solo numpy y onnxruntime).
- Contratos de tensores documentados para Node.js, TypeScript, Rust y C++.
- Gestion de barge-in (interrupcion del usuario) y deteccion de reanudacion de habla durante la evaluacion.

## Casos de uso

- Asistentes de voz en tiempo real: el detector decide cuando el usuario ha terminado de hablar alimentando tramas de 20 ms al centinela GRU, que filtra el 64,2% de las pausas antes de invocar al juez semantico, reduciendo la latencia de respuesta del asistente.
- Atencion al cliente automatizada bilingue: con soporte zh-en y cambio de codigo, gestiona conversaciones multi-turno de usuarios que alternan mandarin e ingles, con una tasa de falso disparo en silencio del 0,0%.
- Sistemas de transcripcion en streaming: integrado con Whisper u otros ASR, segmenta el audio del usuario en turnos limpios, evitando cortes prematuros durante autocorrecciones (0/4 barge-in en autocorreccion mandarin frente a 3/4 de Smart Turn v3.2).
- Telefonia VoIP y centros de llamadas: el bundle de 17,26 MB y el coste de 0,50 CPU-s/min permiten desplegarlo en servidores modestos o dispositivos edge sin GPU, con latencia mediana del juez de 35,1 ms.
- Robots conversacionales y kioscos interactivos: el perfil `snappy_assistant` ofrece una espera media de 631,5 ms en conversaciones 1 a 1 con una tasa de barge-in del 4,13%, adecuado para interacciones cercanas.
- Integracion en pipelines CI/CD de audio: los vectores de verificacion dorados (`test_vectors.json`, tolerancia 1e-4) y la verificacion SHA-256 permiten validar regresiones en el comportamiento del detector de turnos.

## Benchmarks y rendimiento

| Metrica | kvoice-turn-hybrid | Smart Turn v3.2 | CueLight Nano |
|---|---:|---:|---:|
| Strict 463-Pair Blind AUC (Pair Acc) | 0,7862 (81,6%) | 0,6471 (65,3%) | 0,6123 (62,4%) |
| Strict Blind AUC — Mandarin (zh) | 0,7489 (+0,1575) | 0,5914 | 0,587 |
| Strict Blind AUC — English (en) | 0,8070 (+0,1280) | 0,6790 | 0,609 |
| Strict Blind AUC — Code-Switch (zh-en) | 0,7906 (+0,0216) | 0,7690 | 0,770 |
| External Human-AI Dialogue AUC (zh / Overall) | 0,9587 / 0,9712 | 0,9485 / 0,9777 | 0,701 / 0,930 |
| 26-Session Mean Wait / Early Endpoint (balanced) | 860,6 ms / 46,3% (4,4x) | 994,8 ms / 10,6% | 1010 ms / 6,0% |
| Close-Talk 1-on-1 (snappy_assistant) Wait / Barge-In | 631,5 / 434 ms · 4,13% BR | 776 / 832 ms · 8,26% BR | 714 / 832 ms |
| Mandarin Self-Correction Barge-In (KBot-rhythm) | 0 / 4 | 3 / 4 (>= 0,98) | 0 / 4 |
| Pure-Silence / Pause-Only False Trigger | 0,0% (PASS) | 23,3% (FAIL) | 0,0% |
| Bundle Size / CPU Cost (1T, incl. Silero VAD) | 17,26 MB / ~0,50 CPU-s/min | 8,28 MB / 0,30 | 1,46 MB / ~0,27 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (el bundle es exclusivamente ONNX sobre CPU; no requiere GPU).
- GPU recomendadas: no aplica; el modelo esta disenado para inferencia en CPU con un solo nucleo.
- Cabe en cualquier CPU consumer: el coste es de aproximadamente 0,50 CPU-s/min en un nucleo, con el VAD a 0,082 ms por trama de 32 ms y el juez a 35,1 ms de mediana.
- Opciones de despliegue: onnxruntime (Python con numpy, Node.js, TypeScript, Rust, C++); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador ONNX).
- Latencia y throughput: latencia mediana del juez semantico de 35,1 ms; el centinela descarta el 64,2% de las pausas sin invocar al juez.

## Comparativa con modelos similares

| Modelo | Tamano | Enfoque | Rendimiento clave (Strict Blind AUC) | Licencia |
|---|---|---|---|---|
| kvoice-turn-hybrid | 17,26 MB | VAD + GRU + Whisper-Tiny INT8 | 0,7862 (zh-en) | MPL-2.0 |
| Smart Turn v3.2 | 8,28 MB | Detector de turno | 0,6471 | no disponible |
| CueLight Nano | 1,46 MB | Detector de turno ligero | 0,6123 | no disponible |

`kvoice-turn-hybrid` supera a Smart Turn v3.2 y CueLight Nano en AUC ciega global (0,7862 frente a 0,6471 y 0,6123) y en las tres lenguas evaluadas, con especial ventaja en mandarin (+0,1575 sobre Smart Turn v3.2). A cambio, el bundle es mas grande (17,26 MB frente a 8,28 MB y 1,46 MB) y el coste de CPU es mayor (~0,50 CPU-s/min frente a 0,30 y ~0,27). En cambio de codigo la ventaja es mas moderada (+0,0216). En dialogo humano-IA externo, Smart Turn v3.2 obtiene un AUC global ligeramente superior (0,9777 frente a 0,9712), aunque kvoice-turn-hybrid gana en zh (0,9587 frente a 0,9485).

## Limitaciones y advertencias

- Solo soporta chino mandarin e ingles; no hay datos de rendimiento en otros idiomas.
- El modelo es un clasificador de decision de turno, no un generador de texto: no produce transcripciones ni respuestas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero el juez semantico puede clasificar mal pausas ambiguas; las metricas de AUC (0,7862 en prueba ciega) indican margen de error.
- La licencia MPL-2.0 impone copyleft a nivel de fichero: las modificaciones a ficheros existentes de KVoice deben compartirse bajo MPL-2.0; el embedding comercial cerrado esta permitido con atribucion.
- Requiere alimentar exactamente tramas de 20 ms (320 muestras float32 a 16 kHz en rango [-1, 1]); un preprocesado incorrecto degrada la deteccion.
- El perfil `balanced` tiene una tasa de early endpoint del 46,3%, lo que puede cortar al usuario en algunos casos; para conversaciones cercanas se recomienda `snappy_assistant`.
- No se han publicado datos de entrenamiento en numero de tokens ni detalles de ajuste fino (RLHF/DPO no aplican).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/icetomoyo/kvoice-turn-hybrid
- GitHub: https://github.com/icetomoyo/KVoice
- Guia de integracion: https://github.com/icetomoyo/KVoice/blob/main/experiments/turn-detection/KBOT_INTEGRATION_GUIDE.md
- ModelScope (espejo China): https://modelscope.cn/models/icetomoyo/kvoice-turn-hybrid
- Silero VAD (upstream): https://github.com/snakers4/silero-vad
- Whisper-Tiny (upstream): https://huggingface.co/openai/whisper-tiny
