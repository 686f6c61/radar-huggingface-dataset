# dubu-stack/NemoChonk-Flash-422B-A24B-Preview-DUBU

## Resumen

NemoChonk-Flash-422B-A24B-Preview-DUBU es una version cuantizada de forma nativa en el formato propietario `.dubu` del modelo `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el perfil `dubu-stack` el 23 de diciembre de 2026. El modelo base es un modelo de lenguaje de gran escala de tipo mixto (MoE, por la nomenclatura A24B: 422B parametros totales y 24B activos) desarrollado por Mistral AI bajo su licencia Mistral 5 Ecosystem Open-Weight License.

El paquete esta pensado exclusivamente para servir en el runtime Dubu, tanto en un unico nodo con una cuantizacion de 180 GB como en dos nodos con tensor parallelism y cuantizacion de 200 GB. El repositorio ocupa 400,5 GB porque contiene ambos perfiles de pesos, con ficheros `rank0-of-2.dubu` y `rank1-of-2.dubu` para el despliegue distribuido.

Es relevante ahora porque permite ejecutar un modelo de 422B parametros en infraestructura relativamente modesta (un nodo de 180 GB o dos nodos agregando 200 GB) con contexto de 32K tokens y modo razonamiento, algo inviable con los pesos originales en precision bf16. La model card advierte que la evaluacion en runtime esta pendiente (`pending live runtime evaluation`) y que los benchmarks de `lm-eval` siguen en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card (nomenclatura A24B sugiere MoE con 24B activos) |
| Parametros totales | 422B (segun el identificador del modelo) |
| Parametros activos | 24B (segun la nomenclatura A24B del identificador) |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo (`--ctx 32768`) |
| Tipos de cuantizacion | Formatos nativos `.dubu`: perfiles `180gb` y `200gb-2node`; KV cache soporta `q8` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia `other`, con link al LICENSE upstream en el commit pinneado) |
| Formato de pesos | `.dubu` (formato propietario nativo de Dubu); no se publican GGUF ni safetensors en este repo |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, los datos de entrenamiento, el proceso de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo base. Solo se indica que estos pesos derivan del modelo `mistralai/NemoChonk-Flash-422B-A24B-Preview` en el commit `5941d164b2d55751022d52304750b9878eafac29` y que se cuantizaron de forma nativa para Dubu. Como referencia, la nomenclatura A24B indica un modelo MoE con 422B parametros totales y 24B parametros activos por token, lo cual es consistente con la reduccion de huella de memoria observada en los perfiles de peso (180 GB y 200 GB).

La caracteristica tecnica diferencial de este repositorio es la cuantizacion orientada al runtime Dubu: pesos nativos optimizados para vectorizacion y para tensor parallelism en dos nodos con transporte `usb4-rdma`, con KV cache en q8 (`--kv-dtype q8`) y soporte de modo razonamiento (`--reasoning`, descrito como "etiquetas think" en la documentacion del runtime, segun indicaciones habituales del ecosistema). El archivo `benchmarks.json` del repo esta incluido, pero la model card no detalla los resultados.

## Capacidades

- Generacion de texto en modo estandar y modo razonamiento (`--reasoning`).
- Ventana de contexto configurable de hasta 32.768 tokens en los ejemplos de servicio.
- Ejecucion de un solo nodo en perfil `180gb`.
- Servicio con tensor parallelism en dos nodos (`200gb-2node`), usando `cluster.mode=tp`, `cluster.transport=usb4-rdma` y `cluster.world_size=2`.
- KV cache cuantizada en q8, reduciendo el coste de memoria del contexto activo.
- Capacidades de tool calling, agentes, vision, audio o multilingues: no disponibles en la informacion.

## Casos de uso

- Servicio de inferencia de un modelo de 422B en un unico nodo: el perfil `180gb` permite levantar el modelo con `dubu serve` en una maquina con ~180 GB de memoria, adecuado para equipos que no tienen cluster multi-nodo pero si un servidor de gran memoria o una GPU de gran capacidad.
- Despliegue en cluster de dos nodos: el perfil `200gb-2node` con tensor parallelism por `usb4-rdma` permite repartir el modelo entre dos maquinas conectadas por USB4, util en laboratorios con estaciones de trabajo de gama alta interconectadas.
- Procesamiento de documentos largos: con 32.768 tokens de contexto y KV cache q8, se pueden servir tareas de resumen y analisis sobre informes tecnicos o juridicos extensos sin truncar el texto.
- Razonamiento en modo extendido: el flag `--reasoning` activa la generacion con trazas de razonamiento, util para transcribir analisis de problemas matematicos o logicos en un pipeline interno.
- Integracion en pipelines de evaluacion comparativa: al derivar del release upstream pinneado, el set de checksums SHA-256 permite verificar reproducibilidad en pruebas A/B contra el modelo base sin cuantizar.
- Anonimizacion y revision de contenido privado en on-premise: al ser un paquete local sin dependencia de API externa y con pesos verificables por SHA-256, encaja en entornos que no pueden enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "Unified 6-task `lm-eval` benchmarks (`dubu` commit `c47a49e`, reasoning enabled) are in progress and will be published here once complete" y que el perfil 180gb esta en estado "pending live runtime evaluation". Ademas, se señala que no existe un release Unsloth GGUF comparable en tamaño.

## Requisitos de hardware

- VRAM/memoria estimada: ~180 GB para el perfil `180gb` en un nodo; ~200 GB agregados para el perfil `200gb-2node` repartidos entre dos nodos.
- GPU recomendadas: no especificadas en la model card; un unico nodo con ~180 GB de memoria es compatible con equipos tipo H200 (141 GB) solo si se combina con memoria del sistema o con GPU multiples; no cabe en RTX 4090 (24 GB) ni en A100 de 80 GB individuales.
- Consumer GPU: no. Los perfiles de 180 y 200 GB exceden ampliamente la memoria de cualquier GPU de consumo.
- Opciones de despliegue: exclusivamente el runtime Dubu (`dubu pull`, `dubu serve`, `dubu cluster worker`); no hay pesos GGUF, safetensors ni llama.cpp en este repositorio.
- Latencia y throughput: no disponibles (no publicados aun en la model card; se referencian en `benchmarks.json` del repo, pero los datos no se recogen en la informacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-DUBU | 422B totales / 24B activos | 32K en los ejemplos | `.dubu` cuantizado | mistral-5-ecosystem-open-weight-license | Hugging Face, solo runtime Dubu |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible en la informacion | pesos originales de Mistral | mistral-5-ecosystem-open-weight-license | Hugging Face, upstream pinneado |
| GGUFs comparables de terceros (por ejemplo, Unsloth) | no disponibles | no disponibles | GGUF | no disponible | La model card indica que no existe un release Unsloth GGUF de tamano comparable |

## Limitaciones y advertencias

- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License exige revisar las secciones 2 y 3 sobre licenciamiento comercial y evaluacion antes de usar o redistribuir.
- Evaluacion incompleta: el autor marca el perfil `180gb` como pendiente de evaluacion en runtime y los benchmarks `lm-eval` estan en curso; no hay datos de calidad ni de throughput publicados.
- Dependencia de un runtime propietario: los pesos `.dubu` solo se cargan con Dubu; no hay exportacion a GGUF, safetensors ni soporte en vLLM, TGI, llama.cpp o Ollama documentado.
- Contexto efectivo limitado a 32.768 tokens en los comandos de ejemplo; no se indica si el modelo base soporta contextos mayores.
- Riesgo de alucinacion, sesgos y comportamiento multilingue: no documentados en la model card; hay que asumir los del modelo base Mistral.
- Soporte de tool calling, agentes y vision: no documentado; no debe asumirse sin pruebas.
- Repositorio sin descargas ni likes en el momento de la ficha (0 descargas, 0 likes); el mantenimiento y la continuidad del proyecto no estan garantizados.
- El modelo base esta pinneado a un commit concreto; si Mistral actualiza upstream, este paquete no incorpora automaticamente esas mejoras.

## Enlaces

- Hugging Face: https://huggingface.co/dubu-stack/NemoChonk-Flash-422B-A24B-Preview-DUBU
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Commit pinneado del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/5941d164b2d55751022d52304750b9878eafac29
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/5941d164b2d55751022d52304750b9878eafac29/LICENSE.md
- Ficheros del repo: `SHA256SUMS`, `manifest.json`, `benchmarks.json` en el propio repositorio de Hugging Face.
