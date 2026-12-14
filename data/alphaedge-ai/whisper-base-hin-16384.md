# alphaedge-ai/whisper-base-hin-16384

## Resumen

`alphaedge-ai/whisper-base-hin-16384` es una version podada (trimmed) de `openai/whisper-base` especializada en hindi (`hi`), publicada por el usuario alphaedge-ai. La poda se ha realizado mediante reduccion de vocabulario: se pasa de 51.865 tokens a 16.384 tokens, lo que reduce el numero de parametros del modelo de 72.593.920 a 54.427.648, es decir, un 25,02 % menos de parametros y un 68,41 % menos de entradas en el vocabulario.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper (modelo de reconocimiento automatico del habla con supervision debil a gran escala) y se distribuye en formato safetensors para la libreria transformers, con pipeline `automatic-speech-recognition`. Su interes practico es que mantiene un comportamiento esperado similar al modelo original para hindi con una huella de memoria notablemente menor, lo que facilita el despliegue en entornos con recursos limitados.

La seleccion de tokens del vocabulario se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo se publica bajo licencia Apache 2.0 y esta etiquetado como compatible con endpoints y con region EU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 54.427.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; el modelo base esta etiquetado como quantized) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 0,1 GB, 22 descargas, 0 likes, creado el 2026-05-29 y actualizado el 2026-12-14.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-base`: un encoder-decoder transformer disenado para reconocimiento automatico del habla, entrenado originalmente con supervision debil a gran escala (paper arXiv:2212.04356, Radford et al., 2022). El proceso de trimming no reentrena el modelo, sino que elimina del vocabulario los tokens poco relevantes para hindi y recorta las matrices de embedding y de salida en consecuencia, manteniendo el resto de pesos del modelo base.

La seleccion del vocabulario se hizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un vocabulario de 16.384 tokens frente a los 51.865 del original, con una reduccion del 25,02 % en parametros totales. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones tecnicas mas alla del propio metodo de trimming.

## Capacidades

- Transcripcion de voz a texto en hindi (`task: transcribe`).
- Traduccion de voz a texto si se configura `task: translate` en `generate_kwargs` (capacidad heredada de Whisper; no verificada en esta variante podada).
- Procesamiento de audio a 16 kHz, frecuencia de muestreo requerida por Whisper.
- Integracion directa con el pipeline `automatic-speech-recognition` de transformers mediante `AutoProcessor` y `AutoModelForSpeechSeq2Seq`.
- No dispone de tool calling, function calling, modo agente ni capacidades multimodales mas alla del audio de entrada.
- Capacidad multilingue limitada: el propio autor advierte que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens no frecuentes en hindi.

## Casos de uso

- Transcripcion de audio en hindi en produccion: el modelo puede integrarse en un pipeline de `automatic-speech-recognition` para convertir grabaciones de voz en texto, con una huella de memoria un 25 % menor que la del Whisper base original.
- Servicio de subtitulado para contenido en hindi: al procesar audio a 16 kHz y generar texto, es adecuado para generar subtitulos de videos o podcasts en hindi en entornos con GPU modestas.
- Atencion al cliente por voz en hindi: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutamiento, aprovechando que el modelo es ligero (54,4 M de parametros) y cabe en hardware de consumo.
- Procesamiento por lotes de archivos de audio en hindi: al reducir el tamano del repositorio a 0,1 GB, facilita el despliegue en contenedores y el escalado horizontal para transcripcion masiva.
- Integracion en aplicaciones moviles o de borde: el menor numero de parametros y vocabulario reduce el consumo de memoria, lo que permite ejecutar la transcripcion en dispositivos con recursos limitados.
- Investigacion sobre trimming de vocabularios: sirve como caso de estudio reproducible para evaluar el impacto de la reduccion de vocabulario en tareas de ASR, dado que el autor documenta el dataset de minado y las estadisticas de reduccion.
- Evaluacion comparativa frente al modelo base: util para medir la degradacion (o no) de calidad en hindi al pasar de 51.865 a 16.384 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,4 M de parametros en safetensors (aproximadamente 0,1 GB en disco en precision de 16 bits), la inferencia cabe holgadamente en cualquier GPU de consumo; no se proporcionan cifras exactas de VRAM en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU es suficiente por el tamano del modelo; no se especifican recomendaciones concretas en la model card.
- Cabe en consumer GPU: si, por el tamano reducido del modelo.
- Opciones de despliegue: pipeline de transformers (`automatic-speech-recognition`); el modelo esta etiquetado como `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-base-hin-16384 | 54.427.648 | 16.384 tokens | hi | apache-2.0 | no disponible |
| openai/whisper-base | 72.593.920 | 51.865 tokens | multilingue | apache-2.0 | no disponible |
| openai/whisper-small | no disponible en la informacion | no disponible | multilingue | apache-2.0 | no disponible |

La comparativa principal es frente a `openai/whisper-base`, del que deriva: la variante podada reduce parametros un 25,02 % y vocabulario un 68,41 %, a cambio de perder cobertura multilingue y quedarse en hindi. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en hindi: el autor advierte explicitamente que puede no funcionar bien en otros idiomas porque se eliminaron tokens no frecuentes en hindi.
- Riesgo de alucinacion: no se documenta en la model card, pero es una caracteristica conocida de los modelos Whisper en general; no hay datos especificos para esta variante.
- No se han publicado benchmarks que confirmen que el rendimiento en hindi sea equivalente al del modelo original; el autor indica que "deberia" comportarse de forma similar.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `openai/whisper-base` y del dataset de minado.
- El modelo esta etiquetado como `base_model_relation: quantized`, lo que indica que es una variante derivada del modelo base; no se detalla el proceso de cuantizacion.
- No se dispone de informacion sobre sesgos, latencia en produccion ni requisitos exactos de memoria.
- El numero de descargas (22) y likes (0) es muy bajo, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-hin-16384
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
