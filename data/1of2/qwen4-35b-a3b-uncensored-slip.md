# 1of2/Qwen4-35B-A3B-Uncensored-slip

## Resumen

`1of2/Qwen4-35B-A3B-Uncensored-slip` es un empaquetado para Apple Silicon del checkpoint `OpenUncensored/Qwen4-35B-A3B-Uncensored`, un derivado del Qwen4-35B-A3B de la familia Qwen con el comportamiento de rechazo modificado. El autor, 1of2, lo distribuye en el formato propio `.slip` (version v2) del runtime Slipstream, orientado a ejecucion nativa sobre Metal y el Neural Engine (ANE) de los chips de Apple. El paquete incluye el codificador de vision, el modulo de prediccion especulativa MTP y el cabezal DFlash2 de RadixArk con selector F7, por lo que acepta entrada de texto e imagen.

La relevancia de esta publicacion es de nicho pero muy concreta: permite ejecutar un modelo mixto de expertos (MoE) de 35B parametros totales y 3B activos en Macs consumer mediante el streaming por SSD de los pesos de las capas PLE (14,31 GiB en todos los perfiles) y de los expertos enrutados. El repositorio ocupa 222,9 GB porque contiene las tres cuantizaciones completas (`t346-q2`, `t346-q4`, `t346-q6`) junto con sus sidecars; cada perfil individual ocupa entre 27,55 GiB y 40,10 GiB en disco. La ficha se publica con 0 descargas y 0 likes a fecha de 31 de diciembre de 2026, dos dias despues de su ultima actualizacion.

Al ser una cuantizacion de un finetune "uncensored", el modelo mantiene las capacidades generales del base pero elimina buena parte de las negativas de seguridad, lo que traslada toda la responsabilidad de moderacion al despliegue. La licencia declarada es Apache 2.0, heredada del modelo Qwen original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixto de expertos (MoE) segun la nomenclatura 35B-A3B; incluye MTP y DFlash2 como cabezales auxiliares de decodificacion especulativa |
| Parametros totales | 35B (derivado del ID del checkpoint base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el sufijo A3B; no detallado en la model card) |
| Longitud de contexto | No disponible; la model card solo indica que el consumo de memoria depende de la longitud de contexto |
| Tipos de cuantizacion | Tres perfiles SLIP-T346: `t346-q2` (~2,55 bits por peso de experto enrutado), `t346-q4` (~4,86 bits incluyendo metadatos y padding) y `t346-q6` (~5,76 bits incluyendo metadatos y padding) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete `.slip` v2 split en partes, con sidecars `.prior.json` y `.fgates` y `manifest.json` con SHA-256 y `content_id` |
| Pipeline | image-text-to-text |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Runtime requerido | slipstream >= 0.2.0 en Apple Silicon |
| Tamano del repositorio | 222,9 GB (las tres cuantizaciones y sus sidecars) |
| Descargas / likes | 0 / 0 (a 31 de diciembre de 2026) |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B de la familia Qwen, con arquitectura de mezcla de expertos que activa unos 3B parametros por token sobre un total de 35B. Sobre ese checkpoint, OpenUncensored aplica una modificacion que altera el comportamiento de rechazo, es decir, reduce las negativas del asistente ante solicitudes sensibles. La model card de esta ficha no documenta entrenamiento propio: 1of2 unicamente cuantiza y empaqueta para Slipstream.

El componente diferencial es el conjunto de innovaciones de despliegue. Los pesos de las capas PLE (14,31 GiB) se transmiten desde SSD en lugar de residir completos en memoria; los expertos enrutados se reparten entre GPU fija (2,13-2,35 GiB) y paginacion en disco. Se anaden dos sidecars, `expert_prior` (`.prior.json`) y `forecast_gates` (`.fgates`), que guian el paginado y la seleccion de expertos; segun la model card, los rankings de expertos y los cabezales de prediccion se entrenaron especificamente para el paquete Q4 (cabezales L) y para el Q6 (cabezales L+1, L+2 y L+4). Ademas se incluye el MTP (multi-token prediction) y DFlash2 de RadixArk con selector F7 para decodificacion especulativa, mas el codificador de vision necesario para la entrada de imagen. El runtime delega parte de la computacion en Metal y el Neural Engine.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B totales con 3B activos.
- Comprension de imagen combinada con texto: el paquete incluye el codificador de vision y declara el pipeline `image-text-to-text`.
- Decodificacion especulativa mediante MTP y DFlash2 con selector F7, orientada a reducir la latencia por token.
- Ejecucion local en Apple Silicon con streaming de pesos desde SSD, lo que permite cargar modelos de decenas de GiB en equipos de 16-64 GiB de RAM unificada.
- Comportamiento de rechazo modificado: el finetune base esta disenado para no negarse ante peticiones que un modelo alineado convencional rechazaria.
- Capacidad multilingue: no disponible (la model card no documenta idiomas).
- Soporte de tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un MoE de 35B en Mac con 16 GiB de RAM unificada: el perfil `t346-q2` ocupa 27,55 GiB en disco con 9,56 GiB de expertos enrutados y 14,31 GiB de PLE transmitidos desde SSD, lo que permite trabajar con un modelo muy por encima de la memoria fisica disponible mediante paginado guiado por `expert_prior` y `forecast_gates`.
- Prototipado de agentes visuales en escritorio: al incluir el codificador de vision y aceptar entrada image-text-to-text, sirve para experimentar con capturas de pantalla, diagramas o documentos escaneados en un flujo completamente local, sin salida de datos a la nube.
- Analisis de documentos e imagenes sin conexion en entornos con requisitos de confidencialidad: al ejecutarse integramente en el Mac con Metal y ANE, los datos no salen del equipo, lo que encaja en flujos de investigacion o auditoria sobre material sensible.
- Investigacion sobre desalineacion y comportamiento de rechazo: el checkpoint base esta modificado para alterar las negativas, por lo que resulta util como objeto de estudio comparativo frente al Qwen4 original en evaluaciones de seguridad y sesgo.
- Generacion de texto a baja latencia mediante decodificacion especulativa: los cabezales MTP y DFlash2 con selector F7 estan pensados para predecir varios tokens por paso y mejorar el throughput en generacion autoregresiva.
- Banco de pruebas de cuantizacion: los tres perfiles (2,55, 4,86 y 5,76 bits por peso de experto) con la misma arquitectura permiten medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo hardware, con cabezales de prediccion entrenados para Q4 y Q6 respectivamente.
- Empaquetado y distribucion de modelos en formato `.slip`: el repositorio ejemplifica el uso de `manifest.json` con SHA-256, `content_id` y partes divididas para verificar integridad al desplegar modelos de decenas de GiB en flotas de Macs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon (Mac) con `slipstream >= 0.2.0`. No se documenta soporte para CUDA, ROCm ni CPU generica.
- Memoria unificada recomendada por perfil:
  - `t346-q2`: >= 16 GiB de RAM. Disco 27,55 GiB; expertos enrutados 9,56 GiB; GPU fija 2,13 GiB; PLE transmitido 14,31 GiB.
  - `t346-q4`: >= 32 GiB de RAM. Disco 36,50 GiB; expertos enrutados 18,21 GiB; GPU fija 2,33 GiB; PLE transmitido 14,31 GiB.
  - `t346-q6`: >= 64 GiB de RAM. Disco 40,10 GiB; expertos enrutados 21,60 GiB; GPU fija 2,35 GiB; PLE transmitido 14,31 GiB.
- El consumo real de memoria depende de la longitud de contexto y del resto de aplicaciones en ejecucion, segun la model card.
- Los sidecars `.prior.json` y `.fgates` deben permanecer junto al paquete `.slip` para el paginado; sin ellos el streaming de expertos no funciona correctamente.
- GPU dedicadas (A100, H100, RTX 4090): no aplican; el formato `.slip` v2 esta orientado a Metal y ANE.
- Opciones de despliegue: Slipstream (`slipstream pull 1of2/Qwen4-35B-A3B-Uncensored-slip[:t346-q2|t346-q4|t346-q6]`), que verifica SHA-256 y reensambla las partes; la CLI de Hugging Face (`hf download`) descarga todas las cuantizaciones y sidecars (222,9 GB). vLLM, llama.cpp, Ollama y TGI no estan soportados por este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1of2/Qwen4-35B-A3B-Uncensored-slip | 35B totales, 3B activos | No disponible | `.slip` v2 / Slipstream en Apple Silicon | Apache 2.0 | Hugging Face, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, 3B activos | No disponible | Checkpoint estandar (no detallado) | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales, 3B activos | No disponible | Cabezal de decodificacion especulativa DFlash2 | No disponible | Hugging Face |
| Qwen4-35B-A3B (modelo original) | 35B totales, 3B activos | No disponible | Pesos originales | Apache 2.0 (segun atribucion de la model card) | Hugging Face |

La diferencia practica frente a los tres alternativos es el empaquetado: solo la version de 1of2 incluye cuantizaciones Q2/Q4/Q6 con streaming de PLE y expertos para Mac. En rendimiento numerico no hay datos comparativos disponibles.

## Limitaciones y advertencias

- El checkpoint base ha sido modificado para alterar el comportamiento de rechazo. En produccion implica que el modelo puede responder a solicitudes daninas o inapropiadas; cualquier despliegue requiere filtros y moderacion externos.
- No se han publicado benchmarks ni evaluaciones de calidad para ninguna de las tres cuantizaciones, por lo que no hay evidencia publica del impacto de la cuantizacion en el razonamiento o en la fidelidad de la salida.
- Los perfiles Q2 (2,55 bits por peso de experto) son agresivos y previsiblemente degradan la calidad frente a Q4 y Q6; la model card no cuantifica en cuanto.
- El uso de streaming desde SSD introduce dependencia de la velocidad del almacenamiento y del estado de la cache; el rendimiento puede degradarse con contextos largos o con disco lento.
- Los cabezales de prediccion de expertos estan entrenados para paquetes concretos: Q4 para rankings y cabezales L, Q6 para L+1, L+2 y L+4. Mezclar sidecars entre perfiles no esta contemplado.
- El repositorio contiene 222,9 GB; la descarga mediante `hf download` trae todas las cuantizaciones, no solo la deseada.
- Dependencia estricta de Apple Silicon y `slipstream >= 0.2.0`: no es portable a GPU NVIDIA ni a servidores Linux, lo que limita su uso en infraestructura de produccion convencional.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni restricciones adicionales de la licencia mas alla de Apache 2.0.
- Riesgo de alucinacion: no evaluado en la informacion disponible, aplicable como en cualquier LLM.
- El modelo tiene 0 descargas y 0 likes y fue creado el 28 de diciembre de 2026, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1of2/Qwen4-35B-A3B-Uncensored-slip
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Manifest con tamanos, SHA-256 y `content_id`: https://huggingface.co/1of2/Qwen4-35B-A3B-Uncensored-slip/blob/main/manifest.json
- Licencia Apache 2.0: https://huggingface.co/1of2/Qwen4-35B-A3B-Uncensored-slip/blob/main/LICENSE
