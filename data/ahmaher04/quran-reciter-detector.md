# ahmaher04/quran-reciter-detector

## Resumen

Quran Reciter Voiceprints es un sistema de identificacion de recitadores del Coran en conjunto cerrado (closed-set) desarrollado por ahmaher04. No se trata de un modelo generativo al uso, sino de un pipeline de reconocimiento de hablante combinado con alineamiento de texto: identifica cual de 243 recitadores publicos esta recitando en un clip de audio y, ademas, localiza la sura y el rango de aleyas correspondientes. El sistema emplea como encoder el modelo NVIDIA TitaNet-Small, que produce embeddings de 192 dimensiones, y un modelo Whisper afinado para arabe coranico (tarteel-ai/whisper-base-ar-quran) para la transcripcion y el alineamiento con el texto coranico plano.

El repositorio no contiene pesos de red neuronal: es una galeria de embeddings precalculados (matriz de 289 x 192, float32), el indice de versiculos (6.236 aleyas en 114 suras) y el codigo de puntuacion. La identificacion se realiza por similitud coseno entre la media de los embeddings de ventanas de 20 segundos del clip de consulta y las filas de la galeria. El sistema esta disenado para clips de 30 segundos y rechaza explicitamente audios de 15 segundos o menos.

Su relevancia practica reside en que resuelve un problema concreto de catalogacion y verificacion de recitaciones coranicas con un coste computacional minimo (una matriz de 222 KB y un encoder pequeno), lo que permite integrarlo en aplicaciones moviles. La licencia es propietaria (quran-reciter-voiceprint-1.0) y el unico idioma soportado es el arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de identificacion de hablante: encoder TitaNet-Small (192-d) + galeria de embeddings + alineador Whisper base afinado |
| Parametros totales | No disponible (el repositorio no contiene pesos de red; TitaNet-Small y Whisper base son modelos externos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 20 s con salto de 10 s, longitud de puntuacion disenada de 30 s, minimo estricto > 15 s |
| Tipos de cuantizacion | No disponible (la galeria se distribuye en float32; no se documentan cuantizaciones) |
| Idiomas soportados | Arabe (ar), especificamente arabe coranico |
| Licencia | quran-reciter-voiceprint-1.0 (propietaria, tipo "other") |
| Formato de pesos | `embeddings.safetensors` (float32, shape [289, 192]) y `embeddings.bin` (float32 little-endian, row-major, sin cabecera) |

## Arquitectura y entrenamiento

El sistema no entrena un modelo unico, sino que compone dos etapas. En la primera, cada clip de audio se segmenta en ventanas de 20 segundos con un salto de 10 segundos; cada ventana se procesa con NVIDIA TitaNet-Small para obtener un embedding de 192 dimensiones que se normaliza L2. Los vectores resultantes se promedian, replicando exactamente el procedimiento con el que se construyo la galeria. La galeria contiene 289 filas (una por grabacion; un mismo recitador puede aparecer varias veces si tiene varias riwayat o estilos) correspondientes a 243 recitadores, extraidas de un catalogo de 20 transmisiones (riwayat) y 289 grabaciones. La matriz ocupa 221.952 bytes y su SHA-256 es `f0c2561f7ce1d66f738819dcaee9c40362931b99695cc86226fb24dd4501d1fd`.

Para el enrolamiento se seleccionaron 6 suras por grabacion (67, 78, 36, 55, 18, 19, y numeros inferiores si faltaban), con 2 ventanas de 20 segundos por sura comenzando en los segundos 8 y 30. 269 grabaciones tienen las 12 ventanas completas, con una media de 11,7 y un minimo de 2. En la segunda etapa, el mismo clip se transcribe con tarteel-ai/whisper-base-ar-quran (descargado en el primer uso, no almacenado en el repositorio) y el texto se alinea contra el Coran plano incluido en `quran/ayahs.txt.gz` (6.236 aleyas). Los clips de mas de 30 segundos se dividen antes de la transcripcion, ya que una sola pasada sobre el clip completo devuelve una transcripcion vacia. Las lineas que aparecen en mas de un lugar del Coran (como el estribillo de ar-Rahman) se dejan como desconocidas. No se documenta el volumen de datos de entrenamiento de TitaNet-Small ni de Whisper en esta ficha; ambos son modelos externos preentrenados.

## Capacidades

- Identificacion de recitador en conjunto cerrado: nombra al recitador mas cercano entre 243 candidatos a partir de un clip de al menos 20 segundos (30 segundos es la longitud disenada).
- Localizacion de sura y rango de aleyas: transcribe el audio y lo alinea con las 6.236 aleyas de las 114 suras del Coran.
- Ranking con confianza: devuelve los tres mejores candidatos con su similitud coseno para que una persona confirme; el resultado nombrado es siempre el primero de los tres, incluso si el coseno es inferior a 0,70.
- Rechazo de entradas no validas: descarta clips de 15 segundos o menos, silencio y recitadores no enrolados.
- Verificacion de hablante: la misma representacion permite comparar pares de grabaciones (pares del mismo recitador: minimo 0,505, mediana 0,901; pares de recitadores distintos: mediana 0,370, percentil 99 de 0,672, maximo 0,819).
- Integracion en aplicaciones: la galeria se distribuye dentro de la aplicacion Muslim como `assets/reciter_id/embeddings.bin`, con el orden de filas alineado con `catalog.json` en `items`.
- Punto de entrada para Inference Endpoints mediante `handler.py`.
- No soporta tool calling, agentes, vision, audio generativo ni clonacion de voz.

## Casos de uso

- Identificacion de recitador en aplicaciones de audio coranico: dado un fragmento de 30 segundos, el sistema devuelve el nombre del recitador y los tres candidatos con su coseno, lo que permite etiquetar automaticamente grabaciones de archivo o verificar la autoria de una recitacion.
- Catalogacion y curaduria de bibliotecas de recitaciones: con 289 grabaciones de referencia y 243 recitadores, un servicio de archivo puede procesar lotes de audio, asignar recitador y localizar la sura y aleya para generar metadatos estructurados.
- Seguimiento de lectura en tiempo real en aplicaciones educativas: al alinear el texto recitado con las 6.236 aleyas, la aplicacion puede resaltar la aleya que se esta leyendo y avanzar el texto sincronizado con el audio.
- Verificacion de integridad de una grabacion: comparar la similitud coseno de un clip con la galeria permite detectar si una grabacion atribuida a un recitador concreto coincide con su voiceprint de referencia (mediana de 0,901 entre pares del mismo recitador).
- Moderacion de contenido y deteccion de suplantacion: el sistema rechaza recitadores no enrolados y clips demasiado cortos, lo que sirve como filtro previo en plataformas que publican recitaciones y necesitan descartar audio no verificado.
- Asistencia a personas con discapacidad auditiva o estudiantes de tajwid: la transcripcion y localizacion de aleyas permite generar subtitulos sincronizados y material de estudio con la referencia exacta de sura y aleya.
- Despliegue en movil o edge: al requerir solo una matriz de 222 KB y un encoder pequeno (TitaNet-Small), el pipeline puede ejecutarse en dispositivos con recursos limitados sin conexion, como ya hace la aplicacion Muslim.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card proporciona unicamente metricas internas de separacion de la galeria:

| Metrica | Valor |
|---|---|
| Pares del mismo recitador (131) | Coseno minimo 0,505; mediana 0,901 |
| Pares de recitadores distintos (19.861, semilla 0) | Mediana 0,370; percentil 99 0,672; maximo 0,819 |
| Umbral de nombrado | El primer candidato se nombra siempre, incluso con coseno < 0,70 |
| Grabaciones con las 12 ventanas completas | 269 de 289 |
| Media de ventanas por grabacion | 11,7 (minimo 2) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; la galeria ocupa 222 KB y el encoder TitaNet-Small es un modelo pequeno, por lo que la huella dominante es la del encoder y la del modelo Whisper base para la transcripcion.
- GPU recomendadas: no se especifican; por el tamano de los componentes, una GPU consumer moderna es suficiente. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con varios GB de VRAM; la model card no publica requisitos minimos.
- Opciones de despliegue: `handler.py` para Hugging Face Inference Endpoints; la libreria `reciter-identifier` incluida en el repositorio; sherpa-onnx aparece entre las etiquetas, lo que sugiere soporte de despliegue en runtime ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de pipeline).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el sistema se apoya en TitaNet-Small (reconocimiento de hablante de NVIDIA) y en whisper-base-ar-quran (transcripcion de arabe coranico de Tarteel AI), pero no se han publicado comparaciones de rendimiento frente a otros identificadores de recitadores.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quran Reciter Voiceprints (este) | No disponible (galeria de 289 x 192) | Ventana de audio de 20 s; clip de 30 s | quran-reciter-voiceprint-1.0 | Hugging Face (ahmaher04/quran-reciter-detector) |
| TitaNet-Small (encoder base) | No disponible en esta ficha | No aplica | No disponible en esta ficha | NVIDIA NeMo |
| whisper-base-ar-quran (transcriptor base) | No disponible en esta ficha | No aplica | No disponible en esta ficha | Hugging Face (tarteel-ai) |

## Limitaciones y advertencias

- Conjunto cerrado: solo identifica a los 243 recitadores enrolados; cualquier otra persona se rechaza o se fuerza al primer candidato, que puede ser incorrecto.
- Longitud minima estricta: los clips de 15 segundos o menos se rechazan; por debajo de 20 segundos el resultado no es fiable y 30 segundos es la longitud disenada.
- El sistema nombra siempre al primer candidato, incluso con coseno inferior a 0,70, por lo que la salida debe tratarse como sugerencia a confirmar por una persona, no como identificacion definitiva.
- No verifica que el audio sea realmente Coran mas alla de la coincidencia de transcripcion; audio no coranico puede producir alineamientos espurios.
- Las lineas repetidas en el Coran (por ejemplo, el estribillo de ar-Rahman) quedan como desconocidas en la localizacion de aleyas.
- No elige la riwayah por si mismo: cada grabacion es una fila independiente y la etiqueta (Hafs, Warsh, mushaf mujawwad, mushaf de ensenanza) es metadato del catalogo de origen.
- No debe usarse para clonar voces ni para imitar a un recitador; tampoco para identificar a personas privadas, ya que la galeria solo contiene grabaciones publicas.
- Licencia propietaria quran-reciter-voiceprint-1.0: es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no es una licencia open source.
- El repositorio no incluye los pesos del encoder ni de Whisper; estos se descargan por separado, lo que introduce una dependencia externa y posibles cambios de version.
- Idioma unico: arabe coranico; no soporta otros idiomas ni traduccion.
- Riesgo de alucinacion en la transcripcion de Whisper sobre audio ruidoso o con recitacion no estandar, lo que puede desalinear la sura y la aleya.

## Enlaces

- Hugging Face: https://huggingface.co/ahmaher04/quran-reciter-detector
- Encoder TitaNet-Small (NVIDIA NeMo): no disponible en la informacion proporcionada
- Transcriptor tarteel-ai/whisper-base-ar-quran: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- sherpa-onnx (etiqueta del modelo): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
