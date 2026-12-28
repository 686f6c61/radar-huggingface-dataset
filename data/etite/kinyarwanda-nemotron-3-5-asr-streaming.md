# etite/kinyarwanda-nemotron-3.5-asr-streaming

## Resumen

Kinyarwanda Nemotron 3.5 ASR Streaming es un modelo de reconocimiento automático del habla (ASR) en modo streaming para kinyarwanda, desarrollado por ETITE Ltd. a partir del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b`. Resuelve la transcripción de audio en tiempo real: procesa el audio por fragmentos a medida que llega, en lugar de esperar a la grabación completa, lo que permite subtitulado en vivo y atención telefónica con respuesta inmediata.

El modelo es específico de un único idioma (kinyarwanda, código `rw-RW`) y está ajustado sobre el conjunto de datos `DigitalUmuganda/Afrivoice_Kinyarwanda`. Genera texto en minúsculas y sin puntuación, conservando los apóstrofos entre letras. Con 0,6 mil millones de parámetros según el nombre del modelo base, está pensado para desplegarse en CPU o GPU con baja huella computacional, a costa de una precisión inferior a la del modelo Whisper de ETITE (13,86 % de WER medio frente a 10,45 %).

Su relevancia actual radica en que cubre una ventana de streaming con cuatro tamaños de fragmento (0,16, 0,32, 0,56 y 1,12 s) y publica métricas detalladas de latencia y WER por conjunto de prueba. Los pesos no están publicados en el repositorio: se distribuyen únicamente bajo un pedido firmado dentro del acuerdo de licencia de ETITE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo ASR streaming de NVIDIA Nemotron 3.5) |
| Parametros totales | 0,6B (según el identificador del modelo base; no confirmado en la model card) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32 (`.nemo` y ONNX float32), int8 (ONNX) |
| Idiomas soportados | kinyarwanda (`rw`, obligatorio fijar `rw-RW`) |
| Licencia | `etite-model-licence-agreement` (etiquetada como `other`; licencia del base: OpenMDW-1.1) |
| Formato de pesos | NeMo (`.nemo`), ONNX para sherpa-onnx (float32 e int8); ficheros no alojados en el repositorio |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo más allá de indicar que es un ajuste fino del `nvidia/nemotron-3.5-asr-streaming-0.6b`, un modelo de ASR diseñado para decodificación en streaming por fragmentos. El ajuste se realizó sobre `DigitalUmuganda/Afrivoice_Kinyarwanda`, con conjuntos de prueba congelados antes de cualquier entrenamiento y sin solapamiento de hablantes ni frases entre entrenamiento y prueba.

Como innovación operativa destacable, el modelo expone cuatro tamaños de fragmento (0,16, 0,32, 0,56 y 1,12 s) que permiten intercambiar latencia por precisión. Además, el ajuste añadió la entrada de idioma `rw-RW` a la tabla de idiomas del modelo base: NVIDIA no incluye el kinyarwanda entre sus idiomas declarados, y con el idioma en modo automático el modelo falla por completo (WER del 100 % en 40 clips de validación). El autor informa de una verificación del fichero NeMo en un entorno limpio, con una diferencia media de -0,05 puntos de WER frente a sus propias ejecuciones sobre 3.000 clips de prueba.

## Capacidades

- Reconocimiento automático del habla en modo streaming, por fragmentos, con salida incremental.
- Transcripción en kinyarwanda únicamente, con el idioma fijado a `rw-RW`.
- Salida en minúsculas y sin puntuación, conservando apóstrofos entre letras.
- Cuatro configuraciones de tamaño de fragmento: 0,16, 0,32, 0,56 y 1,12 s.
- Ejecución en GPU y CPU mediante NVIDIA NeMo, y en CPU mediante sherpa-onnx (float32 e int8).
- No se documentan capacidades de traducción, diarización, tool calling ni agentes.
- No se documenta modo de razonamiento ni capacidades multimodales más allá del audio.

## Casos de uso

- Subtitulado en directo de emisiones de radio o televisión en kinyarwanda: el modelo emite texto cada 0,16–0,56 s, con un retardo medido de 0,18 s a 0,34 s entre la llegada del audio y su texto en fragmentos de 0,16 y 0,32 s, lo que permite superponer subtítulos casi en tiempo real.
- Atención telefónica o por voz en servicios públicos ruandeses: transcripción incremental de llamadas para clasificación y enrutado de consultas, aprovechando la baja latencia (19 ms de procesado por fragmento en GPU NVIDIA GB10).
- Actas y notas de reuniones en directo: captura de reuniones administrativas o comunitarias con posterior postprocesado (puntuación, mayúsculas) mediante un modelo de lenguaje, dado que la salida del ASR carece de puntuación.
- Accesibilidad para personas con discapacidad auditiva en entornos presenciales o retransmisiones: el bajo factor de tiempo real (0,119 en fragmentos de 0,16 s) permite procesar audio en un hardware modesto.
- Búsqueda y análisis de contenido audiovisual: transcripción masiva de archivos de audio kinyarwanda para indexación por texto, con un modelo de 0,6B ejecutable en CPU mediante sherpa-onnx int8.
- Prototipado de asistentes de voz en kinyarwanda: integración en pipelines de voz a texto para desarrollo de asistentes locales, con la advertencia de que las transcripciones son generadas por máquina.
- Dictado en aplicaciones de campo en sectores como agricultura, educación o salud: en los conjuntos de Afrivoice de esos dominios el WER ronda el 5,77 % (educación), 8,48 % (agricultura) y 7,17 % (salud), suficiente para formularios estructurados.

## Benchmarks y rendimiento

Resultados de WER y CER con decodificación streaming en fragmentos de 1,12 s, idioma `rw-RW`, en GPU, con normalización `kin-norm-v0.1` (minúsculas, sin puntuación) en ambos lados:

| Conjunto de prueba | Clips | WER [rango 95 %] | CER | Whisper de ETITE (configuración recomendada) |
|---|---|---|---|---|
| Common Voice 28.0 test (frases leídas) | 16.214 | 29,88 [28,06, 31,83] | 9,64 | 19,78 |
| Afrivoice agriculture test | 2.109 | 8,48 [6,19, 12,11] | 1,94 | 6,47 |
| Afrivoice education test | 1.812 | 5,77 [4,21, 8,01] | 1,35 | 4,22 |
| Afrivoice financial test | 2.304 | 16,69 [11,80, 21,05] | 6,39 | 14,16 |
| Afrivoice government test | 2.282 | 15,14 [9,95, 20,75] | 5,92 | 12,83 |
| Afrivoice health test | 1.569 | 7,17 [4,91, 9,53] | 1,71 | 5,25 |

Efecto del tamaño de fragmento (misma configuración):

| Fragmento | Common Voice WER | Afrivoice WER (cinco conjuntos) | Media de seis | Cambio medio frente a 1,12 s |
|---|---|---|---|---|
| 0,16 s | 32,45 | 6,28–17,44 | 14,77 | +0,91 [+0,80, +1,02] |
| 0,32 s | 31,41 | 6,02–17,07 | 14,36 | +0,51 [+0,42, +0,60] |
| 0,56 s | 30,79 | 5,84–16,84 | 14,11 | +0,25 [+0,19, +0,32] |
| 1,12 s | 29,88 | 5,77–16,69 | 13,86 | referencia |

Latencia y streaming (60 clips de validación grabados, alimentados como si llegasen en vivo, GPU NVIDIA GB10):

| Fragmento | Procesado por fragmento (mediana) | Texto tras fin del audio (mediana / p90) | Mayor espera (mediana / peor clip) | Factor de tiempo real |
|---|---|---|---|---|
| 0,16 s | 19 ms | 0,02 s / 0,02 s | 0,18 s / 0,18 s | 0,119 |
| 0,32 s | 19 ms | 0,02 s / 0,02 s | 0,34 s / 0,34 s | 0,061 |
| 0,56 s | 21 ms | 0,0 s (dato truncado en la model card) | no disponible | no disponible |
| 1,12 s | no disponible | no disponible | no disponible | no disponible |

Nota del autor sobre los conjuntos financiero y gubernamental: 174 clips (89 financieros, 85 gubernamentales) tienen referencias asociadas a grabaciones incorrectas. Contando esas referencias como errores, el WER es 16,69 y 15,14; excluyéndolas (cifra no oficial), 12,88 [9,29, 16,03] para financiero y 10,93 [8,37, 13,93] para gubernamental.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,6B parámetros en float32 los pesos ocupan aproximadamente 2,4 GB, y en int8 alrededor de 0,6 GB (estimación a partir del tamaño, no publicada por el autor).
- GPU recomendadas: el autor ha medido latencia en una GPU NVIDIA GB10; no publica recomendaciones concretas de gama.
- CPU: soportado mediante NVIDIA NeMo y mediante sherpa-onnx en CPU; la model card indica que la versión sherpa-onnx aún no se ha probado en teléfono.
- Despliegue: NVIDIA NeMo (`.nemo`) en GPU o CPU; sherpa-onnx (ONNX float32 e int8) en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 19 ms por fragmento de 0,16 s y de 0,32 s, 21 ms por fragmento de 0,56 s, en GPU NVIDIA GB10; factor de tiempo real de 0,119 (0,16 s) y 0,061 (0,32 s).
- Cabe en GPU de consumo: no disponible, no se han publicado pruebas con GPU consumer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | WER medio (seis conjuntos) | Idioma | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|---|
| ETITE kinyarwanda-nemotron-3.5-asr-streaming (este) | 0,6B (base) | streaming por fragmentos de 0,16–1,12 s | 13,86 % | kinyarwanda (`rw-RW`) | etite-model-licence-agreement | solo bajo pedido firmado |
| ETITE kinyarwanda-whisper-large-v3-turbo | no disponible en la información | no disponible | 10,45 % (configuración recomendada) | kinyarwanda | no disponible | referenciado en la model card |
| NVIDIA nemotron-3.5-asr-streaming-0.6b (base) | 0,6B | streaming | no disponible | no incluye kinyarwanda entre sus idiomas declarados | OpenMDW-1.1 | repositorio público de NVIDIA |

## Limitaciones y advertencias

- Los ficheros del modelo no están en el repositorio: se suministran solo mediante un pedido firmado bajo el ETITE Model Licence Agreement. Las condiciones de uso comercial no se detallan más allá de que ETITE prepara un servicio alojado y ficheros bajo licencia.
- Idioma único: no funciona con otros idiomas. Con el idioma en modo automático, el 100 % de 40 clips de validación salió incorrecto; es obligatorio fijar `rw-RW`.
- Precisión inferior a la del modelo Whisper de ETITE: 3,41 puntos de WER peores de media (13,86 % frente a 10,45 %) y 10,10 puntos peores en frases leídas (29,88 % frente a 19,78 %).
- Salida sin puntuación y en minúsculas; requiere postprocesado si se necesita texto legible o estructurado.
- Las transcripciones son generadas por máquina y el autor recomienda informar de ello a quien las lea.
- Riesgo de alucinación y errores en nombres propios, números y dominios específicos no cuantificado; los wors WER más altos se dan en Common Voice (29,88 %) y en los dominios financiero y gubernamental (16,69 % y 15,14 %).
- Los conjuntos de Afrivoice tienen solo 12–18 hablantes por conjunto, por lo que los rangos de confianza son amplios.
- 174 clips de prueba con referencias erróneas en los conjuntos financiero y gubernamental, reportados a los mantenedores del conjunto de datos; las cifras oficiales los penalizan.
- No hay pruebas publicadas en dispositivos móviles con la versión sherpa-onnx.
- No hay información sobre sesgos demográficos, dialectales ni de género en la model card.
- El rendimiento en producción con audio real (ruido, solapamiento de hablantes, calidad telefónica) no está medido en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/etite/kinyarwanda-nemotron-3.5-asr-streaming
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo Whisper de ETITE: https://huggingface.co/etite/kinyarwanda-whisper-large-v3-turbo
- Conjunto de datos: DigitalUmuganda/Afrivoice_Kinyarwanda (referenciado en la model card)
- Contacto y servicio: hi@yacu.ai · https://yacu.ai
