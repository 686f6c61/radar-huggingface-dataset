# Gerlan/Qwen4-35B-A3B-ExpertsFirst-GGUF

## Resumen

Qwen4-35B-A3B-ExpertsFirst-GGUF es una cuantizacion experimental en formato GGUF del checkpoint Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal desarrollado por el equipo Qwen de Alibaba. La publica el usuario independiente Gerlan bajo licencia Apache 2.0, con un empaquetado propio denominado "ExpertsFirst" que reorganiza los tensores cuantizados por rol (expertos enrutados, embeddings, proyector de vision) para permitir inferencia local en hardware de gama consumer.

El objetivo declarado es ejecutar un modelo de aproximadamente 55.500 millones de parametros totales en una unica GPU RTX 3060 de 12 GB de VRAM combinada con 32 GB de RAM de sistema, mediante cuantizacion mixta de baja precision (IQ2_XS, IQ2_S e IQ4_NL) y volcado parcial de capas MoE a memoria host. El repositorio ocupa 24,2 GB y se distribuye en tres shards numerados mas un proyector de vision separado de 614 MB.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen4-35B-A3B, de arquitectura MoE con capacidades image-text-to-text; por otro, describe un caso practico de cuantizacion agresiva con benchmark reproducible en hardware modesto. No obstante, los datos disponibles sobre el modelo base son escasos y muchos parametros tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, multimodal image-text-to-text; 40 capas MoE segun la model card |
| Parametros totales | 55.518.065.792 (~55,5 mil millones, dato de safetensors) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3 mil millones activos, pero no se confirma en la informacion) |
| Longitud de contexto | 65.536 tokens de capacidad en el preset de benchmark; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Mixta: IQ2_XS (gate y up de expertos), IQ2_S (down de expertos), IQ4_NL (tabla de embeddings), Q8_0 (proyector de vision), Q8 KV cache |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards) + proyector de vision GGUF separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con enrutamiento por token y 40 capas MoE, segun se desprende de la model card del autor de la cuantizacion. El pipeline declarado es image-text-to-text, lo que implica un codificador de vision acoplado mediante un proyector multimodal. El checkpoint original pesa 55,5 mil millones de parametros totales; el sufijo "A3B" del nombre sugiere del orden de 3 mil millones de parametros activos por token, aunque este dato no se confirma explicitamente en la informacion disponible.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares en el checkpoint original. La innovacion tecnica documentada corresponde a la cuantizacion: Gerlan aplica una matriz de importancia local (imatrix) sobre el checkpoint original y despues reagrupa los tensores por rol en el empaquetado "ExpertsFirst". Los dos primeros shards suman 12,07 GB y contienen los expertos enrutados; el tercer shard aloja la tabla de embeddings por capa de 11,52 GB en IQ4_NL. El runtime parcheado habilita host share para las 40 capas MoE, lo que permite descargar parte de los expertos a RAM.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational" del repositorio.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con proyector de vision dedicado.
- Razonamiento con modo thinking: el benchmark desactiva explicitamente el razonamiento, lo que implica que el modelo base lo soporta mediante etiquetas think.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no se listan en el repositorio).
- Compatibilidad con endpoints estilo OpenAI: el preset expone una API en http://127.0.0.1:18786/v1.

## Casos de uso

- Inferencia local en GPU consumer: el empaquetado esta disenado para correr en una RTX 3060 de 12 GB con 32 GB de RAM, lo que permite desplegar un MoE de 55,5 mil millones de parametros en una estacion de trabajo domestica sin GPU de datacenter.
- Prototipado de asistentes multimodales: al aceptar entrada de imagen y texto, sirve para validar flujos de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas y documentos escaneados en local.
- Evaluacion de cuantizaciones agresivas: el repositorio incluye benchmark.json, benchmark-prompt.txt y un preset reproducible, utiles para investigadores que quieran medir el impacto de IQ2_XS/IQ2_S en calidad y velocidad frente al checkpoint original.
- Chat conversacional con contexto largo: la capacidad de 65.536 tokens del preset permite mantener conversaciones extensas o procesar documentos largos, con reutilizacion de cache de prompt que reduce el tiempo al primer token de 34,58 s a 0,201 s en caliente.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local mediante RustingStrata, los datos no salen del equipo, adecuado para prototipos con informacion sensible.
- Experimentacion con empaquetados por rol: el esquema ExpertsFirst y el host share de capas MoE sirven como referencia para ingenieros que disenen sus propias estrategias de offload en llama.cpp u otros runtimes GGUF.
- Educacion y docencia: permite demostrar el funcionamiento interno de un MoE y el efecto de la cuantizacion mixta en un equipo de laboratorio asequible.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al benchmark local del autor de la cuantizacion, no a benchmarks academicos del modelo base. Entorno: Windows 11 Pro, Intel Core i7-9700F, 32 GB RAM, RTX 3060 12 GB, RustingStrata v1.5.1, contexto de 65.536 tokens, KV cache Q8, una peticion simultanea, 4 hilos, host share 2 y MTP desactivado. Prompt de 32.744 tokens y generacion de 256 tokens con razonamiento desactivado.

| Cache de prompt | Ejecuciones | Tokens/s de decodificacion | Tiempo al primer token |
|---|---:|---:|---:|
| Frio | 1 | 50,33 | 34,58 s |
| Caliente | 3 | 59,36 (mediana) | 0,201 s (mediana) |

Las muestras en caliente fueron 63,81, 58,42 y 59,36 tokens/s. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los dos primeros shards (expertos enrutados) suman 12,07 GB y se cargan en la arena de la GPU; el tercer shard de embeddings (11,52 GB) y el proyector de vision (614 MB) completan el total de 23,59 GB, con parte descargada a RAM host.
- Configuracion minima validada: RTX 3060 de 12 GB + 32 GB de RAM de sistema + CPU Intel Core i7-9700F.
- GPU recomendadas: RTX 3060 12 GB como minimo validado; con mas VRAM se puede reducir el host share de las 40 capas MoE y mejorar la latencia. No hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, al menos en RTX 3060 12 GB con 32 GB de RAM; no se documentan pruebas en otras consumer.
- Opciones de despliegue: RustingStrata 1.6.1 o superior (runtime recomendado por el autor, con fix de host share CUDA en Windows desde 1.6.0); al ser GGUF, es tecnicamente compatible con llama.cpp y derivados, aunque el empaquetado ExpertsFirst esta pensado para el preset strata.toml.
- Latencia y throughput: 50,33 tokens/s en frio y 59,36 tokens/s de mediana en caliente; primer token de 34,58 s en frio y 0,201 s con cache reutilizada, sobre el hardware indicado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Qwen4-35B-A3B ni de sus alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A continuacion se comparan unicamente los atributos documentados.

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ExpertsFirst-GGUF (esta ficha) | ~55,5 mil millones | 65.536 (preset) | GGUF mixto IQ2/IQ4/Q8 | Apache 2.0 | Hugging Face, 1.642 descargas |
| Qwen4-35B-A3B (base) | ~55,5 mil millones | no disponible | safetensors | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cuantizacion muy agresiva: IQ2_XS e IQ2_S en los expertos enrutados degradan la calidad frente al checkpoint original; no se publican metricas de perplejidad ni evaluaciones de calidad que cuantifiquen esa perdida.
- Version experimental etiquetada v0.1: el autor la describe como experimental y el benchmark se ejecuto con un parche especifico de Windows, lo que reduce la reproducibilidad fuera de ese entorno.
- Dependencia de un runtime concreto: el preset y el host share estan disenados para RustingStrata; otros runtimes GGUF pueden no interpretar correctamente el empaquetado ExpertsFirst.
- Rendimiento limitado a una sola peticion simultanea en el benchmark; no hay datos de concurrencia ni de throughput agregado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion para el modelo base ni para esta cuantizacion.
- Sesgos: no disponible; no se documentan analisis de sesgo.
- Idiomas: no se listan los idiomas soportados, por lo que no se puede garantizar calidad multilingue.
- Capacidades de codigo, matematicas, tool calling y agentes: no confirmadas en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias y el modelo base debe verificarse en su repositorio original.
- El repositorio tiene 0 likes y 1.642 descargas, con actualizacion reciente (diciembre de 2026); se trata de un artefacto de la comunidad, no de un lanzamiento oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gerlan/Qwen4-35B-A3B-ExpertsFirst-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint fuente concreto: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Release RustingStrata 1.6.1: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.6.1
- Pull request del fix de host share CUDA en Windows: https://github.com/RustingStudio/RustingStrata/pull/227
- Apoyo al autor: https://ko-fi.com/otimitare
- Ficheros del repositorio citados en la model card: strata.toml, benchmark.json, benchmark-prompt.txt, LICENSE, NOTICE
