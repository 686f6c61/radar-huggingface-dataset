# jancirnodziewiaty/Dark-Craving-31B-v3.0-exl3-mtp

## Resumen

Dark-Craving-31B-v3.0-exl3-mtp es un repositorio de cuantizacion en formato EXL3 (exllamav3) del modelo base ReadyArt/Dark-Craving-31B-v3.0, publicado por el usuario jancirnodziewiaty. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos a baja precisión (4.0 y 2.5 bits por peso) junto con un drafter MTP (multi-token prediction) de 4 capas que habilita decodificacion especulativa en exllamav3.

El paquete resuelve un problema operativo concreto: permitir ejecutar un modelo de 31B parametros en GPUs de consumo con 24 GB o incluso 16 GB de VRAM manteniendo una ventana de contexto de aproximadamente 131k tokens, algo inviable con los pesos en precision original. El repositorio incluye dos variantes de pesos cuantizados y el head auxiliar de prediccion multi-token, lo que reduce la latencia de generacion mediante drafting.

Es relevante para desarrolladores que ya trabajan con el ecosistema exllamav3 y necesitan desplegar modelos de 31B en hardware limitado. La ficha se basa únicamente en la informacion disponible del repositorio; muchos metadatos del modelo base (licencia, idiomas, arquitectura exacta, benchmarks) no estan documentados aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 31B; el repo solo documenta la cuantizacion EXL3 y el drafter MTP de 4 capas) |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | ~131k tokens (con MTP drafting, segun la model card) |
| Tipos de cuantizacion | EXL3: 4.0 bpw (scale mul 1) y 2.5 bpw (scale mul 1.25); drafter MTP en EXL3 a 4 bpw |
| Idiomas soportados | no disponible |
| Licencia | no disponible (hereda la licencia upstream del modelo base, no especificada en el repo) |
| Formato de pesos | safetensors en formato EXL3 (exllamav3), con shards e index |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base ReadyArt/Dark-Craving-31B-v3.0. Lo que sí se detalla es el proceso de cuantizacion: los pesos se convierten a EXL3 (formato de exllamav3) en dos configuraciones, 4.0 bits por peso con factor de escala 1 y 2.5 bits por peso con factor de escala 1.25. La variante 4bpw ocupa 17.7 GiB (19.0 GB decimales) en tres shards; la 2.5bpw ocupa 12.6 GiB (13.5 GB decimales) en dos shards.

El componente MTP (mtp-b4/) es un head drafter de 4 capas convertido a EXL3, de 0.31 GiB, derivado de google/gemma-4-31B-it-assistant. Segun la model card, este drafter es compartido entre las cuantizaciones basadas en Gemma de la serie y no se ajusta por finetune. Su funcion es habilitar decodificacion especulativa multi-token en exllamav3, reduciendo la latencia por token generado. No hay informacion sobre datos de entrenamiento, tokens vistos, RLHF/DPO ni innovaciones adicionales del modelo base.

## Capacidades

- Generacion de texto autoregresiva mediante el modelo base de 31B (capacidades especificas no documentadas en el repo).
- Decodificacion especulativa multi-token (MTP) mediante el drafter de 4 capas incluido en mtp-b4/, que acelera la inferencia en exllamav3.
- Ventana de contexto larga (~131k tokens) con MTP activo, segun la model card.
- Ejecucion en GPUs de consumo: 4bpw cabe en 24 GB y 2.5bpw en 16 GB.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local de un modelo de 31B en una RTX 4090 o similar de 24 GB: cargando exl3-4bpw/ con el drafter mtp-b4/ en exllamav3 se obtiene un modelo de 31B con ~131k de contexto en una sola GPU de consumo.
- Inferencia en GPUs de 16 GB (por ejemplo RTX 4080 o A4000): la variante 2.5bpw (12.6 GiB) permite ejecutar el modelo con MTP drafting y contexto largo, a costa de mayor perdida de precision por la cuantizacion agresiva.
- Procesamiento de documentos largos: la ventana de ~131k tokens habilita tareas de resumen, extraccion y QA sobre contratos, informes o codebases completos en local.
- Servicio de generacion de texto con baja latencia: el drafter MTP reduce el coste por token en comparacion con decodificacion estandar, adecuado para asistentes interactivos self-hosted.
- Evaluacion comparativa de cuantizaciones: el repo ofrece dos niveles de bpw del mismo modelo base, util para medir el trade-off calidad/VRAM antes de fijar una configuracion de produccion.
- Integracion en pipelines de exllamav3: al estar en formato nativo, se puede cargar directamente desde el loader de exllamav3 en scripts de inferencia por lotes o servidores compatibles con la libreria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17.7 GiB para exl3-4bpw/ y 12.6 GiB para exl3-2.5bpw/, mas 0.31 GiB del drafter mtp-b4/ y overhead de contexto KV cache.
- GPU recomendadas: 4bpw en tarjetas de 24 GB (RTX 3090, RTX 4090, A5000, L4 con 24 GB); 2.5bpw en tarjetas de 16 GB (RTX 4080, A4000, T4 de 16 GB).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (4bpw) y RTX 4080 (2.5bpw).
- Opciones de despliegue: exllamav3 (requerido; el repo no indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles; la model card solo indica que MTP drafting funciona a ~131k de contexto en los dos casos de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark-Craving-31B-v3.0-exl3-mtp (4bpw) | 31B | ~131k con MTP | EXL3 safetensors | no disponible | Hugging Face |
| Dark-Craving-31B-v3.0-exl3-mtp (2.5bpw) | 31B | ~131k con MTP | EXL3 safetensors | no disponible | Hugging Face |
| ReadyArt/Dark-Craving-31B-v3.0 (base) | 31B | no disponible | safetensors (precision original) | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2.5 bpw con factor de escala 1.25 introduce una perdida de calidad notable frente a 4bpw; no hay evaluaciones publicadas que cuantifiquen esa degradacion.
- El repositorio no especifica la licencia del modelo base; antes de uso comercial hay que verificar la licencia de ReadyArt/Dark-Craving-31B-v3.0 y de google/gemma-4-31B-it-assistant (origen del drafter).
- Dependencia estricta de exllamav3: los pesos EXL3 no son directamente utilizables en vLLM, llama.cpp u otros runtimes sin conversion.
- El drafter MTP no esta ajustado especificamente a este finetune, por lo que la tasa de aceptacion de tokens especulados puede variar.
- Riesgo de alucinacion, sesgos e idiomas soportados: no documentados en el repo.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jancirnodziewiaty/Dark-Craving-31B-v3.0-exl3-mtp
- Modelo base: https://huggingface.co/ReadyArt/Dark-Craving-31B-v3.0
- Drafter upstream: https://huggingface.co/google/gemma-4-31B-it-assistant
- Loader exllamav3: https://github.com/turboderp-org/exllamav3
