# Mihai-LeanZero/Ling-3.2-air-MLX-4bit-LeanZero

## Resumen

Ling-3.2-air-MLX-4bit-LeanZero es una cuantizacion a 4 bits en formato MLX del modelo inclusionAI/Ling-3.2-air, preparada por LeanZero para su ejecucion en Apple silicon. No se trata de un fine-tuning ni de una fusion: los pesos son los originales de inclusionAI, recomprimidos con cuantizacion afin de MLX, partiendo de la publicacion oficial en FP8 (e4m3, bloques de 128x128 con escalas float32). El modelo base es un MoE hibrido lineal de 124.414.211.552 parametros totales, con 5,5B activos por token segun las cifras de inclusionAI.

La arquitectura combina atencion lineal y atencion completa: 42 capas en total, de las cuales 7 usan MLA (multi-head latent attention) y 35 usan KDA, una capa de atencion lineal. Cada capa MoE dispone de 512 expertos enrutados, de los que se seleccionan 8 por token, mas un experto compartido. La configuracion admite 262.144 tokens de contexto. El build ocupa 79,40 GB (73,95 GiB) en disco y es exclusivamente de texto: se han eliminado el codificador de vision y su proyector, asi como la capa de prediccion multi-token que inclusionAI almacena como `model.layers.42`.

Su relevancia es doble. Por un lado, permite ejecutar en un unico Mac de 128 GB un modelo de 124B parametros con ventanas de hasta 253.030 tokens, con un pico de 103,3 GiB medido por el autor. Por otro, es un caso instructivo de cuantizacion agresiva: solo los expertos enrutados (alrededor del 97% de los parametros) se guardan a 4 bits, mientras que el resto de proyecciones, embeddings y cabecera de salida se mantienen a 8 bits. La advertencia principal es que ninguna libreria publica carga este build hoy: mlx-lm falla con el `kv_b_proj` cuantizado y con el layout de tensores fusionados del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal (bailing_hybrid, BailingMoeV3ForCausalLM) |
| Parametros totales | 124.414.211.552 |
| Parametros activos | 5,5B por token (cifra de inclusionAI) |
| Longitud de contexto | 262.144 tokens en configuracion; probado hasta 253.030 tokens |
| Tipos de cuantizacion | 4 bits (expertos enrutados, grupos de 32) y 8 bits (resto de proyecciones, embeddings y cabecera, grupos de 64); BF16 para router, b_proj, g_proj, convoluciones y normas; escalas y offsets en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, un fichero por capa mas uno para embedding, norma final y cabecera) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido con 42 capas. Siete capas emplean MLA y treinta y cinco emplean KDA, una atencion lineal que reduce el coste de contexto largo. Cada capa MoE contiene 512 expertos enrutados, de los que 8 se activan por token, mas un experto compartido. Las capas 0 y 1 son MLP densas. La configuracion incluye listas `expert_swiglu_limit_list` y `share_expert_swiglu_limit_list` que limitan la activacion SwiGLU de los expertos enrutados a 4 en las capas 35 a 41, y la del experto compartido a 5 en las capas 34 a 39 y a 7 en las capas 40 y 41.

Sobre el entrenamiento del modelo base no se aporta informacion en la model card: no se detallan tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Si se conoce el proceso de cuantizacion: inclusionAI publica los pesos en FP8 (e4m3, bloques de 128x128 con escalas float32); el conversor de LeanZero convierte cada tensor FP8 a float32 y lo recuantiza con cuantizacion afin de MLX, donde cada grupo de pesos comparte una escala y un offset. Los tensores que inclusionAI dejo en BF16 se conservan en BF16, y los parametros de decaimiento KDA (`A_log`, `dt_bias`) y el `expert_bias` del router, que estaban en float32, se guardan en BF16.

El layout de tensores difiere del original: en las capas KDA las proyecciones q, k y v se fusionan en `qkv_proj`, las proyecciones f y g en `fg_proj`, y las tres convoluciones cortas en `qkv_conv1d`; los expertos enrutados de cada capa se apilan en `mlp.experts.gate_proj`, `up_proj` y `down_proj`. Esto explica que el codigo estandar de inclusionAI no pueda cargar el build directamente.

## Capacidades

- Generacion de texto conversacional en ingles, segun los textos de evaluacion empleados por el autor.
- Razonamiento y generacion de codigo: el modelo base esta orientado a text-generation, aunque la model card no detalla evaluaciones de codigo.
- Contexto largo: la configuracion admite 262.144 tokens y el autor verifico una prompt de 253.030 tokens en un Mac de 128 GB.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no soportados en este build (el codificador de vision fue eliminado).
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes o expedientes completos en un unico Mac de 128 GB sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Analisis de repositorios de codigo: la ventana de contexto permite cargar varios ficheros de un proyecto y hacer preguntas transversales sobre la arquitectura, aunque la ausencia de tool calling en este build limita la automatizacion de edicion.
- Asistente de investigacion sobre corpus cientifico: resumir y comparar articulos extensos en una sola pasada, aprovechando la atencion lineal KDA que reduce el coste computacional en secuencias largas.
- Generacion de texto en estaciones de trabajo Apple: desarrolladores con Mac Studio de 128 GB pueden ejecutar un modelo de 124B sin GPU dedicada, usando el motor propietario de LeanZero o portando el modelo a mlx-lm.
- Evaluacion y experimentacion con cuantizacion: util como referencia para estudiar el impacto de cuantizar solo los expertos a 4 bits frente a mantener todo a 8 bits, con metricas de divergencia KL publicadas por el autor.
- Prototipado de pipelines de texto que requieran contexto muy largo y no puedan depender de APIs externas, por ejemplo clasificacion y extraccion sobre transcripciones o registros extensos.
- Base para desarrollos de terceros: al estar bajo licencia MIT, un equipo puede portar el modelo a su propio runtime y adaptarlo, siempre que asuma el trabajo de mapear el layout fusionado de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente publica metricas de fidelidad de la cuantizacion frente a una referencia float32 (su propio port en MLX de los pesos FP8 de inclusionAI), medidas sobre dos textos en ingles:

| Metricas | Texto 1: mismo token top | Texto 1: KL media | Texto 2: mismo token top | Texto 2: KL media |
|---|---|---|---|---|
| Pesos originales en BF16 (sin cuantizar) | 95,90% | 0,0068 | 98,24% | 0,0034 |
| Build de 8 bits de LeanZero | 93,16% | 0,0069 | 98,05% | 0,0044 |
| Este build de 4 bits | 91,21% | 0,0289 | 96,48% | 0,0134 |

La divergencia KL media de este build es aproximadamente 4 veces la de los pesos sin cuantizar en BF16 (4,25 veces en el texto 1 y 4,0 veces en el texto 2). En el texto 1 elige un token top distinto al de float32 en el 8,8% de las posiciones, frente al 4,1% del BF16. La referencia float32 se valido contra el codigo oficial de inclusionAI en cuatro capas (una KDA, una MLA con MoE y las capas 35 y 40 con los limites SwiGLU), con una diferencia maxima de 5e-5 en 256 tokens.

## Requisitos de hardware

- VRAM o memoria unificada: el build ocupa 79,40 GB en disco; el autor midio un pico de 103,3 GiB al procesar una prompt de 253.030 tokens.
- Equipo probado: un unico Mac con 128 GB de memoria unificada (Mac Studio con M5 Max segun las pruebas de fidelidad).
- Build de 8 bits alternativo: 132,25 GB, requiere dos Macs.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el build es MLX y esta pensado para Apple silicon.
- GPU de consumo: cabe en Mac con 128 GB de memoria unificada; en equipos de 64 GB o menos no hay margen para este build.
- Opciones de despliegue: solo el motor propietario de LeanZero, no publico. mlx-lm (main en `3c5fda5c25`, consultado el 2 de diciembre de 2026) mapea la configuracion a su modelo `bailing_moe_v3` pero falla con el `kv_b_proj` cuantizado y espera nombres de proyeccion q, k, v, f y g separados en lugar de los fusionados; tampoco lee las listas de limites SwiGLU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-4bit-LeanZero | 124,4B totales, 5,5B activos | 262.144 | 4 bits (expertos) y 8 bits (resto) | MIT | Pesos publicos, runtime no publico |
| Ling-3.2-air-MLX-8bit-LeanZero | 124,4B totales, 5,5B activos | 262.144 | 8 bits | MIT | Pesos publicos, runtime no publico; requiere dos Macs |
| inclusionAI/Ling-3.2-air | 124,4B totales, 5,5B activos | 262.144 | FP8 original | no disponible | Pesos oficiales con codigo de inclusionAI |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Ninguna libreria publica carga este build: mlx-lm falla con el `kv_b_proj` cuantizado y con el layout de tensores fusionados. Usarlo exige portar el modelo a un runtime propio.
- La cuantizacion a 4 bits de los expertos degrada la fidelidad: divergencia KL media unas 4 veces superior a la de los pesos en BF16 y un 8,8% de tokens top distintos en el texto 1.
- El build es solo de texto: no incluye vision ni prediccion multi-token.
- Los idiomas soportados no estan documentados; las pruebas de fidelidad se hicieron solo con textos en ingles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero es un riesgo inherente a los modelos generativos y la cuantizacion puede agravarlo.
- Sesgos conocidos: no documentados en la model card.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado.
- El rendimiento medido corresponde a un unico Mac de 128 GB con el motor del autor; no hay datos de latencia ni throughput en otros entornos.
- El repositorio tiene 17 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihai-LeanZero/Ling-3.2-air-MLX-4bit-LeanZero
- Build de 8 bits del mismo autor: https://huggingface.co/Mihai-LeanZero/Ling-3.2-air-MLX-8bit-LeanZero
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Sitio del autor: https://leanzero.net
