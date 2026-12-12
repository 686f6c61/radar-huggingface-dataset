# JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-NVFP4-48GB

## Resumen

Swift-Qwen4-35B-A3B-Basalt-NVFP4-48GB es un empaquetado (pack) comunitario no oficial del modelo ukisai/Swift-Qwen4-35B-A3B, cuantizado en formato NVFP4 para ejecutarse en una unica GPU Blackwell de 48 GB. Lo publica el usuario JRamirez-UAB y esta pensado para un caso de uso muy concreto: un agente local de administracion de sistemas Linux (opencode con tool calling) empleado en castellano en un departamento de TI universitario. El modelo base sigue la arquitectura Qwen4-35B-A3B, con mezcla de expertos (MoE) y una embedding n-grama por capa, y anade vision y decodificacion especulativa mediante un drafter DFlash2.

El pack incluye todos los expertos enrutados en NVFP4, las proyecciones densas y la cabeza en INT8, y las hiperconexiones en FP8. El drafter DFlash2 y la torre de vision van embebidos. La tabla n-grama (PLE) de 41 GB no forma parte del pack: se sirve externamente mediante el servicio service-ple, por lo que el pack ocupa 21,3 GiB y requiere el motor Basalt 0.7.3 con un parche especifico.

La relevancia de esta ficha es doble: por un lado demuestra que un MoE de 35B con contexto nativo de 1.048.576 tokens y vision puede caber y funcionar en una GPU profesional de 48 GB; por otro, documenta con detalle el proceso de cuantizacion y evaluacion (KLD, PPL, baterias de herramientas, razonamiento y vision) sobre trazas reales en castellano. Es un artefacto experimental, no una release oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con embedding n-grama por capa, vision y drafter DFlash2 |
| Parametros totales | 35B (aproximado por el nombre; no se detalla en la informacion) |
| Parametros activos | A3B (aproximadamente 3B activos; no se detalla en la informacion) |
| Longitud de contexto | 1.048.576 tokens nativos (local); 524.288 por sesion con 8 sesiones en el portal |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), INT8 (proyecciones densas y cabeza), FP8 (hiperconexiones), KV int8 |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); 22.852.314.081 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4-35B-A3B, con aproximadamente 35B parametros totales y unos 3B activos por token. Incluye una embedding n-grama por capa (PLE) que actua como memoria de secuencias largas y que en este pack se sirve fuera del modelo, a traves de service-ple. Ademas incorpora una torre de vision para entrada image-text-to-text y un drafter DFlash2 para decodificacion especulativa (MTP con 8 tokens). Las hiperconexiones se mantienen en FP8 y las proyecciones densas en INT8.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card del pack solo describe el proceso de cuantizacion: los expertos enrutados se redondearon con estadisticas de routing obtenidas de una calibracion real con conversaciones de sysadmin y agente en castellano. La calidad de la cuantizacion se midio con KLD medio de 0,063828 ± 0,003334 frente al modelo BF16 sobre 417 conversaciones retenidas (top-256), con una PPL de 1,044x la del base y un 93,87 % de coincidencia en el token superior.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con bateria de razonamiento de 18/18 y 0 respuestas truncadas.
- Tool calling y function calling: 30/30 en la peticion real de opencode (29/30 a traves del portal).
- Tareas de agente: 10/10 tareas de agente completadas en 191 s a traves del portal.
- Vision image-text-to-text: 14/15 en la bateria de vision, con torre de vision dinamica.
- Contexto largo nativo: agujas encontradas a 64k, 128k, 256k, 512k y 965k tokens (8/8 en cada nivel).
- Decodificacion especulativa con drafter DFlash2 (MTP 8) para acelerar la generacion.
- Multilingue en es y en, con calibracion orientada a castellano.
- Generacion de codigo: el modelo produce programas que compilan y se ejecutan (snake game 3/3).
- Capacidad de sesiones paralelas: 8 sesiones de 30k tokens simultaneas (8/8).

## Casos de uso

- Agente de administracion de sistemas Linux: el modelo gestiona peticiones de opencode con tool calling sobre un contexto de hasta 1M tokens, adecuado para consultar logs extensos, ficheros de configuracion y documentacion en una sola sesion.
- Atencion al cliente automatizada en castellano: con 524.288 tokens por sesion y 8 sesiones concurrentes, puede mantener conversaciones multi-turno con historial largo y documentacion de producto adjunta.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, scripts de automatizacion y pruebas, con validacion de compilacion (3/3 en el caso snake).
- Analisis de imagenes tecnicas: la torre de vision permite interpretar capturas de pantalla, diagramas de red o salidas de terminal renderizadas, util para diagnostico remoto.
- Procesamiento de documentacion extensa: con contexto de 965k tokens verificados, puede resumir manuales, contratos o repositorios completos sin troceado.
- Asistente de investigacion multilingue es/en: traduccion y sintesis de articulos tecnicos manteniendo terminologia especializada.
- Despliegue en una unica GPU profesional: al ocupar 21,3 GiB de pack y ~20,6 GiB en regimen estable, encaja en estaciones de trabajo con RTX PRO 6000 Blackwell de 48 GB sin necesidad de cluster.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KLD medio vs BF16 (417 conversaciones, top-256) | 0,063828 ± 0,003334 |
| KLD mediana / p90 / p95 / p99 | 0,000481 / 0,151664 / 0,322349 / 1,009809 |
| Coincidencia en token superior | 93,87 % |
| PPL relativa vs BF16 | 1,044x |
| Prefill a 16k / 64k / 128k / 262k / 524k tokens | 31,5k / 28,9k / 27,4k / 26,2k / 24,3k tok/s |
| Decode 8.192 tokens, 1 / 2 / 4 / 8 peticiones | 426 / 525 / 836 / 990 tok/s agregados |
| Decode via portal, 1 / 2 peticiones | 532 / 727 tok/s |
| Agujas 64k / 128k / 256k / 512k / 965k | 8/8 en cada nivel (motor directo) |
| Agujas via portal 64k / 128k / 482k | 8/8 en cada nivel |
| Bateria herramientas / razonamiento / vision | 30/30 · 18/18 · 14/15 |
| Tareas de agente via portal | 10/10 en 191 s |
| 8 sesiones x 30k tokens | 8/8 (19.607 tok/s de prefill agregado) |
| VRAM estable / pico | ~20,6 GiB / ~24,3 GiB |

Como referencia, en el mismo conjunto los packs ThinkingCap Basalt del autor midieron KLD de 0,0733 (NVFP4) y 0,0580 (EXL3 4 bpw).

## Requisitos de hardware

- VRAM estimada: ~20,6 GiB en regimen estable y ~24,3 GiB de pico observado durante la bateria.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell Max-Q de 48 GB (unico setup probado).
- Solo compatible con GPUs Blackwell; no se ha validado en A100, H100 ni RTX 4090.
- No cabe en GPUs consumer de 24 GB por el tamano del pack (21,3 GiB) y el pico de VRAM.
- Motor de despliegue: Basalt 0.7.3 con el parche `basalt-073-ple.diff` de este repositorio; CUDA 13.2.
- Requiere servicio externo service-ple para la tabla n-grama de 41 GB (proxy local + servidor central).
- Throughput: prefill de 24,3k a 31,5k tok/s segun longitud; decode de 426 a 990 tok/s agregados segun concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Basalt-NVFP4-48GB | 35B totales / ~3B activos | 1.048.576 | NVFP4 + INT8 + FP8 | Apache-2.0 | Hugging Face (comunidad) |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Packs ThinkingCap Basalt (referencia del autor) | no disponible | no disponible | NVFP4 / EXL3 4 bpw | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: no es una release oficial de ukisai, Qwen ni RadixArk.
- Requiere el motor Basalt 0.7.3 con un parche especifico y una GPU Blackwell; no es portable a otros motores (vLLM, llama.cpp, Ollama, TGI no soportados).
- Depende de un servicio externo (service-ple) para la tabla n-grama de 41 GB; sin el, el modelo no funciona segun lo descrito.
- Calibrado y evaluado sobre trazas de sysadmin en castellano; el rendimiento en otros dominios o idiomas puede diferir.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados.
- La licencia Apache-2.0 se hereda del modelo base; conviene verificar las condiciones del modelo base y del drafter DFlash2 antes de uso comercial.
- El pack no incluye la tabla n-grama, el modelo BF16 de referencia ni los datos de calibracion, lo que dificulta la reproducibilidad completa.
- Cero descargas y cero likes en el momento de la consulta; sin validacion independiente por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-NVFP4-48GB
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Servicio service-ple: https://github.com/jramirez-uab/service-ple
