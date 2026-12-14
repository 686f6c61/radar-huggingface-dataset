# alphaedge-ai/whisper-medium-arb-16384

## Resumen

`whisper-medium-arb-16384` es una version podada (trimmed) del modelo `openai/whisper-medium` de OpenAI, publicada por el usuario `alphaedge-ai` y optimizada para reconocimiento automatico del habla (ASR) en arabe (`arb`). La poda consiste en reducir el vocabulario del tokenizador de 51.865 a 16.384 tokens, lo que elimina el 68,41% de las entradas del vocabulario y reduce el numero total de parametros en un 4,76%, pasando de 763.857.920 a 727.525.376 parametros.

El objetivo es obtener un modelo de transcripcion de voz en arabe con una huella de memoria menor y una salida mas contenida, manteniendo un rendimiento cercano al modelo original en ese idioma. El modelo se distribuye en formato `safetensors` bajo licencia Apache 2.0 y es compatible con la libreria `transformers` y con el pipeline `automatic-speech-recognition`.

Es relevante ahora porque la tecnica de trimming aplicada a modelos Whisper permite desplegar ASR en entornos con recursos limitados sin reentrenar desde cero, a costa de perder cobertura en otros idiomas distintos del arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 727.525.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/quantizadas) |
| Idiomas soportados | arabe (`arb`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un transformer encoder-decoder disenado para transcripcion y traduccion de voz, entrenado originalmente por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356). El modelo base tiene 763.857.920 parametros y un vocabulario de 51.865 tokens.

Sobre ese modelo base se aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario a 16.384 tokens seleccionados mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientados al arabe. Como consecuencia, se eliminan los tokens poco frecuentes en ese idioma y se recorta la matriz de embeddings y la capa de salida, reduciendo el numero de parametros en 4,76%. No se indica en la informacion disponible si hubo reentrenamiento adicional tras la poda, ni datos sobre RLHF/DPO. El modelo se marca como `base_model_relation: quantized` respecto a `openai/whisper-medium`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en arabe.
- Generacion de transcripciones a partir de audio muestreado a 16 kHz, segun el ejemplo de uso de la model card.
- Compatibilidad con el pipeline `automatic-speech-recognition` de `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline`.
- Soporte de las tareas propias de Whisper (transcribe/translate) a traves de `generate_kwargs`, aunque el modelo esta optimizado para transcripcion en arabe.
- Huella de memoria reducida respecto al modelo original gracias al vocabulario de 16.384 tokens.
- No se documentan capacidades de tool calling, agentes, vision ni audio adicionales mas alla de la transcripcion.

## Casos de uso

- Transcripcion de audio en arabe en entornos con memoria limitada: el modelo reduce el tamano de embeddings y de la capa de salida, por lo que puede desplegarse en GPU con menos VRAM que el `whisper-medium` original manteniendo la misma arquitectura encoder-decoder.
- Subtitulado automatico de contenido en arabe: se alimenta audio a 16 kHz al pipeline `automatic-speech-recognition` con `language="arabic"` y `task="transcribe"` para generar transcripciones que luego se sincronizan como subtitulos.
- Procesamiento por lotes de grabaciones en arabe: al tener un vocabulario mas pequeno, la decodificacion es mas ligera y adecuada para pipelines offline de transcripcion masiva.
- Integracion en aplicaciones de notas de voz: el modelo puede transcribir mensajes de voz en arabe dentro de una app movil o backend, siempre que se respete el muestreo a 16 kHz requerido por Whisper.
- Analisis de llamadas o reuniones en arabe: transcripcion de conversaciones para posterior indexacion o busqueda textual, aprovechando la compatibilidad con `transformers`.
- Prototipado de ASR en arabe con recursos de investigacion limitados: al ser un modelo mas pequeno que el original y con licencia Apache 2.0, es adecuado para experimentos academicos y pruebas de concepto.
- Despliegue en endpoints compatibles: la ficha indica `endpoints_compatible`, por lo que puede servirse en infraestructura de inferencia gestionada que acepte modelos de `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la ficha. Como referencia, el modelo tiene 727.525.376 parametros en safetensors (repo de 1,5 GB), lo que orienta a un consumo en torno a 1,5 GB en precision de los pesos almacenados, sin contar activaciones ni overhead del runtime.
- GPU recomendadas: no disponible. Al ser un modelo de ~727M de parametros, es apto para GPU consumer, aunque la ficha no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: si, por el tamano del modelo, aunque no se detallan modelos concretos ni configuraciones de cuantizacion.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-medium-arb-16384` | 727.525.376 | 16.384 tokens | no disponible (audio 30 s propio de Whisper) | apache-2.0 | Hugging Face |
| `openai/whisper-medium` (base) | 763.857.920 | 51.865 tokens | no disponible (audio 30 s propio de Whisper) | apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es frente a su modelo base `openai/whisper-medium`: el modelo podado reduce el vocabulario un 68,41% y los parametros un 4,76%, a cambio de perder cobertura en idiomas distintos del arabe.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para arabe (`arb`); la model card advierte explicitamente de que puede no funcionar bien en otros idiomas porque se eliminaron los tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinacion y errores de transcripcion propio de los modelos Whisper, no cuantificado en la ficha.
- No se han publicado benchmarks que respalden el rendimiento tras la poda; la model card solo afirma que "deberia comportarse de forma similar" al original.
- La reduccion de parametros es moderada (4,76%), por lo que el ahorro de memoria es limitado en comparacion con la reduccion del vocabulario.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de mineria (`lbourdois/fineweb-2-trimming`).
- El modelo registra solo 12 descargas y 0 likes, por lo que su validacion en produccion es limitada.
- Requiere audio muestreado a 16 kHz, segun el ejemplo de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-arb-16384
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
