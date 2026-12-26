# cypher0n3/NemoChonk-Flash-422B-IQ3R-RAD-DraftHead

## Resumen

NemoChonk-Flash-422B-IQ3R-RAD-DraftHead es una cuantizacion de 3 bits del modelo MoE mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario cypher0n3 en formato `.rad` para el motor de inferencia Radiance. El modelo base es un Mixture-of-Experts de 422.000 millones de parametros totales (24.000 millones activos, segun el sufijo A24B del nombre del repositorio base) desarrollado por Mistral AI.

La aportacion principal de esta ficha es operativa: el autor ha convertido los pesos para ejecutarlos en GPU AMD RDNA4 (gfx1201), concretamente en cuatro AMD Radeon AI PRO R9700 de 32 GB con 128 GB de RAM de sistema, e incluye un draft head cuantizado a 2 bits que habilita la decodificacion especulativa interna de Radiance (`draft-coupling: on`) sin necesidad de una lista de tokens externa. Segun sus mediciones, el draft head triplica la velocidad de generacion de codigo (de 43-44 a 102-108 tokens/s).

Es relevante porque demuestra inferencia de un MoE de 422B en hardware AMD consumer/prosumer con cuantizacion agresiva (3 bits en la mayoria de expertos) y decodificacion especulativa integrada, un escenario poco cubierto por el ecosistema habitual (llama.cpp/vLLM centrado en CUDA y GGUF). El repo ocupa 189,7 GB y la comunidad es muy pequena (26 descargas, 1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base mistralai/NemoChonk-Flash-422B-A24B-Preview; con draft head MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 422B (segun nombre del modelo base) |
| Parametros activos | 24B (segun sufijo A24B del modelo base) |
| Longitud de contexto | 344.064 tokens por lane (config de referencia: 2 lanes); maxima del modelo base no disponible |
| Tipos de cuantizacion | IQ3R: mayoritariamente 3 bits en expertos, 6 capas de expertos a 4 bits, mayoritariamente 8 bits en capas restantes, draft head a 2 bits |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license ("other" en HF) |
| Formato de pesos | `.rad` (Radiance), 189.676.859.392 bytes (176,6 GiB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Mistral AI (422B totales, 24B activos) con soporte de razonamiento por esfuerzo configurable (`low`, `high`, `max`) y capacidad vision multimodal presente en los pesos. Esta version es una conversion cuantizada realizada con `rad-convert` de Radiance 2.12.0 aplicando la receta `nemochonk-flash-iq3r` mas una linea que incorpora `mtp.draft_head.weight`, es decir, un draft head de prediccion multi-token cuantizado a 2 bits embebido en el propio archivo de pesos.

La calibracion se ha hecho con la matriz de importancia publica de Xylolabs (utilizada tambien en su conversión GGUF). El autor advierte que los comentarios de la receta describen un metodo distinto (`EXPCALIB`) que no empleo. No se dispone de detalles sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base mas alla de lo indicado.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking", con niveles de esfuerzo `low`, `high` y `max` (el servidor rechaza `medium`).
- Generacion y edicion de codigo: el autor reporta 155/164 en HumanEval+ y 34/40 en LiveCodeBench (40 problemas AtCoder recientes de la release v6, un intento por problema, `min_p` 0.005 y limite de salida de 64K).
- Edicion de archivos y generacion de codigo nuevo (benchmarks de velocidad propios).
- Capacidad multimodal de vision presente en los pesos, aunque desactivada en la config de referencia (`mm-max-patches: 0`) y no probada por el autor.
- Decodificacion especulativa mediante draft head MTP integrado (modo `draft-coupling: on` de Radiance), sin lista de tokens.
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un MoE de 422B en hardware AMD: ejecucion en 4x Radeon AI PRO R9700 (128 GB VRAM agregada) con 128 GB de RAM de sistema, usando la config `flash-2x340k.yaml` con 99 GiB de expertos y 9 GiB de cache de conversacion en RAM.
- Asistentes de programacion de contexto largo: edicion de archivos y generacion de codigo con dos lanes de 344.064 tokens, adecuado para repositorios grandes y sesiones prolongadas.
- Generacion de codigo acelerada con decodificacion especulativa: el draft head de 2 bits eleva la generacion de codigo nuevo de 43-44 a 102-108 tokens/s en la maquina del autor, lo que hace viable el uso interactivo.
- Evaluacion y benchmarking de motores de inferencia (Radiance, ROCm): el paquete incluye receta de conversion, checksums y plantilla de chat, util para reproducir pipelines de cuantizacion en GPU AMD.
- Laboratorio de investigacion en cuantizacion extrema: permite estudiar el impacto de IQ3R y del draft head sobre un MoE de 422B sin acceso a infraestructura NVIDIA.
- Procesamiento de documentos y conversaciones multi-turno de gran longitud: la ventana de 344K tokens por lane soporta carga de documentos extensos y contexto persistente mediante el cache de conversacion en RAM.
- Despliegue self-hosted con requisitos de sobremesa de 128 GB de RAM: adecuado para equipos Threadripper o similares con varias GPU RDNA4, no para servidores convencionales.

## Benchmarks y rendimiento

Mediciones del autor en una maquina con 4x R9700, Threadripper 9960X, 128 GB de RAM y Radiance 2.12.0:

| Prueba de velocidad (1 peticion, 3 ejecuciones) | Tokens/s |
|---|---|
| Edicion de archivo | 131 a 132 |
| Generacion de codigo nuevo | 102 a 108 |
| Generacion de codigo nuevo, con lista de tokens en lugar del draft head | 43 a 44 |

| Prueba de codigo (1 intento por problema, esfuerzo `high`) | Resueltos |
|---|---|
| HumanEval+ | 155 de 164 |
| LiveCodeBench (40 problemas AtCoder recientes, release v6) | 34 de 40 |

HumanEval+ se ejecuto antes, sin `min_p` y con limite de 32K; LiveCodeBench con `min_p` 0.005 y limite de 64K. El autor advierte que 40 problemas es una muestra pequena y que no ha medido precision frente a los pesos originales. No se han publicado resultados de benchmarks comparativos en la informacion disponible.

## Requisitos de hardware

- VRAM: 4x 32 GB (128 GB en Radeon AI PRO R9700) segun la configuracion de referencia del autor; no cabe en una sola GPU consumer.
- RAM de sistema: 128 GB, de los cuales la config retiene 99 GiB de expertos y 9 GiB de cache de conversacion, dejando ~7 GiB libres.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4, gfx1201) con ROCm; no se indica soporte CUDA ni probado en NVIDIA.
- Cabe en consumer GPU: no; se requiere un conjunto multi-GPU de 128 GB de VRAM agregada o descarga de expertos a RAM.
- Requiere configurar `options ttm pages_limit=30704754` en `/etc/modprobe.d/ttm.conf` y reconstruir el initramfs para memoria fijada.
- Opciones de despliegue: Radiance 2.12.0 (unico formato soportado: `.rad`); no hay GGUF ni safetensors en este repo.
- Throughput: 131-132 tokens/s editando archivos y 102-108 tokens/s escribiendo codigo nuevo con draft head; 43-44 tokens/s sin draft head.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia | Notas |
|---|---|---|---|---|---|---|
| cypher0n3/NemoChonk-Flash-422B-IQ3R-RAD-DraftHead | 422B totales / 24B activos, IQ3R + draft head 2 bits | 344.064 tokens x 2 lanes | `.rad` (Radiance) | 4x R9700, 128 GB RAM | mistral-5-ecosystem-open-weight-license | Este modelo; 102-108 tok/s generando codigo |
| Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD | 422B / 24B activos, IQ3R | no disponible | `.rad` (Radiance) | AMD con Radiance | mistral-5-ecosystem-open-weight-license | Build previo con datos de calibracion distintos y mediciones frente a los pesos originales; mismo rendimiento segun el autor |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF | 422B / 24B activos | no disponible | GGUF | Segun cuantizacion | misma licencia de Mistral | Fuente de la matriz de calibracion usada por este modelo; reutilizable en llama.cpp |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos | no disponible | safetensors | Infraestructura multi-GPU de gran escala | mistral-5-ecosystem-open-weight-license | Modelo base original de Mistral AI |

## Limitaciones y advertencias

- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License exige un acuerdo separado con Mistral para algunos usos comerciales; revisar `LICENSE.md` antes de desplegar.
- Hardware exotico y setup fragil: solo probado en ROCm/RDNA4 con Radiance; requiere ajustar limites de TTM en Linux y reconstruir initramfs.
- Requisito de memoria: 128 GB de RAM con solo ~7 GB libres de margen; la dedicacion exclusiva de la maquina es practicamente obligatoria.
- La multimodalidad de vision esta desactivada en la config de referencia y no ha sido probada, aunque los pesos esten presentes.
- El servidor rechaza el nivel de razonamiento `medium` (usar `low`, `high` o `max`).
- No se ha medido la perdida de precision frente a los pesos originales; la cuantizacion a 3 bits en expertos puede degradar tareas fuera de las evaluadas.
- LiveCodeBench se midio sobre 40 problemas, muestra pequena; el autor recomienda no extrapolar diferencias de pocos puntos.
- El repo ocupa 189,7 GB y no ofrece versiones alternativas de cuantizacion (no hay GGUF ni safetensors).
- Datos de idiomas no disponibles; no hay garantia de soporte multilingue balanceado.
- Riesgo de alucinacion inherente a modelos base de gran escala; sin mediciones especificas en esta ficha.
- Uso comunitario muy bajo (26 descargas, 1 like) y sin validacion independiente de los resultados.

## Enlaces

- Repo Hugging Face: https://huggingface.co/cypher0n3/NemoChonk-Flash-422B-IQ3R-RAD-DraftHead
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Build previo de Pearcenator: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD
- Datos de calibracion Xylolabs (GGUF): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
