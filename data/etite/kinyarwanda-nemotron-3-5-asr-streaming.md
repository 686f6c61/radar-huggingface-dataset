# etite/kinyarwanda-nemotron-3.5-asr-streaming

## Resumen

El modelo `etite/kinyarwanda-nemotron-3.5-asr-streaming` es un sistema de reconocimiento automático del habla (ASR) en kinyarwanda, desarrollado por ETITE Ltd mediante ajuste fino del modelo NVIDIA `nvidia/nemotron-3.5-asr-streaming-0.6b`. Su objetivo es transcribir audio de forma incremental, fragmento a fragmento, a medida que llega la señal, lo que lo hace adecuado para aplicaciones en tiempo real donde la latencia importa más que la precisión absoluta.

Se trata de un modelo especializado exclusivamente en kinyarwanda (código `rw`), que debe ejecutarse con el idioma fijado a `rw-RW`. Genera texto en minúsculas, sin puntuación, y conserva los apóstrofes entre letras. El autor lo presenta explícitamente como una alternativa de menor precisión que su modelo Whisper para kinyarwanda (`etite/kinyarwanda-whisper-large-v3-turbo`), con una tasa de error de palabras media de 13,86 % frente a 10,45 % en seis conjuntos de prueba.

Posee 0,6 mil millones de parámetros, está orientado a streaming con cuatro tamaños de fragmento configurables (0,16, 0,32, 0,56 y 1,12 s) y su licencia es propietaria (`etite-model-licence-agreement`). Los archivos de pesos no se distribuyen públicamente en el repositorio: solo se suministran bajo un pedido firmado por ETITE Ltd, lo que convierte a este modelo en una ficha de carácter comercial más que en un artefacto abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base ASR streaming de NVIDIA Nemotron 3.5, 0.6B) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (streaming por fragmentos de 0,16–1,12 s) |
| Tipos de cuantizacion | float32 (NeMo); float32 e int8 (ONNX para sherpa-onnx) |
| Idiomas soportados | Kinyarwanda (`rw`, debe fijarse `rw-RW`) |
| Licencia | `etite-model-licence-agreement` (licencia propietaria de ETITE Ltd; modelo base OpenMDW-1.1) |
| Formato de pesos | NeMo (`.nemo`), ONNX (sherpa-onnx, float32 e int8) |

## Arquitectura y entrenamiento

No se proporciona en la información disponible una descripción detallada de la arquitectura interna del modelo base Niagara de NVIDIA Nemotron 3.5 ASR streaming 0.6B, más allá de su carácter de modelo ASR en streaming de 0,6 mil millones de parámetros. El ajuste fino se realizó sobre el conjunto de datos `DigitalUmuganda/Afrivoice_Kinyarwanda` y está orientado a la decodificación incremental con fragmentos de audio de longitud fija.

Los resultados presentados en la model card corresponden a la versión "pass 2 (update 110.000)" y se evaluaron sobre conjuntos de prueba congelados antes de cualquier entrenamiento. El autor indica que ningún hablante ni frase de prueba forma parte de los datos de ajuste fino. El proceso de evaluación compara el modelo con el Whisper de ETITE en su configuración recomendada (CTranslate2 float16), y se empleó una normalización previa (`kin-norm-v0.1`: minúsculas y eliminación de puntuación) para el cálculo de WER y CER.

## Capacidades

- Reconocimiento automático del habla en kinyarwanda en modo streaming, transcribiendo audio fragmento a fragmento.
- Decodificación incremental con cuatro tamaños de fragmento: 0,16 s, 0,32 s, 0,56 s y 1,12 s.
- Salida de texto en minúsculas y sin puntuación, manteniendo apóstrofes entre letras.
- Ejecución en GPU (NeMo) o CPU (ONNX para sherpa-onnx).
- No soporta reconocimiento multilingüe ni detección automática de idioma; el idioma debe fijarse explícitamente a `rw-RW`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulación en directo de audio en kinyarwanda: el modelo procesa fragmentos de 0,16 a 0,56 s y entrega texto con un retardo mediano de 18 a 34 ms por fragmento, lo que permite generar subtítulos casi inmediatos en emisiones o eventos en vivo.
- Atención al cliente por voz en tiempo real: puede integrarse en sistemas de atención telefónica para transcribir la intervención del usuario mientras habla, con un retardo de texto tras el fin del audio de apenas 0,02 s en fragmentos de 0,16–0,32 s.
- Transcripción de reuniones o llamadas con visualización progresiva: la decodificación incremental permite mostrar texto que va apareciendo conforme se habla, útil en aplicaciones de notas en vivo.
- Sistemas de dictado o entrada por voz en aplicaciones para hablantes de kinyarwanda: el modelo convierte voz a texto en minúsculas, adecuado para búsqueda o indexación posterior.
- Integración en dispositivos o servicios con CPU (sherpa-onnx con ONNX int8): al existir paquetes ONNX int8 por tamaño de fragmento, puede desplegarse en entornos sin GPU, aunque el autor indica que aún no se ha probado en teléfono.
- Procesamiento de contenido audiovisual para archivado o búsqueda: la transcripción en streaming es útil cuando el objetivo es obtener texto rápido para indexar o clasificar contenido antes de aplicar una pasada de transcripción de mayor precisión.
- Evaluación de calidad de audio o monitorización de llamadas: su baja latencia y la disponibilidad de métricas por fragmento lo hacen apto para pipelines donde se necesita texto inmediato aunque la precisión sea inferior a la de un modelo offline.

## Benchmarks y rendimiento

Tasa de error de palabras (WER, %) y tasa de error de caracteres (CER, %) sobre conjuntos de prueba congelados; decodificación en streaming con fragmentos de 1,12 s, idioma `rw-RW`, GPU. Los rangos son intervalos de confianza del 95 % obtenidos por remuestreo de hablantes (2000 remuestreos).

| Conjunto de prueba | Clips | WER [rango 95 %] | CER | Whisper de ETITE (configuración recomendada) |
|---|---|---|---|---|
| Common Voice 28.0 test (frases leídas) | 16.214 | 29,88 [28,06; 31,83] | 9,64 | 19,78 |
| Afrivoice agriculture test | 2.109 | 8,48 [6,19; 12,11] | 1,94 | 6,47 |
| Afrivoice education test | 1.812 | 5,77 [4,21; 8,01] | 1,35 | 4,22 |
| Afrivoice financial test | 2.304 | 16,69 [11,80; 21,05] | 6,39 | 14,16 |
| Afrivoice government test | 2.282 | 15,14 [9,95; 20,75] | 5,92 | 12,83 |
| Afrivoice health test | 1.569 | 7,17 [4,91; 9,53] | 1,71 | 5,25 |

El autor señala que 174 clips de los conjuntos de financial y government tienen referencias asociadas a grabaciones incorrectas (89 y 85 respectivamente), confirmadas por un hablante nativo sobre una muestra aleatoria de 20 y reportadas a los responsables del conjunto el 28 de diciembre de 2026. Sin esas referencias erróneas, las cifras no oficiales serían: financial 12,88 [9,29; 16,03] y government 10,93 [8,37; 13,93].

Efecto del tamaño de fragmento (mismos conjuntos, diferencias emparejadas frente a 1,12 s):

| Fragmento | WER Common Voice | WER Afrivoice (cinco conjuntos) | Media de seis | Cambio medio vs 1,12 s | Cambio Common Voice vs 1,12 s |
|---|---|---|---|---|---|
| 0,16 s | 32,45 | 6,28–17,44 | 14,77 | +0,91 [+0,80; +1,02] | +2,58 [+2,28; +2,87] |
| 0,32 s | 31,41 | 6,02–17,07 | 14,36 | +0,51 [+0,42; +0,60] | +1,53 [+1,29; +1,77] |
| 0,56 s | 30,79 | 5,84–16,84 | 14,11 | +0,25 [+0,19; +0,32] | +0,92 [+0,72; +1,12] |
| 1,12 s | 29,88 | 5,77–16,69 | 13,86 | — | — |

Latencia en streaming (medida sobre 60 clips de validación grabados, simulando llegada en vivo, en GPU NVIDIA GB10):

| Fragmento | Procesamiento por fragmento (mediana) | Texto tras el fin del audio (mediana / percentil 90) | Espera máxima desde la llegada del audio hasta el texto (mediana / peor clip) | Factor de tiempo real |
|---|---|---|---|---|
| 0,16 s | 19 ms | 0,02 s / 0,02 s | 0,18 s / 0,18 s | 0,119 |
| 0,32 s | 19 ms | 0,02 s / 0,02 s | 0,34 s / 0,34 s | 0,061 |
| 0,56 s | 21 ms | no disponible (truncado en la model card) | no disponible | no disponible |
| 1,12 s | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Parámetros: 0,6 mil millones; en float32 ocupa aproximadamente 2,4 GB de pesos, por lo que cabe en GPUs de consumo con holgura (por ejemplo, RTX 3060, RTX 4060 o RTX 4090) y también en CPU para los paquetes ONNX int8.
- GPU recomendadas: el autor midió latencias en una NVIDIA GB10; con 0,6B de parámetros cualquier GPU moderna de consumo es suficiente. No constan mediciones oficiales para A100, H100 u otras GPU específicas.
- CPU: disponible mediante sherpa-onnx con paquetes ONNX float32 e int8, uno por tamaño de fragmento (0,16, 0,32, 0,56 y 1,12 s). El autor indica que aún no se ha probado en teléfono.
- Despliegue: NVIDIA NeMo (`.nemo`, GPU o CPU) y sherpa-onnx (ONNX, CPU). No se mencionan vLLM, llama.cpp ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia: con fragmentos de 0,16–0,32 s en NVIDIA GB10, el procesamiento por fragmento es de 19 ms y el texto aparece 0,02 s después del final del audio; el factor de tiempo real es 0,119 y 0,061 respectivamente. Los datos de 0,56 y 1,12 s no están disponibles en la información proporcionada.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Modo | WER medio (seis conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| etite/kinyarwanda-nemotron-3.5-asr-streaming | 0,6B (base) | Streaming por fragmentos de 0,16–1,12 s | Streaming | 13,86 % | `etite-model-licence-agreement` (propietaria) | Pesos solo bajo pedido firmado |
| etite/kinyarwanda-whisper-large-v3-turbo | no disponible (Whisper large-v3-turbo) | No disponible | Offline | 10,45 % (según el autor) | No disponible en la información proporcionada | Público en Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6B | Streaming | Streaming | No disponible | OpenMDW-1.1 | Público en Hugging Face |

El modelo de ETITE es menos preciso que su Whisper en 3,41 puntos de WER medio y 10,10 puntos en Common Voice, pero ofrece streaming con baja latencia. Frente al modelo base de NVIDIA, el ajuste fino añade el soporte efectivo de kinyarwanda, idioma que NVIDIA no lista entre los soportados por el modelo base (aunque la tabla de idiomas incluye una entrada `rw-RW`).

## Limitaciones y advertencias

- Precisión inferior a la de `etite/kinyarwanda-whisper-large-v3-turbo`: 13,86 % frente a 10,45 % de WER medio y 29,88 % frente a 19,78 % en Common Voice. El autor recomienda usarlo solo cuando la respuesta en vivo importe más que la precisión.
- Monolingüe: solo kinyarwanda. Con detección automática de idioma, en 40 clips de validación todos fallaron (WER 100 %, sin salida coincidente con la ejecución en `rw-RW`).
- Salida sin puntuación y en minúsculas; los apóstrofes entre letras se conservan. No produce mayúsculas ni signos de puntuación.
- Transcripciones generadas por máquina: el autor advierte de que hay que informar a los lectores de que el texto es automático.
- Referencias erróneas en los conjuntos de prueba de financial y government (174 clips), lo que infla las cifras oficiales de WER en esos dominios.
- Los conjuntos Afrivoice tienen solo 12–18 hablantes cada uno, por lo que los intervalos de confianza son amplios.
- Acceso restringido: los pesos no están en el repositorio; se suministran solo mediante un pedido firmado bajo el acuerdo de licencia de ETITE. No hay uso comercial libre; el acceso comercial está en preparación (servicio alojado y archivos con licencia) y se gestiona a través de hi@yacu.ai.
- Fragmentos más cortos mejoran la latencia pero empeoran la precisión, especialmente en frases leídas (Common Voice): +2,58 puntos de WER con 0,16 s frente a 1,12 s.
- No hay datos de rendimiento documentados para fragmentos de 0,56 y 1,12 s en la tabla de latencia, ni pruebas en teléfono para los paquetes ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/etite/kinyarwanda-nemotron-3.5-asr-streaming
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo Whisper de ETITE para kinyarwanda: https://huggingface.co/etite/kinyarwanda-whisper-large-v3-turbo
- Conjunto de datos: https://huggingface.co/datasets/DigitalUmuganda/Afrivoice_Kinyarwanda
- Contacto comercial: hi@yacu.ai
- Sitio de ETITE: https://yacu.ai
