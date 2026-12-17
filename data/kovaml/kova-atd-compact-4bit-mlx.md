# KovaML/Kova-ATD-Compact-4bit-MLX

## Resumen

Kova-ATD-Compact-4bit-MLX es un modelo especializado en deteccion de actividad de voz (VAD) y deteccion de turnos de conversacion (turn detection), desarrollado por KovaML como adaptacion del modelo base Fish Audio Realtime1-Mini-ATD. Su proposito es detectar de forma causal, en tiempo real y con baja latencia cuando el usuario ha terminado de hablar, cuando interrumpe (barge-in) o cuando emite senales de confirmacion (backchannels), tarea critica en agentes de voz conversacionales.

La aportacion principal es la reduccion drastica de huella: elimina el backbone de lenguaje del modelo original, cuantiza a 4 bits el codificador de audio de 32 capas y anade una cabeza de lectura causal ligera, pasando de 9,73 GB (BF16 original) a 381 MB en disco, y de 7.707 MB a 687 MB de RAM pico en un flujo de 1.100 fragmentos. Esta optimizacion lo hace viable en Macs con Apple Silicon bajo un presupuesto de 1 GB de memoria.

El modelo esta orientado a despliegue local en Apple Silicon mediante la libreria MLX, soporta rusos e ingles, y se publica bajo la Fish Audio Community License v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio en streaming de 32 capas (transformer) cuantizado a 4 bits + cabeza de lectura causal dual (DualReadout) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante fija de 3 segundos de audio; procesamiento en fragmentos de 320 ms sin KV cache creciente |
| Tipos de cuantizacion | 4-bit affine MLX (group_size=64) en las capas lineales del codificador |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Fish Audio Community License v1.1 (license: other) |
| Formato de pesos | MLX (libreria mlx, orientado a Apple Silicon) |

## Arquitectura y entrenamiento

El modelo conserva las 32 capas del codificador de audio en streaming de Fish Audio, con sus capas lineales cuantizadas a 4 bits mediante cuantizacion affine de MLX con group_size=64. Se han eliminado el backbone de lenguaje, el vocabulario y las proyecciones audio-a-texto del modelo original. Sobre los estados ocultos normalizados de las capas 12, 22 y 32 del codificador, dos clasificadores temporales estrictamente causales (DualReadout, 10,9 MB en disco) operan sobre una ventana deslizante fija de 3 segundos y promedian sus logits. El audio se procesa en fragmentos de 320 ms sin acceso a frames futuros y sin KV cache creciente.

La cabeza de lectura se entreno sobre corpus abiertos en ruso e ingles (YO-CPT-ru y LibriSpeech) mezclados con turnos de dialogo sintetizados localmente: 3.200 ejemplos para el primer clasificador y 5.760 para el segundo. La maquina de estados retrasa la confirmacion de un backchannel hasta que cesa el habla y vuelve a comprobar la intencion si el habla continua, evitando que confirmaciones cortas seguidas de una orden (por ejemplo, "uh-huh... wait, cancel") recorten el inicio de la peticion. No se indica el uso de RLHF o DPO.

## Capacidades

- Deteccion de actividad de voz (VAD) en streaming y de forma causal, en fragmentos de 320 ms.
- Deteccion de turnos de conversacion: inicio y fin de turno del usuario.
- Deteccion de interrupciones (barge-in) con senalizacion programatica del estado de reproduccion del asistente mediante el flag `playing`.
- Deteccion de backchannels (confirmaciones como "uh-huh") sin falsos cortes de turno.
- Clasificacion de pausas intra-frase para decidir si una pausa implica fin de turno.
- Soporte multilingue limitado a ruso e ingles.
- Sin soporte de generacion de texto, vision, audio generativo ni tool calling: es un modelo discriminativo de deteccion, no generativo.

## Casos de uso

- Agentes de voz conversacionales en tiempo real: el modelo decide cuando el usuario ha terminado de hablar para que el asistente responda, con latencia mediana de 9,25 ms en el flujo de 1.100 fragmentos, muy por debajo del presupuesto de 320 ms por fragmento.
- Gestion de interrupciones (barge-in) en asistentes de voz: permite que el usuario interrumpa al asistente con latencia mediana de 704 ms desde el inicio del habla, con 24/24 aciertos en las pruebas de interrupciones con inicio intacto.
- Aplicaciones locales en Mac con Apple Silicon: el consumo pico de 687-838 MB de RAM permite ejecutar la deteccion de turnos junto a otros componentes del asistente en equipos con memoria unificada limitada.
- Transcripcion y diarizacion de reuniones: la deteccion de fin de turno y de backchannels ayuda a segmentar correctamente el audio antes de pasarlo a un ASR, evitando cortes prematuros en confirmaciones.
- Telefonia y atencion al cliente automatizada: el modelo distingue pausas intra-frase de pausas de fin de turno (0/12 cortes en pausas de 0,6 s, 12/12 en pausas de 2,0 s en las pruebas), lo que reduce respuestas prematuras del bot.
- Pipelines de voz en produccion con presupuesto de memoria estricto: la eliminacion del backbone de lenguaje y la cuantizacion a 4 bits reducen el tamano en disco de 9,73 GB a 381 MB, facilitando el empaquetado y despliegue en entornos locales.
- Deteccion de ruido sin falsos inicios: en la prueba de 158 clips, 20/20 aciertos en ruido sin falso inicio, util para activacion por voz en entornos con ruido ambiental.

## Benchmarks y rendimiento

| Benchmark | Full 4-bit Fish ATD | Kova-ATD-Compact-4bit-MLX |
|---|---:|---:|
| Referencia corta de Fish (`sample_speech.wav`) | 26 / 26 | 26 / 26 |
| Referencia larga de Fish (`sample_multiturn.wav`) | 107 / 107 | 98 / 107 |
| 108 pruebas core · ordenes simples intactas | 24 / 24 | 24 / 24 |
| 108 pruebas core · interrupciones con inicio intacto | 20 / 24 | 24 / 24 |
| 108 pruebas core · backchannels sin falso corte | 20 / 24 | 23 / 24 |
| 108 pruebas core · etiqueta explicita de backchannel | 13 / 24 | 23 / 24 |
| Latencia de interrupcion desde inicio del habla (mediana / p95) | 969 / 992 ms | 704 / 1.081 ms |
| Pausa intra-frase 0,6 s / 1,2 s / 2,0 s | 12/12 · 0/12 · 0/12 | 12/12 · 0/12 · 0/12 |
| Test de 158 clips · turno humano intacto | 73 / 80 | 78 / 80 |
| Test de 158 clips · interrupciones cortas | 25 / 30 | 26 / 30 |
| Test de 158 clips · backchannels sin falso corte | 10 / 28 | 23 / 28 |
| Test de 158 clips · ruido sin falso inicio | 20 / 20 | 20 / 20 |
| Test de 156 clips · turno humano intacto | 53 / 60 | 58 / 60 |
| Test de 156 clips · interrupciones | 38 / 48 | 43 / 48 |
| Test de 156 clips · backchannels sin falso corte | 27 / 48 | 33 / 48 |
| 72 transiciones backchannel-a-peticion sin pausa | 54 / 72 | 58 / 72 (0 inicios recortados) |

Datos de memoria y latencia por variante:

| Variante | Tamano en disco | RAM pico del proceso | Latencia por paso (mediana / max) |
|---|---:|---:|---:|
| Original Realtime1-Mini-ATD (BF16) | 9,73 GB | 9.870 MB | 54,8-67,8 ms |
| Full 4-bit MLX (cache por defecto, 1.100 pasos) | 3,67 GB | 7.707 MB | 26,0 / 111,2 ms |
| Full 4-bit MLX (cache limitada a 16 MiB, 1.100 pasos) | 3,67 GB | 4.388 MB | 24,6 / 111,6 ms |
| Kova-ATD-Compact-4bit-MLX (1.100 pasos) | 381 MB | 687 MB | 9,25 / 11,38 ms |
| Kova-ATD-Compact-4bit-MLX (6 min 40 s a ritmo real) | 381 MB | 735 MB | 22,22 / 48,48 ms |
| Kova-ATD-Compact-4bit-MLX (1 hora, 11.250 pasos) | 381 MB | 838 MB | 15,31 / 51,85 ms |

Medido en un MacBook Pro con Apple M5 Pro (64 GB de memoria unificada, macOS 26.7.1). En los 11.250 fragmentos del flujo acelerado de una hora y los 1.250 del flujo a ritmo real, 0 pasos superaron el presupuesto de 320 ms por fragmento. En la referencia larga de Fish, el modelo compacto encontro los 3 inicios y los 3 finales de turno; las 9 diferencias son reacciones mas tempranas y marcadores de fin anticipados.

## Requisitos de hardware

- VRAM/RAM estimada: 687 MB de RAM pico del proceso en un flujo de 1.100 fragmentos; 735 MB en un flujo a ritmo real de 6 min 40 s; 838 MB en un flujo de una hora con 11.250 pasos. Incluye Python, MLX, arranque y warm-up, excluyendo la cache de paginas de macOS.
- GPU recomendadas: Apple Silicon con memoria unificada; las mediciones se realizaron en un Apple M5 Pro con 64 GB. No se proporcionan datos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon dentro de un presupuesto de 1 GB de memoria.
- Opciones de despliegue: libreria MLX (requisito del formato de pesos). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 9,25 ms y maxima de 11,38 ms por fragmento en el flujo de 1.100 pasos; 22,22 ms mediana y 48,48 ms maxima en el flujo a ritmo real; 15,31 ms mediana y 51,85 ms maxima en el flujo de una hora. Ningun paso supero los 320 ms.

## Comparativa con modelos similares

| Modelo | Tamano en disco | RAM pico | Licencia | Idiomas | Disponibilidad |
|---|---:|---:|---|---|---|
| Kova-ATD-Compact-4bit-MLX | 381 MB | 687 MB (1.100 pasos) | Fish Audio Community License v1.1 | ru, en | Hugging Face, formato MLX |
| Fish Audio Realtime1-Mini-ATD (BF16) | 9,73 GB | 9.870 MB | no disponible | no disponible | Hugging Face |
| Full 4-bit MLX de Fish ATD | 3,67 GB | 7.707 MB (cache por defecto) | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de deteccion de turnos en la informacion proporcionada.

## Limitaciones y advertencias

- Sin clase de hablante de terceros: a diferencia del modelo completo de Fish ATD, esta version compacta no emite la etiqueta `<|background_third_party|>` para separar hablantes de fondo del usuario principal.
- Pausas largas intra-frase: las pausas de 1,2 s o mas dentro de una frase siguen dividiendo el enunciado en dos turnos (0/12 mantenidos enteros, igual que el modelo original).
- Confirmaciones largas: en el conjunto de 156 clips, las frases de backchannel mas largas siguen causando falsos cortes (15 casos, segun el texto truncado de la model card).
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica como modelo generativo, pero puede producir falsos inicios o falsos cortes de turno en condiciones de audio no cubiertas por los conjuntos de prueba.
- Limitaciones de idioma: solo ruso e ingles.
- Restricciones de licencia: Fish Audio Community License v1.1; deben revisarse sus terminos antes de uso comercial.
- Caveats de produccion: la senalizacion del estado de reproduccion del asistente se realizo programaticamente mediante el flag `playing` sin eco acustico de altavoces; en produccion con eco real el comportamiento puede diferir. Los conjuntos de 158 y 156 clips se excluyeron del entrenamiento, pero sus puntuaciones agregadas se usaron para seleccionar los umbrales de la maquina de estados. En las 108 pruebas core, dos voces pronunciaron 27 frases con dos desplazamientos de inicio, por lo que las frases repetidas no son independientes.

## Enlaces

- Hugging Face: https://huggingface.co/KovaML/Kova-ATD-Compact-4bit-MLX
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-atd
- Dataset YO-CPT-ru: https://huggingface.co/datasets/NCSpeech/YO-CPT-ru
- Dataset LibriSpeech: https://www.openslr.org/12/
