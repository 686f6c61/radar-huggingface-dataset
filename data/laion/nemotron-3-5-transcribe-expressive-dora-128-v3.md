# laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128-v3

## Resumen

`laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128-v3` es un adaptador PEFT DoRA de 58 MB entrenado sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B`, un transformer MoE de 30.000 millones de parametros totales con 4.000 millones activos. Lo desarrolla LAION y su proposito es convertir audio multihablante en bruto en un "guion de director" con marcas de tiempo: transcribe palabras con timestamps a nivel de palabra, segmenta turnos de hablante, anade descripciones de estilo vocal (tono, timbre, ritmo, emocion) y etiqueta vocalizaciones no verbales como risas, suspiros, sollozos, toses o bostezos.

El adaptador es una continuacion directa de la version v2 mediante aprendizaje por refuerzo on-policy (GRPO-RLVR) con cinco recompensas verificables. Su relevancia radica en que ataca tres fallos observados al escalar v2: exceso de "bursts" alucinados en audio limpio o con musica, degradacion en idiomas no europeos y deriva en los limites temporales de las vocalizaciones. La ficha se centra en el adaptador; el modelo base es el que aporta la arquitectura y la mayor parte de la capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT DoRA sobre transformer MoE (modelo base `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B`) |
| Parametros totales | 30B en el modelo base; adaptador DoRA de 58 MB (`r=128, alpha=256, use_dora=True`) |
| Parametros activos | 4B (modelo base, segun el sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos safetensors del adaptador) |
| Idiomas soportados | en, de, fr, es, nl, zh, ja, ko, ar, hi, ru, uk, fi, el, ur, kn, multilingual (17 codigos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el modelo base) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer MoE de 30B parametros totales y 4B activos. El adaptador en si es DoRA de rango 128 con alpha 256 y `use_dora=True`, con un tamano de 58 MB, disenado como drop-in compatible con la version v2: misma estructura de prompt, mismos perfiles de hablante solo-voz, mismos timestamps de palabra y compatibilidad con `EarsBurstGate`.

El entrenamiento es una continuacion on-policy con GRPO-RLVR desde `DoRA-128 v2`: 36 pasos con 240 rollouts paralelos por paso (8.640 rollouts totales), `kl_beta=0.08` y `lr=1.5e-5`. Optimiza cinco recompensas verificables: IoU temporal 1-D frente a limites exactos al milisegundo, MAE de duracion y coherencia entre la descripcion en prosa y la cabecera del burst, F1 sobre un conjunto canonico de 16 tipos de vocalizacion con supresion estricta de falsos positivos en negativos duros, fidelidad ASR verbatim multilingue con estructura valida de guion, y descriptividad acustica (pitch, sonoridad, timbre, matiz emocional y duracion). El componente `EARS-Medium` es una puerta acustica externa (`EarsBurstGate`) que verifica los bursts antes de emitirlos.

## Capacidades

- Reconocimiento automatico del habla multilingue en 17 idiomas, con timestamps a nivel de palabra en segundos.
- Diarizacion de hablantes con soporte de hablantes solapados (`Speaker N <start–end>`).
- Deteccion y descripcion de vocalizaciones no verbales: risa, carcajada, suspiro, jadeo, sollozo, tos, estornudo, carraspeo, gemido, tarareo, sorbo, bostezo, entre otras (conjunto canonico de 16).
- Generacion de "guion de director" con cinco capas alineadas: turnos de hablante, caption completo de perfil vocal, caption de segmento, palabras con timestamps y bursts vocales.
- Descripcion de estilo de entrega: pitch, timbre, ritmo y estado emocional percibido.
- Compatibilidad con `EarsBurstGate` para filtrar bursts cortos o alucinados.
- No se documentan capacidades de tool calling, agentes, vision ni audio de salida.

## Casos de uso

- Transcripcion de podcasts y entrevistas multihablante: el modelo segmenta turnos de hablante con solapamientos y anade timestamps por palabra, lo que permite generar subtitulos sincronizados y busqueda por fragmento con marcas temporales exactas.
- Analisis de audio expresivo para doblaje y actuacion: los captions de segmento y de perfil vocal describen tono, ritmo y emocion, utiles para guionizar o evaluar interpretaciones en produccion audiovisual.
- Indexacion de archivos de audio en almacenes masivos multilingues: v3 mejora la precision de bursts y la estabilidad de etiquetas en idiomas no europeos (zh, ja, ko, ar, hi, ru, uk, fi, el, ur, kn), lo que reduce falsos positivos al procesar corpus globales.
- Deteccion de eventos no verbales en atencion al cliente o call centers: los bursts etiquetados con inicio y fin permiten localizar risas, suspiros o sollozos en grabaciones y priorizar revisiones de calidad.
- Investigacion en paralinguistica y analisis emocional: la salida estructurada con descripciones acusticas y marcas al milisegundo sirve como anotacion automatica de corpus para estudios de habla expresiva.
- Control de calidad en pipelines de ASR: al comparar la transcripcion verbatim con las marcas de hablante y los bursts, se detectan segmentos mal reconocidos o audio con musica y ruido de fondo.
- Filtrado de negativos duros en colecciones de audio: la supresion de bursts en clips sin voz (musica, efectos) reduce el coste de limpieza manual en datasets de entrenamiento.

## Benchmarks y rendimiento

La model card no publica resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K, WER por idioma, etc.). Solo reporta comparaciones internas v3 frente a v2 en un conjunto de evaluacion propio:

| Comparacion | Resultado v3 vs v2 |
|---|---|
| Idiomas no europeos y regionales no vistos (8 idiomas), con EARS | 7–1 a favor de v3 (+0.75 global con gate) |
| Idiomas no europeos y regionales no vistos (8 idiomas), sin gate | 8–0 a favor de v3 |
| Negativos duros de musica/SFX, con gate | 4–2 a favor de v3 |
| Negativos duros de musica/SFX, sin gate | 5–0 a favor de v3 |
| Actuacion expresiva, con gate | 5–3 a favor de v3 |
| Inferencia sin gate (global) | 31–13–4 (70,5 % excluyendo empates) a favor de v3 |
| Clips sin bursts (cero bursts), sin gate | 13–0 a favor de v3 |
| Debates en ingles VoxConverse, con gate | 4–3–1 a favor de v2 (3,81 vs. 3,56) |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas comparaciones internas.

## Requisitos de hardware

- El adaptador pesa 58 MB, pero la inferencia requiere cargar el modelo base de 30B parametros totales y 4B activos.
- VRAM estimada: no disponible en la informacion proporcionada. Con 30B totales, en precision bf16 se situaria en torno a 60 GB solo de pesos; con cuantizacion de 8 bits o 4 bits bajaria sustancialmente, pero no hay cifras confirmadas.
- GPU recomendadas: no disponibles. Por tamano del modelo base, cabria esperar A100/H100 de 80 GB en bf16, y GPUs consumer de 24 GB solo con cuantizacion agresiva; no hay datos confirmados.
- Opciones de despliegue: el repo usa la libreria `peft`, por lo que se carga con `transformers` + `peft` sobre el modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128-v3` | Adaptador 58 MB sobre base 30B (4B activos) | no disponible | ASR expresivo con bursts, diarizacion y timestamps | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128-v2` | Adaptador 58 MB sobre el mismo base | no disponible | Version anterior, centrada en 5 idiomas europeos | apache-2.0 | Hugging Face |
| `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B` | 30B totales / 4B activos | no disponible | Modelo base de transcripcion | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros sistemas ASR (Whisper, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: requiere el modelo base `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B` y la libreria `peft`.
- En debates limpios en ingles (VoxConverse) con EARS activado, v2 obtiene una puntuacion ligeramente superior (3,81 frente a 3,56), por lo que v3 no domina en todos los escenarios.
- Sin la puerta `EarsBurstGate`, el modelo puede emitir micro-bursts o etiquetas fuera de los limites del clip; la model card recomienda el uso conjunto con EARS-Medium.
- Riesgo de alucinacion de vocalizaciones en audio limpio, musica o efectos de sonido, aunque v3 reduce los falsos positivos frente a v2.
- Los perfiles de hablante son "solo voz": la model card advierte de que no deben inventarse detalles de sala o estudio.
- Cobertura de idiomas desigual: el entrenamiento original de v2 se centro en en, de, fr, es y nl; los demas idiomas se evaluan como no vistos y su rendimiento puede ser inferior.
- No hay datos publicados de WER, latencia ni consumo de VRAM, lo que dificulta dimensionar despliegues en produccion.
- La licencia apache-2.0 del adaptador no cubre necesariamente la del modelo base; debe verificarse por separado antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso comunitario muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128-v3
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Version anterior v2: https://huggingface.co/laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128-v2
- Archivo `EarsBurstGate` referenciado en la model card: `ears_burst_gate.py` (en el repositorio del modelo)
