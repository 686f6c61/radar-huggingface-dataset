# glyd/Qwen3.5-2B-swift

## Resumen

Qwen3.5-2B-swift es una cuantizacion del modelo Qwen/Qwen3.5-2B publicada por el usuario glyd bajo el nivel de compresion "linnet" de su motor Glyd. Se trata de un checkpoint de 1,3 GB que reduce el peso original en bf16 (3,8 GB) en un 65%, con una precision efectiva de aproximadamente 5,5 bits por peso. La cuantizacion se realizo una unica vez a partir de los pesos bf16 originales y no es sin perdidas: la divergencia KL respecto a bf16 medida sobre WikiText-2 es de 0,0224.

El modelo conserva la arquitectura y capacidades del Qwen3.5-2B original, pero solo la parte de texto: la componente de vision no esta incluida en este checkpoint. Esta pensado para ejecutarse exclusivamente con el motor propietario de Glyd (`glyd run`), que requiere Linux, una GPU NVIDIA y el driver 580 o superior. No es compatible con vLLM ni con transformers en el momento de su publicacion.

Su relevancia practica es la de ofrecer una variante de muy bajo consumo de memoria (2,2 GB en contexto de 4k en una RTX 4090) con velocidades de generacion de 443 tokens por segundo en esa misma GPU, lo que lo hace atractivo para despliegues de inferencia de texto en hardware de consumo o en GPUs profesionales de gama media, siempre que se acepte la dependencia del motor Glyd y la perdida de fidelidad respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), cuantizada con el esquema "linnet" de Glyd |
| Parametros totales | 1.881.825.088 (segun la model card); 1.296.130.995 segun los safetensors del repo |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k tokens (soportado en RTX 4090, L40S, L40 y RTX A6000) |
| Tipos de cuantizacion | Aproximadamente 5,5 bits por peso (etiquetado como "8-bit" en el Hub por conteo de bytes empaquetados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere el motor Glyd para su ejecucion) |

## Arquitectura y entrenamiento

El checkpoint parte del modelo Qwen/Qwen3.5-2B en su commit `15852e8c`, un transformer de la familia Qwen3.5 con aproximadamente 1,88 mil millones de parametros. Sobre esos pesos bf16 se aplico una cuantizacion post-entrenamiento de tipo "linnet", definida por Glyd como un esquema con perdida que empaqueta los pesos a unos 5,5 bits por peso. No se realizo ningun reentrenamiento ni ajuste fino: la model card indica explicitamente que la cuantizacion se hizo una sola vez desde los pesos originales.

La metrica de fidelidad reportada es la divergencia KL entre las probabilidades del siguiente token del checkpoint cuantizado y las del bf16 original, evaluada sobre WikiText-2, con un valor de 0,0224. Para comparar, el nivel "kestrel" del mismo autor, de 1,5 GB, presenta una KL de 0,00581, por lo que linnet prioriza el ahorro de tamano y velocidad a costa de una mayor desviacion respecto al modelo base. No se detallan en la informacion disponible los datos de entrenamiento originales, la composicion del dataset ni si el modelo base incorporo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del Qwen3.5-2B original.
- Razonamiento y respuesta a instrucciones en formato chat, al conservar la estructura del modelo base.
- Generacion de codigo y matematicas, segun las capacidades del modelo Qwen3.5-2B subyacente (no verificadas de forma independiente en este checkpoint).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no enumera idiomas.
- Vision: no incluida; el checkpoint es solo texto.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la informacion disponible.

## Casos de uso

- Inferencia de texto de baja latencia en GPU de consumo: con 2,2 GB de memoria a contexto de 4k y 443 tokens/s en una RTX 4090, es adecuado para prototipos interactivos y demos locales donde el coste de memoria es critico.
- Generacion de texto por lotes en servidores con L40S o L40: los 355 y 352 tokens/s respectivamente permiten procesar volumenes moderados de peticiones con un solo acelerador.
- Chatbots y asistentes conversacionales autoalojados: el contexto de 32k permite mantener conversaciones multi-turno largas sin truncar el historial, siempre que se ejecute sobre Glyd.
- Procesamiento de documentos de longitud media: resumenes, extraccion de entidades o clasificacion de textos de hasta 32k tokens en entornos con una unica GPU.
- Sustitucion de modelos mayores en pipelines con restricciones de VRAM: cuando un modelo de 7B o superior no cabe en el hardware disponible, este checkpoint ofrece una alternativa de 1,3 GB con calidad degradada de forma controlada (KL 0,0224).
- Experimentacion e investigacion sobre cuantizacion: sirve como referencia para estudiar el compromiso entre tamano, velocidad y divergencia KL frente a bf16 en modelos de ~2B.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para este checkpoint. Los unicos datos de rendimiento disponibles son de velocidad y memoria:

| Metrica | bf16 (original) | kestrel | linnet (este repo) |
|---|---|---|---|
| Tamano | 3,8 GB | 1,5 GB | 1,3 GB |
| Reduccion vs bf16 | – | 59% | 65% |
| KL vs bf16 (WikiText-2) | 0 | 0,00581 | 0,0224 |
| Tokens/s en RTX 4090 | no disponible | 396 | 443 |

| GPU | Tokens/s | Primer token | Memoria a 4k | Contexto 32k |
|---|---|---|---|---|
| RTX 4090 | 443 | 47 ms | 2,2 GB | si |
| L40S | 355 | 41 ms | 2,3 GB | si |
| L40 | 352 | 45 ms | 2,3 GB | si |
| RTX A6000 | 295 | 71 ms | 2,0 GB | si |

Mediciones realizadas el 2026-10-09 con glyd 0.29.4, una GPU por prueba y contexto de 4k tokens.

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,2 GB en RTX 4090 con contexto de 4k; 2,3 GB en L40S y L40; 2,0 GB en RTX A6000.
- GPU recomendadas: RTX 4090, L40S, L40 y RTX A6000, todas capaces de sostener 32k de contexto.
- Cabe en GPU de consumo: si, al menos en RTX 4090; no se confirma compatibilidad con GPUs de gama inferior en la informacion disponible.
- Opciones de despliegue: exclusivamente el motor Glyd (`glyd run`), version 0.35.1 o superior, sobre Linux con driver NVIDIA 580 o superior. No compatible con vLLM ni transformers en el momento de la publicacion.
- Latencia y throughput: primer token entre 41 y 71 ms segun GPU; throughput de 295 a 443 tokens/s segun GPU, con contexto de 4k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | KL vs bf16 | Licencia | Motor |
|---|---|---|---|---|---|---|
| Qwen3.5-2B bf16 (base) | ~1,88B | no disponible | 3,8 GB | 0 | Apache-2.0 | transformers, vLLM, etc. |
| Qwen3.5-2B-kestrel (glyd) | ~1,88B | 32k | 1,5 GB | 0,00581 | Apache-2.0 | Glyd |
| Qwen3.5-2B-swift / linnet (este repo) | ~1,88B | 32k | 1,3 GB | 0,0224 | Apache-2.0 | Glyd |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor, ya que la informacion disponible no incluye otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Cuantizacion con perdida: la divergencia KL de 0,0224 frente a bf16 implica una desviacion apreciable en las distribuciones de probabilidad, superior a la de la variante kestrel (0,00581); puede traducirse en mayor degradacion de calidad en tareas sensibles.
- Dependencia del motor Glyd: solo se ejecuta con `glyd run` (version 0.35.1 o superior), sobre Linux con GPU NVIDIA y driver 580 o superior; no es compatible con vLLM ni transformers.
- Solo texto: la componente de vision del Qwen3.5-2B original no esta incluida.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento multilingue sin evaluacion adicional.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones especificas para esta cuantizacion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; se heredan los del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del motor Glyd (tambien Apache-2.0) y del modelo base Qwen3.5-2B.
- Discrepancia en el recuento de parametros: la model card cita 1.881.825.088 y los safetensors del repo suman 1.296.130.995; conviene validar el dato antes de dimensionar despliegues.
- Adopcion limitada: 209 descargas y 1 like en el momento de la consulta, sin evaluaciones independientes publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glyd/Qwen3.5-2B-swift
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Variante kestrel: https://huggingface.co/glyd/Qwen3.5-2B-kestrel
- Repositorio del motor Glyd: https://github.com/surya-koritala/Glyd
- Instalador de Glyd: https://getglyd.com/install.sh
