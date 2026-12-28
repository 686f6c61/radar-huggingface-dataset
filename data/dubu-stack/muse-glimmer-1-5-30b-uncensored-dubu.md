# dubu-stack/Muse-Glimmer-1.5-30B-Uncensored-DUBU

## Resumen

Muse Glimmer 1.5 30B Uncensored DUBU es una cuantizacion nativa en formato `.dubu` del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario dubu-stack. No es un modelo entrenado desde cero, sino una redistribucion cuantizada en tres perfiles de peso (20 GB, 28 GB y 42 GB) pensada para ejecutarse con el runtime Dubu (commit `94a31e3`).

El modelo subyacente procede, segun la model card, de meta-models/Muse-Glimmer-1.5-30B, una variante de 30.000 millones de parametros afinada para eliminar restricciones de contenido ("uncensored"). La relevancia de esta publicacion es operativa: ofrece pesos ya cuantizados en un formato propietario con sumas SHA-256 verificables, lo que simplifica el despliegue local con `dubu serve` y una ventana de contexto configurada de 32.768 tokens con KV cache en q8.

La ficha presenta limitaciones importantes de informacion: el repositorio no documenta arquitectura, idiomas, licencia del modelo base mas alla de la declaracion Apache 2.0, ni resultados de benchmarks (la propia model card indica que la evaluacion unificada de 6 tareas con `lm-eval` esta pendiente). El repositorio ocupa 74,9 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de 30B; arquitectura no documentada en la informacion proporcionada) |
| Parametros totales | 30.000 millones (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo de `dubu serve`) |
| Tipos de cuantizacion | Tres perfiles nativos `.dubu`: 20gb, 28gb y 42gb; KV cache en q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.dubu` (formato nativo del runtime Dubu); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones de atencion o tipo de atencion. El unico dato estructural es el tamano nominal de 30.000 millones de parametros que figura en el identificador del modelo base (meta-models/Muse-Glimmer-1.5-30B), del que deriva OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored y, a su vez, esta cuantizacion.

Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni el procedimiento de "uncensoring" aplicado por el autor del modelo base. La unica innovacion tecnica verificable en esta publicacion es el proceso de cuantizacion nativa a `.dubu`, que produce tres artefactos de distinto tamano con checksums SHA-256 publicados: `weights/20gb/model.dubu` (3e32d9d3...), `weights/28gb/model.dubu` (f0a7a1f9...) y `weights/42gb/model.dubu` (67e6ad7d...). El repositorio incluye ademas `SHA256SUMS`, `manifest.json` y `benchmarks.json`.

## Capacidades

- Generacion de texto autoregresiva con razonamiento extendido: los comandos de despliegue incluyen el flag `--reasoning`, lo que indica soporte de modo de razonamiento con etiquetas think.
- Contexto de hasta 32.768 tokens con KV cache cuantizada en q8, segun la configuracion recomendada por el autor.
- Generacion sin filtros de contenido ("uncensored"), orientada a reducir rechazos en dominios creativos o de investigacion.
- Capacidades de codigo, matematicas, tool calling, agentes o multimodalidad: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: el perfil de 20 GB permite cargar el modelo cuantizado en una RTX 4090 o similar, dejando margen para la KV cache a 32.768 tokens en q8.
- Servidores con GPU de 40-48 GB (A100 40GB, L40S): el perfil de 28 GB ofrece mayor fidelidad de pesos con holgura para el contexto completo.
- Entornos de doble GPU o A100 80GB/H100: el perfil de 42 GB se aproxima a la precision mas alta disponible en este formato.
- Investigacion sobre comportamiento de modelos sin censura: permite estudiar sistematicamente tasas de rechazo y sesgos en un modelo de 30B con pesos verificables por SHA-256.
- Generacion creativa de ficcion o guiones con requisitos de contenido adulto que modelos alineados rechazan.
- Pipelines internos reproducibles: los checksums publicados y el `manifest.json` facilitan la verificacion de integridad en despliegues automatizados con `dubu pull`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion unificada de 6 tareas con `lm-eval` (commit `94a31e3`, razonamiento activado) esta pendiente; el repositorio incluye un archivo `benchmarks.json` cuyo contenido no se ha proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: 20 GB, 28 GB y 42 GB segun el perfil elegido, mas el espacio de la KV cache a 32.768 tokens en q8 (sobre unos 1-2 GB adicionales).
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para el perfil de 20 GB; A100 40GB o L40S (48 GB) para el perfil de 28 GB; A100 80GB o H100 para el perfil de 42 GB.
- Cabe en GPU de consumo: si, el perfil de 20 GB cabe en GPUs de 24 GB, aunque el margen para contexto largo es reducido.
- Opciones de despliegue: exclusivamente Dubu (`dubu pull` y `dubu serve --ctx 32768 --kv-dtype q8 --reasoning`, commit `94a31e3`). No hay formatos GGUF ni safetensors, por lo que no es desplegable directamente en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-DUBU (esta ficha) | 30B | 32.768 (configurado) | `.dubu` | Apache 2.0 | Dubu |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | No disponible | No disponible | No disponible |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | No disponible | No disponible | No disponible |
| Otras alternativas (Llama, Qwen, Mistral de ~30B) | — | — | — | — | No disponible |

No se dispone de datos de rendimiento para ninguna de las referencias; la comparativa se limita a la relacion de derivacion (base -> uncensored -> cuantizado).

## Limitaciones y advertencias

- Sesgos y riesgos de contenido: el propio nombre del modelo ("uncensored") implica que las salvaguardas de contenido han sido reducidas, con mayor probabilidad de generar material sensible o inadecuado en entornos de produccion no supervisados.
- Riesgo de alucinacion: sin datos de evaluacion (`lm-eval` pendiente), no es posible cuantificar la fiabilidad del modelo en tareas factuales.
- Licencia: se declara Apache 2.0, pero la cadena de derivacion parte de un modelo "uncensored" cuyos terminos originales no se detallan; conviene conservar las atribuciones y avisos de modificacion al redistribuir.
- Dependencia de runtimes: los pesos solo son utilizables con la version concreta de Dubu (commit `94a31e3`); no hay interoperabilidad con ecosistemas estandar (llama.cpp, vLLM, transformers).
- Informacion incompleta: no se documentan arquitectura, idiomas, datos de entrenamiento ni funcionamiento de tool calling, por lo que su idoneidad para tareas agenticas debe validarse empiricamente.
- Repositorio con 0 descargas y 0 likes y publicado el 27 de diciembre de 2026: es un artefacto reciente sin validacion comunitaria.
- Los enlaces de la busqueda web sobre "DUBU" (estudio de fotos, webtoon, KPOP) no guardan relacion con este modelo y se excluyen por no ser relevantes.

## Enlaces

- Hugging Face: https://huggingface.co/dubu-stack/Muse-Glimmer-1.5-30B-Uncensored-DUBU
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Revision fijada del modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored/tree/efcdce88c6f18667ce7e03fc3b03a910c06586ef
- Modelo origen: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Ficheros de verificacion en el repositorio: `SHA256SUMS`, `manifest.json`, `benchmarks.json`, `LICENSE`
