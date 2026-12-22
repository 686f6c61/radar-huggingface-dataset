# goodmai/Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-3bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-3bit es una conversion comunitaria cuantizada del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario goodmai en Hugging Face. Se trata de un checkpoint de arquitectura Mixture-of-Experts (MoE) con 31.577.940.288 parametros originales, orientado a generacion de texto y empaquetado en formato MLX para su ejecucion en Apple Silicon. La cuantizacion emplea el esquema propietario PV-MACaQ con transformada de Hadamard de 64 elementos, escalado por canal y cuantizacion afin en grupos de 64, con una etiqueta de 3 bits que se aplica unicamente a las proyecciones agrupadas de los expertos enrutados.

El modelo base pertenece a la familia Nemotron de NVIDIA y emplea una arquitectura hibrida que combina capas Mamba con atencion y capas MoE (23 capas de expertos enrutados, 128 expertos por capa). La relevancia de esta ficha radica en que permite ejecutar un modelo de ~31,6B parametros en equipos con memoria unificada de Apple Silicon con un peso en disco de 17,3 GB, a costa de requerir un cargador nativo especifico (Basalt con soporte MACaQ) y de que el checkpoint sea experimental.

El autor advierte explicitamente de que las mediciones publicadas (SQNR medio de 15,469 dB, reconstruccion de 5.888 matrices) describen unicamente la reconstruccion de pesos y no la calidad de inferencia, la tasa de aceptacion en decodificacion especulativa ni el rendimiento real. El modelo se distribuye bajo licencia OpenMDW 1.1 y esta pensado para usarse junto con un drafter DFlash2 opcional (checkpoint de 4 bits separado) para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba + atencion + Mixture-of-Experts (campo `nemotron_h`) |
| Parametros totales | 31.577.940.288 (recuento original, sin verificar en el repo) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PV-MACaQ de 3 bits en proyecciones de expertos (4,379 bits por parametro original en el payload total) |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (53 shards, 17.284.566.392 bytes en disco), libreria MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de la familia Nemotron con componentes Mamba, atencion y Mixture-of-Experts. Segun la model card de la conversion, existen 23 capas de expertos enrutados con 128 expertos cada una, cuyas proyecciones up y down se agrupan por capa durante la cuantizacion. Los tensores de Mamba, atencion, experto compartido, router, embedding, salida y normalizacion se preservan sin cuantizar; los tensores de convolucion mantienen el layout esperado por el cargador nativo.

La cuantizacion PV-MACaQ aplica estadisticas de pesos para el escalado por canal, una transformada de Hadamard de 64 elementos, cuantizacion afin en grupos de 64, recorte (clipping) y un paso de reconstruccion local, sin uso de prompts ni calibracion por activaciones. El campo alpha queda inactivo. La verificacion independiente en NumPy desempaqueto cada matriz, invirtio la transformada y recalculo el SQNR: media de 15,469 dB, minimo de 15,402 dB, mediana de 15,455 dB y maximo de 17,636 dB, con 0 de 46 grupos de proyeccion por debajo de la referencia RTN. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en un checkpoint MoE hibrido Mamba-atencion.
- Verificacion de propuestas de tokens de un drafter DFlash2 compatible para decodificacion especulativa (block_size 8, modo dflash, verificacion spectr en el ejemplo de Compose v3).
- Ejecucion autonoma o como etapa de un grafo de inferencia multi-modelo en Basalt (ejemplo con etapa de triage `decide` y etapa `model`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado en MLX y ocupa 17,3 GB en disco, por lo que puede cargarse en equipos con memoria unificada de 32 GB o superior mediante Basalt con cargador MACaQ nativo, sin depender de GPUs NVIDIA.
- Decodificacion especulativa en produccion local: combinando este verificador de 3 bits con el drafter DFlash2 de 4 bits (block_size 8) se reduce el numero de pasos de verificacion por token generado, siempre que la tasa de aceptacion se mida en inferencia real.
- Pipelines de enrutamiento con triage previo: el ejemplo de Compose v3 muestra un grafo donde un modelo Decision-8B decide con umbral `abstain_below: 0.75` y `min_margin: 0.1` si la peticion debe pasar al modelo Cascade, util para filtrar consultas antes de invocar el modelo grande.
- Investigacion sobre cuantizacion extrema: el checkpoint publica SQNR por matriz y un informe de proyecciones, lo que permite reproducir y comparar esquemas de cuantizacion (Hadamard + afin por grupos) frente a RTN en modelos MoE de ~31,6B.
- Evaluacion de reconstruccion de pesos: con 6.243 tensores de origen comprobados, 355 tensores preservados verificados y 5.888 matrices reconstruidas de forma independiente, sirve como banco de pruebas para validar conversores de cuantizacion.
- Despliegue experimental en entornos de desarrollo: mediante `basalt serve --model ... --rest` se expone una API REST local para prototipar aplicaciones de generacion de texto sobre el checkpoint cuantizado.
- Comparacion de huella de memoria: el ratio de 4,379 bits por parametro original (frente a 16 bits en FP16) permite estimar el ahorro de almacenamiento en despliegues con memoria unificada limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de reconstruccion de pesos (SQNR medio de 15,469 dB; minimo 15,402 dB; mediana 15,455 dB; maximo 17,636 dB; 0 de 46 grupos por debajo de RTN; referencia RTN con media de 14,25 dB y 15,29 dB antes del refinamiento de reconstruccion). El propio autor indica que la tasa de aceptacion, la calidad de salida, el uso de memoria a una longitud de contexto dada y el throughput requieren mediciones de inferencia separadas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible como cifra oficial; el peso en disco es de 17,3 GB (53 shards) y el payload de tensores de 17,28 GB, sin contar memoria de activaciones ni cache.
- GPU recomendadas: no disponibles; el checkpoint esta orientado a Apple Silicon (tags `mlx`, `apple-silicon`).
- Compatibilidad con GPU de consumo: no confirmada para NVIDIA; el formato MLX y el cargador MACaQ nativo estan pensados para Apple Silicon.
- Opciones de despliegue: Basalt con soporte Nemotron y cargador MACaQ nativo (`basalt serve --model goodmai/Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-3bit --rest`), o `basalt compose plan -f nemotron.yaml` para grafos multi-modelo. Un cargador generico solo-afin omitiria el escalado por canal y la transformada de Hadamard, por lo que no es valido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-3bit | 31.577.940.288 (original) | No disponible | PV-MACaQ 3 bits (4,379 bits/param) | OpenMDW 1.1 | Hugging Face, ModelScope |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 31.577.940.288 | No disponible | Sin cuantizar | OpenMDW 1.1 | Hugging Face (commit 69f8b672) |
| goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-4bit | No disponible | No disponible | PV-MACaQ 4 bits | OpenMDW 1.1 | Hugging Face |
| goodmai/NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-3bit | No disponible | No disponible | PV-MACaQ 3 bits | OpenMDW 1.1 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint experimental: el autor indica explicitamente que son checkpoints experimentales y que los paquetes no contienen codigo ejecutable del modelo.
- Dependencia de cargador especifico: requiere una build de Basalt con soporte Nemotron y el cargador nativo MACaQ; un cargador generico solo-afin produce resultados incorrectos al omitir el escalado por canal y la transformada de Hadamard.
- Mediciones incompletas: las cifras publicadas (SQNR) describen reconstruccion de pesos, no calidad de generacion; no hay benchmarks de MMLU, HumanEval, GSM8K ni similares.
- La etiqueta "3-bit" no describe el almacenamiento real: el payload completo usa 4,379 bits por parametro original al incluir tensores preservados y metadatos de cuantizacion, por lo que la huella real (17,3 GB) es mayor de lo que sugiere la etiqueta.
- Memoria adicional no contabilizada: el tamano de tensores excluye activaciones y cache; el uso real a contextos largos sera mayor.
- Recuento de parametros sin verificar: el propio repositorio advierte de que el recuento de parametros no esta verificado.
- Omision de auto_map: la distribucion elimina las entradas auto_map del upstream para modulos Python personalizados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas y contexto: no disponibles, lo que impide garantizar cobertura multilingue o longitudes de contexto concretas.
- Licencia: OpenMDW 1.1; deben revisarse los terminos y las notas de origen (NOTICE) antes de uso comercial.
- Repositorio recien creado: 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-3bit
- ModelScope: https://www.modelscope.ai/models/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-3bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- Drafter DFlash2: https://huggingface.co/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-4bit
- Repositorio Basalt: https://github.com/goodmai/basalt
- Issue de soporte Nemotron en Basalt: https://github.com/goodmai/basalt/issues/1685
