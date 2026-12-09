# EIDORA/CLAP_HTSAT_Audio

## Resumen

CLAP HTSAT Audio es un paquete de extraccion de caracteristicas de audio publicado por EIDORA, que empaqueta el codificador de audio del modelo CLAP (Contrastive Language-Audio Pretraining) de LAION en formato ONNX. El modelo original aprende un espacio compartido entre audio y texto mediante aprendizaje contrastivo, pero este paquete expone unicamente la rama de audio: recibe una forma de onda y devuelve un vector de 512 dimensiones por fragmento. No realiza transcripcion, clasificacion de eventos ni fusion multimodal.

El modelo subyacente, laion/clap-htsat-unfused, se entrena sobre LAION-Audio-630K, una coleccion de aproximadamente 633.000 pares audio-caption, y emplea una arquitectura HTSAT (Hierarchical Token-Semantic Audio Transformer) como codificador de audio. Este empaquetado concreto integra dentro del grafo ONNX la preparacion de la senal (mezcla a mono, remuestreo a 48 kHz, repeat-and-pad y banco de filtros log-mel), de modo que el usuario solo debe proporcionar la forma de onda cruda.

La relevancia practica del paquete reside en su formato: ONNX opset 17 con unos 125 MB, ejecutable en CUDA, CPU y CoreML, lo que facilita su integracion en pipelines de busqueda por similitud, archivado de audio o comparacion con embeddings de texto del paquete hermano CLAP_HTSAT_Text. Esta pensado para fragmentos de hasta 10 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP HTSAT (codificador de audio transformer jerarquico) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 segundos de audio (480.000 muestras a 48 kHz) |
| Tipos de cuantizacion | no disponible (pesos en float32 en el grafo ONNX) |
| Idiomas soportados | no disponible (modelo de audio, sin capacidades linguisticas propias) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El codificador de audio es un HTSAT (Hierarchical Token-Semantic Audio Transformer) que procesa espectrogramas log-mel. En este paquete, la preparacion de la senal esta embebida en el grafo ONNX: FFT de 1.024, hop de 480, 64 bins mel con filtros Slaney, mezcla a mono, remuestreo a 48.000 Hz y repeat-and-pad hasta 480.000 muestras. La longitud real se comunica mediante el tensor `valid_samples`. La salida pasa por el audio pooler, la proyeccion preentrenada y una normalizacion L2, produciendo un vector float32 de `[1, 512]`.

El entrenamiento original de CLAP es contrastivo audio-texto sobre LAION-Audio-630K, con inicializacion HTSAT preentrenada en AudioSet segun las notas de los autores. No se declara entrenamiento adicional por parte de EIDORA: el paquete es una exportacion del checkpoint laion/clap-htsat-unfused fijado en la revision `8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a`. La model card advierte que no se especifica con exactitud que checkpoint no fusionado se convirtio ni el subconjunto de entrenamiento completo, y que los checkpoints de musica/habla publicados por separado no deben asumirse equivalentes a este.

## Capacidades

- Extraccion de embeddings de audio: un vector de 512 dimensiones por fragmento, normalizado en L2.
- Comparacion por similitud coseno entre fragmentos de audio.
- Alineacion con el espacio de texto de CLAP: los vectores son comparables con los del paquete hermano CLAP_HTSAT_Text para busqueda audio-texto.
- Procesamiento de audio de hasta 10 segundos por elemento, con seleccion de inicio, centro, final o tiempo de inicio personalizado.
- Soporte de multiples formatos de entrada (WAV, FLAC, MP3, M4A, AAC, Ogg, Opus, WMA, AIFF) mediante la capa de decodificacion de EIDORA.
- Seleccion de canal de audio o mezcla a mono.
- No realiza transcripcion, identificacion de eventos ni fusion conjunta audio-texto.

## Casos de uso

- Busqueda de audio por similitud: indexar un archivo de sonidos con embeddings de 512 dimensiones y recuperar fragmentos acusticamente parecidos mediante similitud coseno, util en bibliotecas de efectos de sonido.
- Busqueda audio-texto: combinando este paquete con CLAP_HTSAT_Text, consultar un catalogo de audio mediante descripciones textuales comparando ambos espacios vectoriales.
- Deduplicacion de archivos de audio: detectar grabaciones duplicadas o casi identicas en un archivo comparando embeddings normalizados, robusto frente a diferencias de codificacion.
- Clasificacion y agrupamiento no supervisado: agrupar grabaciones ambientales o musicales por cercania en el espacio de embeddings para tareas de etiquetado asistido.
- Moderacion y triaje de contenido: prefiltrar grandes volumenes de audio (por ejemplo, deteccion de clips similares a material ya marcado) antes de una revision humana.
- Investigacion en representaciones audio-texto: generar caracteristicas para experimentos de recuperacion multimodal o como baseline en evaluaciones de modelos de audio.
- Integracion en pipelines ONNX: desplegar en entornos con onnxruntime (CUDA, CPU, CoreML) sin dependencias de PyTorch, por ejemplo en servicios de extraccion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el grafo ocupa aproximadamente 125 MB; la inferencia en float32 requiere un margen adicional para activaciones, del orden de pocos cientos de MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA para onnxruntime; no se requiere A100 ni H100. Tambien ejecutable en CPU y CoreML.
- Cabe en GPU consumer: si, incluidas GTX/RTX de gama baja y Apple Silicon via CoreML.
- Opciones de despliegue: onnxruntime (CUDA, CPU, CoreML) a traves de la aplicacion EIDORA; el paquete esta disenado para su uso dentro de EIDORA, no como checkpoint Transformers autonomo.
- Latencia y throughput: no disponibles. La ventana fija de 480.000 muestras (10 s) implica un coste de computo constante por elemento independientemente de la duracion real del clip.

## Comparativa con modelos similares

| Modelo | Modalidad | Embedding | Entrada maxima | Formato | Licencia |
|---|---|---|---|---|---|
| EIDORA/CLAP_HTSAT_Audio | Audio | 512 dim | 10 s | ONNX | Apache-2.0 |
| laion/clap-htsat-unfused | Audio + texto (fusion) | 512 dim (espacio compartido) | 10 s | PyTorch (Transformers) | Apache-2.0 |
| EIDORA/CLAP_HTSAT_Text | Texto | 512 dim | no disponible | ONNX | Apache-2.0 |

La diferencia principal frente al checkpoint original es el empaquetado: el modelo de LAION requiere PyTorch y preparacion manual del audio, mientras que este paquete integra la preparacion en el grafo ONNX y elimina la dependencia del framework. Frente al paquete de texto hermano, la funcionalidad es complementaria: uno codifica audio y el otro texto, y la comparacion entre ambos permite recuperacion cruzada.

## Limitaciones y advertencias

- Solo acepta audio como entrada; no transcribe habla, no identifica eventos y no fusiona audio y texto en una sola pasada.
- Limite estricto de 10 segundos por elemento; por defecto se toma el inicio del primer flujo de audio, lo que puede descartar informacion relevante.
- La similitud en el espacio de embeddings no implica identidad de evento, hablante o significado; la propia model card advierte de ello.
- La calidad de la grabacion (silencio, ruido de fondo, clipping, cambios de condiciones) altera las similitudes observadas.
- La decodificacion depende de los codecs soportados por EIDORA; la extension del archivo no garantiza compatibilidad.
- No se especifica la correspondencia exacta del checkpoint convertido ni el subconjunto de entrenamiento; los checkpoints de musica/habla de LAION no deben asumirse equivalentes.
- Licencia Apache-2.0 permite uso comercial, pero exige atribuir a los autores originales de CLAP y conservar los avisos aplicables.
- Los proveedores de ejecucion declarados (CUDA, CPU, CoreML) no implican que todos hayan sido probados en todas las plataformas.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/EIDORA/CLAP_HTSAT_Audio
- Paquete de texto hermano: https://huggingface.co/EIDORA/CLAP_HTSAT_Text
- Checkpoint original: https://huggingface.co/laion/clap-htsat-unfused
- Revision fijada: https://huggingface.co/laion/clap-htsat-unfused/tree/8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a
- Paper CLAP (ICASSP 2023): https://arxiv.org/abs/2211.06687
- Repositorio LAION CLAP: https://github.com/LAION-AI/CLAP
- Web de EIDORA: https://www.eidora.org/
