# dubu-stack/Muse-Glimmer-1.5-30B-DUBU

## Resumen

Muse-Glimmer-1.5-30B-DUBU es una reedición cuantizada en formato nativo `.dubu` del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `dubu-stack` el 23 de diciembre de 2026. El modelo original cuenta con 30.000 millones de parámetros y está pensado para ejecutarse en el motor de inferencia Dubu, que ofrece perfiles de cuantización de 20 GB, 28 GB y 42 GB para ajustar el consumo de memoria al hardware disponible.

El repositorio pesa 74,9 GB e incluye los tres conjuntos de pesos, cada uno con su verificación SHA-256 publicada, además de un `manifest.json` y un `benchmarks.json`. La licencia declarada es Apache 2.0, heredada del modelo upstream fijado en el commit `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`.

La relevancia de esta publicación radica en que permite desplegar un modelo de 30B con una ventana de contexto de 32.768 tokens y modo razonamiento en GPU de consumo o en servidores con VRAM limitada, mediante el binario `dubu` y sin necesidad de convertir manualmente los pesos a GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 30B segun el nombre del checkpoint base) |
| Parametros totales | 30B (inferido del nombre del checkpoint base; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun los comandos de ejemplo `--ctx 32768`) |
| Tipos de cuantizacion | tres perfiles nativos `.dubu`: 20 GB, 28 GB y 42 GB, con KV cache en `q8` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.dubu` (formato nativo del runtime Dubu) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base mas alla de su denominacion como Muse-Glimmer 1.5 30B. La model card no detalla si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni especifica el numero de capas, cabezas de atencion o dimension del estado oculto. Tampoco se documenta el corpus de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF, DPO o instruccion supervisada.

La contribucion tecnica de este repositorio es exclusivamente la cuantizacion: los pesos se derivan del checkpoint upstream fijado en el commit `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` y se ofrecen tres niveles de compresion (20 GB, 28 GB y 42 GB) que el runtime Dubu puede cargar directamente. Cada perfil incluye su checksum SHA-256 en la model card y en el archivo `SHA256SUMS`. El arranque del servidor admite los parametros `--ctx 32768`, `--kv-dtype q8` y `--reasoning`, lo que indica soporte de cache KV cuantizada y de un modo de razonamiento explicito.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 32.768 tokens.
- Modo razonamiento activable mediante el flag `--reasoning` del servidor Dubu.
- Cache KV en precision de 8 bits (`--kv-dtype q8`), que reduce el consumo de memoria en contextos largos.
- Cuantizacion seleccionable por perfil de memoria (20 GB, 28 GB, 42 GB).
- No se documenta soporte de tool calling, function calling ni orquestacion de agentes.
- No se documenta capacidad multimodal (vision, audio) ni modo thinking con etiquetas think.
- Idiomas soportados no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: con el perfil de 20 GB el modelo cabe en tarjetas de 24 GB como la RTX 4090, permitiendo inferencia local de un modelo de 30B con contexto de 32K.
- Asistente de codigo en estacion de trabajo: el modo razonamiento y la ventana de 32K permiten analizar ficheros completos y refactorizaciones de varios archivos en un entorno de desarrollo local sin conexion.
- Procesamiento de documentos largos: informes, contratos o articulos de hasta decenas de miles de tokens pueden resumirse o extraerse mediante el perfil de 42 GB en un servidor con 2 GPUs de 48 GB.
- Servicio de chat multi-turno autohospedado: el runtime Dubu expone el modelo como servidor local (`dubu serve`), lo que encaja en entornos con requisitos de soberania de datos y sin salida a la nube.
- Evaluacion comparativa de cuantizaciones: los tres perfiles permiten medir el impacto de la cuantizacion en calidad y latencia sobre el mismo checkpoint, con checksums verificables para reproducibilidad.
- Pipeline de generacion de texto por lotes: la carga directa de pesos `.dubu` y el contexto de 32K simplifican tareas de clasificacion, extraccion y resumen sobre corpus extensos en servidores dedicados.

## Benchmarks y rendimiento

La model card indica que los benchmarks unificados de 6 tareas con `lm-eval` (commit `c47a49e` de Dubu, modo razonamiento activado) estan en curso y se publicaran cuando esten completos. El repositorio incluye un archivo `benchmarks.json`, pero su contenido no se ha facilitado en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20 GB, 28 GB y 42 GB segun el perfil `.dubu` elegido, mas la memoria asociada a la cache KV cuantizada en `q8` para el contexto configurado.
- GPU recomendadas para el perfil de 20 GB: RTX 4090 (24 GB), L4 (24 GB) o A6000 (48 GB) para dejar margen de cache KV.
- GPU recomendadas para los perfiles de 28 GB y 42 GB: A100 40 GB, A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, el perfil de 20 GB entra en una RTX 4090 o RTX 3090 de 24 GB con margen para cache KV en contextos moderados.
- Opciones de despliegue: exclusivamente el runtime Dubu (`dubu pull` y `dubu serve`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime | Rendimiento |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DUBU | 30B (no confirmado) | 32.768 tokens | `.dubu` (20/28/42 GB) | Apache 2.0 | Dubu | Benchmarks en curso |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | Apache 2.0 (heredada) | no disponible | no disponible |
| Alternativas de 30B de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Unicamente se dispone de datos verificables del modelo base upstream y de esta cuantizacion; no se han proporcionado cifras de modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados: los benchmarks `lm-eval` estan pendientes, por lo que la calidad de las cuantizaciones de 20 GB, 28 GB y 42 GB no esta medida.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que reduce la evidencia externa sobre su correcto funcionamiento.
- Dependencia total del runtime Dubu: los pesos `.dubu` no son compatibles con ecosistemas estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue y portabilidad.
- La arquitectura, los idiomas y las capacidades del modelo base no estan documentadas en la informacion disponible; no puede asumirse soporte multilingue ni de tool calling.
- Riesgo de alucinacion: no cuantificado por el autor; cualquier uso en produccion requiere evaluacion propia.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero obliga a conservar los avisos de atribucion y de modificacion al redistribuir, tal como indica la model card.
- El modo `--reasoning` consume tokens adicionales de salida, lo que afecta a la latencia y al coste por consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dubu-stack/Muse-Glimmer-1.5-30B-DUBU
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Commit fijado del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Checksums: SHA256SUMS (en el repositorio)
- Manifiesto: manifest.json (en el repositorio)
- Benchmarks: benchmarks.json (en el repositorio)
