# Ba1jaa/whisper-small-mn-med

## Resumen

`whisper-small-mn-med` es un modelo de reconocimiento automático del habla (ASR) en mongol, desarrollado por el usuario Ba1jaa como prototipo de prácticas. Se trata de un ajuste fino de `Blgn94/whisper-small-mn-v3` (a su vez derivado de Whisper Small de OpenAI) sobre el corpus Google FLEURS en mongol y sobre grabaciones propias de frases médicas en mongol que cubren síntomas, fármacos y dosis.

El modelo resuelve la transcripción de voz en mongol en un dominio especializado: terminología médica. Con 241,7 millones de parámetros y licencia Apache 2.0, es un modelo pequeño que puede ejecutarse en hardware modesto. Su relevancia es limitada y muy específica: se trata de un prototipo de internado, no validado clínicamente, con cero descargas y cero likes en el Hub en el momento de la consulta, y cuyas grabaciones de entrenamiento no se han publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parámetros totales | 241.734.912 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | mongol (mn) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper Small de OpenAI: un transformer encoder-decoder con 241,7 millones de parámetros, orientado a transcripción de audio a texto. No se documentan innovaciones técnicas propias en la model card.

El entrenamiento consistió en un ajuste fino del modelo base `Blgn94/whisper-small-mn-v3` sobre dos fuentes de datos: el corpus Google FLEURS en mongol y grabaciones propias de frases médicas en mongol (síntomas, fármacos y dosis). La model card no indica el número de tokens, el tamaño del conjunto de grabaciones ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se publican las grabaciones, solo los pesos del modelo. La model card menciona una corrección ortográfica utilizada en la demo, cuyo código está en el repositorio de GitHub enlazado.

## Capacidades

- Reconocimiento automático del habla en mongol (transcripción de audio a texto).
- Especialización en vocabulario médico en mongol: síntomas, fármacos y dosis.
- Integración directa con la librería `transformers` mediante el pipeline `automatic-speech-recognition`.
- No se documentan capacidades de generación de texto general, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documenta modo de razonamiento ni soporte multilingüe más allá del mongol.

## Casos de uso

- Transcripción de notas de voz médicas en mongol: el modelo está ajustado específicamente sobre frases de síntomas, fármacos y dosis, por lo que puede transcribir dictados breves de personal sanitario en ese dominio, siempre como prototipo no clínico.
- Prototipado de asistentes de voz para consultas médicas en mongol: puede servir como base para experimentos de reconocimiento de voz en un dominio sanitario antes de invertir en un modelo mayor o en datos anotados propios.
- Investigación en ASR de bajos recursos: el modelo y su código asociado permiten reproducir y comparar el ajuste fino de Whisper Small sobre FLEURS mongol.
- Integración en pipelines de `transformers`: al exponerse como pipeline estándar de ASR, se puede conectar a aplicaciones Python existentes sin adaptadores adicionales.
- Evaluación de corrección ortográfica en transcripciones: la demo del autor incluye una corrección ortográfica que puede reutilizarse para estudiar el impacto de la normalización textual en ASR médico.
- Docencia y prácticas: el modelo sirve como ejemplo reproducible de ajuste fino de Whisper para un idioma y dominio concretos, con código y resultados publicados en GitHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 241,7 millones de parámetros, la inferencia en fp32 ronda aproximadamente 1 GB de pesos, y en fp16 aproximadamente 0,5 GB, más el coste de activaciones y del procesamiento de audio.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM, aunque el autor no lo documenta.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers` (documentado en la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ba1jaa/whisper-small-mn-med | 241,7 M | mongol | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Blgn94/whisper-small-mn-v3 | no disponible | mongol | no disponible | no disponible | Hugging Face (modelo base) |
| Whisper Small (OpenAI) | 244 M | multilingüe | no disponible | MIT (según el modelo original) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Prototipo de internado: la model card indica explícitamente que no es apto para uso clínico.
- Grabaciones de entrenamiento no publicadas: no es posible auditar ni reproducir el conjunto de datos médico utilizado.
- Dominio muy restringido: el ajuste fino se centra en frases médicas en mongol; el rendimiento fuera de ese dominio no está documentado.
- Un solo idioma: solo mongol (mn).
- Riesgo de alucinación en transcripciones: como cualquier modelo Whisper, puede generar texto plausible no presente en el audio, especialmente con ruido o vocabulario fuera del dominio.
- Sin benchmarks publicados: no hay métricas de WER ni comparativas verificables.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de validación clínica y de datos de entrenamiento públicos desaconseja su uso en producción sanitaria.
- Sin cuantizaciones documentadas: no se ofrecen versiones GGUF ni otras cuantizaciones listas para usar.
- Cero descargas y cero likes en el Hub: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Ba1jaa/whisper-small-mn-med
- Repositorio de código, resultados y demo: https://github.com/Ba1jaa/mongolian-medical-speech
- Modelo base: https://huggingface.co/Blgn94/whisper-small-mn-v3
