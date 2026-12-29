# mmalicki/mc-tiny-mfa-aligner

## Resumen

mc-tiny-mfa-aligner es un cabezal de alineamiento forzado (forced alignment) de 45.036 parametros desarrollado por el usuario mmalicki, disenado para predecir duraciones de fonemas en polaco dentro de un pipeline de sintesis de voz (text-to-speech). El modelo sustituye las duraciones generadas por Montreal Forced Aligner (MFA) en un modelo TTS entrenado desde cero con diez minutos de voz en polaco, y evalua si ello afecta a la inteligibilidad del audio sintetizado.

La arquitectura parte de un frontend congelado Conv2dSubsampling de TinyASR Polish (TelegramMessenger/TinyASR), que produce 192 canales a 50 Hz, seguido de un BiParaGRU de 64 unidades que predice dos clases de fonema adyacentes por fotograma (resolucion de 10 ms). El modelo solo predice duraciones para una secuencia de fonemas conocida y no necesita duraciones de referencia en sintesis.

Es relevante porque demuestra que un aligner aprendido de apenas 45.036 parametros puede igualar o superar ligeramente a MFA en inteligibilidad medida por CER/WER con un modelo TTS extremadamente pequeno, lo que abre la puerta a pipelines de TTS ligeros y autocontenidos en lenguas de recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontend Conv2dSubsampling congelado (TinyASR Polish) + BiParaGRU bidireccional de 64 unidades; prediccion de 2 clases de fonema por fotograma a 50 Hz |
| Parametros totales | 45.036 (cabezal alineador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa la utterance completa de forma bidireccional |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl (polaco) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt: align-4000.pt contiene estado del cabezal y vocabulario) |

## Arquitectura y entrenamiento

El alineador es un cabezal ligero superpuesto a un frontend congelado: el Conv2dSubsampling de TelegramMessenger/TinyASR Polish genera 192 canales a 50 Hz y un BiParaGRU de 64 unidades predice dos clases de fonema adyacentes por fotograma (10 ms). El entrenamiento usa entropia cruzada sobre 23.094 grabaciones del dataset MC Speech etiquetadas con MFA (dataset mmalicki/mc-speech-kanade), excluyendo textos de replay normalizados y de evaluacion. La decodificacion usa Viterbi monotono que permite duraciones nulas en los cortes de palabra; al ser bidireccional, el modelo emplea la utterance completa.

La evaluacion mide la diferencia absoluta media de fronteras (incluyendo pausas) sobre 586 grabaciones de replay unicas: 5,24 ms de media, 0,00 ms de mediana y 10,00 ms en el percentil 90, con acierto de posicion de token del 93,57%. En la comparativa del estudio, sustituir duraciones MFA por duraciones del estudiante reduce el CER de 18,50% a 16,28% y el WER de 34,34% a 31,59% (intervalo bootstrap del 95% para J menos R: -6,23 a +1,49 puntos porcentuales). No se documenta uso de RLHF ni DPO.

## Capacidades

- Alineamiento forzado de audio y transcripcion fonetica en polaco con resolucion de 10 ms.
- Prediccion de duraciones de fonemas para una secuencia de fonemas conocida (no realiza reconocimiento de voz general).
- Decodificacion de duraciones mediante Viterbi monotono con duraciones nulas permitidas en cortes de palabra.
- Operacion bidireccional sobre la utterance completa, aprovechando contexto futuro y pasado.
- Integracion en pipelines TTS como sustituto de MFA para la etapa de duraciones.
- Evaluacion indirecta de inteligibilidad mediante transcripcion con TinyASR (CER/WER como proxy).
- No soporta tool calling, agentes, vision, audio general ni modo de razonamiento.

## Casos de uso

- Generacion de voz polaca ligera: usar el alineador para fijar duraciones de fonemas en un TTS de pocos parametros sin depender de MFA en tiempo de sintesis, reduciendo el coste de despliegue en entornos embebidos.
- Investigacion en TTS de bajos recursos: replicar el experimento con diez minutos de audio para comparar estrategias de duracion (MFA frente a aligner aprendido) con CER/WER medidos por TinyASR.
- Etiquetado fonetico de corpus: producir alineamientos a nivel de fonema de 10 ms sobre grabaciones polacas para construir datasets de entrenamiento o evaluacion.
- Control de prosodia y ritmo: modificar las duraciones predichas manualmente antes de la sintesis para ajustar velocidad y pausas en locuciones.
- Replay y verificacion reproducible: ejecutar los scripts alinit.sh, pred.sh, alrun.sh y alpage.py con las semillas 73, 74 y 75 para reproducir los 36 checkpoints TTS y las seis evaluaciones ASR.
- Prototipado de voces clonadas o personalizadas: reutilizar el frontend y el tokenizador congelados para alinear nuevas grabaciones de un mismo locutor con el mismo esquema de fonemas.
- Evaluacion de calidad de pipelines TTS: medir el impacto de cambios en el alineador sobre la inteligibilidad del audio final usando CER y WER como metricas proxy.

## Benchmarks y rendimiento

| Metrica | R · MFA | J · Student |
|---|---:|---:|
| CER (80 prompts retenidos por semilla) | 18,50% | 16,28% |
| WER | 34,34% | 31,59% |
| Resultados ASR vacios (de 240) | 19 | 16 |
| Diferencia absoluta media de fronteras | no disponible | 5,24 ms |
| Diferencia absoluta mediana de fronteras | no disponible | 0,00 ms |
| Diferencia absoluta p90 de fronteras | no disponible | 10,00 ms |
| Acierto de posicion de token | no disponible | 93,57% |

Intervalo bootstrap del 95% para J menos R: -6,23 a +1,49 puntos porcentuales. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el cabezal tiene 45.036 parametros y el frontend TinyASR se descarga por separado, por lo que la huella deberia ser minima.
- GPU recomendadas: no disponible; el entorno de reproduccion exige PyTorch 2.8 con CUDA y Python 3.11, lo que sugiere uso de GPU NVIDIA.
- Cabe en GPU de consumo: previsiblemente si, dada la escala, aunque no hay requisitos explicitos publicados.
- Opciones de despliegue: inferencia con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo procesa la utterance completa de forma bidireccional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mc-tiny-mfa-aligner | 45.036 | utterance completa | 5,24 ms MAD, 93,57% token center | no disponible | Hugging Face |
| Montreal Forced Aligner (MFA) | no disponible | no disponible | usado como referencia (R · MFA) | no disponible | externo |
| TinyASR Polish | no disponible | no disponible | frontend congelado del pipeline | no disponible | TelegramMessenger/TinyASR |

## Limitaciones y advertencias

- El estudio cubre un unico locutor; la generalizacion a otras voces no esta demostrada.
- El tokenizador congelado fue destilado previamente sobre ese locutor, incluyendo muchas grabaciones de replay, lo que puede introducir sesgo.
- El modelo solo predice duraciones para una secuencia de fonemas conocida; no realiza reconocimiento fonetico autonomo.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- La evaluacion usa CER/WER de TinyASR como proxy de inteligibilidad, no juicios humanos.
- El intervalo de confianza de la mejora sobre MFA incluye el cero (-6,23 a +1,49 puntos), por lo que la ventaja no es concluyente.
- Requiere acceso a un decodificador auxiliar y a scripts de reproduccion no incluidos en el repo (solo copiar scripts y alpage.src).
- El repositorio ocupa 0,0 GB en Hugging Face y los artefactos pesados se distribuyen aparte (align-4000.pt, replays.zip).

## Enlaces

- Hugging Face: https://huggingface.co/mmalicki/mc-tiny-mfa-aligner
- Experimento original: https://huggingface.co/mmalicki/mc-online-ten-minute-e2e
- Dataset MC Speech: https://huggingface.co/datasets/czyzi0/the-mc-speech-dataset
- Etiquetas MFA: https://huggingface.co/datasets/mmalicki/mc-speech-kanade
- Frontend TinyASR Polish: https://huggingface.co/TelegramMessenger/TinyASR
