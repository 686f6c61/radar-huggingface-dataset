# ConstantQJ/constant-edge-sst2

## Resumen

Constant Edge SST-2 es un clasificador binario de sentimiento (negativo / positivo) para ingles, publicado por James Kerr bajo el nombre Constant Systems en el repositorio ConstantQJ. No es un modelo generativo ni un transformer de gran tamano: es una red convolucional pequena sobre un vocabulario WordPiece podado de 10.907 tokens, con 383.618 parametros y un fichero ONNX de 1.542.385 bytes (1,47 MB). Su proposito es ofrecer inferencia de sentimiento en CPU, sin GPU, en entornos de borde y TinyML.

El modelo se entreno por destilacion de conocimiento (knowledge distillation) a partir de un BERT fine-tuneado como profesor (420 MB), lo que permite reducir el tamano en mas de dos ordenes de magnitud a costa de precision: 83,1% de accuracy en validacion de SST-2 frente al 92,2% del profesor en el mismo split. La latencia medida es de 0,067 ms por frase con padding a 128 tokens en una CPU Apple M-series con onnxruntime 1.32.

Es relevante para escenarios donde el coste por inferencia y el tamano del binario son criticos (dispositivos empotrados, filtrado previo en pipelines, clasificacion masiva en CPU), no para tareas que requieran razonamiento, contexto largo o multilingueismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional (CNN) sobre embeddings WordPiece; no es un transformer |
| Parametros totales | 383.618 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (padding/truncado fijo) |
| Tipos de cuantizacion | no disponible (el artefacto distribuido es un ONNX de 1,47 MB; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`); tokenizador WordPiece en `vocab.txt` + `vocab_map.json` |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional pequena que opera sobre ids de un vocabulario WordPiece podado: el vocabulario original de BERT uncased tiene 30.522 tokens y el modelo usa 10.907, con un mapeo `old_to_new` en `vocab_map.json` que redirige los tokens no mapeados a `unk_id`. La entrada es `input_ids` de tipo int64 con forma (batch, 128) y la salida son dos logits (negativo, positivo). El preprocesado replica el de BERT uncased: normalizador BertNormalizer con lowercase, pre-tokenizador BertPreTokenizer y post-procesador con `[CLS]`/`[SEP]`.

El entrenamiento se hizo exclusivamente sobre el dataset stanfordnlp/sst2 mediante destilacion de conocimiento desde un BERT fine-tuneado como profesor (420 MB, 92,2% en el mismo split). No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de SST-2, ni si hubo RLHF o DPO (no aplica a una tarea de clasificacion). El autor reporta 82,0% ± 0,8 de accuracy sobre 5 semillas de entrenamiento con la misma arquitectura, lo que da una idea de la varianza del procedimiento.

## Capacidades

- Clasificacion binaria de sentimiento en ingles: devuelve dos logits (negativo, positivo) por frase.
- Inferencia en CPU pura con ONNX Runtime, sin dependencia de GPU ni de frameworks de deep learning pesados.
- Tokenizacion integrada mediante la libreria `tokenizers` con vocabulario WordPiece podado y mapeo de ids.
- Entrada de longitud fija: padding o truncado a 128 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo thinking, vision ni audio.
- No es un modelo generativo: no produce texto, solo etiquetas.

## Casos de uso

- Filtrado de resenas en dispositivos empotrados: el modelo cabe en 1,47 MB y corre en CPU sin GPU, por lo que puede desplegarse en Raspberry Pi, moviles o microcontroladores con ONNX Runtime para clasificar resenas de producto localmente antes de enviarlas a un servidor.
- Pre-filtrado en pipelines de moderacion: usar el clasificador como primera etapa barata (0,067 ms por frase) para descartar contenido claramente negativo o positivo y reservar modelos mayores solo para los casos ambiguos.
- Analisis de sentimiento masivo en CPU: procesar grandes volumenes de resenas de peliculas o textos cortos en lotes sobre servidores sin GPU, aprovechando el bajo coste por inferencia.
- Clasificacion en tiempo real en aplicaciones de escritorio: integrar el ONNX en una app de escritorio o plugin para etiquetar texto del usuario sin llamadas a red ni dependencias de servicios externos.
- Etiquetado automatico de datasets: usar el modelo para pre-anotar sentimiento en corpus de resenas en ingles y reducir el trabajo manual de anotacion, aceptando el ruido de un 83,1% de accuracy.
- Demo educativa de destilacion de conocimiento: servir como ejemplo reproducible de como comprimir un BERT profesor de 420 MB a 1,47 MB manteniendo un 83,1% de accuracy, util en cursos y talleres de TinyML.
- Clasificacion de sentimiento en logs o tickets: etiquetar automaticamente tickets de soporte o comentarios en ingles en sistemas con recursos limitados, siempre que el dominio se parezca al de resenas de peliculas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SST-2 validation accuracy (872 frases) | 83,1% |
| Misma arquitectura sobre 5 semillas | 82,0% ± 0,8 |
| Profesor BERT en el mismo split (420 MB) | 92,2% |
| Tamano del fichero | 1.542.385 bytes (1,47 MB) |
| Latencia mediana (1 frase, padding a 128 tokens) | 0,067 ms en CPU Apple M-series, onnxruntime 1.32 |

Advertencia del autor: el split de validacion se uso tambien para elegir hiperparametros, por lo que 83,1% no es una puntuacion de test held-out. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo corre en CPU. El fichero ONNX ocupa 1,47 MB, por lo que la memoria necesaria es del orden de megabytes.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier GPU consumer y en practicamente cualquier CPU; tambien en dispositivos de borde con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (libreria oficial del modelo), con dependencias `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador ONNX).
- Latencia y throughput: 0,067 ms por frase (mediana) en CPU Apple M-series con onnxruntime 1.32; el throughput depende del hardware y del batching, no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Formato |
|---|---|---|---|---|---|
| Constant Edge SST-2 | 383.618 | 128 tokens | 83,1% (validacion) | Apache 2.0 | ONNX |
| BERT-base fine-tuneado (profesor) | ~110 M | 512 tokens | 92,2% (mismo split) | Apache 2.0 | safetensors / PyTorch |
| DistilBERT SST-2 | ~66 M | 512 tokens | no disponible en la informacion | Apache 2.0 | safetensors / PyTorch |

La comparativa con DistilBERT y otros destilados no puede completarse con datos de la informacion proporcionada; solo se dispone de las cifras del profesor reportadas por el autor. No se han publicado comparaciones con alternativas en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles y solo dominio de resenas de peliculas (SST-2); el rendimiento en otros dominios o registros no esta medido.
- Entrada fija a 128 tokens: textos mas largos se truncan y se pierde informacion.
- Precision limitada: 83,1% en validacion frente al 92,2% del profesor; el autor cifra la perdida en unos nueve puntos a cambio del tamano.
- El 83,1% no es una puntuacion de test held-out, ya que el split de validacion se uso para elegir hiperparametros.
- Riesgo de alucinacion no aplica (no es generativo), pero si de clasificacion erronea en frases ambiguas, sarcasmo o dominios distintos.
- Sesgos conocidos: no documentados por el autor; al entrenarse solo con SST-2 hereda los sesgos de ese corpus.
- Licencia Apache 2.0, permisiva para uso comercial; `vocab.txt` es el vocabulario de BERT de Google (Apache 2.0).
- Para produccion: fijar la version de onnxruntime y del tokenizador, ya que el mapeo de ids depende de `vocab_map.json` y de la configuracion exacta del tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConstantQJ/constant-edge-sst2
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- ONNX Runtime: https://onnxruntime.ai/
- Libreria tokenizers: https://github.com/huggingface/tokenizers
