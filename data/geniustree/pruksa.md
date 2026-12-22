# geniustree/pruksa

## Resumen

Pruksa v3.0 (`geniustree/pruksa`) es un modelo de reconocimiento automático del habla (ASR) para tailandés y tailandés-inglés, desarrollado por Genius-Tree Co., Ltd. y publicado con licencia CC-BY-SA-4.0. Se trata de un ajuste fino de `nectec/Pathumma-asr-rnnt-0.6b` sobre la arquitectura NVIDIA NeMo FastConformer-RNNT, con 618 millones de parámetros y entrenamiento adicional sobre aproximadamente 3.257 horas de corpus 100 % comercial-abierto, sin datos de GigaSpeech2 ni de FLEURS en entrenamiento.

El modelo destaca por combinar pesos NeMo (`.nemo`) de precisión completa para GPU con una versión ONNX Dynamic INT8 de unos 632 MB pensada para inferencia en CPU a aproximadamente 80 veces tiempo real, además de un troceador Pause-VAD de 24 segundos (`pruksa_longform.py`) para audio largo. Su relevancia actual radica en que ofrece un ASR offline de calidad competitiva en tailandés con licencia permisiva para uso comercial, una combinación poco frecuente en este idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer bidireccional con decodificador RNNT (NeMo) |
| Parametros totales | 618 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; procesa audio por ventanas con Pause-VAD de 24 s) |
| Tipos de cuantizacion | Dynamic INT8 (ONNX); pesos NeMo en precisión completa |
| Idiomas soportados | Tailandés (`th`) y tailandés-inglés (`th`, `en`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | `.nemo` (NeMo) y ONNX (INT8 dinámico) |

## Arquitectura y entrenamiento

Pruksa v3.0 parte de `nectec/Pathumma-asr-rnnt-0.6b` y mantiene la arquitectura FastConformer-RNNT de NVIDIA NeMo: un codificador FastConformer bidireccional acoplado a un decodificador RNNT (transducer). El entrenamiento se realizó desde el checkpoint limpio de Pathumma-0.6B sobre aproximadamente 3.257 horas de datos 100 % comercial-abiertos, con la restricción explícita de cero datos de GigaSpeech2 y cero datos de entrenamiento de FLEURS (etiqueta Zero-GS2).

El proceso de ajuste incluyó dos etapas de Noisy Student, un pulido con datos "Ultra-Gold" filtrados a CER ≤ 2,5 % y una fusión de pesos 70/30 mediante WiSE-FT. El autor reporta mejoras frente a las versiones v1.0 y v2.0 en la mayoría de conjuntos de evaluación, incluyendo dialecto isan, TVSpeech y reuniones en campo cercano y lejano.

## Capacidades

- Reconocimiento de voz offline en tailandés y en habla mixta tailandés-inglés.
- Transcripción de audio de formato largo (conferencias de 10-15 minutos y reuniones) mediante el troceador Pause-VAD de 24 segundos incluido (`pruksa_longform.py`).
- Manejo de audio de múltiples micrófonos en escenarios de reunión (campo cercano con 3 micrófonos y campo lejano con 2 micrófonos).
- Robustez frente a habla rápida, ruido de fondo y música (evaluado en TVSpeech).
- Reconocimiento de dialecto isan.
- Inferencia en CPU mediante ONNX Dynamic INT8 a aproximadamente 80 veces tiempo real.
- No dispone de tool calling, capacidades de agente ni modalidades distintas del audio.

## Casos de uso

- Transcripción de reuniones corporativas: el modelo procesa audio de campo cercano (CER 14,13 % con promedio de 3 micrófonos) y de campo lejano (40,84 %), por lo que es adecuado para actas automáticas en salas con micrófonos de solapa, condensador o altavoz.
- Subtitulado y transcripción de contenidos audiovisuales tailandeses: el CER de 6,15 % en TVSpeech, con habla rápida y música de fondo, lo hace viable para archivos de broadcast.
- Digitalización de conferencias y clases magistrales: con el troceador Pause-VAD de 24 s, transcribe audio de 10-15 minutos con un CER de 8,97 % en la prueba de conferencia técnica de 10 minutos.
- Atención al cliente en tailandés: al ser un modelo offline y con licencia comercial, puede desplegarse en entornos sin conexión o con requisitos de privacidad, transcribiendo llamadas y conversaciones para análisis de calidad.
- Procesamiento por lotes en servidores sin GPU: la versión ONNX INT8 de 632 MB permite transcribir grandes volúmenes de audio a ~80× tiempo real en CPU, útil para pipelines de archivado masivo.
- Investigación lingüística sobre dialecto isan: con un CER de 3,73 % en el conjunto de prueba de isan, sirve como base para estudios de variación dialectal o para construir corpus anotados.
- Integración en aplicaciones móviles o embebidas: el tamaño reducido de la versión cuantizada y su ejecución en CPU facilitan el despliegue en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER, normalización VISAI spoken-form, 0 % LLM, beam=6):

| Modelo | VISAI All6 | FLEURS | Isan | TVSpeech | GigaSpeech2 (Zero-GS2) | Close (3-Mic) | Far (2-Mic) | Lec10m (Pause-VAD 24s) |
|---|---|---|---|---|---|---|---|---|
| Pruksa v3.0 | 12,34 % | 5,36 % | 3,73 % | 6,15 % | 11,13 % | 14,13 % | 40,84 % | 8,97 % |
| Pruksa v2.0 (checkpoint interno) | 12,54 % | 5,39 % | 4,46 % | 6,65 % | 10,85 % | 14,12 % | 41,46 % | 8,91 % |
| Pruksa v1.0 (línea base VISAI) | 12,51 % | 5,86 % | 3,58 % | 7,01 % | 10,66 % | 14,24 % | 41,14 % | no disponible |

Nota: los resultados de v2.0 y v1.0 son de checkpoints internos o de línea base oficial VISAI citados por el autor; los valores de v3.0 están marcados como no verificados en el model-index.

## Requisitos de hardware

- VRAM para pesos NeMo en precisión completa: no disponible de forma explícita; con 618 M de parámetros, la inferencia en fp16 requiere aproximadamente 1,5-2 GB de VRAM, y en fp32 alrededor de 2,5-3 GB (estimación orientativa, no publicada por el autor).
- Versión ONNX Dynamic INT8: unos 632 MB de pesos, ejecutable en CPU sin GPU.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con ≥ 4 GB de VRAM sería suficiente para la versión NeMo (A100, H100, RTX 4090, RTX 3060, etc.).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con más de 4 GB de VRAM.
- Opciones de despliegue: NVIDIA NeMo para `.nemo`; ONNX Runtime para la versión INT8; el script `pruksa_longform.py` para audio largo.
- Rendimiento: ~80× tiempo real en CPU con la versión ONNX INT8 (dato del autor). No se publican cifras de latencia o throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Pruksa v3.0 | 618 M | th, en | CC-BY-SA-4.0 | FastConformer-RNNT, offline, ONNX INT8 |
| Pathumma ASR (`nectec/Pathumma-asr-rnnt-0.6b`) | ~0,6 B | th | CC-BY-SA-4.0 | Modelo base; VISAI All6 14,82 % según el autor |
| Pruksa-stream (`geniustree/pruksa-stream`) | no disponible | th, en | CC-BY-SA-4.0 | Variante en streaming a 560 ms; TVSpeech 5,67 %, Far 40,97 % |

No se dispone de comparativas con otros ASR tailandeses (por ejemplo, modelos de Whisper ajustados) en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en campo lejano es notablemente peor (CER 40,84 %) que en campo cercano (14,13 %); no es adecuado para captación a distancia sin micrófonos dedicados.
- Los benchmarks declarados están marcados como no verificados en el model-index y proceden del propio autor.
- El modelo está orientado a tailandés; el soporte de inglés se limita a habla mixta tailandés-inglés y no se documentan métricas específicas para inglés.
- Licencia CC-BY-SA-4.0: el uso comercial está permitido, pero exige atribución a Genius-Tree Co., Ltd. y compartir los pesos derivados bajo la misma licencia.
- No se documentan sesgos específicos ni tasas de alucinación; como todo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- La longitud máxima de audio no está especificada; para audio largo es necesario usar el troceador Pause-VAD incluido.

## Enlaces

- Hugging Face: https://huggingface.co/geniustree/pruksa
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
- Variante streaming: https://huggingface.co/geniustree/pruksa-stream
- Empresa: https://geniustree.co.th
- Licencia: https://creativecommons.org/licenses/by-sa/4.0/
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
