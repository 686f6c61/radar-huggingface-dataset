# d0d0d9/prisjam-models

## Resumen

Prisjam models es un repositorio de conversiones a ONNX de cuatro modelos de procesamiento de audio musical, publicadas por el desarrollador d0d0d9 como parte de Prisjam, una aplicacion open source de practica para musicos. No se trata de un modelo unico de lenguaje, sino de un paquete de utilidades de audio: un separador de pistas (htdemucs_6s), un refinador de bajo (htdemucs_ft_bass), un reconocedor de acordes (chords_lvc) y un detector de ritmo y tonalidad (beat_this). Los pesos originales pertenecen a sus autores (Meta AI, Music X Lab y JKU Linz) y se distribuyen sin reentrenamiento ni ajuste fino, solo convertidos al formato ONNX para su uso en la aplicacion.

El repositorio es relevante para desarrolladores que quieran integrar analisis musical en aplicaciones de escritorio o moviles sin depender de frameworks de Python pesados: al estar en ONNX, los modelos se pueden ejecutar con ONNX Runtime en multiples plataformas. El tamano total del repo es de 0,4 GB y la licencia global es MIT, aunque cada archivo conserva la licencia de su autor original (todas MIT). No hay informacion sobre idiomas, pipeline ni parametros de lenguaje porque no son modelos de texto.

Las conversiones incluyen archivos `.json` que describen como se alimenta cada red (frecuencia de muestreo, ventana, disposicion de bandas), y los scripts de conversion estan en el codigo fuente de Prisjam bajo `tools/model-lab/`. La aplicacion descarga los modelos en el primer uso y verifica cada archivo con un checksum SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de cuatro redes: Hybrid Transformer Demucs (htdemucs_6s y htdemucs_ft_bass), red de reconocimiento de acordes de gran vocabulario (chords_lvc) y red de beat tracking (beat_this) |
| Parametros totales | No disponible (no se publican recuentos por archivo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de audio, no de texto) |
| Tipos de cuantizacion | No disponible (los archivos se distribuyen como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT (global del repo; cada archivo conserva la licencia MIT de su autor) |
| Formato de pesos | ONNX (con archivos JSON de configuracion por modelo) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro conversiones independientes. `htdemucs_6s.onnx` (115 MB) es el modelo Hybrid Transformer Demucs de Meta AI, que combina un encoder/decoder convolucional con atencion transformer para separar una mezcla musical en seis pistas: voz, bateria, bajo, guitarra, piano y resto. `htdemucs_ft_bass.onnx` (174 MB) es la variante fine-tuned de htdemucs especializada en bajo, que se aplica sobre la salida del separador principal para reducir el sangrado de otros instrumentos. `chords_lvc.onnx` (9 MB) es una red de reconocimiento de acordes de gran vocabulario (ISMIR 2019) que promedia cinco redes publicadas en un solo archivo y usa el diccionario de acordes de los autores. `beat_this.onnx` (88 MB) es la red Beat This! (ISMIR 2024), que detecta pulsos, compases, tempo y tonalidad sin postprocesado DBN.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion de los datasets ni el uso de RLHF/DPO, porque no son modelos de lenguaje. Las conversiones no incluyen reentrenamiento ni ajuste fino: los pesos son los originales de cada autor, solo transformados a ONNX. La innovacion tecnica destacable es la propia conversion a ONNX con archivos JSON que documentan la interfaz de entrada de cada red, lo que facilita el despliegue multiplataforma con ONNX Runtime.

## Capacidades

- Separacion de fuentes musicales en seis pistas (voz, bateria, bajo, guitarra, piano y resto) con htdemucs_6s.
- Refinado especifico de la pista de bajo con htdemucs_ft_bass para reducir el sangrado de otros instrumentos.
- Reconocimiento de acordes, incluyendo septimas, acordes suspendidos e inversiones, con chords_lvc.
- Deteccion de pulsos, compases, tempo y tonalidad con beat_this, util para numeracion de compases, bucles y cuenta de entrada.
- Ejecucion multiplataforma mediante ONNX Runtime (escritorio, movil, web).
- Verificacion de integridad de cada archivo mediante checksum SHA-256 en la aplicacion Prisjam.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, porque no es un modelo de lenguaje.

## Casos de uso

- Aplicacion de practica musical: Prisjam usa los cuatro modelos para separar una cancion en pistas, mostrar acordes, marcar pulsos y compases, y permitir al musico practicar sobre la mezcla. Es el caso de uso original y el mas directo.
- Creacion de karaokes o pistas de acompanamiento: htdemucs_6s permite aislar la voz o eliminarla de una mezcla para generar versiones instrumentales, con la ventaja de que el modelo esta en ONNX y se puede ejecutar en un movil sin Python.
- Transcripcion de acordes para aplicaciones de aprendizaje: chords_lvc reconoce acordes con septimas e inversiones, lo que permite generar diagramas de acordes sincronizados con la reproduccion de audio en una app educativa.
- Sincronizacion y metronomo automatico: beat_this detecta pulsos, compases y tempo, lo que permite generar un metronomo alineado con la cancion o numerar compases para bucles de practica.
- Edicion de audio en el navegador: al ser ONNX, los modelos se pueden cargar con onnxruntime-web y ejecutar en el cliente, lo que permite separar pistas o detectar acordes sin enviar el audio a un servidor.
- Analisis musical por lotes: un pipeline en Python con ONNX Runtime puede procesar bibliotecas de canciones para extraer pistas, acordes y tempo, y almacenar los resultados en una base de datos para busqueda o recomendacion.
- Prototipado rapido en investigacion: los archivos JSON documentan la interfaz de entrada de cada red, lo que facilita reutilizar las conversiones en experimentos de separacion de fuentes o beat tracking sin depender de los repositorios originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los tamanos de archivo (115 MB, 174 MB, 9 MB y 88 MB) sugieren que los modelos caben holgadamente en GPUs de consumo, pero no se documenta el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible. Al ser modelos pequenos en ONNX, deberian funcionar en GPUs de consumo como RTX 3060 o superiores, y tambien en CPU mediante ONNX Runtime, pero no hay datos oficiales.
- Cabe en consumer GPU: previsiblemente si, dado el tamano de los archivos, aunque no se confirma en la model card.
- Opciones de despliegue: ONNX Runtime (escritorio, movil y web con onnxruntime-web); la aplicacion Prisjam los descarga en el primer uso y verifica el checksum SHA-256.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prisjam models (este repo) | Separacion de fuentes, acordes y beat tracking en ONNX | 0,4 GB total (115 MB + 174 MB + 9 MB + 88 MB) | ONNX | MIT | Hugging Face |
| Demucs original (facebookresearch/demucs) | Separacion de fuentes | No disponible en la informacion | PyTorch | MIT | GitHub |
| Beat This! original (CPJKU/beat_this) | Beat tracking | No disponible en la informacion | PyTorch | MIT | GitHub |
| Large-Vocabulary Chord Recognition original (music-x-lab) | Reconocimiento de acordes | No disponible en la informacion | PyTorch | MIT | GitHub |

La comparativa se limita a los repositorios originales de los que proceden las conversiones, porque no se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada. La ventaja de este repo es el formato ONNX y la interfaz JSON documentada; la desventaja es que no incluye los modelos de guitarra de becruily y listra92 por falta de permiso de redistribucion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso en ese sentido es inviable.
- Los pesos son conversiones de los originales; los sesgos y limitaciones de cada modelo original se heredan sin cambios.
- No se incluyen los modelos de guitarra de becruily (Mel-Band RoFormer) ni de listra92 (lead/rhythm guitar) porque sus autores no han dado permiso de redistribucion; el usuario debe aportar su propia copia convertida.
- La licencia MIT permite uso comercial, pero cada archivo conserva la licencia de su autor original; hay que respetar los avisos de copyright de Meta AI, Music X Lab y JKU Linz.
- No hay informacion sobre cuantizacion, latencia ni consumo de memoria, lo que dificulta planificar el despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de validacion externa.
- La calidad de la separacion de fuentes depende del modelo original htdemucs_6s; el refinado de bajo solo mejora esa pista concreta.
- No se documentan idiomas porque no aplica, pero el reconocimiento de acordes y beat tracking esta entrenado sobre musica occidental; puede tener limitaciones en otros generos o tradiciones musicales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/d0d0d9/prisjam-models
- Demucs (Meta AI): https://github.com/facebookresearch/demucs
- Beat This! (JKU Linz): https://github.com/CPJKU/beat_this
- Large-Vocabulary Chord Recognition (Music X Lab): https://github.com/music-x-lab/ISMIR2019-Large-Vocabulary-Chord-Recognition
- Paper Hybrid Transformers for Music Source Separation (ICASSP 2023): no disponible como enlace directo en la informacion
- Paper Beat this! Accurate beat tracking without DBN postprocessing (ISMIR 2024): no disponible como enlace directo en la informacion
- Paper Large-Vocabulary Chord Transcription via Chord Structure Decomposition (ISMIR 2019): no disponible como enlace directo en la informacion
