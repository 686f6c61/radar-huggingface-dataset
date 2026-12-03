# EIDORA/CLAP_HTSAT_Audio

## Resumen

CLAP HTSAT Audio es un paquete ONNX publicado por EIDORA que exporta unicamente el codificador de audio del checkpoint `laion/clap-htsat-unfused`, un modelo de representacion audio-texto entrenado con aprendizaje contrastivo. El paquete devuelve un vector de 512 dimensiones por cada fragmento de audio de entrada, sin realizar transcripcion, deteccion de eventos ni fusion conjunta con texto. Su proposito es servir como extractor de embeddings de audio listo para produccion dentro del ecosistema EIDORA, con el preprocesado (repeticion y relleno, filtro log-mel) integrado en el propio grafo ONNX.

El modelo subyacente procede del trabajo Large-scale Contrastive Language-Audio Pretraining (CLAP) de Wu et al. (ICASSP 2023), que alinea representaciones de audio y texto mediante contraste sobre el conjunto LAION-Audio-630K, de aproximadamente 633.000 pares audio-descripcion. La arquitectura del codificador de audio es HTSAT (Hierarchical Token-Semantic Audio Transformer), un transformer jerarquico con atencion por ventanas adaptado a espectrogramas. El paquete exporta el codificador y su proyeccion, pero no el codificador de texto ni el mecanismo de fusion.

Es relevante ahora porque ofrece una via de despliegue ligera (grafo de unos 125 MB, formato ONNX opset 17, con soporte declarado para CUDA, CPU y CoreML) para busqueda y comparacion de audio por similitud, sin necesidad de cargar el stack completo de Transformers. La licencia Apache-2.0 y la disponibilidad del checkpoint original facilitan su integracion en pipelines comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP HTSAT (codificador de audio HTSAT, transformer jerarquico) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; ventana de audio de hasta 480.000 muestras (10 s a 48 kHz) |
| Tipos de cuantizacion | no disponible (paquete ONNX float32) |
| Idiomas soportados | no disponible (modelo audio-texto; el paquete no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); grafo de aproximadamente 125 MB, paquete de 131 MB |

## Arquitectura y entrenamiento

El codificador de audio es HTSAT, un transformer jerarquico con mecanismos de atencion por ventanas que opera sobre espectrogramas log-mel. El paquete integra en el grafo ONNX la preparacion de la senal: decodificacion del primer flujo de audio, mezcla a mono, remuestreo a 48.000 Hz, repeticion y relleno hasta 480.000 muestras, y filtro log-mel con FFT de 1.024, salto de 480 y 64 bandas mel con filtros Slaney. La salida pasa por el audio pooler, la proyeccion preentrenada y una normalizacion L2, produciendo un vector de 512 dimensiones. Las entradas son `waveform` (float32, `[1, 480000]`) y `valid_samples` (int64, `[1]`); la salida es `embedding` (float32, `[1, 512]`).

El entrenamiento original de CLAP se basa en aprendizaje contrastivo sobre pares audio-descripcion de LAION-Audio-630K, con inicializacion del backbone HTSAT preentrenado en AudioSet. La model card de EIDORA no declara entrenamiento adicional ni identifica con exactitud que checkpoint sin fusion de los publicados por LAION fue convertido, ni el subconjunto de entrenamiento ni el historial del codificador de texto asociado. El paquete hermano `EIDORA/CLAP_HTSAT_Text` contiene el codificador de texto correspondiente; ninguno de los dos realiza fusion conjunta de entradas.

## Capacidades

- Extraccion de embeddings de audio: un vector de 512 dimensiones por fragmento, normalizado en L2.
- Comparacion por similitud coseno entre fragmentos de audio (busqueda de sonidos similares, agrupamiento, deduplicacion).
- Exploracion de archivos de sonido ambiental, musica y voz, siempre en el espacio de representacion del codificador de audio.
- Compatibilidad con el codificador de texto hermano para comparar representaciones audio-texto de forma separada (sin fusion en un mismo grafo).
- Decodificacion de multiples formatos de entrada: WAV, FLAC, MP3, M4A, AAC, Ogg, Opus, WMA y AIFF.
- Ejecucion via ONNX Runtime con los proveedores declarados CUDA, CPU y CoreML.
- No realiza transcripcion de voz, identificacion de eventos ni combinacion de audio y texto.

## Casos de uso

- Busqueda de audio por similitud: indexar un archivo de sonidos con los embeddings de 512 dimensiones y recuperar los fragmentos mas proximos por similitud coseno; adecuado porque el vector es compacto y esta normalizado.
- Deduplicacion de archivos de audio: comparar embeddings de una coleccion para detectar grabaciones repetidas o casi identicas, con independencia de la codificacion del contenedor.
- Organizacion de archivos sonoros: agrupar grabaciones ambientales o musicales por proximidad en el espacio de embeddings antes de una revision manual.
- Deteccion de cambios de condiciones de grabacion: comparar embeddings de fragmentos de una misma fuente para localizar cortes o variaciones de ruido de fondo, dado que la model card advierte de su influencia en las similitudes.
- Emparejamiento audio-texto en dos etapas: usar este paquete para el audio y `EIDORA/CLAP_HTSAT_Text` para las descripciones, comparando ambos espacios por separado cuando no se requiere fusion conjunta.
- Preprocesado en pipelines de machine learning: generar caracteristicas de audio para modelos posteriores de clasificacion o clustering, aprovechando que el log-mel y el relleno ya estan dentro del grafo ONNX.
- Despliegue en entornos con CoreML o CPU: al declarar estos proveedores, el paquete puede ejecutarse en equipos sin GPU dedicada para tareas de extraccion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ocupa aproximadamente 125 MB en float32; el consumo real depende del proveedor de ejecucion y del tamano de lote (lote fijo de 1 en la interfaz descrita).
- GPU recomendadas: no se especifican en la informacion disponible; los proveedores declarados son CUDA, CPU y CoreML.
- GPU de consumo: por el tamano del grafo (unos 125 MB), es previsible que quepa en cualquier GPU de consumo con soporte CUDA, aunque no se aportan mediciones.
- Opciones de despliegue: ONNX Runtime con los proveedores CUDA, CPU o CoreML; version minima de EIDORA 0.3.0. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card advierte que la lista de proveedores declarados no garantiza que cada uno haya sido probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EIDORA/CLAP_HTSAT_Audio (este paquete) | no disponible | 480.000 muestras (10 s a 48 kHz) | Embedding de audio de 512 dim | Apache-2.0 | ONNX en Hugging Face |
| laion/clap-htsat-unfused (checkpoint original) | no disponible | misma ventana de audio | Embeddings de audio y texto con fusion | Apache-2.0 | Transformers en Hugging Face |
| EIDORA/CLAP_HTSAT_Text (paquete hermano) | no disponible | no disponible | Embedding de texto de 512 dim | Apache-2.0 | ONNX en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo acepta audio como entrada: no transcribe voz, no identifica eventos y no combina audio con texto.
- Limite de 10 segundos por elemento; por defecto se toma el inicio del primer flujo de audio. Las grabaciones largas no se dividen automaticamente en fragmentos.
- La extension del archivo no garantiza soporte de codec; el archivo debe contener un flujo de audio decodificable por EIDORA.
- La calidad de grabacion (silencio, ruido de fondo, saturacion, cambios de condiciones) puede alterar las similitudes aparentes.
- Los grupos obtenidos en una proyeccion no establecen por si mismos un evento, hablante o significado compartido; se recomienda escuchar los fragmentos originales.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de interpretar erroneamente similitudes como equivalencias semanticas.
- Sesgos: no documentados en la informacion disponible; el modelo hereda los sesgos del conjunto LAION-Audio-630K y de la inicializacion en AudioSet.
- Licencia Apache-2.0: permite uso comercial, pero exige atribuir a los autores originales de CLAP y conservar los avisos aplicables.
- La lista de proveedores de ejecucion declarados no implica que todos hayan sido probados; conviene validar el proveedor elegido en el entorno de destino.
- No se declara entrenamiento adicional ni se identifica con precision el checkpoint sin fusion convertido, lo que limita la trazabilidad completa del artefacto.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/EIDORA/CLAP_HTSAT_Audio
- Checkpoint original: https://huggingface.co/laion/clap-htsat-unfused
- Revision fijada del checkpoint: https://huggingface.co/laion/clap-htsat-unfused/tree/8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a
- Model card del checkpoint fijado: https://huggingface.co/laion/clap-htsat-unfused/blob/8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a/README.md
- Paquete hermano de texto: https://huggingface.co/EIDORA/CLAP_HTSAT_Text
- Paper de CLAP: https://arxiv.org/abs/2211.06687
- Repositorio de LAION CLAP: https://github.com/LAION-AI/CLAP
- Notas de versiones preentrenadas: https://github.com/LAION-AI/CLAP#pretrained-models
- Web de EIDORA: https://www.eidora.org/
