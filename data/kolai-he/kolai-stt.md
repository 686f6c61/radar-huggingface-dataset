# kolai-he/KolAI-STT

## Resumen

KolAI-STT es un modelo de reconocimiento automatico del habla (ASR) en hebreo desarrollado por kolai-he, obtenido por fine-tuning de `ivrit-ai/whisper-large-v3-turbo` sobre llamadas telefonicas reales de 8 kHz. Resuelve el problema especifico de transcribir audio telefonico de baja calidad (buzon de voz, dictados, respuestas y comandos de voz cortos), un regimen donde los modelos Whisper genericos degradan su precision de forma notable.

El modelo se distribuye en formato CTranslate2 en float16 (~1,6 GB) y esta pensado para ejecutarse con faster-whisper, de modo que la misma version (v16A85) utilizada en produccion es la publicada en abierto. Incluye una mezcla de pesos 85% fine-tuned / 15% base para preservar generalizacion fuera de dominio, y la version actual reduce los errores de caracteres en llamadas reales entre un 14% y un 33% respecto a la version anterior v11.

Su relevancia actual radica en que cubre un nicho poco atendido (ASR hebreo telefonico de 8 kHz) con una licencia permisiva Apache-2.0, un modelo base ampliamente conocido y metricas publicas comparadas frente al modelo base oficial de ivrit.ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer), convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio Whisper de 30 s; el autor recomienda `without_timestamps=True` en clips de hasta 28 s) |
| Tipos de cuantizacion | float16 (CTranslate2); otras cuantizaciones via CTranslate2 no documentadas en la informacion disponible |
| Idiomas soportados | he (hebreo) |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (`model.bin`, ~1,6 GB, float16) y `tokenizer.json`, `vocabulary.json`, `config.json`, `preprocessor_config.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3-turbo (encoder-decoder transformer especializado en reconocimiento del habla) y parte de los pesos de `ivrit-ai/whisper-large-v3-turbo`. El autor aplica un fine-tuning dirigido a audio telefonico real de 8 kHz, seguido de una mezcla de pesos consistente en 85% modelo fine-tuned y 15% modelo base, para no perder generalizacion en dominios fuera del conjunto de entrenamiento telefonico.

El entrenamiento se realizo con aproximadamente 110 horas de audio telefonico hebreo real (dictados de buzon de voz, respuestas, comandos de voz y clips de silencio), con revision de calidad de etiquetas y sin datos de clientes liberados: solo se publican los pesos resultantes bajo Apache-2.0. No se documentan en la informacion disponible las tecnicas de alineacion (RLHF/DPO) ni el uso de decodificacion especulativa; el autor recomienda parametros concretos de decodificacion (`beam_size=5`, `vad_filter=True`, `temperature=0.0`, `condition_on_previous_text=False`) para reproducir los resultados medidos.

## Capacidades

- Reconocimiento automatico del habla en hebreo sobre audio telefonico de 8 kHz (buzon de voz, dictados, respuestas y comandos de voz cortos).
- Manejo especifico de silencios y ruido de linea: en 200 clips de ruido o silencio puro no se produjeron transcripciones inventadas.
- Gestion de puntuacion y de marcas de salto de linea habladas (`מעבר שורה`), cuya tasa de acierto sube del 55% al 99,1% en la version v16A85 frente a v11.
- Compatible con faster-whisper y CTranslate2, con soporte de filtro VAD (`vad_filter=True`) y decodificacion por haz (`beam_size`).
- Funciona en clips largos (dictados de mas de 30 s) y en clips cortos (llamadas de menos de 10 s y comandos breves).
- No se documentan capacidades de vision, audio general, tool calling ni agentes: la informacion disponible se limita a ASR.

## Casos de uso

- Transcripcion de buzon de voz: el modelo esta entrenado expresamente sobre dictados de buzon de voz a 8 kHz, por lo que transcribe mensajes largos (incluidas grabaciones de mas de 30 s) con un CER del 3,47% en el conjunto de prueba de dictados largos del autor.
- Comandos de voz cortos en IVR: en llamadas de menos de 10 s con telefonos no vistos reduce el CER al 2,91% con cero alucinaciones, lo que lo hace adecuado para desviar llamadas y respuestas de menu.
- Atencion al cliente telefonica automatizada: integrado mediante faster-whisper en un pipeline de transcripcion en tiempo cercano con VAD, permite convertir llamadas reales a texto para analitica o asistencia al agente.
- Generacion de actas y resumenes de llamadas: la mejora en puntuacion y en marcas de salto de linea habladas (99,1% de acierto) facilita pasar la transcripcion a un modelo de lenguaje para resumir conversaciones.
- Sistemas de accesibilidad para hablantes de hebreo: dictado telefónico o de voz convertido a texto con pesos Apache-2.0 y despliegue local sin dependencia de servicios en la nube.
- Filtrado de ruido y silencios en produccion: los 200 clips de ruido de linea y silencio sin transcripciones inventadas permiten usarlo como etapa previa de deteccion de llamadas vacias o buzoneos sin mensaje.
- Transcripcion de audios de WhatsApp y llamadas simuladas a 8 kHz: en los benchmarks publicos `eval-d1`, `eval-whatsapp` y FLEURS he_il obtiene WER de 7,01%, 8,51% y 20,80% respectivamente, por lo que sirve para evaluar y desplegar ASR en audios de mensajeria de baja calidad.

## Benchmarks y rendimiento

Resultados medidos el 2026-12-28 con los mismos ajustes (`beam_size=5`, `vad_filter=True`, `temperature=0.0`) en todos los modelos.

Benchmarks publicos con evaluacion humana (simulacion telefonica a 8 kHz):

| Benchmark | Clips | ivrit.ai turbo oficial | v11 anterior | KolAI-STT (v16A85) |
|---|---:|---:|---:|---:|
| `ivrit-ai/eval-d1` (8 kHz) WER | 71 | 7,22% | 7,22% | 7,01% |
| `ivrit-ai/eval-whatsapp` WER | 54 | no disponible | 9,09% | 8,51% |
| `google/fleurs` he_il (8 kHz) WER | 792 | no disponible | 21,89% | 20,80% |

Llamadas telefonicas reales a 8 kHz (conjuntos privados de test, interlocutores no vistos):

| Conjunto de test | Clips | v11 anterior | KolAI-STT (v16A85) | Cambio frente a v11 |
|---|---:|---:|---:|---:|
| Auditoria de produccion en GPU (modo solo texto) CER | 438 | 4,45% | 3,06% | -31% |
| Dictados largos (> 30 s) CER | 515 | 5,15% | 3,47% | -33% |
| Comandos de voz cortos WER | 372 | 18,29% | 14,53% | -21% |
| Dictados recientes held-out WER | 445 | 8,34% | 7,09% | -15% |
| Llamadas cortas (< 10 s, 500 telefonos no vistos) CER | 864 | 3,37% | 2,91% | -14% (p = 0,0015, 0 alucinaciones) |
| Ruido de linea / silencios puros | 200 | 0 inventados | 0 inventados | no aplica |

Los conjuntos privados de llamadas telefonicas no estan publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en float16 para los pesos (~1,6 GB); con margen de trabajo, el autor indica que funciona con holgura en una GPU de 12 GB.
- GPU recomendadas: el autor reporta ejecucion fluida en una RTX 3060 de 12 GB, con un tiempo de carga de ~0,99 s. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al menos en RTX 3060 de 12 GB segun el autor; no se detalla en GPUs con 8 GB o menos.
- Opciones de despliegue: faster-whisper sobre CTranslate2 (ruta oficial, con parametros `device="cuda"`, `compute_type="float16"`), servidor autoalojado HebSTT del autor y demo publica en Google Colab.
- Latencia y throughput: no disponible de forma numerica; el autor comenta que pasar `without_timestamps=True` en clips de hasta 28 s acelera la inferencia unas 1,5 veces. El tiempo de carga medido es de ~0,99 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en hebreo telefonico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KolAI-STT (v16A85) | no disponible (deriva de whisper-large-v3-turbo) | ventana de audio de 30 s | WER 7,01% en `eval-d1`, CER 3,06% en auditoria telefonica | Apache-2.0 | Hugging Face (CTranslate2) |
| `ivrit-ai/whisper-large-v3-turbo` | no disponible | ventana de audio de 30 s | WER 7,22% en `eval-d1`; sin datos reportados en el resto de conjuntos | no disponible en la ficha | Hugging Face |
| KolAI-STT v11 (version anterior) | no disponible | ventana de audio de 30 s | WER 7,22% en `eval-d1`, CER 4,45% en auditoria telefonica | Apache-2.0 | reemplazada por v16A85 |

## Limitaciones y advertencias

- Modelo monoidioma: solo soporta hebreo (`he`); no esta entrenado ni evaluado para otros idiomas.
- Especializado en audio telefonico a 8 kHz: su comportamiento en audio de banda ancha (16 kHz o superior) no se reporta en la informacion disponible, y el fine-tuning sobre datos telefonicos puede degradar ligeramente otros dominios, motivo por el que el autor mezcla un 15% del modelo base.
- Los conjuntos privados de llamadas reales no se han publicado, por lo que las mejoras del 14%-33% en CER frente a v11 no son verificables de forma independiente.
- Rendimiento aun moderado en algunos escenarios: WER del 20,80% en FLEURS he_il a 8 kHz y del 14,53% en comandos de voz cortos, lo que exige revision o post-procesado en tareas sensibles.
- No se documentan analisis de sesgos por acento, edad, genero ni ruido de fondo, ni evaluaciones de alucinacion fuera de los 200 clips de silencio y ruido.
- La model card no detalla la composicion exacta del dataset de entrenamiento ni los parametros totales o activos, lo que limita la reproducibilidad del entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `ivrit-ai/whisper-large-v3-turbo`, cuya licencia no figura en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kolai-he/KolAI-STT
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Servidor autoalojado HebSTT: https://github.com/showf68/hebstt
- Demo en Google Colab: https://colab.research.google.com/github/showf68/hebstt/blob/main/colab/HebSTT_demo.ipynb
- Modelo KolAI-Nikud (G2P / nikud hebreo, ONNX, Apache-2.0): https://huggingface.co/kolai-he/KolAI-Nikud
- Modelo KolAI-Voice (estilo de voz hebreo, MIT): https://huggingface.co/kolai-he/KolAI-Voice
- Portal del proyecto: https://showf68.github.io/
