# nativ-community/NemoChonk-Flash-422B-A24B-Preview-8bit

## Resumen

NemoChonk Flash 422B A24B Preview 8-bit es una conversion cuantizada del checkpoint original de Mistral (mistralai/NemoChonk-Flash-422B-A24B-Preview), publicada por la comunidad nativ-community para ejecucion en Apple silicon mediante MLX. El modelo es multimodal de tipo image-text-to-text, con arquitectura Mistral 5 y un esquema de mezcla de expertos (MoE) cuyo nombre indica 422B parametros totales y 24B activos por token, aunque el recuento de parametros del repositorio no esta verificado.

La relevancia de esta ficha radica en que permite ejecutar un modelo de escala frontier en hardware Apple con cuantizacion mixta: las proyecciones del lenguaje se almacenan en 8 bits afines con grupos de 64, mientras que los expertos enrutados conservan el formato MXFP4 original con grupos de 32, y el encoder de vision, embeddings, cabeza de salida, routers y normalizacion se mantienen en precision nativa. Ademas, incluye un drafter MTP (multi-token prediction) empaquetado que habilita decodificacion especulativa sin codigo adicional.

El checkpoint ocupa 245,9 GB en el repositorio (239,38 GB de tensores objetivo mas 6,52 GB del archivo MTP), por lo que su despliegue practico requiere equipos Apple de gama alta con memoria unificada muy amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 con mezcla de expertos (MoE), multimodal (image-text-to-text) |
| Parametros totales | 422B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | 24B (segun denominacion del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (grupos de 64) en 320 proyecciones del lenguaje; MXFP4 (grupos de 32) en expertos enrutados; precision nativa en vision, embeddings, cabeza de salida, routers y normalizacion |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), con archivo adicional mtp-native.safetensors |

## Arquitectura y entrenamiento

El modelo base es Mistral 5, una arquitectura transformer con mezcla de expertos: de los 422B parametros totales, 24B estarian activos por token. La conversion de nativ-community aplica cuantizacion mixta: 320 proyecciones del lenguaje (incluidas atencion y capas feed-forward) pasan a 8-bit affine con grupos de 64, los expertos enrutados conservan el MXFP4 original con grupos de 32 y el resto de componentes (encoder de vision, embeddings, cabeza de salida, routers y normalizacion) se preservan a precision nativa del modelo. Como los expertos enrutados concentran la mayor parte de los pesos, el tamano total varia menos de lo que sugiere la diferencia de bits.

El checkpoint incluye un drafter MTP (multi-token prediction) en el archivo mtp-native.safetensors, con los tensores originales de Mistral, incluidos expertos MXFP4, que permite decodificacion especulativa automatica en MLX-VLM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con control de esfuerzo de razonamiento mediante el parametro `--reasoning-effort`.
- Entrada de imagen y texto (pipeline image-text-to-text): respuesta a preguntas visuales y analisis de imagenes.
- Decodificacion especulativa mediante el drafter MTP empaquetado, con opcion de desactivarla con `--no-mtp`.
- Ejecucion en Apple silicon mediante MLX y MLX-VLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de vision por computador en local: el modelo acepta imagenes junto con el prompt (`--image path/to/image.jpg`) y puede responder preguntas sobre el contenido visual sin salir del equipo Apple, lo que resulta adecuado para entornos con requisitos de privacidad.
- Analisis de documentos escaneados o capturas: al combinar entrada de imagen y generacion de texto, puede extraer y resumir informacion de imagenes en flujos de trabajo internos.
- Razonamiento asistido con control de coste: el parametro `--reasoning-effort low` permite ajustar la profundidad de razonamiento y el numero de tokens generados, util para tareas de clasificacion o respuesta breve.
- Aceleracion de inferencia mediante MTP: en despliegues MLX-VLM con la revision indicada, la decodificacion especulativa con el drafter empaquetado reduce la latencia de generacion autoregresiva.
- Experimentacion e investigacion en modelos MoE de gran escala: el checkpoint permite estudiar el comportamiento de un MoE de 422B/24B activos en hardware de consumo profesional Apple sin infraestructura de datacenter.
- Comparacion de formatos de cuantizacion: la coleccion de nativ-community permite contrastar el formato 8-bit affine con otras variantes del mismo modelo base en condiciones equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: los tensores objetivo ocupan 239,38 GB y el archivo MTP anade 6,52 GB; la memoria en tiempo de ejecucion depende ademas de la longitud de contexto y de la configuracion de cache.
- Hardware: disenado para Apple silicon con memoria unificada; el tamano del checkpoint excede la memoria de cualquier Mac de gama estandar, por lo que requiere configuraciones de memoria unificada muy alta.
- GPU consumer (NVIDIA/AMD): no disponible; el formato es MLX, orientado a Apple silicon.
- Despliegue: MLX-VLM en la revision ff87dd13 de Neywa-Labs (instalacion via pip desde git) para MTP automatico; en versiones anteriores con soporte de Mistral 5 se puede pasar `--draft-model` apuntando al propio repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/NemoChonk-Flash-422B-A24B-Preview-8bit | 422B totales / 24B activos (no verificado) | no disponible | MLX safetensors, 8-bit affine + MXFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face, 49 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos (no verificado) | no disponible | safetensors (checkpoint original) | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| Otras variantes de cuantizacion de nativ-community | mismo modelo base | no disponible | distintas cuantizaciones MLX | mistral-5-ecosystem-open-weight-license | coleccion mistral-5 en Hugging Face |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- El checkpoint es una conversion comunitaria del modelo original de Mistral; para detalles y limitaciones del modelo base debe consultarse la model card upstream.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y no es una licencia open source estandar; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- El despliegue esta limitado a Apple silicon con MLX; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Requiere una cantidad de memoria unificada muy elevada (mas de 245 GB de pesos), lo que restringe su uso a equipos Apple de gama muy alta.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar cobertura multilingue o contextos largos sin verificar la model card original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/NemoChonk-Flash-422B-A24B-Preview-8bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revision del checkpoint original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/9f04c09b0444936bcae65aff4709310582a5650a
- Coleccion de cuantizaciones: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (revision ff87dd13): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Nativ: https://runnativ.ai/
