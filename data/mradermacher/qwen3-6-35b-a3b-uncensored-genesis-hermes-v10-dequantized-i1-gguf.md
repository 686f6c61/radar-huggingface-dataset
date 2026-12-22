# mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-V10-dequantized-i1-GGUF

## Resumen

`mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-V10-dequantized-i1-GGUF` es una recopilacion de cuantizaciones GGUF en formato imatrix (i1) del modelo `symrex/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-V10-dequantized`, un fine-tune "uncensored" de la familia Qwen3.6 con arquitectura MoE de 35.505.251.456 parametros totales y, segun el nombre del modelo, 3B parametros activos. El trabajo de cuantizacion lo publica mradermacher, conocido por distribuir versiones GGUF de modelos abiertos para ejecucion local.

El paquete ofrece 15 cuantizaciones i1 (desde Q2_K de 13,3 GB hasta Q6_K de 29,3 GB), ademas del fichero imatrix de 0,3 GB para generar cuantizaciones propias. La model card indica que se trata de un modelo con capacidad de vision, con los ficheros mmproj disponibles en el repositorio estatico hermano. Es relevante para desarrolladores que quieran desplegar un MoE de ~35B en hardware consumer o en servidores con VRAM limitada, aprovechando que solo se activa una fraccion de los parametros por token.

La ficha se basa exclusivamente en los metadatos del Hub y la model card del cuantizador; no hay informacion publicada sobre licencia, idiomas, contexto ni benchmarks en el material disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia Qwen3.6, segun el nombre del modelo); detalles internos no disponibles |
| Parametros totales | 35.505.251.456 (~35,5B) |
| Parametros activos | ~3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles, segun metadatos del Hub) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers |
| Tamano del repo | 279,2 GB (incluye todas las cuantizaciones y el imatrix) |
| Cuantizacion mas pequena | i1-Q2_K, 13,3 GB |
| Cuantizacion recomendada | i1-Q4_K_M, 21,8 GB ("fast, recommended" segun el autor) |
| Cuantizacion mas grande | i1-Q6_K, 29,3 GB |
| Vision | Si; los ficheros mmproj estan en el repositorio estatico hermano |

## Arquitectura y entrenamiento

La informacion disponible solo permite confirmar que el modelo base emplea una arquitectura de mezcla de expertos (MoE) con 35.505.251.456 parametros totales y una activacion de aproximadamente 3B parametros por token, segun la nomenclatura `35B-A3B`. El modelo base es `symrex/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-V10-dequantized`, un fine-tune de la familia Qwen3.6 orientado a eliminar restricciones de contenido ("uncensored") y con ajuste de estilo Hermes. La model card del cuantizador no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

La innovacion tecnica del repositorio es la cuantizacion imatrix (tipo i1): mradermacher genera cuantizaciones ponderadas mediante una matriz de importancia, lo que permite conservar mejor la calidad en niveles bajos (por ejemplo, IQ3_S de 15,7 GB se describe como superior a los Q3_K estandar). El repositorio incluye tambien el fichero imatrix de 0,3 GB para que otros usuarios puedan reproducir o crear sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en los metadatos del Hub).
- Capacidad de vision: la model card indica explicitamente que es un modelo con vision y remite a los ficheros mmproj del repositorio estatico.
- Inferencia en ingles (unico idioma declarado en los metadatos).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Comportamiento "uncensored": el fine-tune reduce los rechazos de contenido, segun la denominacion del modelo base.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en hardware consumer: las cuantizaciones Q4_K_M (21,8 GB) o IQ4_XS (19,3 GB) permiten cargar el modelo en GPUs con 24 GB de VRAM o en configuraciones con offload parcial a CPU, manteniendo la ventaja de un MoE que solo activa ~3B parametros por token.
- Asistente conversacional en ingles con capacidad visual: usando los ficheros mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto en tareas de descripcion o analisis de capturas.
- Prototipado de aplicaciones de chat sin filtros: util para investigacion en seguridad, red teaming o evaluacion de sesgos, donde se necesita un modelo con menores restricciones de rechazo.
- Despliegue en entornos con VRAM limitada mediante llama.cpp u Ollama: el rango de cuantizaciones desde 13,3 GB (Q2_K) hasta 29,3 GB (Q6_K) permite ajustar el compromiso calidad/memoria segun el hardware disponible.
- Generacion de cuantizaciones personalizadas: el fichero imatrix incluido permite a investigadores crear sus propios niveles de cuantizacion con calidad optimizada para su caso de uso.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 15 variantes del mismo modelo, lo que facilita estudios empiricos sobre el impacto de la cuantizacion en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF, con overhead adicional de contexto y KV cache):
  - i1-Q2_K: ~13,3 GB de pesos; viable en GPU de 16 GB.
  - i1-IQ3_S / IQ3_M: ~15,7-15,9 GB; viable en GPU de 24 GB.
  - i1-Q4_K_M: ~21,8 GB; cabe en RTX 3090/4090 (24 GB) con contexto moderado.
  - i1-Q5_K_M: ~25,4 GB; requiere 32 GB o offload parcial a CPU.
  - i1-Q6_K: ~29,3 GB; requiere GPU de 32 GB o superior, o configuracion hibrida CPU/GPU.
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q4; A100 40/80 GB o H100 para Q5/Q6 con contexto largo; el modelo es apto para consumer GPU en cuantizaciones bajas y medias.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; los tags del Hub indican `endpoints_compatible`.
- Latencia y throughput estimados: no disponible. La arquitectura MoE con ~3B parametros activos sugiere throughput superior a un modelo denso de 35B, pero no hay mediciones publicadas en la informacion disponible.
- Para vision, es necesario cargar ademas el fichero mmproj del repositorio estatico, lo que incrementa el consumo de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-V10 (este, i1-GGUF) | 35,5B totales / ~3B activos | no disponible | no disponible | GGUF i1 | Fine-tune uncensored con vision; 15 cuantizaciones |
| Repositorio estatico del mismo modelo (mradermacher, -GGUF) | 35,5B totales / ~3B activos | no disponible | no disponible | GGUF estatico | Incluye ficheros mmproj para vision |
| Modelo base symrex/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-V10-dequantized | 35,5B totales / ~3B activos | no disponible | no disponible | transformers | Pesos sin cuantizar; origen de las cuantizaciones |
| Otros MoE de ~30-40B con ~3B activos (p. ej. Qwen3-30B-A3B) | ~30B totales / ~3B activos | no disponible en esta ficha | no disponible | safetensors, GGUF | Alternativa de la misma familia; no hay datos comparativos de rendimiento en la informacion disponible |

No hay datos de benchmarks que permitan una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base `symrex/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-V10-dequantized` antes de cualquier despliegue en produccion.
- Modelo "uncensored": el fine-tune reduce los rechazos de contenido, lo que implica mayor riesgo de generar contenido inapropiado, sesgado o danino; requiere filtros y politicas de uso adicionales en produccion.
- Solo ingles declarado en los metadatos: el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar la configuracion del modelo base.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; como cualquier modelo generativo, requiere verificacion de salidas.
- Es una cuantizacion de terceros: la calidad puede degradarse respecto al modelo base, especialmente en Q2_K y Q3; el autor recomienda IQ3_S sobre Q3_K_S y Q4_K_M como opcion equilibrada.
- El repositorio ocupa 279,2 GB: descargar solo los ficheros necesarios.
- Sin datos de benchmarks ni de rendimiento de la arquitectura MoE en este fine-tune concreto.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-V10-dequantized-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj para vision): https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-V10-dequantized-GGUF
- Modelo base: https://huggingface.co/symrex/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-V10-dequantized
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-V10-dequantized-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
