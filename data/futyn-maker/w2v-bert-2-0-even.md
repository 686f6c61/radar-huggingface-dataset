# Futyn-Maker/w2v-bert-2.0-even

## Resumen

`Futyn-Maker/w2v-bert-2.0-even` es un modelo de reconocimiento automático del habla (ASR) publicado por Futyn-Maker, derivado por ajuste fino (*fine-tuning*) del modelo `tbkazakova/wav2vec-bert-2.0-even-pakendorf`. Su tarea es transcribir grabaciones cortas de even, una lengua tungús hablada en la península de Kamchatka (variante dialectal de Bystraja), a la transcripción latina que emplean los lingüistas.

El modelo es relevante porque cubre un idioma sin recursos convencionales de ASR: no se trata de un modelo multilingüe generalista, sino de una herramienta de documentación lingüística entrenada con el conjunto `Futyn-Maker/even-asr-dataset`. Los metadatos del Hub indican 605.715.300 parámetros en formato safetensors, un repositorio de 1,2 GB y la arquitectura `wav2vec2-bert` dentro de la librería `transformers`.

Es un artefacto de publicación reciente (creado el 24 de diciembre de 2026) sin descargas ni valoraciones registradas, orientado a investigadores que necesiten transcribir material de campo o construir corpus orales anotados de even.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-bert (w2v-BERT 2.0) |
| Parametros totales | 605.715.300 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; procesa clips cortos) |
| Tipos de cuantizacion | no disponible (safetensors en fp32/fp16 según el Hub) |
| Idiomas soportados | even (`eve`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | automatic-speech-recognition |
| Modelo base | tbkazakova/wav2vec-bert-2.0-even-pakendorf |
| Dataset de entrenamiento | Futyn-Maker/even-asr-dataset |
| Metrica | CER, WER |
| Region en el Hub | us |

## Arquitectura y entrenamiento

La arquitectura es w2v-BERT 2.0, un codificador auto-supervisado de voz que combina un módulo de atención de contexto con una predicción contrastiva de unidades de habla. En este caso, el modelo no se entrena desde cero: parte de `tbkazakova/wav2vec-bert-2.0-even-pakendorf`, que ya realiza ASR sobre even, y aplica un ajuste fino con el conjunto `Futyn-Maker/even-asr-dataset`.

La model card solo describe el objetivo funcional: transcribir clips cortos de habla even en la transcripción latina utilizada por lingüistas. No se detallan el número de tokens de audio, la composición del dataset, el número de horas de grabación, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas añadidas sobre el w2v-BERT 2.0 original; el interés técnico reside en la adaptación de un codificador de voz auto-supervisado a una lengua de documentación con recursos escasos.

## Capacidades

- Reconocimiento automático del habla para clips cortos de even (dialecto de Bystraja, Kamchatka).
- Salida en transcripción latina de uso lingüístico, no en ortografía oficial.
- Modelo de un solo idioma: no se declara soporte multilingüe.
- Métricas evaluadas en la model card: CER y WER.
- No se documenta tool calling, function calling ni soporte para agentes.
- No se documenta razonamiento multi-paso, generación de texto ni capacidades de visión o audio más allá de la transcripción.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Documentación lingüística de campo: transcribir grabaciones de hablantes de even para construir corpus anotados con transcripción latina, acelerando el trabajo manual de lingüistas.
- Archivo de lenguas tungús: procesar colecciones de grabaciones históricas de Kamchatka para obtener transcripciones preliminares que luego se revisan manualmente.
- Investigación en fonética y tipología: generar alineaciones y transcripciones que permitan análisis fonético comparativo del dialecto de Bystraja.
- Construcción de datasets ASR de bajos recursos: usar las transcripciones como material de entrenamiento para modelos posteriores en la misma familia de idiomas.
- Búsqueda y recuperación en audio de campo: indexar clips transcritos para localizar fragmentos concretos dentro de un archivo oral extenso.
- Evaluación comparativa de modelos ASR en lenguas sin recursos: servir como línea base frente a modelos multilingües como Whisper o MMS cuando se mida WER en even.
- Herramientas de apoyo al hablante en documentación participativa: transcripción inicial automática revisada por el hablante o el lingüista en sesiones de anotación supervisadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara las métricas CER y WER como campos de evaluación, pero no incluye valores numéricos.

## Requisitos de hardware

- VRAM estimada en fp32: en torno a 2,4 GB para los 605 millones de parámetros; en fp16, alrededor de 1,2 GB (cálculo derivado del tamaño de pesos, no confirmado en la model card).
- En GPU consumer: cabe en tarjetas con 4-8 GB de VRAM, como RTX 3060, RTX 4060 o RTX 4090, siempre que exista soporte suficiente en la librería de inferencia.
- GPU recomendadas para producción: A100, H100 o L4 para procesamiento por lotes de archivos de audio largos.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`) es el soporte declarado; el Hub indica `endpoints_compatible`. No se declara soporte para GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| Futyn-Maker/w2v-bert-2.0-even | 605.715.300 | even (`eve`) | no disponible | Hugging Face, safetensors |
| tbkazakova/wav2vec-bert-2.0-even-pakendorf | no disponible | even (`eve`) | no disponible | Hugging Face (modelo base) |
| Whisper large-v3 | no disponible en esta ficha | multilingüe | no disponible en esta ficha | Hugging Face |
| MMS (Meta) | no disponible en esta ficha | multilingüe | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo (WER, CER) en la información proporcionada. La alternativa natural es el modelo base del que deriva, `tbkazakova/wav2vec-bert-2.0-even-pakendorf`; los modelos multilingües generalistas son una comparación de referencia, pero sus métricas en even no están documentadas en esta información.

## Limitaciones y advertencias

- Licencia no disponible: antes de cualquier uso, comercial o académico, debe verificarse la licencia del autor y la del modelo base, ya que no se declara en los metadatos.
- Modelo monolingüe: únicamente cubre even (`eve`); no debe esperarse funcionamiento en ruso ni en otras lenguas tungús.
- Dialecto restringido: la model card menciona la variedad de Bystraja de Kamchatka, por lo que el rendimiento en otros dialectos de even es desconocido.
- Dominio de audio limitado: la descripción habla de clips cortos; no hay evidencia de robustez con audio largo, ruido de campo, múltiples hablantes o solapamientos.
- Riesgo de alucinación y errores de transcripción: al ser un modelo de ASR con recursos escasos, es esperable una tasa de error elevada (CER/WER no publicados) y transcripciones que requieran revisión humana.
- Transparencia limitada: no se documentan datos de entrenamiento, horas de audio, ni proceso de validación; esto dificulta evaluar sesgos y cobertura.
- Sin garantías de producción: no se declara cuantización, latencia ni throughput; el uso en producción requeriría benchmarks propios.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Futyn-Maker/w2v-bert-2.0-even
- Modelo base: `tbkazakova/wav2vec-bert-2.0-even-pakendorf` (referenciado en los metadatos del Hub; no se proporciona URL en la información disponible)
- Dataset: `Futyn-Maker/even-asr-dataset` (referenciado en los metadatos del Hub; no se proporciona URL en la información disponible)
- Paper, blog, repositorio o demo adicionales: no disponible
