# JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-48GB

## Resumen

ThinkingCap-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-48GB es un pack de cuantizacion no oficial publicado por el usuario JRamirez-UAB sobre el modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, un fine-tune Apache-2.0 de Qwen/Qwen4-35B-A3B. El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, con capacidad de vision (pipeline image-text-to-text) y contexto largo. El pack emplea cuantizacion EXL3 trellis a 4 bits por peso en los expertos enrutados y 8 bits en atencion lineal, atencion completa, experto compartido y cabeza de salida.

El objetivo declarado por el autor es desplegar un agente local de administracion de sistemas Linux (opencode con tool calling) en espanol para un departamento de TI universitario, sobre una unica GPU Blackwell de 48 GB. El pack integra el drafter de decodificacion especulativa DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2) y el proyector de vision, y excluye deliberadamente la tabla n-gram PLE, que se sirve desde un repositorio companero de 41 GB compartido entre packs.

Es relevante ahora porque demuestra que un MoE de 35B con vision y contexto de 524.288 tokens puede caber en una GPU de 48 GB con perdida de calidad medida y baja (KLD 0.0580 frente a BF16, PPL 1,032x), a velocidades de prefill de 13,5-14,2k tok/s y decodificacion de 448 tok/s en una sola peticion. El pack es experimental y depende de un motor concreto (Basalt, solo Blackwell) y de un parche externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal y atencion completa, vision (image-text-to-text) y decodificacion especulativa MTP (DFlash2) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE, segun nomenclatura A3B) |
| Longitud de contexto | 524.288 tokens por sesion (configuracion probada, KV int8) |
| Tipos de cuantizacion | EXL3 trellis 4 bpw en expertos enrutados; 8 bpw (Q8_0) en atencion lineal, atencion completa y experto compartido; cabeza a 8 bits |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Pack Basalt (`.basalt`, 22.336.173.708 bytes, 15 secciones); no safetensors ni GGUF |
| Tamano del pack | 22,3 GB (20,8 GiB) |
| Tabla PLE | Externa, 41 GB en BF16, repositorio companero (no incluida en el pack) |
| Motor de inferencia | Basalt 0.7.3 (solo Blackwell) + parche de tabla externa |
| Hardware probado | NVIDIA RTX PRO 6000 Blackwell Server 96 GB a 300 W; VRAM pico 38,8 GB |
| Fecha de publicacion | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atencion hibrida (combinacion de atencion lineal y atencion completa) y 35B parametros totales con 3B activos. El fine-tune bottlecapai/ThinkingCap-Qwen4-35B-A3B anade capacidades de agente y vision sobre Qwen/Qwen4-35B-A3B. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO en el fine-tune.

La innovacion principal de este pack es la estrategia de cuantizacion mixta: los expertos enrutados se comprimen a 4 bpw con EXL3 trellis (calibracion propia del autor, exllamav3 1.7.2), mientras que las capas mas sensibles (atencion lineal, atencion completa, experto compartido y cabeza) se mantienen a 8 bits. El pack integra el drafter DFlash2 para decodificacion especulativa con MTP 8 y el proyector de vision con resolucion dinamica. La tabla n-gram PLE se externaliza para compartirla entre packs y motores, lo que reduce el tamano del pack en aproximadamente 41 GB. El autor reporta que esta configuracion supera en calidad a su pack NVFP4/MXFP8 (KLD 0.0580 frente a 0.0594) con 6 GB menos de tamano.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de pensamiento (etiquetas think) heredado del modelo base.
- Tool calling y function calling, orientado a agentes de administracion de sistemas (opencode).
- Vision: entrada image-text-to-text con proyector integrado y resolucion dinamica.
- Contexto largo: hasta 524.288 tokens por sesion, con needle testing validado a 64k, 128k y 482k.
- Decodificacion especulativa MTP 8 mediante drafter DFlash2 integrado.
- Multilingue limitado a espanol e ingles.
- Capacidades de agente: tareas de sysadmin Linux, razonamiento sobre comandos y pipelines.
- Sesiones paralelas: hasta 8 sesiones concurrentes con KV int8 en la configuracion probada.

## Casos de uso

- Agente local de administracion Linux: el modelo gestiona conversaciones multi-turno con tool calling sobre opencode para diagnosticar y resolver incidencias en servidores, aprovechando sus 524.288 tokens de contexto para mantener el historial completo de una sesion de troubleshooting.
- Atencion al cliente tecnica en espanol: con contexto largo puede absorber manuales, tickets previos y transcripciones completas, y responder en espanol e ingles sin perder el hilo de la conversacion.
- Analisis de documentacion y capturas: la capacidad de vision permite procesar diagramas de red, capturas de terminal o pantallas de error junto con texto para generar diagnosticos.
- Automatizacion de tareas de CI/CD con razonamiento: el soporte de tool calling y multi-step reasoning permite encadenar comandos, interpretar salidas y decidir el siguiente paso en pipelines de despliegue.
- Asistente de investigacion sobre corpus largos: con 524k tokens de contexto puede resumir y consultar repositorios de documentacion o conjuntos de papers en una sola pasada.
- Despliegue en infraestructura universitaria con una sola GPU: el pico de 38,8 GB permite servirlo en una RTX 5000 de 48 GB, lo que facilita el alojamiento on-premise de un asistente interno sin depender de la nube.
- Procesamiento por lotes de conversaciones: con 1.029 tok/s agregados en 8 peticiones paralelas, es viable para clasificar o resumir lotes de tickets de soporte.

## Benchmarks y rendimiento

Calidad de cuantizacion (417 conversaciones, 204.170 tokens de respuesta, top-256, frente a BF16):

| Metrica | Valor |
|---|---|
| KLD media | 0,058009 ± 0,003065 |
| KLD mediana / p90 / p95 / p99 | 0,000313 / 0,132985 / 0,293501 / 0,968976 |
| Mismo token top-1 | 94,16 % |
| PPL (cuantizado) / PPL (base) | 1,2142 / 1,1760 → ratio 1,0324 |

Comparativa de packs del mismo autor (misma configuracion de motor):

| Pack | KLD | Tamano |
|---|---|---|
| NVFP4 en todas las capas | 0,0733 | 22,9 GB |
| EXL3 4 bpw con bits densos mixtos | 0,0597 | 22,7 GB |
| NVFP4 + MXFP8 capas 16-31 | 0,0594 | 28,9 GB |
| EXL3 4 bpw, denso 8 bpw (este pack) | 0,0580 | 22,3 GB |

Bateria funcional sobre el pack servido: tools 30/30, razonamiento 18/18, vision 15/15, needle 64k/128k/482k 8/8 en cada uno, 8 sesiones paralelas de 30k 8/8, tareas de agente 10/10, sin fugas de CJK ni caidas del motor.

Velocidad (RTX PRO 6000 a 300 W, KV int8, MTP 8, una peticion):

| Prompt (tokens) | tok/s (wall) |
|---|---|
| 16.676 | 11.515 |
| 66.617 | 13.690 |
| 133.205 | 13.977 |
| 266.381 | 14.223 |
| 532.733 | no disponible (dato truncado en la model card) |

Decodificacion: 448 tok/s con 1 peticion (8.192 tokens) y 1.029 tok/s agregados con 8 peticiones.

## Requisitos de hardware

- VRAM estimada: pico medido de 38,8 GB con la configuracion de produccion (KV int8, 524.288 tokens por sesion, 8 sesiones, MTP 8, vision dinamica, expertos residentes).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server 96 GB (probada) y RTX 5000 / RTX PRO 5000 de 48 GB (cabe por pico medido, misma configuracion).
- Solo Blackwell: el motor Basalt 0.7.3 es exclusivo de arquitectura Blackwell; no hay soporte para Ampere, Ada ni GPUs de consumo anteriores.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en configuraciones por debajo de 48 GB; el autor declara "< 48 GB: no probado".
- Despliegue: Basalt 0.7.3 con el parche `basalt-073-ple.diff` (tabla externa via `--exp ple_service` o `ple_file`), CUDA 13.2. Existe una variante para vLLM en el repositorio ThinkingCap-Qwen4-35B-A3B-EXL3-4.0bpw-MTP-48GB.
- La tabla PLE de 41 GB debe servirse aparte (repositorio de datasets Qwen4-35B-A3B-PLE-BF16) y no computa en la VRAM del pack.
- Throughput: prefill de 13,5-14,2k tok/s entre 64k y 524k; decodificacion de 448 tok/s (1 peticion) y 1.029 tok/s agregados (8 peticiones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-48GB (este) | 35B totales / 3B activos | 524.288 | EXL3 4 bpw + denso 8 bpw | Apache-2.0 | Pack Basalt, solo Blackwell |
| ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-mx16b-48GB | 35B totales / 3B activos | 524.288 | NVFP4 + MXFP8 | Apache-2.0 | Pack Basalt, solo Blackwell |
| ThinkingCap-Qwen4-35B-A3B-EXL3-4.0bpw-MTP-48GB | 35B totales / 3B activos | 524.288 | EXL3 4 bpw | Apache-2.0 | vLLM |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Pesos completos, requiere mas VRAM |

Los tres packs comparados son del mismo autor y comparten modelo base; la diferencia esta en el esquema de cuantizacion, el tamano (22,3-28,9 GB) y el motor. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Pack experimental: el autor lo marca explicitamente como EXPERIMENTAL y no es una release oficial de Qwen, BottleCap AI ni RadixArk.
- Dependencia de motor: requiere Basalt 0.7.3 con un parche especifico y solo funciona en GPUs Blackwell; no hay soporte para otras arquitecturas.
- Dependencia externa: la tabla PLE de 41 GB no esta incluida y debe servirse desde un repositorio companero; sin ella el pack no funciona correctamente.
- Calibracion sesgada al caso de uso: los datos de calibracion son conversaciones reales de sysadmin y agente en espanol de un departamento de TI universitario; el rendimiento en otros dominios o idiomas puede diferir.
- Idiomas limitados a espanol e ingles; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de factualidad para este pack.
- Sesgos: no se documentan en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero al ser un pack no oficial el usuario asume la responsabilidad de validacion en produccion.
- No probado en configuraciones por debajo de 48 GB de VRAM; el margen en 48 GB es ajustado (pico de 38,8 GB en una tarjeta de 96 GB).
- Los numeros de velocidad se midieron a 300 W; con otros limites de potencia pueden variar.

## Enlaces

- Repositorio Hugging Face del pack: https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-48GB
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Tabla PLE companera: https://huggingface.co/datasets/JRamirez-UAB/Qwen4-35B-A3B-PLE-BF16
- Variante para vLLM: https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-EXL3-4.0bpw-MTP-48GB
- Pack NVFP4/MXFP8 del mismo autor: https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-mx16b-48GB
- Motor Basalt: https://github.com/jesdga95/basalt
