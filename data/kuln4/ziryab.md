# kuln4/ziryab

## Resumen
Ziryab es un modelo de reconocimiento automático del habla (ASR) especializado en darija marroquí conversacional, es decir, habla informal y rápida con cambio de código frecuente entre darija, francés e inglés. Lo desarrolla el usuario kuln4 y es un fine-tune del modelo MoulSot v0.3 de atlasia, que a su vez deriva de Qwen3-ASR-1.7B de Alibaba, por lo que su arquitectura es la de un transformador de 1.700 millones de parámetros (2.038.052.480 pesos completos según el Hub) con tipología `qwen3_asr`.

Su relevancia radica en cubrir un nicho mal servido: la transcripción de conversaciones reales en darija, un dialecto sin ortografía estándar y con mezcla de idiomas constante. El autor reporta un WER de 0,567 en conversaciones reales, idéntico al de Voxtral Mini Realtime Arabic (4.4B) pero con menos errores de carácter (0,324 frente a 0,364), y con menos de la mitad de parámetros. El modelo se publica bajo licencia Apache 2.0 y está disponible en Hugging Face con 13 descargas y 0 «likes» a fecha de actualización.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformador de ASR Qwen3-ASR (`qwen3_asr`, familia Qwen3-ASR-1.7B) |
| Parámetros totales | 2.038.052.480 (≈1.7B según la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card recomienda segmentos de 1 a 20 segundos y `max_new_tokens=448`) |
| Tipos de cuantización | no disponible (el ejemplo de uso emplea `torch.bfloat16`) |
| Idiomas soportados | darija marroquí (`ary`), árabe (`ar`), francés (`fr`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento
Ziryab parte de MoulSot v0.3, un checkpoint de ASR de 1.7B construido sobre Qwen3-ASR-1.7B. El modelo trabaja sobre la tarea `automatic-speech-recognition` y se sirve mediante la librería `qwen-asr` (`Qwen3ASRModel`), con soporte de lotes de audio y parámetro `language="Arabic"`. La longitud de contexto del componente de audio no está documentada en la información disponible; la recomendación práctica del autor es segmentar en intervalos de 1 a 20 segundos para evitar desbordamientos y bucles de decodificación.

El ajuste se hizo en dos etapas. Primero, un conjunto amplio de darija conversacional con transcripciones generadas automáticamente, filtradas por calidad, junto a datasets públicos de habla darija. Después, un conjunto más reducido de transcripciones humanas más difíciles, revisadas por un hablante nativo. Se fusionaron clips vecinos para entrenar con audio más largo y se aplicó aumento de datos de audio ligero. No se menciona en la información disponible el uso de RLHF o DPO, ni el número exacto de tokens o horas de audio de entrenamiento.

## Capacidades
- Transcripción de voz a texto en darija marroquí conversacional, con manejo de habla rápida, solapamientos y risas.
- Reconocimiento de cambio de código dentro de una misma frase entre darija, francés, inglés y árabe.
- Salida con etiquetas de no-habla como `[ضحك]` (risa), `[موسيقى]` (música) y `[غير مفهوم]` (ininteligible), que pueden eliminarse si se quieren solo palabras.
- Procesamiento por lotes de varios archivos de audio en una sola llamada (`transcribe(audio=[...], language="Arabic")`).
- Soporte multilingüe declarado en `ary`, `ar`, `fr` y `en`.
- Compatibilidad con `endpoints_compatible` del Hub, lo que permite desplegarlo en Inference Endpoints.
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento dentro de la información disponible.

## Casos de uso
- Transcripción de entrevistas y llamadas de atención al cliente en darija: segmentando por detección de actividad de voz y con un paso de fallback ante bucles, el modelo produce texto utilizable en contact centers marroquíes que trabajan en mezcla de darija y francés.
- Subtitulado de contenido audiovisual local: el modelo reconoce el habla informal y el cambio de idioma a mitad de frase, lo que reduce el postprocesado manual frente a modelos entrenados solo en árabe estándar.
- Investigación sociolingüística y corpus de dialecto: con WER de 0,500 en el benchmark Casablanca y 0,550 en Omnilingual según la model card, sirve para construir transcripciones a escala revisables por humanos.
- Sistemas de cumplimiento y calidad en centros de contacto: la transcripción por lotes permite auditar conversaciones y detectar bonificación o incidencias sin un modelo de 4B en GPU.
- Procesado en local o en el borde con la variante Ziryab Lite de 0,6B, que el propio autor presenta como opción para ejecución en dispositivo y que obtiene 0,603 de WER en conversaciones reales.
- Asistencia a la transcripción de reuniones técnicas moderadas: útil para segmentos de 20 segundos con turnos cortos y pausas claras, aunque el vocabulario técnico es el punto más débil frente a fihrIA.
- Aplicaciones de accesibilidad y actas automáticas para radio y podcast en darija: el modelo tolera audio ruidoso y puede procesar archivos en lotes con la API de `qwen-asr`.

## Benchmarks y rendimiento
Todos los datos proceden de la model card del autor (métricas no verificadas, `verified: false`). En todos los casos, menor es mejor. Los intervalos entre corchetes son intervalos de confianza bootstrap del 95 %.

Conversaciones reales (conjunto held-out propio, 650 clips, ~1 hora, 25 grabaciones conversacionales):

| Modelo | Tamaño | WER | CER | Salidas vacías |
|---|---|---|---|---|
| Ziryab | 1.7B | 0,567 [0,538; 0,594] | 0,324 | 0 |
| Voxtral Mini Realtime Arabic | 4.4B | 0,567 [0,542; 0,590] | 0,364 | 57 |
| Ziryab Lite | 0.6B | 0,603 [0,575; 0,628] | 0,342 | 0 |
| MoulSot v0.3 | 1.7B | 0,627 [0,587; 0,684] | 0,374 | 0 |

DarijaCS (cambio de código y habla técnica; Prism 357 clips, Probe 109 clips):

| Modelo | Tamaño | Prism WER | Prism CER | Probe WER | Probe CER |
|---|---|---|---|---|---|
| fihrIA 1.7B | 1.7B | 0,128 | 0,059 | 0,163 | 0,078 |
| fihrIA 0.6B | 0.6B | 0,159 | 0,075 | 0,189 | 0,089 |
| Ziryab | 1.7B | 0,189 | 0,090 | 0,216 | 0,117 |
| Ziryab Lite | 0.6B | 0,349 | 0,192 | 0,355 | 0,226 |

Benchmarks públicos (WER; entre paréntesis, normalización de Voxtral):

| Modelo | Casablanca | MGB-5 | Omnilingual | MoulSot test |
|---|---|---|---|---|
| Ziryab | 0,500 (0,442) | 0,561 (0,521) | 0,550 (0,503) | 0,353 (0,289) |
| Voxtral Mini Realtime Arabic | 0,521 (0,455) | 0,549 (0,504) | 0,531 (0,492) | 0,338 (0,268) |
| MoulSot v0.3 | 0,535 (0,470) | 0,581 (0,549) | 0,589 (0,537) | 0,348 (0,297) |

El propio autor advierte de que el test de MoulSot está contaminado, ya que Ziryab parte de MoulSot v0.3, y de que en una ejecución separada sobre los clips de conversación fihrIA obtuvo 0,559 de WER frente a 0,571 de Ziryab, diferencia demasiado pequeña para ser concluyente. Los WER tan altos se explican por la dificultad del audio (habla rápida, solapamiento, risas) y por la ausencia de ortografía estándar en darija.

## Requisitos de hardware
- VRAM estimada en `bfloat16` para los ~2.038 millones de parámetros: aproximadamente 4,1 GB de pesos más el estado de activación y el codificador de audio; el repositorio ocupa 4,1 GB en disco.
- GPU recomendadas para producción: A100, H100, L40S o RTX 6000 Ada, donde el modelo cabe holgadamente y permite lotes amplios.
- GPU de consumo: cabe en GPUs con 8 GB o más de VRAM, como RTX 3070 Ti, RTX 4070 o RTX 4090; en 6-8 GB hay que segmentar el audio y evitar lotes grandes.
- Opciones de despliegue: la librería oficial `qwen-asr` (con `Qwen3ASRModel.from_pretrained`), el ecosistema `transformers` y los Inference Endpoints del Hub, dado que el modelo está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponible. No se han publicado cifras de latencia ni de RTF en la información disponible.
- Si se necesita ejecución en dispositivo, el autor ofrece Ziryab Lite (0,6B), que reduce el requisito de memoria en torno a tres veces a costa de un WER más alto.

## Comparativa con modelos similares
| Modelo | Tamaño | Contexto | WER conversacional | WER DarijaCS Prism | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ziryab | 1.7B | no disponible | 0,567 | 0,189 | Apache 2.0 | Hugging Face (`kuln4/ziryab`) |
| fihrIA 1.7B | 1.7B | no disponible | 0,559-0,571 | 0,128 | no disponible en la información | mencionado en la model card, sin enlace |
| Voxtral Mini Realtime Arabic | 4.4B | no disponible | 0,567 | no evaluado en DarijaCS | no disponible en la información | Hugging Face |
| MoulSot v0.3 | 1.7B | no disponible | 0,627 | no evaluado en DarijaCS | no disponible en la información | Hugging Face (`atlasia/moulsot.v0.3`) |

Ziryab es el modelo más pequeño de la comparativa con rendimiento equiparable a Voxtral en conversación, pero queda por detrás de fihrIA (1.7B) en la evaluación de cambio de código y habla técnica de DarijaCS. MoulSot v0.3, su modelo base, es un punto de partida claramente inferior en conversación (0,627 frente a 0,567).

## Limitaciones y advertencias
- Vocabulario técnico: términos de ciencia, ingeniería y negocio en francés o inglés se pierden a menudo o se sustituyen por otra palabra; el propio autor señala que es la mayor brecha frente a fihrIA.
- Elección de grafía: palabras en francés dentro de una frase en darija a veces se transcriben en caracteres árabes.
- Habla formal: el entrenamiento está centrado en conversaciones, por lo que rinde peor en árabe estándar.
- Riesgo de bucles de decodificación: el modelo a veces repite una frase hasta agotar el límite de tokens, sobre todo en clips largos y música. La model card recomienda un fallback que redecodea con `repetition_penalty=1.05` cuando la salida tiene 12 o más palabras y menos de la mitad de sus secuencias de 3 palabras son distintas.
- Etiquetas de no-habla: puede emitir `[ضحك]`, `[موسيقى]` o `[غير مفهوم]` que deben limpiarse si solo se quieren palabras.
- Sesgos: no se documentan sesgos específicos en la información disponible, aunque el WER alto en conversación refleja la variabilidad de la darija hablada y puede penalizar variantes regionales no representadas.
- Normalización obligatoria: los WER y CER de la model card solo son comparables con la normalización descrita (eliminación de etiquetas, diacríticos y puntuación, unificación de variantes de letras árabes y minúsculas), y en DarijaCS se usa la normalización de Voxtral.
- Contexto y duración: el uso recomendado es de segmentos de 1 a 20 segundos con detección de actividad de voz; los clips largos sin cortar elevan el riesgo de bucles y de errores acumulados.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (Qwen3-ASR-1.7B) y de MoulSot v0.3 por si impusiera condiciones adicionales, dato no disponible en la información proporcionada.
- Tracción: solo 13 descargas y 0 «likes», y métricas en el model-index no verificadas; el modelo es experimental y no ha pasado validación independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kuln4/ziryab
- Artículo sobre la construcción del modelo: https://huggingface.co/spaces/kuln4/ziryab-article
- Versión ligera (0,6B): https://huggingface.co/kuln4/ziryab-lite
- Modelo base MoulSot v0.3: https://huggingface.co/atlasia/moulsot.v0.3
- Modelo base original Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Comparativa Voxtral Mini Realtime Arabic: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-Arabic
- Dataset de evaluación DarijaCS: https://huggingface.co/datasets/Morocco-MITNRA-Labs/DarijaCS-asr-eval
