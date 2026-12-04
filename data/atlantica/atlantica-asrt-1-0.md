# atlantica/atlantica-asrt-1.0

## Resumen

Atlantica ASRT (`atlantica-asrt-1.0`) es un modelo de reconocimiento automático del habla (ASR) especializado en tamazight marroquí, desarrollado por el equipo de Atlantica. Cubre cuatro variedades lingüísticas: tachelhit (`shi`), tarifit (`rif`), atlas central (`tzm`) y amazigh marroquí estándar (`zgh`). El modelo parte del checkpoint `omniASR_LLM_3B_v2` de Meta (`facebook/omnilingual-asr`), un sistema ASR multilingüe de 3.000 millones de parámetros, y lo adapta al dominio del tamazight marroquí.

La propuesta diferencial del modelo no es solo la transcripción, sino la salida determinista en tres sistemas de escritura: latino, neo-tifinagh IRCAM y árabe marroquí. Esta conversión la realiza el conversor de código abierto `AtlanticaAI/atlantica-tifinagh`, lo que permite obtener las tres representaciones en una sola llamada mediante `response_format=verbose_json`. Es relevante para desarrolladores que necesitan integrar ASR en productos dirigidos a hablantes de tamazight, un colectivo con escasa cobertura en los sistemas ASR convencionales.

El modelo se distribuye bajo licencia Apache 2.0, con un rendimiento declarado de 0,131 RTF (aproximadamente 7,6 veces más rápido que tiempo real en una NVIDIA L4) y un CER del 23,3 % en Common Voice `zgh`. La ficha se basa exclusivamente en la información publicada en la model card y en los resultados de búsqueda disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ASR basado en `omniASR_LLM_3B_v2` (Meta omnilingual-asr); detalles internos no disponibles |
| Parámetros totales | 3.000 millones (3B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | zgh, shi, rif, tzm (tamazight marroquí) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo se construye sobre el checkpoint `omniASR_LLM_3B_v2` de Meta, un sistema ASR de 3.000 millones de parámetros. La model card no detalla la arquitectura interna del checkpoint base (si es transformer puro, híbrido o con componentes LLM), ni el número de tokens de entrenamiento, la composición del dataset o si hubo etapas de ajuste fino supervisado, RLHF o DPO. Tampoco se especifica el proceso de adaptación al tamazight marroquí más allá de la referencia al checkpoint base.

La innovación técnica destacable es el motor de salida en tres escrituras, implementado mediante el conversor determinista `AtlanticaAI/atlantica-tifinagh` (Apache 2.0). Este conversor transforma la transcripción latina en neo-tifinagh IRCAM y en árabe marroquí, y permite devolver las tres simultáneamente en una sola llamada. El modelo admite además selección de dialecto mediante el parámetro `dialect` (`auto`, `shi`, `rif`, `tzm`, `zgh`) y de escritura mediante `script` (`latin`, `tifinagh`, `arabic`).

## Capacidades

- Transcripción de voz a texto en tamazight marroquí en cuatro variedades: tachelhit, tarifit, atlas central y amazigh marroquí estándar.
- Salida determinista en tres sistemas de escritura: latino, neo-tifinagh IRCAM y árabe marroquí.
- Devolución simultánea de las tres escrituras mediante `response_format=verbose_json`.
- Selección de dialecto automática o manual (`auto | shi | rif | tzm | zgh`).
- Selección de escritura de salida (`latin | tifinagh | arabic`).
- Procesamiento por lotes y por API REST compatible con el patrón de transcripciones (`/v1/audio/transcriptions`).
- No se documentan capacidades de traducción, diarización de hablantes, timestamps por palabra ni detección de idioma más allá de las variedades indicadas.

## Casos de uso

- Subtitulado de contenido audiovisual en tamazight: el modelo transcribe clips de audio y devuelve la salida en latino, tifinagh o árabe, lo que permite generar subtítulos para plataformas que requieren una escritura concreta sin postprocesado adicional.
- Atención al cliente en tamazight: integración en centralitas o chatbots de voz para transcribir consultas de hablantes de tachelhit, tarifit o atlas central, con selección de dialecto para mejorar la precisión en cada región.
- Digitalización de archivos orales: transcripción de grabaciones etnográficas, entrevistas o material de patrimonio inmaterial en tamazight, con salida en tifinagh para publicaciones académicas.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en medios que emiten contenido en variedades del tamazight marroquí.
- Investigación lingüística: obtención de transcripciones en tres escrituras para estudios comparativos de ortografía y fonética entre variedades, usando el parámetro `dialect` para segmentar el corpus.
- Integración en aplicaciones móviles de dictado: el modelo puede desplegarse detrás de una API y consumirse desde apps que permitan dictado en tamazight, con la ventaja de ofrecer la escritura que prefiera el usuario (latina o tifinagh).
- Transcripción de reuniones y notas de voz: con un RTF de 0,131, un clip de 10 minutos se procesaría en aproximadamente 1,3 minutos en una NVIDIA L4, lo que lo hace viable para procesamiento casi en tiempo real en flujos de trabajo internos.

## Benchmarks y rendimiento

Resultados publicados en la model card (bake-off `asr-v0.1`, 47 clips de tamazight, NVIDIA L4):

| Candidato | Common Voice `zgh` CER ↓ (40 clips) | Common Voice `zgh` WER ↓ (40 clips) | Bucles de repetición en clips sociales reales ↓ (7 clips) | Velocidad (RTF ↓) |
|---|---:|---:|---:|---:|
| Atlantica ASRT (3B) | 23,3 % | 77,3 % | 0,0 % (0/7) | 0,131 (7,6× RT) |
| `omniASR_CTC_1B_v2` (1B) | 30,5 % | 92,3 % | 0,0 % (pierde palabras) | 0,053 |
| `omniASR_LLM_7B_v2` (7B) | 22,0 % | 78,5 % | 42,9 % (3/7 bucles) | 0,158 |

Según la model card, el modelo de 3B reduce el CER en Common Voice `zgh` en 7,2 puntos respecto al modelo CTC de 1B y elimina por completo la tasa de fallos por bucles de repetición del 42,9 % observada en el modelo de 7B sobre grabaciones espontáneas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para un modelo de 3B parámetros, las estimaciones habituales en FP16 rondarían los 6-7 GB, pero este dato no está confirmado por el autor.
- GPU recomendadas: la model card cita NVIDIA L4 como hardware de referencia para los benchmarks de velocidad (RTF 0,131). No se detallan otras GPU probadas.
- Viabilidad en GPU de consumo: no confirmada por el autor; no se especifican requisitos mínimos ni configuraciones de cuantización.
- Opciones de despliegue: el modelo se ofrece principalmente mediante API REST en `api.atlantica.ma` (endpoint `/v1/audio/transcriptions`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni instrucciones de despliegue local.
- Latencia y throughput: RTF de 0,131 en NVIDIA L4, equivalente a 7,6 veces más rápido que tiempo real. No se publican métricas de throughput por lotes ni latencia de red de la API.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER `zgh` | RTF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Atlantica ASRT | 3B | no disponible | 23,3 % | 0,131 | Apache 2.0 | Hugging Face + API |
| `omniASR_CTC_1B_v2` | 1B | no disponible | 30,5 % | 0,053 | no disponible en la información | Hugging Face (Meta) |
| `omniASR_LLM_7B_v2` | 7B | no disponible | 22,0 % | 0,158 | no disponible en la información | Hugging Face (Meta) |

La comparativa se limita a los tres candidatos evaluados en el bake-off del autor. No se dispone de datos de otros sistemas ASR especializados en tamazight en la información proporcionada.

## Limitaciones y advertencias

- El CER zero-shot en Common Voice `zgh` es del 23,3 %, lo que implica un margen de error apreciable en producción.
- La variación fonética regional entre tachelhit, tarifit y atlas central puede hacer que el WER a nivel de palabra parezca más alto que la inteligibilidad humana; conviene validar con hablantes nativos antes de desplegar.
- El WER del 77,3 % en Common Voice `zgh` es elevado y debe tenerse en cuenta para casos de uso que requieran transcripción literal exacta.
- Solo cubre cuatro variedades del tamazight marroquí; no se documenta soporte para otras lenguas ni para tamazight de otras regiones.
- No se detallan sesgos conocidos ni el proceso de evaluación de sesgos en la model card.
- El modelo se apoya en un conversor externo (`atlantica-tifinagh`) para la salida en tres escrituras; la calidad de la conversión depende de dicho componente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del checkpoint base de Meta y del conversor para confirmar compatibilidad.
- El acceso principal es mediante API de pago (8 MAD / 100 min); no se documenta un procedimiento de despliegue local ni pesos descargables en la información disponible.
- La model card declara cumplimiento de Zero Data Retention, CSA STAR Level 1, GDPR y la ley marroquí 09-08, pero estos extremos no se han verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlantica/atlantica-asrt-1.0
- Checkpoint base: https://huggingface.co/facebook/omnilingual-asr
- Conversor tifinagh: https://github.com/AtlanticaAI/atlantica-tifinagh
- Sitio web: https://atlantica.ma
- Playground de voz: https://atlantica.ma/playground/voice
- Documentación de API: https://atlantica.ma/api
- Space interactivo: https://huggingface.co/spaces/atlantica/atlantica-voice
- Contacto: contact@atlantica.ma
- Registro CSA STAR: https://cloudsecurityalliance.org/star/registry/atlantica
