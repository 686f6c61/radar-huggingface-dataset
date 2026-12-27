# algerian-nlp/EL-HARRACHI-Lite

## Resumen

EL-HARRACHI-Lite (الحراشي لايت) es un modelo ligero de síntesis de voz neuronal (text-to-speech) de 82 millones de parametros, adaptado por el colectivo Algerian NLP (Kamel Touati) a partir de `hexgrad/Kokoro-82M` (arquitectura StyleTTS2 + iSTFTNet). Su proposito es convertir texto en habla para darija argelina (`arq`), con soporte de alternancia de codigo (code-switching) hacia frances, un fenomeno cotidiano en el norte de Africa.

El modelo incluye tres voces argelinas predefinidas (`kahwa`, `rawi` y `loubna`), genera audio a 24 kHz en mono y no requiere audio de referencia en inferencia. Su relevancia radica en que cubre un hueco poco servido: la sintesis de voz en darija, una variedad arabe con escasos recursos, con un tamano de repositorio de solo 0,3 GB que permite desplegarlo en hardware modesto.

La evaluacion perceptiva formal (pruebas MOS, WER/CER mediante ASR inverso y similitud de hablante) esta pendiente; los unicos datos publicados son diagnosticos acusticos automaticos sobre 75 generaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (StyleTTS2 + PL-BERT de 12 capas + vocoder iSTFTNet) |
| Parametros totales | 82M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz; la entrada es texto con tabla fonetica de 178 slots IPA/puntuacion) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint PyTorch `kokoro_arabic.pth`) |
| Idiomas soportados | darija argelina (`arq`), con prestamos y code-switching al frances |
| Licencia | algerian-nlp-community-model-1.0 (se aplican tambien los terminos upstream de Kokoro) |
| Formato de pesos | PyTorch (`.pth`) y tensores de voz `.pt`; configuracion en `config.json` |
| Salida de audio | WAV mono a 24 kHz (80 canales mel) |
| Voces integradas | 3 personas (`kahwa`, `rawi`, `loubna`), vectores de estilo `[510, 1, 256]` |

## Arquitectura y entrenamiento

EL-HARRACHI-Lite parte de `hexgrad/Kokoro-82M`, por lo que hereda su diseno: StyleTTS2 como componente de sintesis, un codificador de lenguaje PL-BERT de 12 capas y un vocoder iSTFTNet. La adaptacion introduce un vocabulario fonetico IPA/puntuacion de 178 slots documentado en `config.json`, que mapea de forma nativa los fonemas de la darija `ɡ`, `q`, `v` y `p`, y parchea los fonemas faringeos `ʕ` (ع) y `ħ` (ح) a los slots 7 y 8.

El modelo incorpora tres embeddings de hablante en `voices/*.pt` con perfiles fonologicos diferenciados: `kahwa` enfatiza la velar sonora /ɡ/ con velocidad recomendada 1,08x, `rawi` enfatiza la oclusiva uvular /q/ a 0,88x y `loubna` ofrece un balance fonetico panargelino a 1,00x. El pipeline documentado convierte texto en darija a IPA aplicando primero un diccionario de prestamos franceses (por ejemplo, "c'est bon" a `seː boːn`) y luego mapeando grafias arabes a simbolos IPA.

No se han publicado detalles del volumen de datos de entrenamiento, su composicion, ni si se emplearon tecnicas de RLHF o DPO; tampoco se describe el proceso de fine-tuning acustico mas alla de la adaptacion a partir de Kokoro-82M.

## Capacidades

- Sintesis de voz multi-hablante para darija argelina en tres voces distintas, sin audio de referencia.
- Generacion de audio mono a 24 kHz, con 80 canales mel y vocoder iSTFTNet integrado.
- Manejo de code-switching con prestamos franceses frecuentes mediante un diccionario de transcripcion documentado.
- Control de velocidad de habla por voz (de 0,88x a 1,08x como valores recomendados).
- Transcodificacion texto a IPA con mapa de grafias arabes (گ, ڤ, پ, ع, ح, خ, ش, ج) a simbolos foneticos.
- Exportacion directa del modulo `KPipeline` de `kokoro` o carga del checkpoint para ajuste acustico.
- Separacion de segmentos largos mediante `split_pattern` por saltos de linea.

## Casos de uso

- Audiolibros y narracion en darija: la voz `rawi` proporciona un perfil narrativo formal con pausas medidas, adecuado para lectura de textos largos por capitulos.
- Podcasts y contenido urbano: la voz `kahwa` a 1,08x imita ritmo de presentador energetico, util para guiones de audio generados masivamente.
- Asistentes de voz en atencion al cliente: el modelo permite responder en darija local con 24 kHz y bajo coste computacional en entornos de call-center automatizados.
- Accesibilidad para personas con discapacidad visual: conversion de noticias o interfaces de aplicaciones a habla en francés-darija mixto, habitual en el dialecto.
- Generacion de voces para videos cortos y redes sociales: tres perfiles distintos permiten diversificar contenido sin grabar hablantes humanos.
- Prototipado de interfaces de voz en ecosistemas moviles: el tamano de 82M parametros y repositorio de 0,3 GB lo hace viable en CPU o GPU consumer.
- Pruebas de traje acustico y data augmentation: la carga directa del checkpoint y exportacion de embeddings (`voices/*.pt`) sirve para experimentar con ajuste fino o analisis de latentes de hablante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks perceptuales formales (MOS, WER/CER, similitud de hablante) contra lineas base externas en la informacion disponible. Solo se han publicado diagnosticos acusticos automaticos sobre 75 generaciones resultado de 25 prompts en 5 niveles de estres y las tres voces:

| Metrica de senal | Linea base sin ajustar / colapsada | EL-HARRACHI-Lite |
|---|---:|---:|
| Energia de formantes de habla (< 2 kHz) | 5,4% - 8,5% | 93,5% |
| Suelo de ruido de alta frecuencia (> 4 kHz) | 77,9% - 85,1% | 3,9% |
| Centroide espectral | 6.700 - 7.800 Hz | 576 - 996 Hz |
| Contorno de tono (F0) | ~6,88 Hz (plano) | 100 - 250 Hz |
| Recorte (clipping) | no disponible | 0,0% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 82M parametros en precisión FP16 el modelo ocupa del orden de 164 MB de pesos mas los tensores de voces (`[510, 1, 256]` cada uno), mas el overhead de la libreria `kokoro` y del pipeline.
- GPU recomendadas: cualquier GPU moderna (RTX 20xx o superior) es suficiente; tambien funciona en `cpu` segun el codigo de ejemplo del autor (`device = "cuda" if torch.cuda.is_available() else "cpu"`).
- Cabe holgadamente en GPU consumer y en entornos sin GPU dedicada, dado el bajo número de parametros.
- Opciones de despliegue: `kokoro` como libreria Python con `KModel` y `KPipeline`; el checkpoint `.pth` tambien puede cargarse directamente para inferencia o ajuste acustico. No se documentan conversiones a GGUF ni soporte en vLLM, llama.cpp o Ollama (son motores orientados a LLM, no a TTS).
- Latencia y throughput: no disponibles. El autor recomienda `split_pattern="\\n+"` para dividir textos largos y velocidades entre 0,88x y 1,08x segun voz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Evaluacion publicada |
|---|---:|---|---|---|---|
| EL-HARRACHI-Lite | 82M | texto -> WAV 24 kHz, 3 voces | darija (`arq`) + frances | algerian-nlp-community-model-1.0 | solo diagnosticos acusticos |
| Kokoro-82M (upstream) | 82M | texto -> WAV, varias voces | principalmente ingles y otros | Apache 2.0 | si, benchmarks publicados por el autor upstream |
| EL-HARRACHI (no-Lite) | no disponible en la informacion | no disponible | darija | no disponible | no disponible |
| Modelos TTS arabes genericos (por ejemplo XTTS, Bark) | no disponible en la informacion | texto -> audio, con clonacion | arabe estandar | variable | variable |

La comparativa detallada con `algerian-nlp/EL-HARRACHI` (version completa) no esta disponible en la informacion proporcionada, aunque el propio model card menciona que aun no se ha puntuado contra ella en una particion de test retenida.

## Limitaciones y advertencias

- Evaluacion perceptiva pendiente: no hay resultados de MOS, WER/CER ni similitud de hablante; los diagnosticos acusticos no sustituyen una validacion perceptual.
- No hay particion de test publica ni comparativa oficial frente a baselines o versiones anteriores.
- Riesgo de alucinacion fonetica en textos fuera de dominio: el pipeline depende de un diccionario manual de prestamos franceses (`FRENCH_LOANS`) y de un mapa explicito de grafias arabes a IPA, por lo que palabras no cubiertas pueden transcribirse de forma incorrecta.
- El vocabulario fonetico es de 178 slots, lo que limita combinaciones fuera del inventario IPA/puntuacion cubierto; los fonemas faringeos requieren un parche manual (`model.vocab["ʕ"]=7`, `model.vocab["ħ"]=8`).
- Restricciones de licencia: se aplica `algerian-nlp-community-model-1.0` y, ademas, los terminos upstream de Kokoro-82M; conviene revisar el archivo `LICENSE-MODEL` antes de uso comercial.
- Solo se soporta darija argelina con code-switching al frances; no se garantiza rendimiento en arabe estandar (MSA), arabe marroqui o tunecino, ni en otros idiomas.
- Solo 3 voces predefinidas (`kahwa`, `rawi`, `loubna`); no se documenta clonacion de voz con audio de referencia en inferencia.
- La salida es 24 kHz mono; no se documenta soporte para 44,1/48 kHz ni estereo.
- No se documenta cuantizacion ligera (GGUF, ONNX, int8) para reducir consumo en CPU; las opciones de optimizacion quedan a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/algerian-nlp/EL-HARRACHI-Lite
- Licencia del modelo: https://huggingface.co/algerian-nlp/EL-HARRACHI-Lite/resolve/main/LICENSE-MODEL
- Modelo upstream Kokoro-82M (referenciado en el model card): https://huggingface.co/hexgrad/Kokoro-82M
- Libreria `kokoro` para Python: instalable via `pip install kokoro`
- Version comparable mencionada (sin datos proporcionados): `algerian-nlp/EL-HARRACHI`
