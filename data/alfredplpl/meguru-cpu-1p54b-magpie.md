# alfredplpl/meguru-cpu-1p54b-magpie

## Resumen

Meguru CPU 1.54B es un modelo de lenguaje de tipo Looped MoE (mezcla de expertos con reciclado de bloques) desarrollado desde cero por el autor independiente alfredplpl. Se distribuye con licencia MIT y esta disenado especificamente para inferencia en CPU, con un peso de aproximadamente 3,07 GB en BF16 y un total de 1.536.606.720 parametros. Su proposito es ofrecer un modelo conversacional en japones e ingles que pueda ejecutarse en hardware sin GPU, algo poco habitual en modelos de esta escala.

La arquitectura combina ocho bloques independientes que se ejecutan un total de doce veces: dos de entrada, cuatro intermedios compartidos que se recorren dos veces y dos de salida. Cada bloque contiene 42 expertos y cada token activa los dos mejores, lo que reduce el coste computacional por token. El vocabulario es de 16.384 tokens y la longitud de contexto es de solo 512 tokens, una ventana muy limitada que condiciona sus casos de uso.

El modelo fue preentrenado con aproximadamente 10.000 millones de tokens (3.000 millones iniciales mas 7.000 millones de continuacion), con una proporcion de japones a ingles de 1:8, y posteriormente ajustado con el dataset conversacional japones Magpie de LLM-jp (131.195 conversaciones, 16.400 pasos de SFT). Es relevante ahora como experimento reproducible de arquitectura MoE con bucles y como alternativa ligera para despliegues en CPU, aunque sus limitaciones de contexto y fiabilidad factual son notables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (transformer con 8 bloques, 12 ejecuciones por pasada) |
| Parametros totales | 1.536.606.720 |
| Parametros activos | 2 expertos de 42 por bloque (por token); total de parametros activos no disponible |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (distribucion en BF16 y ejecucion en FP32) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (BF16, ~3,07 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con mezcla de expertos y reciclado de bloques (looped transformer). Consta de ocho bloques independientes: dos de entrada, cuatro intermedios compartidos que se ejecutan dos veces y dos de salida, sumando doce ejecuciones por pasada. La dimension oculta es de 512 con 8 cabezas de atencion. Cada bloque contiene 42 expertos y cada token activa los dos de mayor puntuacion, lo que introduce dispersion en el calculo y reduce el coste por token frente a un modelo denso equivalente. El vocabulario es de 16.384 tokens y el contexto maximo de 512 tokens.

El preentrenamiento utilizo unos 10.000 millones de tokens en total: aproximadamente 3.000 millones en una primera fase y 7.000 millones adicionales en continuacion. La mezcla fue de japones e ingles en proporcion 1:8, con cerca de un 10% de FineWiki en ambos idiomas, complementada con FineWeb-Edu y FineWeb-2-Edu-Japanese. El ajuste supervisado (SFT) se realizo sobre el dataset japones de conversaciones Magpie de LLM-jp (`llm-jp/magpie-sft-v1.0`), con 131.195 conversaciones y 16.400 pasos de entrenamiento. La perdida de validacion del SFT fue de 1,8845 y la perplejidad de 6,58. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con enfasis en japones por el dataset de SFT.
- Razonamiento basico y respuesta a instrucciones conversacionales de un solo turno o multi-turno corto.
- Generacion de codigo y matematicas: no documentado de forma especifica; el modelo no se presenta como especializado en estas tareas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a japones e ingles; no se documentan otros idiomas.
- Capacidad especial: inferencia en CPU sin GPU, con un motor propio incluido en el repositorio (`engine.py`) y scripts de benchmark (`benchmark_cpu.py`).
- Modo de pensamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Demo conversacional en CPU: el modelo se puede ejecutar en un portatil o servidor sin GPU usando el motor incluido y PyTorch en CPU, con un consumo de memoria de 3,02 GiB en BF16 o 9,20 GiB en FP32. Es adecuado para prototipos y demostraciones publicas alojadas en Hugging Face Spaces.
- Asistente de chat japones de baja latencia en hardware modesto: con 512 tokens de contexto sirve para intercambios cortos de una o dos frases, como respuestas a preguntas frecuentes o generacion de texto breve en japones.
- Generacion de texto corto en ingles y japones para tareas de relleno o plantillas: por ejemplo, completar descripciones de producto o respuestas predefinidas donde no se requiera precision factual alta.
- Educacion y experimentacion con arquitecturas MoE: el modelo es un caso reproducible de Looped MoE entrenado desde cero, util para investigadores que quieran estudiar el comportamiento de expertos y bucles en modelos pequenos.
- Despliegue en entornos con restricciones de GPU: servidores de bajo coste o dispositivos edge donde no hay acelerador grafico y se necesita un modelo conversacional bilingue japones/ingles.
- Filtrado o clasificacion ligera de texto: con contexto corto puede emplearse para tareas de etiquetado simple o generacion de respuestas controladas, siempre con validacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de entrenamiento y de inferencia en CPU:

| Metrica | Valor |
|---|---|
| Perdida de validacion SFT | 1,8845 |
| Perplejidad de validacion SFT | 6,58 |
| Velocidad CPU BF16 (i5-12400F, 4 hilos, 64 tokens) | 5,47 tok/s |
| Velocidad CPU FP32 (i5-12400F, 4 hilos, 64 tokens) | 61,09 tok/s |
| Pico de RSS BF16 | 3,02 GiB |
| Pico de RSS FP32 | 9,20 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo esta disenado para CPU; en GPU no se documenta.
- GPU recomendadas: no disponible; el modelo no se ha validado en GPU segun la informacion proporcionada.
- Cabe en CPU consumer: si, con un consumo de RAM de 3,02 GiB en BF16 o 9,20 GiB en FP32. El ejemplo del autor usa un Intel Core i5-12400F con 4 hilos.
- Opciones de despliegue: motor propio incluido en el repositorio (`engine.py`) con PyTorch en CPU, Safetensors y Tokenizers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,47 tok/s en BF16 y 61,09 tok/s en FP32 en el hardware de referencia, con 64 tokens generados y 4 hilos. El rendimiento varia segun CPU, sistema operativo y cache de ficheros.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparacion rigurosa con modelos de la misma categoria. A continuacion se comparan caracteristicas estructurales con alternativas plausibles de tamano similar, sin datos de rendimiento:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Meguru CPU 1.54B | 1,54B (MoE, 2 de 42 expertos) | 512 | MIT | Looped MoE para CPU, japones/ingles |
| Qwen2.5-1.5B | 1,54B (denso) | 32.768 | Apache 2.0 | Transformer denso multilingue |
| SmolLM2-1.7B | 1,7B (denso) | 8.192 | Apache 2.0 | Transformer denso para edge |
| TinyLlama-1.1B | 1,1B (denso) | 2.048 | Apache 2.0 | Transformer denso en ingles |

La comparacion de rendimiento real no esta disponible; los modelos alternativos citados cuentan con benchmarks publicos, pero no se han contrastado con Meguru en las mismas condiciones.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (512 tokens), lo que impide conversaciones largas o documentos extensos.
- Riesgo alto de alucinacion: el autor advierte que el modelo puede identificarse con otro nombre, inventar informacion turistica o confundir hechos basicos.
- Repeticiones, desviaciones del tema y respuestas con problemas de seguridad documentadas por el autor.
- La perplejidad de 6,58 es una metrica de prediccion del siguiente token y no garantiza exactitud factual ni seguridad.
- Idiomas limitados a japones e ingles; no se documenta soporte para castellano ni otros idiomas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre calidad ni seguridad en produccion.
- No se documenta soporte para tool calling, agentes ni cuantizacion GGUF, lo que limita su integracion en pipelines estandar.
- El rendimiento en CPU depende fuertemente del hardware y del tipo de dato; BF16 puede ser mas lento que FP32 en algunas CPUs, como muestra el propio benchmark del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfredplpl/meguru-cpu-1p54b-magpie
- Demo de chat en CPU (Hugging Face Spaces): https://huggingface.co/spaces/alfredplpl/meguru-cpu-demo
- Dataset de SFT Magpie de LLM-jp: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Revision externa del modelo: https://note.com/fujimotec/n/n9296fc6617f4
- Configuracion del modelo: https://huggingface.co/alfredplpl/meguru-cpu-1p54b-magpie/blob/main/config.json
- Script de benchmark en CPU: https://huggingface.co/alfredplpl/meguru-cpu-1p54b-magpie/blob/main/benchmark_cpu.py
