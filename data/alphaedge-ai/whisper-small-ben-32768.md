# alphaedge-ai/whisper-small-ben-32768

## Resumen

`whisper-small-ben-32768` es una version podada (trimmed) de `openai/whisper-small`, desarrollada por alphaedge-ai, especializada en reconocimiento automatico del habla (ASR) para bengali (`bn`). La poda se ha realizado reduciendo el vocabulario del tokenizador de 51.865 a 32.768 tokens, lo que elimina los tokens poco frecuentes en bengali y reduce el numero total de parametros un 6,07%, pasando de 241.734.912 a 227.068.416 parametros.

El modelo mantiene la arquitectura encoder-decoder de Whisper (transformer seq2seq con encoder de audio y decoder de texto) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su interes practico reside en la reduccion de huella de memoria y del tamano del repositorio (0,5 GB) para despliegues de ASR en bengali, a costa de perder capacidad multilingue: al eliminar tokens no usados en bengali, el rendimiento en otros idiomas puede degradarse.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, siguiendo el metodo de trimming documentado en el blog de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder seq2seq para ASR) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bengali (`bn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un encoder que procesa espectrogramas mel de audio de 30 segundos y un decoder autorregresivo que genera tokens de transcripcion. Whisper fue entrenado originalmente por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356), y esta version no ha sido reentrenada desde cero, sino derivada mediante poda del vocabulario.

La innovacion concreta es el metodo de trimming: se minaron 200.000 textos de `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en bengali y se recorto el vocabulario de 51.865 a 32.768 tokens (reduccion del 36,82%). Esto elimina filas de la matriz de embeddings y de la capa de salida del decoder, reduciendo el numero de parametros un 6,07%. No se dispone de informacion sobre fine-tuning adicional, RLHF ni datos de entrenamiento especificos tras la poda.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en bengali.
- Traduccion de audio a texto dentro del paradigma Whisper (tarea `transcribe` documentada en el ejemplo de uso).
- Procesamiento de audio a 16 kHz (frecuencia de muestreo requerida por Whisper).
- Integracion con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y llamadas en bengali: el modelo convierte audio de 16 kHz en texto mediante el pipeline de `transformers`, adecuado para actas automaticas en equipos bangladesies.
- Subtitulado de contenido audiovisual en bengali: genera transcripciones que pueden sincronizarse como subtitulos en plataformas de video, con un modelo de solo 0,5 GB de repositorio.
- Atencion al cliente por voz en bengali: integrado en un pipeline ASR + LLM, permite transcribir consultas telefonicas antes de pasarlas a un sistema de respuesta.
- Archivado y busqueda de grabaciones: transcripcion masiva de audios historicos o periodisticos en bengali para indexacion y busqueda textual.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido hablado en bengali.
- Despliegue en entornos con memoria limitada: al reducir parametros y vocabulario, es apto para servir ASR en bengali en instancias pequenas o dispositivos con menos VRAM que el modelo original.
- Investigacion en poda de vocabulario: sirve como referencia reproducible del metodo trimming aplicado a Whisper para idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tamano (227 M de parametros en fp32, ~0,9 GB de pesos), cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponibles; el modelo es lo suficientemente pequeno para GPUs consumer como RTX 3060 o superiores, aunque no se documenta oficialmente.
- Cabe en consumer GPU: si, por el tamano de parametros (227 M), aunque no hay confirmacion en la model card.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`; compatibilidad con endpoints de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-ben-32768` | 227.068.416 | 32.768 | bengali | Apache 2.0 | 30 s (Whisper) |
| `openai/whisper-small` | 241.734.912 | 51.865 | multilingue | Apache 2.0 | 30 s (Whisper) |
| `openai/whisper-base` | no disponible | no disponible | multilingue | Apache 2.0 | 30 s (Whisper) |

La comparativa se limita al modelo base y a la variante `whisper-base` de la misma familia; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del bengali puede degradarse, ya que se eliminaron tokens no frecuentes en bengali.
- No se han publicado benchmarks que confirmen que el rendimiento en bengali iguala al del modelo original.
- Riesgo de alucinacion en transcripciones de audio ruidoso o con acentos no representados, inherente a Whisper.
- La ventana de audio de Whisper es de 30 segundos; audios mas largos requieren segmentacion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar atribuciones del modelo base y del dataset de mineria.
- El modelo tiene solo 37 descargas y 0 likes, por lo que su validacion en produccion es limitada.
- No se documentan cuantizaciones ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-ben-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
