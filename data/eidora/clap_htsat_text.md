# EIDORA/CLAP_HTSAT_Text

## Resumen

EIDORA/CLAP_HTSAT_Text es un paquete ONNX que exporta unicamente el codificador de texto del modelo CLAP (Contrastive Language-Audio Pretraining) de LAION, en concreto el derivado del checkpoint `laion/clap-htsat-unfused`. El modelo original aprende un espacio latente compartido entre audio y texto mediante aprendizaje contrastivo; este paquete aísla la rama de texto para generar embeddings de 512 dimensiones a partir de descripciones de sonidos, notas de grabacion o pies de foto acusticos. Lo desarrolla EIDORA como parte de su model zoo orientado a ejecucion con ONNX Runtime.

La relevancia practica es acotada pero clara: permite comparar descripciones textuales de eventos sonoros con embeddings de audio generados por el paquete hermano `EIDORA/CLAP_HTSAT_Audio`, habilitando busquedas y agrupaciones multimodales sin necesidad de cargar el modelo completo. No es un modelo generativo ni un encoder de similitud semantica general: la representacion se aprendio para alineamiento audio-texto.

El paquete pesa aproximadamente 501 MB (grafo) y 506 MB (paquete completo), usa un tokenizador RoBERTa empaquetado, admite hasta 512 tokens por entrada y se distribuye bajo licencia Apache-2.0. La fecha de creacion del repositorio es diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto CLAP con proyeccion (base: HTSAT-unfused de LAION) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens, incluidos tokens especiales |
| Tipos de cuantizacion | no disponible (se distribuye como grafo ONNX, presumiblemente FP32) |
| Idiomas soportados | no disponible (la model card advierte que la calidad multilingue no esta establecida) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), con tokenizador RoBERTa empaquetado |

## Arquitectura y entrenamiento

El modelo subyacente es CLAP, presentado en el paper *Large-scale Contrastive Language-Audio Pretraining with Feature Fusion and Keyword-to-Caption Augmentation* (arXiv:2211.06687). CLAP entrena dos codificadores, uno de audio (HTSAT) y otro de texto (transformer tipo RoBERTa), y los alinea mediante una perdida contrastiva sobre pares audio-caption. El conjunto de entrenamiento de referencia es LAION-Audio-630K, con aproximadamente 633.000 pares audio-descripcion. Los autores publicaron variantes para audio general, AudioSet aumentado y versiones posteriores de musica y habla; la model card advierte que no debe asumirse que los checkpoints de musica/habla correspondan a este modelo.

Este paquete EIDORA no reentrena nada: exporta el codificador de texto y su proyeccion a ONNX (opset 17), con pooling del text pooler, proyeccion preentrenada y normalizacion L2. La entrada son `input_ids` y `attention_mask` (int64, `[1, 512]`), y la salida es un tensor `embedding` float32 de `[1, 512]`. El padding y el truncamiento son por la derecha por defecto, con tokens especiales añadidos y sin prefijo ni sufijo. La model card reconoce que no esta documentado el mapeo exacto del checkpoint crudo ni el historial completo de entrenamiento del codificador de texto heredado.

## Capacidades

- Generacion de embeddings de texto de 512 dimensiones por pasaje, normalizados en L2 y comparables por similitud coseno.
- Representacion de descripciones de sonidos y eventos acusticos en el espacio latente compartido de CLAP.
- Alineamiento con embeddings de audio generados por `EIDORA/CLAP_HTSAT_Audio`, lo que permite busqueda texto-a-audio y agrupaciones multimodales.
- Procesamiento de entradas de hasta 512 tokens con truncamiento configurable (izquierda o derecha).
- Ejecucion via ONNX Runtime con proveedores declarados CUDA, CPU y CoreML.
- No genera texto, no responde preguntas, no soporta tool calling ni razonamiento multi-paso, no procesa audio directamente y no realiza OCR ni transcripcion.

## Casos de uso

- Busqueda en catalogos de efectos de sonido: indexar las descripciones textuales de una biblioteca de SFX con este encoder y consultar por lenguaje natural, comparando la consulta contra embeddings de audio del paquete hermano para recuperar los clips mas cercanos.
- Etiquetado y agrupacion de grabaciones de campo: convertir las notas de grabacion (especie, habitat, hora) en vectores y agruparlas por similitud para detectar duplicados o clusters tematicos antes de una revision manual.
- Curacion de datasets audio-texto: verificar la coherencia entre pares caption-audio calculando la similitud coseno entre el embedding de texto y el de audio; los pares con similitud baja son candidatos a revision.
- Organizacion de archivos de postproduccion: representar las descripciones de sesiones y tomas para construir un indice semantico interno que permita recuperar material por tematica sonora.
- Filtrado previo en pipelines de anotacion: descartar o priorizar pasajes de texto que no describen contenido audible antes de enviarlos a un anotador humano o a un modelo mayor.
- Analisis de subtitulos y transcripciones (`.srt`, `.vtt`): proyectar lineas de subtitulo para estudiar la distribucion tematica de una pieza audiovisual y su relacion con la banda sonora.
- Prototipado de interfaces de recomendacion musical o de paisajes sonoros: usar los embeddings como caracteristica ligera en un sistema de ranking que combine texto y audio sin desplegar el CLAP completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion, similitud ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ocupa aproximadamente 501 MB; en FP32 y con overhead de runtime, el consumo tipico ronda 1-2 GB de VRAM, aunque no se ha publicado una medicion oficial.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre; el modelo es lo bastante pequeno para ejecutarse en GPUs integradas y en CPU.
- Cabe holgadamente en GPUs de consumo: GTX 1650, RTX 3060, RTX 4090, asi como en Apple Silicon via CoreML.
- Opciones de despliegue: ONNX Runtime (proveedores CUDA, CPU, CoreML) y el runtime de EIDORA (version minima 0.3.0). No se distribuye en GGUF ni en safetensors, por lo que llama.cpp, Ollama, vLLM o TGI no son aplicables directamente.
- Latencia y throughput: no disponibles. Al tratarse de un encoder de 512 tokens y una sola pasada, se espera una latencia de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| EIDORA/CLAP_HTSAT_Text | no disponible | 512 tokens | embedding 512-d | Apache-2.0 | ONNX | Hugging Face (0 descargas) |
| laion/clap-htsat-unfused | no disponible | 512 tokens (rama texto) | embeddings audio y texto | Apache-2.0 | PyTorch (Transformers) | Hugging Face |
| EIDORA/CLAP_HTSAT_Audio | no disponible | no aplica (audio) | embedding de audio | Apache-2.0 | ONNX | Hugging Face |
| sentence-transformers (familia general) | 22M-335M tipico | 256-512 tokens | embedding 384-768-d | Apache-2.0 / MIT | safetensors, ONNX | Amplia |

La comparacion con sentence-transformers es solo orientativa: aquellos modelos estan entrenados para similitud semantica general, mientras que este encoder esta especializado en alineamiento audio-texto y no debe usarse como sustituto en tareas de recuperacion de documentos o preguntas-respuestas.

## Limitaciones y advertencias

- La representacion se aprendio para alineamiento audio-texto, no para similitud semantica general; los embeddings pueden comportarse de forma inesperada en tareas de comparacion de frases ajenas al dominio sonoro.
- La calidad multilingue no esta establecida; la model card recomienda un modelo multilingue para colecciones en varios idiomas.
- Limite estricto de 512 tokens con truncamiento; los documentos largos deben dividirse manualmente y las representaciones parciales pueden perder informacion.
- No realiza OCR, extraccion de layout ni transcripcion; los PDFs, escaneos y grabaciones deben convertirse a texto antes.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos en similitud: agrupaciones en una proyeccion no implican tema, significado o autoria compartidos.
- Sesgos potenciales heredados de LAION-Audio-630K, incluyendo errores de OCR, ortografia historica y sesgos de los captions originales.
- El paquete declara proveedores CUDA, CPU y CoreML, pero la model card advierte que no esta garantizado que todos hayan sido probados en todas las plataformas.
- Uso comercial permitido bajo Apache-2.0, con obligacion de atribuir a los autores originales de CLAP y conservar los avisos aplicables.
- El modelo no combina entradas emparejadas ni genera audio; para audio-texto hay que orquestar ambos paquetes por separado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/EIDORA/CLAP_HTSAT_Text
- Modelo base: https://huggingface.co/laion/clap-htsat-unfused
- Revision fijada del checkpoint: https://huggingface.co/laion/clap-htsat-unfused/tree/8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a
- Paquete de audio hermano: https://huggingface.co/EIDORA/CLAP_HTSAT_Audio
- Paper CLAP: https://arxiv.org/abs/2211.06687
- Repositorio de LAION CLAP: https://github.com/LAION-AI/CLAP
- Notas de versiones preentrenadas: https://github.com/LAION-AI/CLAP#pretrained-models
