# EIDORA/CLAP_HTSAT_Multimodal

## Resumen

CLAP HTSAT Multimodal es un paquete ONNX que expone los dos codificadores del checkpoint `laion/clap-htsat-unfused` (un encoder de audio HTSAT y un transformer de texto con tokenizador RoBERTa) para generar embeddings de 512 dimensiones en un espacio compartido entre audio y texto. Lo publica EIDORA dentro de su model zoo, empaquetando las proyecciones ya validadas de sus variantes audio-only y text-only sin modificar los bytes del grafo ONNX. El modelo base procede de LAION y se entrena con aprendizaje contrastivo sobre pares audio-caption.

El interés practico esta en que permite busqueda cross-modal (recuperar grabaciones a partir de una descripcion textual y viceversa), comparacion de similitud coseno entre modalidades y generacion de un vector combinado por Item cuando se aportan ambas entradas. No es un modelo generativo: es un extractor de caracteristicas con salida fija de 512 dimensiones, batch 1 y limites estrictos de entrada (10 segundos de audio, 512 tokens de texto).

El paquete esta pensado para ejecutarse con ONNX Runtime sobre CPU o CUDA (CoreML declarado pero no probado) y esta atado al ecosistema EIDORA (version minima 0.3.2). Su utilidad fuera de ese entorno es limitada: el grafo es reutilizable, pero la logica de combinacion de modalidades (media normalizada de los dos embeddings) es una convencion propia de EIDORA, no un encoder conjunto entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP HTSAT: encoder de audio HTSAT + transformer de texto (RoBERTa) con proyecciones preentrenadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | texto: 512 tokens incluyendo tokens especiales; audio: hasta 480.000 muestras (10 s a 48 kHz) |
| Tipos de cuantizacion | no disponible (se distribuye como grafo ONNX float32) |
| Idiomas soportados | no disponible; la model card indica que la calidad multilingue no esta establecida |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (opset 17), batch fijo 1; grafo de audio ~119,64 MiB y grafo de texto ~478,14 MiB; ~602 MiB de assets en runtime |

## Arquitectura y entrenamiento

El modelo base `laion/clap-htsat-unfused` combina un encoder de audio HTSAT con un transformer de texto y proyecciones que alinean ambas modalidades en un espacio comun mediante entrenamiento contrastivo. Segun la model card, el corpus de referencia es LAION-Audio-630K, con aproximadamente 633.000 pares audio-caption descritos en el paper arXiv:2211.06687. La model card advierte que no estan establecidos el mapeo exacto del checkpoint crudo, el subconjunto de entrenamiento, la distribucion de idiomas ni el historial de entrenamiento del encoder de texto heredado.

El empaquetado de EIDORA no anade entrenamiento: reutiliza las proyecciones de audio y de texto de sus variantes unimodales y las publica como un paquete ONNX con dos grafos. La combinacion de modalidades se realiza con una media normalizada (L2) de los dos embeddings de 512 dimensiones, con peso igual para cada encoder; no existe un encoder conjunto que modele interacciones entre una grabacion concreta y su descripcion. El preprocesado de audio fija mono, 48 kHz, 480.000 muestras desde el inicio por defecto y recorte al numero valido de muestras; el de texto usa tokenizador RoBERTa empaquetado con padding y truncamiento a la derecha a 512 tokens.

## Capacidades

- Generacion de embeddings de audio de 512 dimensiones a partir de waveform float32 `[1, 480000]` mas `valid_samples` int64 `[1]`.
- Generacion de embeddings de texto de 512 dimensiones a partir de `input_ids` y `attention_mask` int64 `[1, 512]`.
- Recuperacion cross-modal por similitud coseno entre audio y texto.
- Vector combinado por Item mediante media normalizada de los embeddings de audio y texto seleccionados.
- Comparacion y agrupamiento de grabaciones y descripciones en un mismo espacio vectorial.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No transcribe voz ni realiza reconocimiento de habla.
- No es un modelo generativo: no produce texto ni audio.

## Casos de uso

- Busqueda de archivos sonoros por descripcion: indexar los embeddings de audio de una fonoteca y consultar con descripciones textuales para recuperar las grabaciones mas proximas en similitud coseno.
- Etiquetado y enriquecimiento de catalogos: comparar el embedding de cada grabacion con un vocabulario controlado de descripciones para proponer etiquetas y revisarlas manualmente.
- Deduplicacion y agrupamiento de field recordings: proyectar los embeddings de audio y agrupar por cercania para detectar tomas redundantes o clusters de paisajes sonoros.
- Verificacion de consistencia audio-descripcion: calcular la similitud entre la grabacion y su descripcion de catalogo para detectar pares mal emparejados antes de publicar.
- Exploracion interactiva de colecciones: generar un vector combinado por Item (audio + descripcion) y visualizar una proyeccion para explorar similitudes entre registros de un archivo.
- Filtrado previo en pipelines de anotacion: descartar clips que no superan un umbral de similitud con la consulta antes de enviarlos a un anotador humano o a un modelo generativo.
- Analisis de entornos acusticos: comparar grabaciones de hasta 10 segundos de sonidos ambientales contra un conjunto de referencia para clasificacion gruesa por similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete ocupa ~602 MiB de assets, con grafos de ~119,64 MiB (audio) y ~478,14 MiB (texto), por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente memoria para los grafos; con TF32 desactivado (`NVIDIA_TF32_OVERRIDE=0`) para cumplir la tolerancia de validacion.
- Cabe en GPU de consumo: si, dado el tamano de los grafos; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime con execution providers CUDA, CoreML (declarado, no probado) y CPU; la integracion esta pensada para EIDORA >= 0.3.2.
- Latencia y throughput: no disponibles; batch fijo 1 limita el procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| EIDORA/CLAP_HTSAT_Multimodal | no disponible | 512 tokens de texto / 10 s de audio | audio + texto | apache-2.0 | ONNX |
| laion/clap-htsat-unfused | no disponible | 512 tokens de texto / 10 s de audio | audio + texto | no disponible en la informacion | safetensors (checkpoint original) |
| EIDORA/CLAP_HTSAT_Audio | no disponible | 10 s de audio | audio | apache-2.0 | ONNX |
| EIDORA/CLAP_HTSAT_Text | no disponible | 512 tokens | texto | apache-2.0 | ONNX |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos audio-texto en la informacion proporcionada.

## Limitaciones y advertencias

- El vector combinado es una media normalizada de dos representaciones alineadas; el modelo no aprende interacciones entre una grabacion concreta y su descripcion.
- No transcribe voz ni reconoce habla; el audio se limita a los primeros 10 segundos (480.000 muestras a 48 kHz) desde el inicio por defecto.
- La calidad multilingue no esta establecida y no se documenta la distribucion de idiomas del entrenamiento.
- Ruido, silencio, descripciones incompletas y diferencias de idioma o de condiciones de grabacion afectan a las similitudes.
- Batch fijo 1: no admite procesamiento por lotes en el grafo.
- CUDA requiere TF32 desactivado para superar la tolerancia de validacion; CoreML esta declarado pero no se ha probado.
- El paquete esta atado a EIDORA (version minima 0.3.2); la logica de combinacion de modalidades es una convencion de ese entorno.
- Riesgo de alucinacion no aplica en sentido generativo, pero las similitudes pueden producir agrupaciones enganosas si se interpretan sin escuchar las grabaciones y leer las descripciones originales.
- Licencia apache-2.0 para el empaquetado; conviene verificar las condiciones del checkpoint base `laion/clap-htsat-unfused` antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/CLAP_HTSAT_Multimodal
- Variante audio-only: https://huggingface.co/EIDORA/CLAP_HTSAT_Audio
- Variante text-only: https://huggingface.co/EIDORA/CLAP_HTSAT_Text
- Checkpoint base: https://huggingface.co/laion/clap-htsat-unfused/tree/8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a
- Paper: https://arxiv.org/abs/2211.06687
- Notas de release de LAION CLAP: https://github.com/LAION-AI/CLAP#pretrained-models
