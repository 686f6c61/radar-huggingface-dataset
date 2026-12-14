# KhadijaYahya/quraa-models

## Resumen

Quraa es un paquete de artefactos de reconocimiento de hablante (voiceprints) orientado a la identificacion de recitadores del Coran en el navegador. No se trata de un modelo de lenguaje generativo, sino de un conjunto de pesos derivados del modelo preentrenado `speechbrain/spkrec-ecapa-voxceleb`, exportado a ONNX y acompanado de una galeria de embeddings. El autor es KhadijaYahya y el repositorio se publica bajo licencia Apache-2.0.

El componente principal es `ecapa.onnx`, una exportacion del clasico sistema ECAPA-TDNN de SpeechBrain entrenado sobre VoxCeleb. Recibe fragmentos de audio de 6 segundos a 16 kHz en mono (vector de entrada de 96000 muestras float32) y devuelve un embedding de 192 dimensiones. La transformada STFT se implementa internamente con capas Conv1d para poder ejecutarse en `onnxruntime-web`, lo que permite inferencia cliente-side sin backend.

El segundo componente es `gallery.bin`/`gallery.json`, que contiene un voiceprint promedio por conjunto de grabaciones para 199 recitadores, mas una proyeccion LDA para discriminar entre ellos. Los embeddings se derivaron de grabaciones de mp3quran.net y everyayah.com, pero el repositorio no incluye el audio original. Es relevante para desarrolladores que quieran construir funciones de identificacion de recitador en aplicaciones web de audio coranico con un consumo de recursos minimo (repo de 0,1 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (speaker embedding), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio fija de 6 s (96000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX float32) |
| Idiomas soportados | no disponible (dominio: recitacion coranica en arabe) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`ecapa.onnx`), galeria en `gallery.bin`/`gallery.json` |

Especificaciones adicionales de entrada/salida:

| Parametro | Valor |
|---|---|
| Entrada | `wav` float32 `[batch, 96000]` (6 s, 16 kHz, mono) |
| Salida | `emb` float32 `[batch, 192]` |
| Numero de recitadores en galeria | 199 |
| Proyeccion | LDA sobre embeddings |
| Libreria | speechbrain / onnxruntime-web |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network), una arquitectura de reconocimiento de hablante que combina bloques convolucionales 1D con atencion de canal y agregacion estadistica para producir embeddings de hablante. El checkpoint original `spkrec-ecapa-voxceleb` fue entrenado por SpeechBrain sobre VoxCeleb. En este repositorio se reexporta a ONNX y se reimplementa la STFT con Conv1d para compatibilidad con `onnxruntime-web`.

No se dispone de informacion sobre el proceso de entrenamiento adicional, numero de tokens o horas de audio, ni sobre fine-tuning especifico para recitacion coranica. La galeria de 199 recitadores se construyo a partir de grabaciones de mp3quran.net y everyayah.com, promediando embeddings por conjunto de grabaciones y ajustando una proyeccion LDA para separar identidades. No se documentan datos de validacion, metricas EER ni composicion exacta del conjunto de grabaciones.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio de 6 segundos.
- Identificacion de recitador del Coran entre 199 identidades mediante comparacion contra la galeria.
- Verificacion de hablante (misma persona / distinta persona) mediante similitud de embeddings.
- Inferencia en navegador con `onnxruntime-web`, sin necesidad de servidor.
- Procesamiento de audio mono a 16 kHz con ventana fija de 6 s.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.
- No dispone de modo thinking ni capacidades de agente.
- Capacidades multilingues no documentadas; el dominio de uso es recitacion coranica en arabe.

## Casos de uso

- Identificacion de recitador en una app web de audio coranico: el usuario sube o reproduce un fragmento de 6 s y la app compara el embedding contra `gallery.bin` para mostrar el nombre del recitador, todo en cliente con `onnxruntime-web`.
- Verificacion de autoria de una recitacion: dado un audio atribuido a un recitador concreto, calcular la similitud coseno entre el embedding extraido y el voiceprint de la galeria para detectar atribuciones erroneas.
- Organizacion automatica de bibliotecas de audio: procesar lotes de grabaciones y agruparlas por recitador usando los embeddings de 192 dimensiones y la proyeccion LDA.
- Filtrado y recomendacion: etiquetar recitaciones por recitador para construir sistemas de recomendacion o busqueda por voz dentro de un catalogo.
- Moderacion y control de calidad: detectar fragmentos que no corresponden al recitador declarado en metadatos de una plataforma de publicacion.
- Aplicaciones educativas: ejercicios de identificacion de recitadores o comparacion de estilos de recitacion con retroalimentacion inmediata en el navegador.
- Procesamiento offline en dispositivos de bajos recursos: al ser un modelo ONNX pequeno (repo de 0,1 GB) y de ventana fija, puede ejecutarse en moviles o navegadores sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se documentan metricas de EER, accuracy de identificacion ni comparaciones con otros sistemas de reconocimiento de hablante.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es pequeno y esta pensado para ejecucion en CPU via `onnxruntime-web`.
- GPU recomendadas: no aplica para el caso de uso principal (navegador); en servidor puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo esta disenado para inferencia en cliente.
- Opciones de despliegue: `onnxruntime-web` (navegador), `onnxruntime` (CPU/GPU en servidor), integracion con SpeechBrain para el checkpoint original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Licencia | Despliegue |
|---|---|---|---|---|
| Quraa (este repo) | ECAPA-TDNN ONNX + galeria | 192 dim, ventana 6 s | Apache-2.0 | Navegador (onnxruntime-web) |
| speechbrain/spkrec-ecapa-voxceleb | ECAPA-TDNN | 192 dim | Apache-2.0 | Python/SpeechBrain |
| Modelos de reconocimiento de hablante tipo x-vector | TDNN | 512 dim (tipico) | variable | Python |

La comparativa con alternativas especificas de identificacion de recitadores coranicos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas; su unica funcion es extraer embeddings de hablante.
- La galeria cubre solo 199 recitadores; cualquier recitador fuera de esa lista no podra identificarse correctamente.
- Ventana fija de 6 s a 16 kHz mono; audios con otra frecuencia de muestreo, estereo o duracion distinta requieren preprocesado.
- No se documentan metricas de rendimiento ni validacion, por lo que la fiabilidad en produccion no esta cuantificada.
- Riesgo de confusion entre recitadores con voces o estilos similares; la proyeccion LDA mitiga pero no elimina este riesgo.
- Las grabaciones originales no se incluyen; solo embeddings derivados, lo que limita la reproducibilidad del proceso de construccion de la galeria.
- Posibles sesgos derivados de la distribucion de grabaciones de mp3quran.net y everyayah.com (recitadores, calidad de audio, estilos).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y las grabaciones de origen pueden tener condiciones adicionales que conviene verificar.
- No se documentan idiomas soportados; el uso fuera del arabe coranico no esta validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KhadijaYahya/quraa-models
- Aplicacion Quraa (GitHub): https://github.com/Khadigayahya/quraa
- Modelo base: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- Fuente de grabaciones: https://mp3quran.net
- Fuente de grabaciones: https://everyayah.com
