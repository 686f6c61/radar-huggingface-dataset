# jssaluja/sravaani-sggs-kirtan-kl-stems-4817-epochs-2-dev-24-heads-base-first-fused-real50-smoke

## Resumen

SraVaani SGGS Kirtan KL Stems es un modelo de reconocimiento automático del habla (ASR) en panyabí, especializado en la transcripción de kirtan (canto devocional sij) y paath (recitación del Guru Granth Sahib). Lo desarrolla el usuario de Hugging Face `jssaluja` como un fine-tuning del modelo base `sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`, empleando destilación de conocimiento con una copia congelada del propio modelo base como profesor.

La innovación principal es que el estudiante aprende a separar las voces de los instrumentos dentro del propio modelo: durante el entrenamiento recibe la grabación real en el 50% de los clips de kirtan, de modo que no es necesario ejecutar un separador (como BS-RoFormer) antes de la inferencia. El modelo está orientado a escenarios con reverberación de sala (simulada, no grabada) y con mezclas donde los instrumentos tienen un volumen alto.

El modelo tiene 433.489.503 parámetros entrenables, arquitectura FastConformer con cabecera CTC, y un tamaño de repositorio de 36,8 GB. Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, y su licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabecera CTC (encoder + head + cabeceras auxiliares base_head y first_head) |
| Parametros totales | 433.489.503 (parámetros entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; el contexto lo determina la ventana de audio de entrada) |
| Tipos de cuantizacion | no disponible (se menciona exportación a ONNX y Core ML, sin cuantizaciones publicadas) |
| Idiomas soportados | pa (panyabí) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final/model.pt` con state dicts de encoder, head y cabeceras auxiliares); exportable a ONNX y Core ML; fichero de tokenizer/vocabulario `final/gurbani_512.model` |

## Arquitectura y entrenamiento

El modelo sigue la familia FastConformer con decodificación CTC, con cabeceras auxiliares (`base_head` y `first_head`) que reciben pérdidas ponderadas de 0,3 cada una. El entrenamiento es una destilación de conocimiento desde el modelo base congelado como profesor: el profesor recibe voces separadas con BS-RoFormer más 0,25 veces los instrumentos en seco, mientras que el estudiante recibe la grabación real en el 50% de los clips de kirtan y una versión con mayor volumen de instrumentos y reverberación de sala en el resto. La pérdida combina KL con el profesor, CTC con pesos `kl=0.5`, `ctc=1`, `enc=1` y L1 sobre el encoder en todos los clips retenidos.

Los datos de entrenamiento son 2.637 stems de kirtan core más 2.180 stems de Sukhpal no-raag, repartidos 50/50 por lote. Las aumentaciones incluyen ganancia uniforme de instrumentos 1,1-1,4, voces no más de 5 dB por debajo de los instrumentos, velocidad 0,9/1,0, transposición de +2 semitonos (solo estudiante, p=0), reverberación de sala media y grande (p=1), filtrado telefónico (p=0, ninguno pasa por Opus) y volumen ±6 dB. Se añade replay de 25% de paath hablado limpio (120 clips) y 2,5% de música (32 clips). Se descartan clips cuando el NCER del profesor supera el 10% en la versión limpia o el 80% en la versión del estudiante. Optimizador AdamW con `lr=1e-05` (warmup + cosine), 2 épocas, 16 pasos por época, batch de 8. La mejor época es la 2.

## Capacidades

- Reconocimiento automático del habla en panyabí específicamente entrenado para kirtan (canto devocional sij) y paath (recitación del Guru Granth Sahib).
- Robustez frente a mezclas con instrumentos de alto volumen: la separación de voz e instrumentos está aprendida dentro del modelo, sin necesidad de ejecutar un separador externo en inferencia.
- Cierta tolerancia a reverberación de sala (media y grande), entrenada con reverb simulada, no con grabaciones reales en salas.
- Salida CTC con cabeceras auxiliares (`base_head`, `first_head`) y encoder exportable a ONNX y Core ML.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modalidades distintas del audio a texto.
- Soporte multilingüe: no, solo panyabí (`pa`).

## Casos de uso

- Transcripción de kirtan en grabaciones de gurdwara: el modelo está entrenado con clips reales de colecciones como Fremont, Sidak y AKJ y con reverberación de sala simulada, por lo que puede transcribir canto devocional con acompañamiento instrumental sin un paso previo de separación de fuentes.
- Digitalización de archivos de recitación (paath): con un nCER de 0,00% en el conjunto de validación de paath (versión de estudio) y 4,14% en la versión con reverberación de sala, es adecuado para indexar y buscar pasajes del Guru Granth Sahib en grabaciones de recitación.
- Búsqueda y recuperación de pasajes en corpus de kirtan: al obtener transcripciones con nCER de 0,37% en el conjunto de desarrollo de kirtan (24 clips de vídeos de core-kirtan nunca vistos en entrenamiento), permite construir índices de texto para localizar shabads concretos.
- Subtitulado automático de vídeos de kirtan: con una WER de 2,40% en el conjunto de desarrollo de kirtan, es viable generar subtítulos de alta calidad en panyabí para contenido devocional.
- Investigación en ASR de bajo recurso: el modelo y su receta de destilación con separación aprendida interna sirven como referencia para otras lenguas con canto y música de fondo.
- Despliegue en dispositivos con exportación a Core ML u ONNX: el repositorio incluye `export_sravaani_onnx.py` y compatibilidad con exportación a Core ML, lo que permite integrar la transcripción en aplicaciones móviles o de escritorio.
- Evaluación de robustez acústica: los resultados comparados entre versión de estudio y versión con reverberación de sala (WER 2,98% frente a 14,04%/16,17% en kirtan official) permiten usar el modelo como banco de pruebas para estudiar el impacto de la reverberación en ASR.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados una sola vez tras el entrenamiento; profesor = modelo base, estudiante = época 2):

| Conjunto | Clips | Profesor WER / CER / nCER | Estudiante WER / CER / nCER |
|---|---:|---|---|
| Kirtan (official) | 32 | 2,98% / 1,18% / 0,65% | 2,98% / 0,90% / 0,26% |
| Kirtan (official), versión con sala fija | 32 | 14,04% / 6,24% / 5,74% | 16,17% / 7,42% / 6,40% |
| Paath (official) | 32 | 7,80% / 2,22% / 1,30% | 8,06% / 2,36% / 1,45% |
| Paath (official), versión con sala fija | 32 | 50,59% / 25,67% / 23,17% | 43,82% / 20,98% / 18,36% |
| Música retenida (salidas no vacías) | 16 | 0 | 0 |

Mejor época (menor NCER medio en desarrollo, real + sala, paath retenido): época 2.

| Conjunto de desarrollo | WER | nCER |
|---|---:|---:|
| Kirtan dev (24 clips, vídeos core-kirtan nunca entrenados) | 2,40% | 0,37% |
| Mismos clips, versión con sala fija (ganancia 1,3, reverb) | 32,34% | 14,29% |
| Paath val (32 clips) | 0,90% | 0,00% (v5: 0,00%) |
| Paath val, versión con sala fija | no disponible | 4,14% (v5: 4,55%) |

Historial de épocas:

| Época | Pérdida de entrenamiento | Clips ayudados | Clips descartados | Dev kirtan nCER | Dev hall nCER | Paath val WER | Paath val nCER | Paath hall nCER | Paath retenido | Música |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 1 | 1,7179 | 36,5% | 5,2% | 0,37% | 14,66% | 0,90% | 0,00% | 4,41% | sí | 0/16 |
| 2 | 1,3461 | 31,2% | 3,1% | 0,37% | 14,29% | 0,90% | 0,00% | 4,14% | sí | 0/16 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 433,5 M de parámetros en precisión completa (fp32) el peso ronda 1,7 GB; en fp16/bf16 aproximadamente 0,9 GB. No se publican cuantizaciones oficiales.
- GPU recomendadas: no disponible en la model card. Por tamaño, cabría en GPUs de consumo como RTX 4090, RTX 3090 o incluso GPUs con 4-8 GB de VRAM en fp16, pero no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del modelo, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: PyTorch con `final/model.pt` y `final/gurbani_512.model`; exportación a ONNX (`export_sravaani_onnx.py`) y a Core ML. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR CTC de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El propio modelo base (`jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`) actúa como referencia directa y se compara en la tabla de benchmarks anterior, con mejoras del estudiante en nCER de kirtan (0,26% frente a 0,65%) y en paath con sala fija (18,36% frente a 23,17%), y un ligero empeoramiento en kirtan con sala fija (6,40% frente a 5,74%) y en paath oficial (1,45% frente a 1,30%).

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SraVaani SGGS Kirtan KL Stems (este modelo) | 433.489.503 | no disponible | no disponible | Hugging Face, 0 descargas |
| SraVaani SGGS NCER train (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos ASR en panyabí | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- El modelo está entrenado y evaluado con reverberación de sala simulada, no con grabaciones reales en salas; el rendimiento en salas reales puede diferir.
- Degradación notable con reverberación: en kirtan official la WER pasa de 2,98% (estudio) a 16,17% (sala fija), y en paath official de 8,06% a 43,82%.
- Solo soporta panyabí (`pa`); no es multilingüe.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se publican datos sobre sesgos, tasa de alucinación en ASR ni comportamiento fuera del dominio (kirtan, paath y música de entrenamiento).
- El entrenamiento es corto (2 épocas, 16 pasos por época), lo que limita la generalización más allá de los conjuntos evaluados.
- El repositorio pesa 36,8 GB, muy por encima del tamaño de los pesos del modelo (433,5 M de parámetros), probablemente por artefactos de entrenamiento; conviene revisar el contenido antes de descargarlo.
- No se documentan cuantizaciones oficiales ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-kirtan-kl-stems-4817-epochs-2-dev-24-heads-base-first-fused-real50-smoke
- Modelo base: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
- Plan de entrenamiento mencionado en la model card: `KIRTAN_ROBUST_SRAVAANI_PLAN.md` en el repositorio `jsaluja/gurbani-asr-tools` (no se proporciona URL directa)
