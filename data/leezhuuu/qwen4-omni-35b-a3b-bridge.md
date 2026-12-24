# leezhuuu/Qwen4-Omni-35B-A3B-Bridge

## Resumen

Qwen4-Omni-35B-A3B-Bridge es un experimento comunitario de transplante de pesos que injerta el codificador de audio AuT (648M), el decodificador de audio Talker (3,32B MoE) y el vocoder Code2Wav (216M) de Qwen/Qwen3-Omni-30B-A3B-Instruct sobre el modelo Qwen/Qwen4-35B-A3B-FP8, que permanece congelado al 100 %. Lo desarrolla el usuario independiente leezhuuu y no se trata de un lanzamiento oficial de Alibaba/Qwen, sino de una alineacion de espacios vectoriales entre dos generaciones de modelos.

El repositorio publica unicamente los pesos puente entrenados (unos 236 MB, mas metadatos y muestras de audio hasta ~243 MB): una proyeccion de entrada de audio de 17,31M parametros, un LoRA de audio conmutable de 11,30M (r=16, alpha=32) y un puente de estado oculto de 16,79M que conecta la capa 20 de Qwen4 (4 flujos, 8192 dimensiones) con el espacio de 2048 dimensiones de Talker. La relevancia radica en que permite interaccion voz-vision-voz en tiempo real sobre una sola GPU, verificada en RTX PRO 6000 (96 GB) y H100 (80 GB), usando tan solo cuatro particiones oficiales (~8,5 GB) del modelo Omni en lugar de los 62 GB completos.

La arquitectura de Qwen4-35B-A3B-FP8 es un transformer MoE con 256 expertos FP8 y un codificador visual de 32x32 px/token; la dimension oculta de 2048 coincide de forma natural con la salida de AuT y la entrada de Talker, y la propia vocabulario de Qwen4 ya reserva los tokens `<|audio_start|>` (248070), `<|audio_end|>` (248071) y `<|audio_pad|>` (248076).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B-FP8 como base congelada) mas codificador de audio AuT, decodificador Talker (MoE) y vocoder causal Code2Wav; puentes de proyeccion MLP residual con RMS y gating acustico |
| Parametros totales | Qwen4-35B-A3B-FP8 (35B, segun nombre del modelo) mas AuT 648M, Talker 3,32B MoE y Code2Wav 216M; pesos puente nuevos: 17,31M + 11,30M + 16,79M = 45,40M |
| Parametros activos | No disponible (A3B indica MoE de ~3B activos en la base, sin desglose publicado para los modulos Omni) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (pesos originales de Qwen4) y BF16 (capas de atencion/lineales; LoRA y puentes); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | zh, en (entrenamiento de audio con WenetSpeech, ASCEND, LibriSpeech y FLEURS) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo; pesos puente `.pt` en PyTorch segun listado de archivos) |
| Tamano del repositorio | 0,3 GB (pesos puente ~236 MB, total ~243 MB) |
| Pipeline | any-to-any |

## Arquitectura y entrenamiento

El flujo de inferencia encadena seis etapas con bases congeladas: voz continua de 16 kHz → codificador AuT (12,5 Hz, salida 2048 dim) → puente de proyeccion de audio (17,31M, MLP residual con normalizacion RMS y gating acustico) → inyeccion en tokens especiales de audio de Qwen4 → paso por Qwen4-35B-A3B-FP8 congelado al 100 % (con LoRA de audio conmutable opcional de 11,30M, que representa el 0,03 %) → estado oculto de la capa 20 (4 flujos, 8192 dim) → puente de estado oculto (16,79M, pesos de plegado de 4 flujos [0,28, 0,21, 0,23, 0,28] → 2048 dim) → Talker 3,32B MoE con predictor de 5 capas y 16 codebooks → Code2Wav (216M) → audio 24 kHz en streaming con tres timbres (Chelsie, Ethan, Aiden).

El entrenamiento de alineacion auditiva emplea aproximadamente 169 horas de voz multilingue publica (WenetSpeech, ASCEND, LibriSpeech, FLEURS y muestras negativas de ruido ambiental), mas 2 314 pares de destilacion propia de Qwen4 en preguntas-respuestas de voz y 60 pares de vision-texto; los conjuntos de entrenamiento y evaluacion estan fisicamente aislados. La alineacion de emision usa 3 600 pares de destilacion entre estados ocultos de generaciones distintas con anclaje en 16 codebooks. La combinacion de pesos puente con LoRA conmutable permite desactivar la adaptacion (`disable_adapter()`) y recuperar exactamente el comportamiento original de Qwen4 para texto e imagen puros. La formacion completa de puentes se ejecuto sobre una RTX PRO 6000 (96 GB) y una H100 (80 GB) individuales.

## Capacidades

- Reconocimiento de voz en chino y chino-ingles (WenetSpeech, AISHELL-1, ASCEND) y en ingles (LibriSpeech), con salida de transcripcion y respuestas a preguntas habladas.
- Comprension conjunta de audio y vision: lectura de pantallas con contenido hablado (Unseen Screen Audio-Vision QA, 90 % de precision de anclaje visual y 0 % de repeticion).
- Generacion de voz end-to-end en 24 kHz en streaming, con tres timbres predefinidos (Chelsie, Ethan, Aiden).
- Preservacion verificada de capacidades nativas de Qwen4 (matematicas, codigo, logica, OCR de imagenes) al 100 % con LoRA de audio desactivado y activado.
- Sensibilidad prosodica: diferencias de F0 (~14,05 Hz) y RMS entre pares de emociones con el mismo texto, por encima del texto plano (0 Hz).
- Conversacion voz-a-voz y voz-vision-voz en un solo dispositivo GPU, con aversion a la repeticion (0 % en la prueba de guarda).
- Soporte multilingue limitado a zh y en; no se documentan function calling, agentes ni modo de razonamiento explicito (etiquetas think no mencionadas).

## Casos de uso

- Asistentes de voz en tiempo real: el flujo voz → Qwen4 → Talker con Code2Wav permitido en streaming 24 kHz puede integrarse en interfaces tipo centro de llamadas, ya que el diseno apunta a interaccion voz-vision-voz sobre una unica GPU y a respuesta simultanea con contexto de imagen.
- Accesibilidad para personas con discapacidad visual: el modelo combina OCR visual (conservado a pleno rendimiento tras el puente) con salida de voz en tres timbres, permitiendo leer en voz alta documentos o pantallas con el mismo modelo que atiende las preguntas del usuario.
- Transcripcion y analisis de reuniones en chino e ingles: con CER de 7,44 % en AISHELL-1, 9,49 % en WenetSpeech test_net y WER de 8,44 % en LibriSpeech test-other, el modelo puede transcribir audio y responder preguntas sobre el contenido sin modelos separados de ASR y LLM.
- Evaluacion de modelos y reproducción de investigacion: los scripts de entrenamiento e inferencia del repositorio GitHub permiten reproducir la alineacion de espacios vectoriales entre generaciones de modelos con datos de voz publicos; util para estudios sobre transferencia de modulos Omni sin reentrenar la base.
- Integracion en pipelines de desarrollo con requisitos de privacidad: el despliegue se puede hacer en GPU propia (RTX PRO 6000 o H100) cargando solo cuatro particiones de Qwen3-Omni (~8,5 GB), lo que reduce la huella de almacenamiento y evita el trafico a APIs externas.
- Experimentos de voz con estado de animo: la sensibilidad medida en F0 y RMS permite usarlo en prototipos de lectura expresiva o adaptacion de tono segun el contexto, aunque las metricas publicadas no garantizan calidad subjetiva en produccion.
- Benchmarking interno de modelos Omni: los informes JSON de evaluacion (`eval_reports/*.json`) y el conjunto de pruebas whisper-large-v3-turbo pueden emplearse como referencia para comparar sistemas propios de ASR y TTS en mixed-language chino-ingles.

## Benchmarks y rendimiento

Los resultados provienen de las pruebas cero-fuga publicadas por el autor con conjuntos de entrenamiento y evaluacion aislados:

| Evaluacion | Conjunto | Muestras | Metrica | Resultado |
|---|---|---|---|---|
| Voz en chino (red) | WenetSpeech test_net | 150 | CER ↓ | 9,49 % |
| Voz en chino (reunion) | WenetSpeech test_meeting | 150 | CER ↓ | 12,73 % |
| Voz estandar china | AISHELL-1 test | 150 | CER ↓ | 7,44 % |
| Ingles con ruido | LibriSpeech test-other | 150 | WER ↓ | 8,44 % |
| Code-switching zh-en | ASCEND test | 150 | MER ↓ | 19,56 % |
| QA audio-vision en pantalla | Unseen Screen Audio-Vision QA | 10 | Precision visual ↑ / repeticion ↓ | 90,0 % / 0,0 % |
| Retencion base (LoRA off) | matematicas/codigo/logica/OCR | 10 | Pass ↑ | 100,0 % (10/10) |
| Retencion base (LoRA on) | matematicas/codigo/logica/OCR | 10 | Pass ↑ | 100,0 % (10/10) |

Comparativa de variantes del puente de audio (60 muestras de validacion cada una):

| Version | CER zh ↓ | MER zh-en ↓ | WER en ↓ | Repeticion QA ↓ | Precision QA ↑ |
|---|---|---|---|---|---|
| Proyeccion pura sin LoRA (`stage1a_proj_only`) | 2,70 % | 11,87 % | 3,59 % | no disponible | no disponible |
| Recomendada (proyeccion + LoRA conmutable + guarda anti-repeticion) | 2,84 % | 10,73 % | 3,25 % | 0,0 % | 100 % (6/6) |

Evaluacion de la emision (retrotraduccion con whisper-large-v3-turbo):

| Evaluacion | Muestras | Linea base de texto | Puente de capa 20 (recomendada) |
|---|---|---|---|
| Voz de entrada hasta voz de salida, MER ↓ | 12 (3 timbres) | 6,47 % (1 con ruido) | 0,65 % (0 con ruido) |
| Misma prueba en code-switching zh-en, MER ↓ | 7 | 8,78 % | 0,00 % |
| Lectura de texto en 3 timbres, MER ↓ | 24 | 3,63 % | 3,63 % |
| Desviacion media de F0 con distinta emocion | 6 pares | 0,00 Hz | 14,05 Hz |

## Requisitos de hardware

- La base Qwen4-35B-A3B-FP8 ocupa, segun el profesional, 62 GB completos en formato original; los puentes nuevos suman ~236 MB y el resto de modulos Omni se cargan por particiones desde Qwen3-Omni (~8,5 GB de cuatro shards).
- GPU recomendadas para inferencia completa: RTX PRO 6000 (96 GB) y H100 (80 GB), que son las plataformas donde el autor verifico el funcionamiento.
- VRAM estimada: no publicada de forma individual; por composicion de pesos, un despliegue con la base en FP8 y los modulos Omni completos requiere del orden de 50-70 GB, por lo que no cabe en GPU de consumo como RTX 4090 (24 GB); no se documenta ninguna ruta de cuantizacion para reducirla.
- Formato de pesos: no hay versiones GGUF ni AWQ/GPTQ descritas, de modo que llama.cpp/Ollama no son opciones documentadas.
- Despliegue: el repositorio GitHub leezhuuuuu/Qwen4-Omni incluye envoltorio de inferencia, scripts de descarga de particiones, benchmark propio y servicio en streaming; no se documentan integraciones con vLLM, TGI ni SGLang.
- Latencia y throughput: el autor describe interaccion de voz en tiempo real y audio de salida a 24 kHz, pero no se publican valores numericos de latencia (TTFT, tiempo real factor) ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-Omni-35B-A3B-Bridge (este) | 35B base + puentes 45,4M + Omni ~4,2B | no disponible | Voz-voz y voz-vision-voz sobre Qwen4 congelado | Apache 2.0 (pesos puente) | HF y GitHub comunitario |
| Qwen3-Omni-30B-A3B-Instruct | 30B MoE | no disponible | Omni nativo oficial (audio, vision, texto) | no detallada en la informacion | Hugging Face (oficial) |
| Qwen4-35B-A3B-FP8 | 35B MoE FP8 | no disponible | Texto e imagen; sin audio nativo | no detallada en la informacion | Hugging Face (oficial) |

No se dispone de comparativas con otros sistemas de voz-vision-voz en la informacion proporcionada.

## Limitaciones y advertencias

- Es un experimento comunitario, no oficial de Alibaba/Qwen; no hay garantia de soporte ni de mantenimiento.
- Los idiomas de evaluacion se limitan a chino e ingles, con peor resultado en code-switching (MER 19,56 %) y en reunion (CER 12,73 %); el rendimiento en espanol u otras lenguas no esta documentado.
- El sistema necesita cargar Qwen4-35B-A3B-FP8 y cuatro particiones oficiales de Qwen3-Omni; estimar VRAM de forma conservadora y no asumir ejecucion en GPU de consumo sin pruebas.
- La identificacion del puente (`cp1_aut_qwen4`, `cp2_talker_bridge`) y de los pesos `*.pt` exige confiar en archivos binarios externos, hecho relevante para produccion y revision de seguridad.
- La LoRA de audio puede activarse antes de procesar peticiones de texto puro o de imagen; aunque el autor reporta retencion del 100 % de la base en ambos modos, conviene desactivarla (`disable_adapter()`) para texto e imagen puros.
- Hay riesgo de alucinacion y de contenido incorrecto en preguntas de voz; las metricas de QA y repeticion se basan en conjuntos pequeños (6 a 12 muestras en varias evaluaciones), lo que limita su interpretacion estadistica.
- No existen datos sobre sesgos demograficos, idiomaticos o de genero en la voz sintetizada.
- Sin cuantizacion documentada, no hay ruta de despliegue en entornos con menos de ~40-70 GB de VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/leezhuuu/Qwen4-Omni-35B-A3B-Bridge
- Codigo de inferencia y entrenamiento: https://github.com/leezhuuuuu/Qwen4-Omni
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo Omni origen de auT, Talker y Code2Wav: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Informes de evaluacion en el propio repositorio: `eval_reports/speech_benchmarks_eval.json`, `eval_reports/multimodal_and_iq_guard_eval.json`, `eval_reports/talker_omni_eval.json`, `eval_reports/prosody_sensitivity_eval.json` (esten en la raiz del repo HF)
- Muestras de audio: `audio_samples/*.wav` en el repositorio
