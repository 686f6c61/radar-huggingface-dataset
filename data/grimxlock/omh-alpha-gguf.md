# Grimxlock/OMH-Alpha-GGUF

## Resumen

OMH-Alpha-GGUF es la distribucion en formato GGUF del modelo OMH-Alpha 120B, un modelo de lenguaje de tipo GPT-OSS cuantizado para su uso con llama.cpp. Lo publica el usuario Grimxlock bajo licencia Apache 2.0 y esta pensado como builds autocontenidos: un unico archivo descargable que ya incluye los pesos ajustados (fine-tuned) del modelo base.

El modelo parte de la arquitectura GPT-OSS 120B de OpenAI, con aproximadamente 116.800 millones de parametros totales, y le aplica una adaptacion de ajuste fino (adapter de la epoca 3) fusionada en 144 proyecciones de atencion en precision F16. Las cuantizaciones disponibles (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0) rondan los 64 GB, lo que permite ejecutar un modelo de esta escala en equipos con memoria unificada o configuraciones multi-GPU.

Su relevancia radica en ofrecer una via de despliegue local de un modelo de 120B con llama.cpp, sin necesidad de infraestructura de servidor dedicada, aunque con requisitos de memoria considerables y sin datos publicados sobre rendimiento o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-OSS (transformer, base de OpenAI GPT-OSS 120B) |
| Parametros totales | 116.829.156.672 (~116,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso de llama.cpp emplea `-c 2048`) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (builds para llama.cpp); modelo base en safetensors presumiblemente |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GPT-OSS 120B de OpenAI, segun indican las etiquetas del repositorio (`gpt-oss`) y la referencia explicita en la model card a los GGUF de Unsloth GPT-OSS 120B como origen de los tensores. Sobre esa base se ha fusionado un adapter de ajuste fino (OMH-Alpha, epoca 3) en 144 proyecciones de atencion en F16. Los tensores de expertos conservan su almacenamiento original, de ahi que los tamanos de archivo entre cuantizaciones sean muy similares (~64 GB en todos los casos).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el ajuste. Tampoco se detallan innovaciones tecnicas especificas mas alla de la fusion del adapter y la cuantizacion GGUF. La model card indica que cada archivo supero nueve comprobaciones independientes en llama.cpp b13358 sobre CPU, cubriendo correccion, formato y manejo sintetico de secretos, pero aclara que estas pruebas no establecen garantias mas amplias de precision o privacidad.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`, pipeline `text-generation`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecucion local mediante llama.cpp en modo conversacional (`-cnv`).
- Capacidades de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Despliegue local de un modelo de 120B en estaciones de trabajo con memoria unificada o multi-GPU: la distribucion GGUF permite cargar el modelo con llama.cpp sin infraestructura de servidor, usando `llama-cli -m OMH-Alpha-120B-Q3_K_M.gguf -cnv -c 2048`.
- Prototipado conversacional en entornos aislados: al ser un archivo unico autocontenido con los pesos ajustados incluidos, facilita pruebas de conversacion sin dependencias de red ni de frameworks adicionales.
- Evaluacion de cuantizaciones: al ofrecer cinco niveles (Q3_K_M a Q8_0) con tamanos casi identicos, permite comparar el impacto de la precision en la calidad de salida sobre el mismo modelo base.
- Integracion en pipelines de inferencia basados en llama.cpp: la etiqueta `endpoints_compatible` sugiere compatibilidad con servidores compatibles con la API de endpoints, util para exponer el modelo como servicio local.
- Experimentacion con modelos ajustados sobre GPT-OSS 120B: util para investigadores que quieran evaluar el efecto del ajuste fino OMH-Alpha frente al GPT-OSS 120B original.
- Verificacion de integridad en produccion: el repositorio incluye `SHA256SUMS` y manifiestos por archivo con enlaces a ejecuciones de prueba, lo que facilita auditorias de descarga y validacion en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 64 GB solo para los pesos en cualquiera de las cuantizaciones ofrecidas (Q3_K_M a Q8_0), mas memoria adicional para el contexto y el overhead de ejecucion, segun advierte la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen de pesos, se requiere memoria total agregada de al menos ~64 GB (por ejemplo, configuraciones multi-GPU o sistemas con memoria unificada).
- Cabe en GPU de consumo: no en una unica GPU de consumo convencional (24 GB o menos); requeriria multiples GPU o memoria unificada de gran capacidad.
- Opciones de despliegue: llama.cpp (verificado en b13358 CPU); otros motores compatibles con GGUF no estan confirmados en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OMH-Alpha-GGUF | ~116,8B | no disponible | Apache 2.0 | GGUF | Builds de llama.cpp con adapter OMH-Alpha fusionado |
| GPT-OSS 120B (Unsloth GGUF) | ~120B (segun nombre) | no disponible | no disponible en esta ficha | GGUF | Origen de los tensores segun la model card |
| OMH-Alpha (base) | no disponible | no disponible | Apache 2.0 | no disponible | Modelo base del que deriva esta distribucion |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- No hay benchmarks publicados que respalden la calidad del modelo; las nueve comprobaciones en llama.cpp solo cubren correccion, formato y manejo sintetico de secretos, no precision general.
- Los idiomas soportados no estan documentados, por lo que el comportamiento multilingue es incierto.
- La longitud de contexto no esta especificada; el ejemplo de la model card usa `-c 2048`, lo que sugiere un contexto practico reducido en ese caso de uso.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Requisitos de memoria muy elevados (~64 GB solo en pesos), lo que limita el despliegue a hardware de gama alta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base GPT-OSS y los terminos de Unsloth deberian verificarse antes de produccion.
- Los archivos de cuantizacion tienen tamanos casi identicos entre niveles, lo que puede llevar a confusion sobre la precision real de cada build; conviene revisar los manifiestos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF
- Modelo base: https://huggingface.co/Grimxlock/OMH-Alpha
- GGUF de referencia (Unsloth GPT-OSS 120B): https://huggingface.co/unsloth/gpt-oss-120b-GGUF/tree/ff1a82da6ad466e32284fa3d2b86694db3204789
- Descarga Q3_K_M: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF/resolve/main/OMH-Alpha-120B-Q3_K_M.gguf?download=true
- Descarga Q4_K_M: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF/resolve/main/OMH-Alpha-120B-Q4_K_M.gguf?download=true
- Descarga Q5_K_M: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF/resolve/main/OMH-Alpha-120B-Q5_K_M.gguf?download=true
- Descarga Q6_K: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF/resolve/main/OMH-Alpha-120B-Q6_K.gguf?download=true
- Descarga Q8_0: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF/resolve/main/OMH-Alpha-120B-Q8_0.gguf?download=true
- Sumas de verificacion: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF/blob/main/SHA256SUMS
