# loom-fun/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. La nomenclatura indica 35 000 millones de parametros totales y aproximadamente 3000 millones de parametros activos por token, aunque el recuento real de pesos en safetensors asciende a 55 518 065 792 parametros, un dato que conviene tener en cuenta al planificar el despliegue. El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El repositorio analizado, loom-fun/Qwen4-35B-A3B-GGUF, no es el modelo original sino una copia fijada (pinned copy) de tres ficheros GGUF procedentes de ggml-org/Qwen4-35B-A3B-GGUF en una revision concreta que dejo de existir tras reescribirse el historial de ese repositorio. Los ficheros incluidos son el modelo principal cuantizado en Q4_K_M, una variante con cabecera MTP (multi-token prediction) y un proyector multimodal en BF16 (mmproj), lo que sugiere capacidades de vision.

Su relevancia actual es doble: por un lado, proporciona una referencia reproducible e integra de pesos GGUF para un modelo MoE de ultima generacion; por otro, sirve de base verificable para el proyecto loom-fun/Qwen-Qwen4-35B-A3B-loom, que se construye contra estos hashes exactos. La ausencia de descargas y likes indica que es un repositorio de preservacion tecnica, no un destino de consumo masivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura A3B; detalles internos no disponibles |
| Parametros totales | 55 518 065 792 (recuento real en safetensors); la denominacion comercial indica 35B |
| Parametros activos | aproximadamente 3B (inferido del sufijo A3B); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal y variante MTP), BF16 (proyector multimodal mmproj); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como formato del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo Mixture of Experts con aproximadamente 35 000 millones de parametros nominales y unos 3000 millones activos por token, aunque el recuento efectivo de pesos en safetensors (55 518 millones) supera esa cifra, algo habitual cuando el conteo comercial excluye ciertos componentes o se redondea. No se dispone de detalles sobre el numero de expertos, la estrategia de enrutamiento, la composicion del dataset de entrenamiento, el numero de tokens vistos ni las fases de alineacion (RLHF, DPO u otras).

El repositorio incluye un fichero mtp-Qwen4-35B-A3B-Q4_K_M.gguf, lo que apunta a soporte de multi-token prediction, una tecnica que permite predecir varios tokens por paso y acelera la decodificacion. Tambien incluye un proyector multimodal mmproj-Qwen4-35B-A3B-BF16.gguf, indicativo de que el modelo base incorpora o admite entrada visual. Los pesos se han cuantizado con imatrix (matriz de importancia), una tecnica que mejora la calidad de las cuantizaciones de baja precision. No hay informacion publica sobre innovaciones adicionales como atencion lineal, decodificacion especulativa nativa o arquitecturas hibridas SSM.

## Capacidades

- Generacion de texto conversacional en multiples turnos, segun el tag "conversational" del repositorio.
- Razonamiento y respuesta a instrucciones, propio de un modelo base de la familia Qwen.
- Procesamiento multimodal de imagenes gracias al proyector mmproj incluido, aunque las capacidades exactas de vision no estan documentadas en este repo.
- Decodificacion acelerada mediante multi-token prediction (fichero MTP).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en infraestructuras de inferencia estandar.
- Capacidades de codigo, matematicas y tool calling: no confirmadas en la informacion disponible, aunque plausibles en la familia Qwen; deben verificarse contra la model card del modelo base.
- Soporte multilingue: no disponible.

## Casos de uso

- Preservacion y reproducibilidad de pesos: el repositorio permite reconstruir exactamente los ficheros GGUF originales mediante sus hashes sha256, util para auditorias, replicacion de experimentos y pipelines que dependen de artefactos inmutables.
- Despliegue local en estaciones de trabajo: el fichero Q4_K_M (38,2 GB de repo) puede ejecutarse con llama.cpp u Ollama en equipos con suficiente RAM o VRAM, ofreciendo un MoE de gran calidad con coste de inferencia reducido gracias a sus aproximadamente 3B parametros activos.
- Integracion en pipelines de CI/CD para el proyecto loom: al ser la base verificable de loom-fun/Qwen-Qwen4-35B-A3B-loom, sirve como artefacto de referencia para pruebas de regresion y validacion de builds.
- Aplicaciones multimodales experimentales: el proyector BF16 permite probar tareas de descripcion de imagenes o document understanding con llama.cpp, siempre validando primero la calidad frente al modelo base completo.
- Servicio de chat con contexto largo: si el modelo base soporta ventanas amplias (dato no confirmado), puede emplearse en atencion al cliente o asistentes multi-turno desplegados con vLLM o TGI una vez convertidos los pesos.
- Investigacion sobre cuantizacion con imatrix: el repo es un caso de estudio para medir la degradacion de calidad de Q4_K_M frente a BF16 en un MoE de este tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para Q4_K_M: en torno a 22-24 GB para los pesos del modelo principal; el repo completo ocupa 38,2 GB e incluye ademas la variante MTP y el proyector BF16.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues de produccion con contexto largo; RTX 4090 (24 GB) puede alojar el Q4_K_M justo, con margen limitado para cache KV.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion Q4_K_M y contextos moderados; en GPUs de 16 GB requeriria cuantizaciones menores no incluidas en este repo.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; para vLLM o TGI seria necesario partir de los pesos safetensors del modelo base.
- Latencia y throughput: no disponibles; por su naturaleza MoE con aproximadamente 3B parametros activos, se espera un throughput notablemente superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo) | 55,5B reales (35B nominales) | ~3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen/Qwen4-35B-A3B (base) | 55,5B reales (35B nominales) | ~3B | no disponible | Apache 2.0 | safetensors |
| ggml-org/Qwen4-35B-A3B-GGUF | identico | ~3B | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparado con otras familias (por ejemplo, MoE de tamano similar de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio de preservacion, no oficial: es una copia fijada de ficheros de ggml-org; no debe tratarse como la fuente canonica ni como el modelo original de Alibaba.
- Sin garantias de mantenimiento: 0 descargas y 0 likes; el autor no ofrece soporte ni actualizaciones.
- Sesgos y alucinaciones: no documentados en este repo; deben evaluarse contra la model card del modelo base Qwen/Qwen4-35B-A3B.
- Capacidades multimodales no verificadas: la presencia del proyector mmproj no garantiza calidad de vision sin pruebas.
- Contexto e idiomas desconocidos: no hay datos publicados aqui; planificar el despliegue sin asumir ventanas largas ni cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los pesos originales de ggml-org.
- Riesgo de integridad: los hashes sha256 permiten verificar los ficheros, pero cualquier modificacion posterior invalida la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Proyecto dependiente: https://huggingface.co/loom-fun/Qwen-Qwen4-35B-A3B-loom
