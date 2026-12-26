# Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4-Flare-TP2

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4-Flare-TP2 es un checkpoint de preparacion derivado de Mistral 5 Flash Preview (repositorio original de Mistral AI: `mistralai/NemoChonk-Flash-422B-A24B-Preview`), publicado por el usuario Avifenesh el 23 de diciembre de 2026. Se trata de una cuantizacion MXFP4 en un formato propietario llamado "flare-balanced50", disenado para ejecutar el modelo en parejas de GPU GB10 (DGX Spark) mediante tensor parallelism en dos rangos.

El checkpoint contiene 219.210.480.552 bytes (aproximadamente 204,16 GiB) repartidos en 80 ficheros. La arquitectura es Mixture of Experts (MoE) con 422B parametros totales y 24B activos. Los expertos enrutados conservan los valores y escalas MXFP4 de Mistral, distribuidos en 36 bancos de 512 expertos de anchura variable cada uno; el autor elimino 21.584.896 canales cuyos pesos de down-projection eran integramente cero.

Este repositorio es relevante porque ilustra una tecnica concreta para desplegar modelos MoE de 400B+ en hardware de escritorio de altas prestaciones (dos DGX Spark), pero no es un modelo utilizable directamente: requiere una receta parcheada externa para exportar un nucleo de ejecucion y un cargador personalizado, y el propio autor advierte que los inputs de imagen y las peticiones concurrentes no estan cualificadas en esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) denso-dispersa, derivada de Mistral 5 Flash (no se detalla mas en la model card) |
| Parametros totales | 422B (segun el nombre del modelo) |
| Parametros activos | 24B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, valores y escalas originales de Mistral); MXFP8 para proyecciones GDP con activaciones de 16 bits durante la exportacion; propuestas BF16 en la decodificacion especulativa |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | Checkpoint personalizado "flare-balanced50" en 80 ficheros (36 bancos de expertos + ficheros JSON de anchuras + tensores densos). El cargador estandar de Transformers no puede leer estos bancos |
| Tamano del checkpoint | 219.210.480.552 bytes (204,16 GiB) |
| Repositorio base | `Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4` |
| Revision de origen | `mistralai/NemoChonk-Flash-422B-A24B-Preview` |
| Descargas | 38 |
| Likes | 0 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral 5 Flash Preview, un transformer Mixture of Experts con 422B parametros totales y 24B activos. No se proporcionan detalles de dataset de entrenamiento, numero de tokens, composicion ni fases de RLHF/DPO en la informacion disponible.

Lo especifico de este checkpoint es la preparacion para inferencia. Se usa el layout `flare-balanced50`, con ambos rangos de tensor parallelism en cada banco de expertos. Los 36 bancos agrupan 512 expertos de anchura variable cada uno y la model card indica que se eliminaron 21.584.896 canales cuyo down-projection era todo ceros. El cargador localiza los shards leyendo las dos listas de anchuras de cada fichero `experts-*.json`, que deben mantenerse junto a los tensores. Los ficheros originales de MTP (multi-token prediction), vision y Tekken permanecen sin cambios.

La exportacion medida en el repositorio de recetas utiliza prediccion multi-token nativa con tres borradores (drafts), propuestas BF16 filtradas y proyecciones MXFP8 GDP con activaciones de 16 bits; la conversion GDP se realiza durante la exportacion. El autor probo texto con concurrencia uno. La entrada de imagen y las peticiones concurrentes quedan explicitamente sin cualificar en esta compilacion.

## Capacidades

- Generacion de texto en el preview base de Mistral 5 Flash (derivado de un modelo MoE de 422B/24B).
- Prediccion multi-token (MTP) con tres borradores como mecanismo de aceleracion, segun la exportacion medida.
- Capacidades de vision y codificacion Tekken presentes en el checkpoint original, aunque segun el autor la entrada de imagen no esta cualificada en esta build.
- Ejecucion en parejas de GPU GB10 (DGX Spark) mediante tensor parallelism en dos rangos.
- No se documentan tool calling, function calling, agentes, multilingue ni modo thinking en la informacion proporcionada: no disponible.

## Casos de uso

- Laboratorio de cuantizacion para MoE: investigar el layout `flare-balanced50` permite estudiar como distribuir bancos de expertos entre dos GPUs con tensor parallelism y medir el impacto de la poda de canales nulos.
- Despliegue experimental en DGX Spark en pareja: el checkpoint esta preparado para dos GB10 con Hyperflare y sirve para validar recetas de servido local de un modelo de 400B+ activando solo 24B.
- Evaluacion de decodificacion especulativa con MTP: los tres borradores y las propuestas BF16 filtradas permiten medir speedups de generacion frente a decodificacion autoregresiva estandar.
- Investigacion sobre ^fundicion de canales nulos: la eliminacion de 21.584.896 canales de down-projection abre linea de trabajo sobre redundancia estructural en MoE.
- Benchmarking de mixed precision MXFP4/MXFP8: el perfil de precision mixta (expertos MXFP4, proyecciones MXFP8 con activaciones FP16) sirve para comparar calidad frente a cuantizaciones uniformes.
- Integracion como modelo base para cuantizaciones posteriores en pipelines de investigacion, siempre que se respete la licencia Mistral 5 Ecosystem Open-Weight License.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el rendimiento cualitativo de la exportacion medida (concurrencia uno en texto, propuestas BF16 filtradas) sin cifras de throughput ni latencia.

## Requisitos de hardware

- VRAM/tamano: el checkpoint ocupa 204,16 GiB; el autor indica que hay que reservar ese espacio mas margen para descarga, compilacion y exportacion.
- Diseno objetivo: dos GPU GB10 (DGX Spark) con tensor parallelism en dos rangos y layout `flare-balanced50`.
- No cabe en una GPU consumidora unica; precisa la pareja DGX Spark o hardware equivalente con memoria agregada suficiente.
- Opciones de despliegue: receta parcheada de `github.com/avifenesh/mistral5-flash-spark-recipe` para exportar un nucleo de ejecucion. El cargador estandar de Transformers no puede leer los bancos; vLLM, llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles. Solo se indica que la exportacion medida se probo con concurrencia uno en texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4-Flare-TP2 (este) | 422B totales / 24B activos | no disponible | MXFP4 + layout flare-balanced50 (80 ficheros) | Mistral 5 Ecosystem Open-Weight License | Checkpoint de preparacion, requiere exporter manual |
| NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4 | 422B / 24B | no disponible | MXFP4, pack residente Myron | Mistral 5 Ecosystem Open-Weight License | Base de la que deriva este checkpoint |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | Original de Mistral, MTP/vision/Tekken incluidos | Mistral 5 Ecosystem Open-Weight License | Preview oficial upstream |

No se dispone de datos de benchmarks para situar estos modelos frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio es un checkpoint de preparacion: no es cargable directamente con el loader estandar de Transformers; hay que exportar un nucleo de ejecucion con la receta parcheada.
- La exportacion crea una firma de desarrollo local; no se documenta soporte para otros cargadores de produccion.
- Los ficheros `experts-*.json` con las listas de anchuras deben conservarse junto a los tensores o el cargador no encuentra los shards.
- Texto solo probado con concurrencia uno; la entrada de imagen y las peticiones concurrentes quedan sin cualificar en esta build.
- La licencia Mistral 5 Ecosystem Open-Weight License tiene condiciones comerciales propias; revisar antes de desplegar.
- No hay informacion sobre sesgos, idiomas soportados ni contexto maximo; la alucinacion es un riesgo no evaluado en esta version.
- El autor indica que las 36 bank files y el fichero de tensores densos difieren del pack de origen; la integridad del archivo se verifica con `SHA256SUMS` del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4-Flare-TP2
- Repositorio base: https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4/tree/2de9704f6d66491ec06ce11361c729661f55cfb1
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/5941d164b2d55751022d52304750b9878eafac29
- Receta y handover: https://github.com/avifenesh/mistral5-flash-spark-recipe
- Handover detallado: https://github.com/avifenesh/mistral5-flash-spark-recipe/blob/main/HANDOVER.md
- Exportador residente Myron (flash_resident.py): https://github.com/avifenesh/myron/blob/4ce6fd87781ae6f39d2ab95a1d4f8734d2a7d3bf/myron/quant/flash_resident.py
- Fichero de licencia: https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4-Flare-TP2/blob/main/LICENSE.md
- Inventario del checkpoint: https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4-Flare-TP2/blob/main/checkpoint.json
- Hashes SHA-256: https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4-Flare-TP2/blob/main/SHA256SUMS
