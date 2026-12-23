# jssaluja/sravaani-sggs-kirtan-kl-stems-43246-epochs-8-dev-400-heads-base-first-fused-real100

## Resumen

SraVaani SGGS Kirtan KL Stems es un modelo de reconocimiento automático del habla (ASR) en panyabí, especializado en *gurbani* (texto sagrado sij) y en grabaciones de *kirtan* (canto devocional con acompañamiento instrumental). Lo desarrolla el usuario de Hugging Face `jssaluja` como un ajuste fino (*fine-tuning*) por destilación de conocimiento del modelo `sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`, usando una copia congelada de ese mismo modelo como profesor.

La aportación principal es su robustez frente a la música: el estudiante escucha la grabación real en el 100 % de los clips de kirtan y aprende implícitamente la separación de fuentes (el profesor, en cambio, recibe voces separadas con BS-RoFormer más un 0,25 de los instrumentos), de modo que en inferencia no hace falta ejecutar ningún separador previo. El modelo se entrenó durante 8 épocas con una pérdida combinada de KL hacia el profesor, CTC y L1 sobre el encoder, y se seleccionó la época 1 como mejor checkpoint según el NCER medio de desarrollo.

El repositorio ocupa 7,0 GB e incluye pesos en `final/model.pt` (state dicts de `encoder`, `head` y cabezas auxiliares), compatibles con `final/gurbani_512.model` y con los scripts de exportación a ONNX y Core ML. No se han publicado descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabeza CTC y cabezas auxiliares (`base_head`, `first_head`) |
| Parametros totales | No disponible (el autor indica 433.489.503 parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Panyabí (`pa`) |
| Licencia | No disponible |
| Formato de pesos | `final/model.pt` (state dicts de PyTorch); compatible con exportación a ONNX y Core ML |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura FastConformer (encoder convolucional aumentado con atención) con decodificación CTC y cabezas auxiliares. El ajuste fino se realizó por destilación de conocimiento: un profesor congelado (el modelo base `sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`) escucha voces separadas con BS-RoFormer más 0,25 de los instrumentos en seco, mientras que el estudiante recibe la grabación real en el 100 % de los clips de kirtan y una versión con reverberación de sala para el resto. La pérdida combina KL hacia el profesor (`kl=0.5`), CTC (`ctc=1`), L1 sobre el encoder (`enc=1`) y pesos auxiliares de 0,3 para `base_head` y `first_head`.

El entrenamiento usó 2.637 stems de kirtan core y 40.609 de Sukhpal no-raag, con un 50/50 por lote, y un 25 % de *replay* de paath hablado limpio (3.000 clips) más un 2,5 % de música (311 clips). Las aumentaciones del estudiante incluyen ganancia de instrumentos uniforme 1,1–1,4, velocidad 0,9/1,0, transposición de +2 semitonos, reverberación de sala (media y grande), filtrado de banda telefónica y variación de volumen de ±6 dB. Se descartaron clips cuando el NCER del profesor superaba el 10 % en la versión limpia o el 80 % en la versión del estudiante. Optimizador AdamW con `lr=1e-05` (warmup + coseno), 8 épocas, 500 pasos por época y `batch_size=8`. Se aplicó una guarda de paath: una época solo puede ser la mejor si su NCER de validación de paath (estudio y sala fija) no supera en más de 0,1 puntos al de la versión v5.

## Capacidades

- Reconocimiento automático del habla en panyabí para *gurbani* y *kirtan*.
- Transcripción de *paath* (recitación hablada del texto sagrado) con WER de validación de 0,85 % en la mejor época.
- Robustez frente a música y reverberación de sala: el modelo aprende la separación de fuentes de forma implícita, sin separador externo en inferencia.
- Rechazo de música sin voz: 0 de 81 clips de música aislada produjeron texto.
- Decodificación CTC con cabezas auxiliares (`base_head`, `first_head`).
- Exportación a ONNX y Core ML para despliegue en dispositivos.
- No hay soporte documentado de *tool calling*, agentes, visión ni audio más allá del ASR.

## Casos de uso

- **Transcripción de grabaciones de kirtan en gurdwara**: el modelo está entrenado con grabaciones reales con instrumentos y reverberación de sala, por lo que puede transcribir directamente sin preprocesar ni separar voces, lo que simplifica el pipeline de producción.
- **Indexación y búsqueda de archivos de gurbani**: al obtener transcripciones con NCER de 0,67 % en el conjunto de desarrollo de kirtan, se pueden generar índices de texto fiables para buscar pasajes en archivos de audio históricos.
- **Subtitulado automático de vídeos devocionales**: el modelo puede generar subtítulos en panyabí para vídeos de kirtan y paath, aprovechando su tolerancia a música de fondo y a la reverberación de sala.
- **Aplicaciones móviles de recitación**: el formato exportable a Core ML y ONNX permite integrar la transcripción en apps de dispositivos con recursos limitados para asistir en la recitación de paath.
- **Verificación de recitación en tiempo real**: con WER de 0,85 % en paath de validación, el modelo puede comparar la recitación del usuario con el texto de referencia y señalar errores.
- **Archivo y catalogación de colecciones (Fremont, Sidak, AKJ)**: el modelo está ajustado para mantener las grabaciones de estas colecciones tal como se registraron, lo que permite catalogar colecciones existentes sin reelaborarlas.
- **Filtrado de clips musicales sin voz**: al no generar texto en música aislada (0/81 clips), puede usarse para descartar fragmentos instrumentales en pipelines de procesamiento masivo.

## Benchmarks y rendimiento

Resultados del conjunto de test (puntuado una vez tras el entrenamiento; profesor = modelo base, estudiante = época 1):

| Conjunto | Clips | Profesor WER / CER / nCER | Estudiante WER / CER / nCER |
|---|---:|---|---|
| Kirtan (oficial) | 677 | 18,43 % / 7,77 % / 7,72 % | 18,80 % / 8,12 % / 7,98 % |
| Kirtan (oficial), versión sala fija | 677 | 48,58 % / 25,55 % / 27,98 % | 47,60 % / 25,68 % / 27,67 % |
| Paath (oficial) | 1569 | 12,15 % / 3,59 % / 1,98 % | 12,58 % / 3,74 % / 2,15 % |
| Paath (oficial), versión sala fija | 1569 | 53,11 % / 25,30 % / 27,01 % | 46,31 % / 21,33 % / 22,43 % |
| Música retenida (salidas no vacías) | 81 | 0 | 0 |

Resultados de desarrollo de la mejor época (época 1, menor NCER medio de desarrollo real + sala, con paath conservado):

| Conjunto | WER | nCER |
|---|---:|---:|
| Kirtan dev (400 clips) | 2,77 % | 0,67 % |
| Kirtan dev, versión sala fija | 29,20 % | 14,28 % |
| Paath val (200 clips) | 0,85 % | 0,12 % |
| Paath val, versión sala fija | No disponible | 2,27 % |

Resultados globales (mejor época) sobre 2.246 clips: WER 0,1347; CER 0,0436; NCER 0,0300; CCER 0,0500. Desglose: Paath (1.569 clips) WER 0,1258, CER 0,0374, NCER 0,0215, CCER 0,0431; Kirtan (677 clips) WER 0,1880, CER 0,0812, NCER 0,0798, CCER 0,0903; Música (81 clips) 0 con texto (0,00 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 433,5 millones de parámetros entrenables y un repositorio de 7,0 GB, la inferencia en fp32 rondaría los 1,7 GB de pesos, pero no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exportación a ONNX (`export_sravaani_onnx.py`) y Core ML; pesos en `final/model.pt` compatibles con `final/gurbani_512.model`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani SGGS Kirtan KL Stems | 433,5 M entrenables | No disponible | Kirtan test WER 18,80 %, NCER 7,98 %; Paath test WER 12,58 % | No disponible | Hugging Face (`jssaluja`) |
| SraVaani SGGS NCER base (profesor) | No disponible | No disponible | Kirtan test WER 18,43 %, NCER 7,72 %; Paath test WER 12,15 % | No disponible | Hugging Face (`jssaluja`) |
| Otros modelos ASR en panyabí | No disponible | No disponible | No disponible | No disponible | No disponible |

El estudiante queda ligeramente por detrás del profesor en los conjuntos oficiales (kirtan y paath), pero lo supera en las versiones con sala fija: en paath con sala fija reduce el WER de 53,11 % a 46,31 % y el nCER de 27,01 % a 22,43 %. No se dispone de comparativas con modelos ASR genéricos en panyabí en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- El idioma está restringido al panyabí (`pa`); no se documenta soporte multilingüe.
- El rendimiento cae notablemente en las versiones con reverberación de sala simulada: en kirtan, el NCER pasa de 7,98 % a 27,67 %; en paath, de 2,15 % a 22,43 %.
- La época seleccionada como mejor es la 1, no la última (época 8); el checkpoint publicado corresponde a la época 1.
- Los resultados de sala fija son simulados (habitación de gurdwara elegida por el audio del clip), no grabados en una sala real.
- Riesgo de alucinación en música: aunque el modelo no generó texto en los 81 clips de música retenidos, no hay garantía fuera de ese conjunto.
- Los parámetros entrenables indicados (433.489.503) no equivalen necesariamente al total del modelo.
- No hay datos de sesgos, latencia ni requisitos de hardware publicados.

## Enlaces

- Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-kirtan-kl-stems-43246-epochs-8-dev-400-heads-base-first-fused-real100
- Modelo base: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
- Plan de entrenamiento y scripts: `KIRTAN_ROBUST_SRAVAANI_PLAN.md` en `jsaluja/gurbani-asr-tools` (repositorio no enlazado en la información proporcionada)
- Scripts de exportación mencionados: `export_sravaani_onnx.py`, `kirtan_augment.py`, `final/gurbani_512.model` (no enlazados en la información proporcionada)
