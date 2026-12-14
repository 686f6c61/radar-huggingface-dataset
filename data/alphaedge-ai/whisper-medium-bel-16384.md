# alphaedge-ai/whisper-medium-bel-16384

## Resumen

`alphaedge-ai/whisper-medium-bel-16384` es una version recortada (trimmed) de `openai/whisper-medium` especializada en bielorruso (codigo de idioma `be`). El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Hugging Face para reducir el vocabulario del tokenizer de Whisper de 51.865 a 16.384 tokens, lo que elimina el 68,41% de las entradas del vocabulario y reduce el numero de parametros del modelo en un 4,76% (de 763.857.920 a 727.525.376 parametros).

El objetivo es obtener un modelo de reconocimiento automatico del habla (ASR) con una huella de memoria menor y un vocabulario adaptado al bielorruso, manteniendo un comportamiento cercano al modelo original en ese idioma. Es relevante para despliegues en entornos con recursos limitados o para pipelines de transcripcion centrados en bielorruso, donde el vocabulario completo de Whisper resulta innecesario.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, es compatible con la libreria `transformers` y con endpoints de inferencia, y esta etiquetado como `region:eu`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer seq2seq para ASR) |
| Parametros totales | 727.525.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bielorruso (`be`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 1,5 GB, 30 descargas, 0 likes, creado el 2026-06-01 y actualizado el 2026-12-14.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un encoder-decoder transformer disenado para reconocimiento automatico del habla, presentado en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (arXiv:2212.04356). El modelo base `openai/whisper-medium` fue entrenado con supervision debil a gran escala sobre datos de audio y texto, y este derivado no se ha reentrenado: la relacion con el modelo base es de cuantizacion/recorte (`base_model_relation: quantized`).

La modificacion aplicada es el trimming del vocabulario. Segun la model card, se utilizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para minar los tokens relevantes para el bielorruso, reduciendo el vocabulario de 51.865 a 16.384 tokens. Esto reduce el tamano del modelo en 4,76% y el vocabulario en 68,41%. No se proporciona informacion sobre el proceso de entrenamiento adicional, datos de audio utilizados ni tecnicas de ajuste (RLHF/DPO no aplican a un modelo ASR de este tipo).

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en bielorruso.
- Generacion de texto a partir de audio mediante el pipeline `automatic-speech-recognition` de `transformers`.
- Soporte de la tarea de transcripcion (`task: transcribe`) y seleccion de idioma (`language: belarusian`) en los argumentos de generacion.
- Entrada de audio a 16 kHz, frecuencia de muestreo requerida por Whisper.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de la transcripcion estandar de Whisper.
- Capacidad multilingue limitada: al haberse eliminado tokens no usados en bielorruso, el rendimiento en otros idiomas puede degradarse, segun advierte la propia model card.

## Casos de uso

- Transcripcion de reuniones y entrevistas en bielorruso: el modelo convierte audio de 16 kHz en texto mediante el pipeline de `transformers`, con un vocabulario reducido que disminuye el consumo de memoria frente a `whisper-medium` completo.
- Subtitulado automatico de contenido audiovisual en bielorruso: se puede integrar en un pipeline que carga el audio con `librosa`, lo remuestrea a 16 kHz y genera transcripciones para postprocesar en subtitulos.
- Archivado y busqueda de audio historico en bielorruso: la transcripcion permite indexar grabaciones y hacerlas consultables por texto.
- Atencion al cliente en bielorruso: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutamiento, aprovechando la reduccion de huella de memoria para despliegues en servidores modestos.
- Investigacion linguistica y corpus orales: generacion de transcripciones para estudios de lengua bielorrusa con un modelo especializado en ese idioma.
- Despliegue en entornos con recursos limitados: al tener un 4,76% menos de parametros y un vocabulario mucho menor, es adecuado para inferencia en CPU o GPU consumer cuando solo se necesita bielorruso.
- Prototipado rapido de aplicaciones de voz: la compatibilidad con `transformers` y endpoints permite integrarlo en demos y pruebas de concepto sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate) ni comparaciones cuantitativas con `openai/whisper-medium` u otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 727.525.376 parametros en precision completa (fp32) el modelo ocupa aproximadamente 2,9 GB, y en fp16 aproximadamente 1,5 GB, coherente con el tamano del repo de 1,5 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: si, por el tamano de pesos (aproximadamente 1,5 GB en fp16), es compatible con GPU consumer de gama media, aunque no se especifican modelos concretos.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`, endpoints de inferencia (etiqueta `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-medium-bel-16384 | 727.525.376 | no disponible (ventanas de 30 s) | no disponible | apache-2.0 | Hugging Face |
| openai/whisper-medium | 763.857.920 | no disponible (ventanas de 30 s) | no disponible | apache-2.0 | Hugging Face |
| openai/whisper-small | no disponible en la informacion | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a la familia Whisper; no se dispone de datos de rendimiento para establecer diferencias cuantitativas. La diferencia principal frente a `openai/whisper-medium` es el vocabulario reducido (16.384 frente a 51.865 tokens) y la especializacion en bielorruso.

## Limitaciones y advertencias

- El modelo esta optimizado para bielorruso; la model card advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado.
- No se han publicado benchmarks ni metricas de WER, por lo que el rendimiento real frente al modelo original no esta cuantificado.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es un comportamiento conocido en modelos Whisper; conviene validar transcripciones en produccion.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantia; no se indican restricciones adicionales.
- El proceso de trimming se basa en 200.000 textos de `lbourdois/fineweb-2-trimming`; la cobertura del vocabulario puede no ajustarse a dominios muy especificos.
- Requiere audio a 16 kHz; es necesario remuestrear las entradas.
- El modelo tiene muy pocas descargas (30) y 0 likes, lo que indica un uso limitado y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-bel-16384
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
