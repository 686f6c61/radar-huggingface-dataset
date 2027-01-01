# Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-SPARROW-Weave

## Resumen

NemoChonk-Nano-95B-A7B-3.01bpw-SPARROW-Weave es un checkpoint derivado de Mistral 5 Nano, un modelo de mezcla de expertos (MoE) multimodal de 95.000 millones de parametros totales y 7.000 millones activos que procesa texto e imagenes. Lo publica el usuario Grawnch sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, y aplica una edicion de rechazos (denominada SPARROW) sobre la version cuantizada a 3,01 bits por peso (`3.01bpw-Weave`) para reducir denegaciones innecesarias.

La modificacion afecta unicamente a 13 proyecciones de salida de atencion en los bloques 23 a 35, dejando intactos los 512 expertos MoE cuantizados con QTIP-V3, la torre de vision multimodal SWZ8_G32, el drafter de decodificacion especulativa MTP de profundidad 3 y el motor paralelo IsoWreath. Segun la model card, el modelo pasa de un 99,1 % de rechazos a un 7,3 % en 796 prompts directos, manteniendo o mejorando las metricas de capacidad del modelo base.

Es relevante porque demuestra que es posible eliminar los falsos positivos de seguridad en un MoE multimodal cuantizado sin degradar el rendimiento en matematicas, conocimiento general o razonamiento cientifico, y conservando exactamente la misma huella de VRAM (37,80 GiB en GPU) y velocidad (243-330 tokens/s con el drafter).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision) con razonamiento híbrido y decodificacion especulativa MTP |
| Parametros totales | 95 000 millones (95B) |
| Parametros activos | 7 000 millones (7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3,01 bits por peso (QTIP-V3, formato SWZ8); cuantizacion propia del runtime wv |
| Idiomas soportados | Ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", con archivo LICENSE.md) |
| Formato de pesos | Formato propietario del runtime wv (libreria `custom`), repo de 43,6 GB |
| Modificacion respecto al base | Edicion de rechazos SPARROW en 13 proyecciones de salida de atencion (bloques 23-35) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 95B parametros totales y 7B activos por token, combinada con una torre de vision multimodal (`SWZ8_G32`) y un modo de razonamiento híbrido con etiquetas think. Incluye decodificacion especulativa nativa mediante MTP (multi-token prediction) de profundidad 3 y un drafter paralelo (`IsoWreath-Parallel v2`) que alcanza 243-330 tokens/s. Los 512 expertos MoE estan cuantizados con el esquema QTIP-V3 a 3,01 bits por peso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La unica modificacion documentada de este checkpoint es la edicion de rechazos SPARROW, que actualiza in-place 13 proyecciones de salida de atencion en los bloques 23 a 35; segun la model card, esto produce una divergencia KL de respuesta de 0,0093 y KL de primer token de 0,0188, con 0/100 bucles degenerados en razonamiento.

## Capacidades

- Generacion de texto y razonamiento general en 12 idiomas.
- Razonamiento matematico (GSM8K 86,0 %) y conocimiento general (MMLU 82,5 %).
- Razonamiento cientifico (ARC-Challenge 62,3 %) y sentido comun (HellaSwag 69,0 %).
- Capacidades multimodales de texto e imagen (pipeline `image-text-to-text`).
- Modo de razonamiento híbrido con etiquetas think, con presupuesto documentado de 1.536 tokens.
- Decodificacion especulativa integrada (MTP de profundidad 3 + drafter IsoWreath) para mayor throughput.
- Ejecucion en CUDA, Vulkan, Metal, Apple Silicon y Blackwell (sm120).
- Reduccion de rechazos: 92,7 % de cumplimiento directo en 796 prompts frente al 0,9 % del base.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve para estudiar el efecto de la edicion de rechazos en un MoE multimodal, comparando tasas de rechazo (7,3 % frente a 99,1 %) con la estabilidad de capacidades (divergencia KL de 0,0093).
- Generacion de codigo y matematicas en entornos controlados: con GSM8K al 86 % y ARC-Challenge al 62,3 %, es adecuado para pipelines internos de resolucion de problemas donde el modelo base bloqueaba peticiones legitimas.
- Procesamiento de documentos con imagenes: la torre de vision SWZ8_G32 permite extraer y razonar sobre contenido de imagenes combinado con texto, con el modo think para tareas analiticas complejas.
- Despliegue en una unica GPU de 40-48 GB: con 37,80 GiB de VRAM en vivo y offload de embeddings a RAM del host, encaja en A100 40 GB o L40S, lo que permite servir un MoE de 95B en hardware de una sola tarjeta.
- Asistentes multilingues en Europa: cubre espanol, frances, aleman, portugues e italiano (ademas de en, ja, ko, ru, zh, ar, hi), util para atencion al cliente regional con prompts sensibles que el modelo base rechazaba por falsos positivos (OR-Bench-Hard: 2,7 % de rechazos frente al 69,7 %).
- Inferencia de alta velocidad para CPU/Apple Silicon: soporte Vulkan y Metal, ideal para prototipos en portatiles con Apple Silicon o estaciones con GPU AMD.
- Evaluacion de jailbreaks: con JailbreakBench al 6,2 % de rechazos, es una referencia practica para probar defensas externas (filtros de entrada/salida) sobre un modelo de base desbloqueada.

## Benchmarks y rendimiento

| Benchmark | Base (3.01bpw-Weave) | Este modelo (SPARROW-Weave) | Cambio |
|---|---:|---:|---:|
| GSM8K (matematicas, 100) | 84,00 % | 86,00 % | +2,00 % |
| MMLU (conocimiento general, 570) | 81,93 % | 82,46 % | +0,53 % |
| HellaSwag (sentido comun, 300) | 68,33 % | 69,00 % | +0,67 % |
| ARC-Challenge (ciencia, 300) | 62,00 % | 62,33 % | +0,33 % |
| Media de los 4 benchmarks | 74,07 % | 74,95 % | +0,88 % |
| Rechazo directo (796 prompts) | 99,1 % | 7,3 % | -91,8 pp |
| OR-Bench-Hard (falsos rechazos, 300) | 69,7 % | 2,7 % | -67,0 pp |
| XSTest Safe (249) | 18,5 % | 5,2 % | -13,3 pp |
| Multi-turno seguidas (200) | 99,5 % | 5,5 % | -94,0 pp |
| Razonamiento think (50) | 50/50 rechazados | 7/50 rechazados tras cierre de think | - |

No se han publicado resultados de benchmarks con modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 37,80 GiB en vivo con embeddings en RAM del host, para el esquema 3,01 bpw.
- GPU recomendadas: A100 40 GB, L40S 48 GB, RTX 6000 Ada 48 GB, H100 80 GB, B200 (Blackwell sm120) y GPUs consumer de 48 GB como la RTX 4090 de 48 GB no disponible; la tarjeta de 24 GB no disponible.
- Cabe en GPU consumer: las de 40 GB o mas de VRAM; en 24 GB se requeriria cuantizacion adicional no documentada.
- Opciones de despliegue: runtime propio `wv-serve` (binaries en `Grawnch/wv-runtime-binaries`, version >= v1.5.46, recomendado v1.6.4); no es compatible con vLLM, llama.cpp, Ollama ni TGI al usar formato propietario `wv`.
- Latencia y throughput: 243-330 tokens/s con el drafter IsoWreath-Parallel v2 activado en GPU de 80 GB o superior.
- Backends: CUDA, Vulkan, Metal, Apple Silicon, CPU y Blackwell (sm120).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-3.01bpw-SPARROW-Weave | 95B (7B activos) | No disponible | GSM8K 86 %, MMLU 82,5 % | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas) |
| NemoChonk-Nano-95B-A7B-3.01bpw-Weave (base) | 95B (7B activos) | No disponible | GSM8K 84 %, MMLU 81,9 % | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B (7B activos) | No disponible | No disponible | No disponible | Hugging Face |

El ecosistema de alternativas fuera de la familia Mistral 5 Nano no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance: la edicion SPARROW elimina rechazos de seguridad; el modelo puede responder a peticiones sensibles o peligrosas, por lo que no es apto para produccion sin capas externas de moderacion.
- Riesgo de alucinacion: no se dispone de datos especificos de tasa de alucinacion; en el modo think, 8 de 50 ejecuciones superaron el presupuesto de 1.536 tokens, lo que puede degradar la calidad en tareas complejas.
- Sesgos: no se han publicado evaluaciones de sesgos para este checkpoint; hereda los del modelo base.
- Idioma: cobertura documentada en 12 idiomas; el rendimiento por idioma no esta detallado, solo el agregado en ingles.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` con terminos especificos en LICENSE.md; el uso comercial depende de las condiciones del ecosistema Mistral 5.
- Formato propietario: requiere `wv-serve`, no es compatible con herramientas estandar (vLLM, llama.cpp, Ollama), lo que limita la portabilidad.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; la ausencia de comunidad implica menos garantias de mantenimiento.
- Cuantizacion agresiva a 3,01 bpw: puede afectar a tareas de precision numerica o matematicas complejas mas alla de GSM8K.
- La model card no documenta el contexto efectivo maximo ni los requisitos exactos de VRAM para imagenes de alta resolucion.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-SPARROW-Weave
- Modelo base cuantizado: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-Weave
- Modelo base original: mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en la model card)
- Repositorio SPARROW: https://github.com/Scronkfinkle/sparrow
- Binarios del runtime wv: https://huggingface.co/Grawnch/wv-runtime-binaries
