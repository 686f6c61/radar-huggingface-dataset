# JRamirez-UAB/Qwen4-35B-A3B-Basalt-EXL3-3.0bpw-YAQA-32GB

## Resumen

Qwen4-35B-A3B-Basalt-EXL3-3.0bpw-YAQA-32GB es un empaquetado no oficial de la comunidad del modelo Qwen/Qwen4-35B-A3B (Apache-2.0), publicado por el usuario JRamirez-UAB. Se trata de una cuantizacion EXL3 trellis a 3.0 bits por peso con calibracion YAQA sobre los expertos enrutados de un modelo de arquitectura MoE (mixture of experts), orientada a servir sesiones de contexto largo con vision y decodificacion especulativa en una unica GPU Blackwell de 32 GB.

El pack esta pensado para Basalt, un motor de inferencia exclusivo para Blackwell, e incluye embebidos el drafter DFlash2 (decodificacion especulativa MTP) y la torre de vision. La tabla n-gram PLE de 41 GB no forma parte del pack: se sirve externamente mediante `service-ple` o `ple_file` desde un repositorio companero.

El caso de uso declarado por el autor es un agente local de administracion de sistemas Linux (opencode con tool calling) para un departamento de TI universitario, usado en espanol. El pack es experimental: se probo una unica pasada completa en una tarjeta de 96 GB con un pico medido de 27.5 GB, y su calidad (KLD 0.117) es aproximadamente el doble de peor que la de los packs de 4 bpw del mismo autor (0.058-0.072).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atencion linear y full, torre de vision y decodificacion especulativa MTP (DFlash2) |
| Parametros totales | 35B (denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 262.144 tokens por sesion (hasta 8 sesiones en la configuracion probada) |
| Tipos de cuantizacion | EXL3 trellis 3.0 bpw con YAQA en expertos enrutados; atencion a 5 bpw y experto compartido a 8 bpw (almacenados como Q8_0 en Basalt); cabeza en int8; KV cache int8 |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); 18.620.020.209 bytes en disco (17.3 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parametros totales con 3B activos por token. Incluye capas de atencion linear y atencion completa, un experto compartido y una torre de vision para entrada image-text-to-text. Sobre esta base, el pack incorpora el drafter DFlash2 de RadixArk para decodificacion especulativa con MTP (multi-token prediction) a 8 tokens.

El proceso de cuantizacion es propio del autor: los expertos enrutados se cuantizan con EXL3 trellis a 3.0 bpw usando calibracion YAQA con trazas reales de conversaciones sysadmin/agente en espanol; las capas densas (atencion linear y full) se cuantizan a 5 bpw y el experto compartido a 8 bpw. La tabla n-gram PLE (41 GB en BF16) se mantiene fuera del pack y se sirve de forma compartida entre todos los packs Qwen4 de la maquina. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso (bateria de razonamiento: 18/18 en las pruebas del autor).
- Tool calling y function calling: 30/30 en la peticion real de opencode.
- Vision image-text-to-text mediante torre de vision embebida, con resolucion dinamica (15/15 en la bateria de vision).
- Contexto largo: pruebas de needles a 64k, 128k y 241k tokens con 8/8 aciertos en cada profundidad.
- Sesiones paralelas: 8 sesiones concurrentes de 30k tokens con 8/8.
- Tareas de agente: 10/10 en la bateria de tareas de agente del autor.
- Decodificacion especulativa MTP a 8 tokens mediante el drafter DFlash2 embebido.
- Multilingue en espanol e ingles, con foco declarado en espanol para sysadmin.

## Casos de uso

- Agente local de administracion de sistemas Linux: el pack esta calibrado y evaluado especificamente para opencode con tool calling en espanol; puede ejecutar tareas de diagnostico, gestion de servicios y automatizacion en un departamento de TI con contexto de 262k tokens por sesion.
- Asistente de terminal con contexto de repositorio: con 262.144 tokens por sesion y 8 sesiones concurrentes, permite mantener el historial completo de una sesion de trabajo larga sin truncar.
- Analisis de documentacion tecnica extensa: la ventana de 262k tokens y los needles a 241k verificados permiten consultar manuales, logs y configuraciones completas en una sola pasada.
- Procesamiento de capturas de pantalla y diagramas de infraestructura: la torre de vision embebida permite interpretar imagenes junto con texto en el mismo flujo image-text-to-text.
- Automatizacion de pipelines con tool calling: los 30/30 en la peticion real de opencode indican que puede integrarse en flujos de agente que invocan herramientas externas de forma encadenada.
- Despliegue en una unica GPU de 32 GB: el pico medido de 27.5 GB en la configuracion probada (262k por sesion, 8 sesiones) hace viable el despliegue en tarjetas Blackwell de 32 GB, aunque el autor no lo ha probado en esa clase de tarjeta.
- Servicio de atencion a usuarios tecnicos en espanol: el modelo esta calibrado con conversaciones reales en espanol y soporta multi-turno con contexto largo, adecuado para mesas de ayuda de TI.

## Benchmarks y rendimiento

Calidad de cuantizacion (KLD frente al modelo BF16, 417 conversaciones retenidas, top-256, medido en Basalt 0.7.3):

| Metrica | Valor |
|---|---|
| KLD medio del pack 3.0 bpw YAQA | 0.1171 |
| KLD de pack NVFP4 4 bpw (referencia del autor) | 0.072 |
| KLD de pack ThinkingCap EXL3 4 bpw (referencia del autor) | 0.058 |

Prefill por profundidad (`basalt-bench`, KV int8, MTP 8 DFlash2, tabla via service-ple, una peticion):

| Prompt (tokens) | Prefill (tok/s, wall) |
|---|---|
| 16.676 | 11.388 |
| 66.617 | 13.725 |
| 133.205 | 13.635 |
| 258.058 | 13.454 |

Motor servido (endpoint OpenAI):

| Comprobacion | Resultado |
|---|---|
| Carga | 14.3 GiB de pesos en 19.8 s |
| Decode de 8.192 tokens, 1 peticion | 404 tok/s |
| Decode de 8.192 tokens, 4 peticiones | 764 tok/s agregados |

Bateria funcional del pack servido: tools 30/30, razonamiento 18/18, vision 15/15, needles a 64k/128k/241k 8/8 cada uno, 8 sesiones paralelas de 30k 8/8, tareas de agente 10/10, sin fugas de CJK y sin caidas del motor.

## Requisitos de hardware

- VRAM estimada: pico medido de 27.5 GB en la configuracion probada (262.144 tokens por sesion, 8 sesiones, KV int8, MTP 8, vision dinamica, todos los expertos en VRAM).
- GPU recomendadas: RTX PRO 6000 Blackwell Server 96 GB (configuracion probada a 300 W); clase RTX 5090 de 32 GB (encaja por pico medido, no probado por el autor).
- No cabe en GPU consumer de 24 GB en la configuracion probada; en esa clase Basalt moveria expertos a RAM del host mediante cache de expertos, opcion no probada.
- Solo Blackwell: el motor Basalt es exclusivo de esta generacion.
- Despliegue: Basalt 0.7.3 con el parche `basalt-073-ple.diff` (tabla externa via `--exp ple_service` o `ple_file`), CUDA 13.2. Para vLLM existe una cuantizacion equivalente en el repo Qwen4-35B-A3B-EXL3-3.0bpw-YAQA-MTP-24GB.
- Dependencia externa: la tabla PLE de 41 GB en BF16 debe servirse desde el repositorio companero Qwen4-35B-A3B-PLE-BF16.
- Throughput medido: prefill de 11.4k a 13.7k tok/s segun profundidad; decode de 404 tok/s con una peticion y 764 tok/s agregados con cuatro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (EXL3 3.0 bpw YAQA) | 35B totales / 3B activos | 262.144 | 0.117 | Apache-2.0 | Basalt, Blackwell |
| Qwen4-35B-A3B-EXL3-3.0bpw-YAQA-MTP-24GB | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | vLLM |
| ThinkingCap EXL3 4 bpw (mismo autor) | 35B totales / 3B activos | no disponible | 0.058 | Apache-2.0 | Basalt |
| Pack NVFP4 4 bpw (mismo autor) | 35B totales / 3B activos | no disponible | 0.072 | Apache-2.0 | no disponible |

## Limitaciones y advertencias

- Pack experimental: se probo una unica pasada completa en una tarjeta de 96 GB; el rendimiento en 32 GB no esta verificado.
- Calidad inferior a los packs de 4 bpw del mismo autor: KLD 0.117 frente a 0.058-0.072, aproximadamente el doble de error de cuantizacion.
- Los numeros de calidad y velocidad corresponden a un dominio concreto (sysadmin/agente en espanol); en otros dominios o idiomas pueden diferir.
- El KLD incluye tanto la cuantizacion como la numerica del motor Basalt, ya que la referencia BF16 se midio en vLLM y el pack en Basalt.
- Dependencia de una tabla PLE externa de 41 GB que no esta incluida en el repositorio; sin ella el pack no funciona segun lo descrito.
- Requiere el motor Basalt y una GPU Blackwell; no es compatible con otros motores ni generaciones de GPU.
- Solo soporta espanol e ingles; no se declaran otros idiomas.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion proporcionada.
- Licencia Apache-2.0 heredada del modelo base; no es un lanzamiento oficial de Qwen ni de RadixArk.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/JRamirez-UAB/Qwen4-35B-A3B-Basalt-EXL3-3.0bpw-YAQA-32GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla PLE companera: https://huggingface.co/datasets/JRamirez-UAB/Qwen4-35B-A3B-PLE-BF16
- Cuantizacion equivalente para vLLM: https://huggingface.co/JRamirez-UAB/Qwen4-35B-A3B-EXL3-3.0bpw-YAQA-MTP-24GB
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Pack ThinkingCap Basalt (mismo autor): https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-48GB
