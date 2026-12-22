# aesoteric/DeepSeek-V4.1-Flash-1214-Basalt-STQ

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt-STQ es un empaquetado cuantizado en formato `.basalt` v2 del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario aesoteric. Se trata de una arquitectura Mixture-of-Experts (MoE) con capacidades multimodales (image-text-to-text) y soporte de tool calling en paralelo, empaquetada a 2,724 bits por peso (bpw) en promedio mediante quantizacion dinámica STQ (`pair1`). El paquete ocupa 379,08 GiB (407,03 GB) e incluye el tronco denso, los expertos enrutados, la tabla Engram en MXFP8 sin perdida, un borrador especulativo DSpark y el proyector de vision.

Su relevancia radica en que permite servir localmente un modelo de la familia DeepSeek V4.1 en GPUs NVIDIA Ampere, Hopper y Blackwell con el motor de inferencia open source `aesoteric-labs/basalt`, manteniendo los pesos base en disco como solo lectura y sin modificar. Ademas, incluye un fichero `abliteration-edit.npz` de 41.780 bytes que permite activar en tiempo de ejecucion un modo sin censura (abliterated) en FP32 exacto mediante el flag `--proj-edit`, sin doble cuantizacion ni mutacion del paquete. La licencia es MIT y el repo acumula 40.289 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con tronco denso, vision projector y borrador especulativo DSpark |
| Parametros totales | no disponible (el empaquetado incluye 40 x 384 = 15.360 expertos enrutados; el numero total de parametros del modelo base no se indica) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun la seccion de API hospedada del model card) |
| Tipos de cuantizacion | STQ dinamico `pair1` a 2,724 bpw promedio (10.869 expertos a 2,5 bpw, 2.098 a 3,0 bpw, 2.393 a 3,5 bpw); tronco denso Q8_0; routers BF16; normas y gates F32; Engram nativo MXFP8 (F8_E4M3_RAW); DSpark Q8_0; vision projector BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (paquete unico de 407.031.028.871 bytes) mas `abliteration-edit.npz` |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura MoE con 40 capas y 384 expertos enrutados por capa (15.360 expertos en total). El empaquetado STQ aplica cuantizacion dinamica por capa con asignacion variable de bits por experto: 10.869 expertos a 2,5 bpw, 2.098 a 3,0 bpw y 2.393 a 3,5 bpw, con una media ponderada de 2,724 bpw. Los expertos se recalibraron a partir de `beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw` sobre 906.240 tokens del corpus `6pCorpus-1m` con Hessians por capa, logrando una biyeccion de router con `min_cos=0.999990` y `max_bias=0.00e+00`.

El paquete integra ademas una tabla Engram en MXFP8 sin perdida (188,83 GiB, con streaming desde NVMe mediante `--ple-io direct`), un tronco denso en Q8_0 con routers BF16 y normas F32 (8,86 GiB), un borrador especulativo DSpark en Q8_0 (7,43 GiB) para decodificacion especulativa, y un proyector de vision BF16 (0,91 GiB). El tokenizador y la plantilla de chat con tool calling en paralelo estan embebidos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de proposito general.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`) mediante proyector de vision BF16.
- Tool calling y function calling en paralelo (plantilla de chat embebida con soporte de llamadas paralelas).
- Modo sin censura opcional (abliterated) activable en tiempo de ejecucion via `--proj-edit` con el fichero `abliteration-edit.npz`.
- Decodificacion especulativa mediante borrador DSpark integrado.
- Ventana de contexto de hasta 1M tokens (segun la API hospedada).
- Compatibilidad con APIs OpenAI y Anthropic en el servicio hospedado Aesoteric.
- Soporte de agentes y razonamiento multi-paso a traves de tool calling en paralelo.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana extendida, manteniendo el historial completo del cliente y llamando a herramientas internas de consulta de pedidos o estado de cuenta.
- Generacion de codigo en produccion: soporta tool calling en paralelo y puede integrarse en pipelines de CI/CD para generar parches, ejecutar pruebas y consultar documentacion mediante llamadas a herramientas simultaneas.
- Asistentes de agentes autonomos: la combinacion de tool calling paralelo, contexto de 1M tokens y decodificacion especulativa DSpark lo hace adecuado para agentes que encadenan multiples pasos de razonamiento con retroalimentacion de herramientas.
- Analisis de documentos e imagenes: el proyector de vision BF16 permite procesar capturas, diagramas o formularios junto con texto extenso en un mismo flujo de conversacion.
- Servicio local en estaciones de trabajo con GPU Ampere, Hopper o Blackwell: el empaquetado STQ a 2,7 bpw reduce el peso a 379 GiB para despliegue con `aesoteric-labs/basalt`, con streaming de la tabla Engram desde NVMe.
- Despliegue con requisitos de contenido sin filtros: el flag `--proj-edit` permite alternar entre comportamiento stock y abliterated sin reempaquetar ni duplicar el modelo en disco.
- Evaluacion comparativa de cuantizaciones: al mantener los pesos base como solo lectura, permite comparar el efecto de la edicion de proyeccion en FP32 sin ruido de doble cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 379,08 GiB (407,03 GB) en disco; la tabla Engram (188,83 GiB) puede transmitirse desde NVMe mediante `--ple-io direct`, por lo que la VRAM necesaria depende de cuanta parte de la tabla se mantenga residente.
- GPU recomendadas: NVIDIA Ampere, Hopper y Blackwell (el model card menciona explicitamente las tres arquitecturas y una configuracion CMake por arquitectura, con ejemplo para Blackwell RTX PRO).
- Cabe en GPU de consumo: no disponible; el tamano del paquete (379 GiB) excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: motor `aesoteric-labs/basalt` (commit `6b11f3d` o posterior) con flags `--proj-edit` y `--ple-io direct`; servicio hospedado Aesoteric con APIs compatibles OpenAI y Anthropic.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Basalt-STQ (este) | no disponible (15.360 expertos enrutados) | 1M tokens | STQ 2,724 bpw + MXFP8 Engram | MIT | Hugging Face, 40.289 descargas |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | no disponible | no disponible | STQ 2,7 bpw | no disponible | Hugging Face (modelo base de este empaquetado) |
| mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt | no disponible | no disponible | STQ 2,5 bpw | no disponible | Hugging Face (modelo base de este empaquetado) |
| Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated | no disponible | no disponible | no disponible | MIT | Hugging Face (fuente del fichero de abliteracion) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el modo abliterated elimina la subespacio de rechazo, lo que puede alterar el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion a 2,724 bpw puede introducir degradacion adicional respecto al modelo base en tareas sensibles a precision.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; el contexto de 1M tokens se menciona para la API hospedada, no se confirma para el despliegue local.
- Restricciones de licencia: MIT, permite uso comercial; el fichero `abliteration-edit.npz` procede de `Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated` (MIT), pero la licencia del modelo base DeepSeek-V4.1-Flash-1214 no se detalla en la informacion proporcionada.
- Caveats para produccion: requiere el motor `aesoteric-labs/basalt` en commit `6b11f3d` o posterior; el tamano de 379 GiB exige almacenamiento NVMe y provisionamiento de GPU de datacenter; el streaming de la tabla Engram desde NVMe puede introducir latencia dependiente del almacenamiento; el comportamiento sin censura es opt-in y debe evaluarse antes de exponerlo a usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1214-Basalt-STQ
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base cuantizado (Sushi STQ): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Modelo base cuantizado (Basalt STQ 2.5): https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt
- Fuente del fichero de abliteracion: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Edicion alternativa compatible: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Motor de inferencia basalt: https://github.com/aesoteric-labs/basalt
- Pull request del hook `--proj-edit`: https://github.com/aesoteric-labs/basalt/pull/12
- API hospedada: https://app.aesoteric.ai
- Documentacion de la API: https://docs.aesoteric.ai
- Endpoint OpenAI-compatible: https://api.aesoteric.ai/v1
- Endpoint Anthropic-compatible: https://api.aesoteric.ai
