# ducvh5/wan21-a5b5x4c5-tm-u5-qt-fw-hd-item-wanneg

## Resumen

Este repositorio contiene un ajuste fino (fine-tune) del modelo de difusion texto-a-video Wan2.1-T2V-1.3B de Alibaba, publicado por el usuario ducvh5 en Hugging Face. Se trata de una variante experimental que modifica la arquitectura del transformer de difusion original hacia un esquema de "recurrent transformer" con bloques ejecutados en bucle: segun la model card, la estructura pasa por etapas A5, B5×4 y C5, con 15 bloques unicos y 30 ejecutados en total, lo que sugiere que algunos bloques se reutilizan dos veces en el paso hacia delante.

El modelo se distribuye en formato diffusers (safetensors) con un repositorio de 135,8 GB, coherente con un checkpoint de difusion de video que incluye el VAE, el text encoder y los pesos del transformer en varias copias (EMA y no-EMA). La model card es extremadamente criptica y usa abundantes abreviaturas sin definir (TM, OV, QT, VB, FW-HD, WN), lo que limita seriamente la reproducibilidad y la evaluacion independiente.

Es relevante ahora como ejemplo de investigacion abierta sobre reutilizacion de bloques en difusion de video, pero no constituye un modelo listo para produccion: cero descargas, cero likes, licencia no especificada y documentacion insuficiente. Cualquier uso en produccion exigiria validar primero la calidad de generacion y los terminos legales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video con bloques recurrentes (A5 → B5×4 → C5; 15 bloques unicos, 30 ejecutados) |
| Parametros totales | No disponible (derivado de Wan2.1-T2V-1.3B; el prefijo del nombre sugiere ~1,3B en el backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la configuracion de frames y resolucion de Wan2.1; no especificado) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria diffusers); incluye `step0008000/state.pt` como ultimo estado de entrenamiento |

## Arquitectura y entrenamiento

El modelo parte de Wan2.1-T2V-1.3B-Diffusers, un transformer de difusion para generacion texto-a-video. La modificacion principal consiste en una topologia de bloques recurrente: la secuencia A5 → B5×4 → C5 implica cinco bloques en la etapa A, un bloque B repetido cuatro veces y cinco bloques en la etapa C, sumando 15 bloques unicos pero 30 ejecuciones efectivas en el paso hacia delante. La inicializacion de las copias B se toma del ciclo 1 del modelo profesor (capas 11–15), lo que indica una destilacion o expansion de un tramo concreto del transformer original.

En cuanto al entrenamiento, la model card menciona una perdida "TM" aplicada a todas las salidas del bucle ("all loop exits"), un schedule de ruido σ ~ U(0,1) con shift=5 y t=1000σ, y un dataset con captions "QT" en proporcion 50/50 VB/full y datos "OV/FW-HD" en proporcion 50/50 por item, con dropout "WN". Estas siglas no se definen en la informacion disponible, por lo que no es posible determinar la composicion exacta del dataset ni el numero de tokens o clips de video usados. El snapshot incluye 25 pesos EMA y no-EMA y un estado de entrenamiento en el paso 8000.

## Capacidades

- Generacion de video a partir de texto (text-to-video) mediante pipeline diffusers.
- Control de la trayectoria de difusion mediante el schedule de ruido documentado (σ uniforme con shift).
- Reutilizacion de bloques para reducir el numero de parametros unicos manteniendo profundidad efectiva.
- No se documenta soporte de image-to-video, control por pose, tool calling ni agentes.
- Capacidades multilingues: no disponibles; el text encoder heredado de Wan2.1 determina el soporte idiomatico, no especificado aqui.
- No se documenta modo thinking ni otras capacidades especiales.

## Casos de uso

- Investigacion sobre reutilizacion de bloques en difusion: el modelo permite estudiar si repetir un bloque B cuatro veces mantiene la calidad frente al transformer original de Wan2.1, comparando muestras con la misma semilla.
- Experimentos de destilacion y expansion de profundidad: la inicializacion desde las capas 11–15 del profesor sirve como caso de estudio para tecnicas de "depth up-scaling" en modelos de video.
- Generacion de clips cortos para prototipado creativo: util para generar borradores de video en un entorno de investigacion, siempre que se valide antes la calidad real de las muestras.
- Reproduccion de experimentos academicos: al incluir estados intermedios (`step0008000/state.pt`) y pesos EMA/no-EMA, permite analizar la evolucion del entrenamiento y el efecto del promediado de pesos.
- Benchmarking de pipelines diffusers con arquitecturas no estandar: sirve para probar la compatibilidad de diffusers con grafos de bloques recurrentes.
- Estudio de sensibilidad al schedule de ruido: el uso de σ ~ U(0,1) con shift=5 permite comparar con schedules estandar de Wan2.1 en tareas de generacion condicionada por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 135,8 GB, aunque en inferencia solo se carga un subconjunto de pesos (transformer, VAE y text encoder). Para un backbone de ~1,3B en fp16 se puede estimar un consumo de 8–16 GB solo para el transformer, mas el VAE y el text encoder, pero es una estimacion, no un dato del autor.
- GPU recomendadas: no especificadas. Por tamano del backbone, una RTX 4090 (24 GB) o A100/H100 serian candidatas razonables para fp16, sin confirmacion del autor.
- Cabe en GPU de consumo: probablemente en RTX 4090 y superiores para el transformer en fp16, pero la generacion de video anade memoria para latentes y decodificacion VAE; no confirmado.
- Opciones de despliegue: diffusers (libreria declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| ducvh5/wan21-a5b5x4c5-tm-u5-qt-fw-hd-item-wanneg | ~1,3B (backbone, no confirmado) | No disponible | No disponible | Hugging Face, 0 descargas |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers (modelo base) | ~1,3B | Configuracion estandar de Wan2.1 | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Wan-AI/Wan2.1-T2V-14B | ~14B | Configuracion estandar de Wan2.1 | Apache 2.0 (segun el modelo base) | Hugging Face |
| Modelos text-to-video abiertos tipo LTX-Video o CogVideoX | Variable | Variable | Variable | Hugging Face |

La comparativa se limita a parametros y disponibilidad porque no hay benchmarks publicados para este fine-tune. La licencia del modelo base (Wan2.1) es Apache 2.0 segun la documentacion publica de Alibaba, pero este repositorio no declara licencia propia, lo que genera incertidumbre legal.

## Limitaciones y advertencias

- Documentacion insuficiente: la model card usa siglas sin definir (TM, OV, QT, VB, FW-HD, WN) que impiden reproducir el entrenamiento.
- Licencia no declarada: aunque el modelo base Wan2.1 es Apache 2.0, este repositorio no especifica terminos; el uso comercial es juridicamente incierto.
- Cero validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia independiente de calidad.
- Riesgo de alucinacion visual: como todo modelo de difusion texto-a-video, puede generar contenido fisicamente incoherente o distinto al prompt.
- Sesgos: no documentados; hereda los sesgos del dataset de entrenamiento del modelo base y del dataset no identificado usado en el fine-tune.
- Limitaciones de idioma: no especificadas; el rendimiento en castellano depende del text encoder de Wan2.1, no evaluado aqui.
- Pesos EMA y no-EMA mezclados en el snapshot (25 archivos): es necesario identificar cual usar para inferencia; el autor no lo indica.
- Arquitectura no estandar: la reutilizacion de bloques puede no ser compatible con pipelines diffusers sin adaptaciones.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la integridad del repositorio antes de descargar 135,8 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ducvh5/wan21-a5b5x4c5-tm-u5-qt-fw-hd-item-wanneg
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Repositorio de Wan2.1 en GitHub: https://github.com/Wan-Video/Wan2.1
- Documentacion de diffusers: https://huggingface.co/docs/diffusers
