# firelzrd/Qwen4-35B-A3B-Unbound-RR-Halogen

## Resumen

Qwen4-35B-A3B-Unbound-RR-Halogen es un checkpoint cuantizado en formato halogen (`.hgn`, ht4) derivado de Qwen4-35B-A3B-Unbound v1.4 de nokeep, a su vez una variante sin censura del modelo base Qwen4-35B-A3B de Alibaba Cloud. Lo publica el usuario firelzrd y esta pensado para ejecutarse en equipos AMD Strix Halo mediante el servidor halogen-flash-server, en modalidad solo texto.

Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales con 3.000 millones activos por token, segun la nomenclatura A3B del identificador. La variante RR (Repetition-Reduced) aplica una edicion sobre los pesos del propio archivo `.hgn`: los cabezales de atencion 9 y 12 de la ultima capa (capa 39) se anulan poniendo a cero sus columnas de entrada en `layers.39.self_attn.o_proj.suh`. El autor aclara que no se trata de una arquitectura con capas en bucle.

El modelo se publica bajo licencia Apache-2.0, con un aviso de atribucion obligatoria a nokeep para cualquier uso como servicio alojado, API o producto. Su estado es experimental: la verificacion `halogen verify` pasa y hay una prueba de humo correcta, pero la calidad (KL frente a BF16, precision) y la tasa de bucles no se han medido en esta compilacion. El repositorio ocupa 77,8 GB e incluye el checkpoint (17,1 GiB) y la tabla n-gram (19 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; etiquetas del repo: qwen4, moe |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | halogen ht4 (formato `.hgn`); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible en la model card (se mencionan pruebas con japones e ingles) |
| Licencia | Apache-2.0 (con aviso de atribucion a nokeep para uso como servicio) |
| Formato de pesos | halogen `.hgn` (ht4), mas tabla n-gram `.hgn` y tokenizer/chat template en el repo |

## Arquitectura y entrenamiento

El modelo es una red MoE de 35B parametros totales con 3B activos, heredada de la familia Qwen4-35B-A3B de Alibaba Cloud. La variante Unbound de nokeep elimina los rechazos (refusals) del modelo base, de modo que sigue las instrucciones que recibe, incluidas las daninas. Sobre esa base, firelzrd aplica dos transformaciones: primero cuantiza Unbound v1.4 con `halogen quant` (halogen 0.23.1, gfx1151) usando un texto de calibracion de 387.000 tokens, con el resultado de que 362 de 1466 tensores difieren del Qwen4-35B-A3B original; despues aplica la edicion RR directamente sobre el archivo `.hgn`, poniendo a cero los 512 valores correspondientes a los cabezales 9 y 12 de la ultima capa (indices 2304-2559 y 3072-3327) en `layers.39.self_attn.o_proj.suh`, y actualiza el checksum de la tabla.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta publicacion es la ablacion de cabezales de atencion (idea tomada de la discusion #130 en `Qwen/Qwen4-35B-A3B`) orientada a reducir repeticiones y bucles de razonamiento, junto con el formato halogen ht4 y su servidor asociado. La verificacion `halogen verify` pasa con 1687 tensores y checksums correctos.

## Capacidades

- Generacion de texto en modalidad solo texto (el checkpoint no incluye vision ni audio).
- Razonamiento y modo "thinking": el repo etiqueta el modelo con `thinking-loops`, es decir, se ha intervenido para mitigar bucles en las etiquetas think.
- Reduccion de repeticiones mediante la ablacion RR de los cabezales 9 y 12 de la ultima capa.
- Modelo sin censura: no presenta rechazos y sigue instrucciones, incluidas las daninas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no detalladas; las pruebas del autor incluyen historias cortas en japones, con incidencias de caracteres chinos.
- Decodificacion especulativa: el servidor halogen usa un drafter (`qwen4-35b-a3b-drafter-v2.hgn`) que no esta incluido en este repo y debe descargarse de `peonist-ai/halogen-qwen4-35b-a3b-ht4`.

## Casos de uso

- Inferencia local en AMD Strix Halo: el checkpoint esta compilado especificamente para el servidor halogen-flash-server sobre gfx1151, de modo que se puede desplegar en un equipo con GPU integrada Strix Halo usando el comando podman documentado en la model card.
- Investigacion sobre ablacion de cabezales de atencion: el modelo sirve como caso de estudio reproducible de como anular cabezales concretos en la ultima capa afecta a repeticiones y bucles, con los indices exactos y el checksum documentados.
- Evaluacion de modelos sin censura en entornos controlados: util para estudiar el comportamiento de modelos con los rechazos eliminados, siempre que la aplicacion mantenga moderacion y comprobaciones de aprobacion propias.
- Generacion de texto creativo en japones e ingles: el autor ha probado 64 historias cortas en japones (8 prompts x 8 muestras), por lo que es un caso realista, aunque con la advertencia de caracteres chinos en el 7 de las respuestas.
- Servicio de generacion de texto autoalojado: el servidor halogen expone el modelo por HTTP (puerto 8731 en el ejemplo) y permite integrarlo en pipelines internos con control total de los datos.
- Pruebas de decodificacion especulativa: combinado con el drafter v2 de peonist-ai, permite medir el rendimiento de la decodificacion especulativa en el formato halogen ht4.
- Comparacion de cuantizaciones: al existir el modelo base Unbound v1.4 y esta version ht4, se puede comparar la fidelidad de la cuantizacion frente a BF16, aunque el autor aun no ha publicado la KL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad (KL frente a BF16, precision) y la tasa de bucles no se han medido en esta compilacion; solo consta que `halogen verify` pasa y que una prueba de humo de una pregunta es correcta.

## Requisitos de hardware

- VRAM estimada: el checkpoint `.hgn` ocupa 17,1 GiB y la tabla n-gram 19 GiB; el total de archivos del repo es de 77,8 GB. No se indica la VRAM exacta necesaria en la model card.
- GPU recomendadas: AMD Strix Halo (gfx1151), unica plataforma mencionada por el autor.
- Cabe en GPU consumer: si, en equipos AMD Strix Halo con memoria unificada; no hay datos para GPU NVIDIA.
- Opciones de despliegue: halogen-flash-server 0.23.1 mediante contenedor podman (`ghcr.io/peonist-ai/halogen-flash-server:0.23.1`), con montaje del modelo y del tokenizer y variables `HALOGEN_MODEL_ID` y `HALOGEN_CHECKPOINT`.
- Decodificacion especulativa: requiere descargar el drafter `qwen4-35b-a3b-drafter-v2.hgn` de `peonist-ai/halogen-qwen4-35b-a3b-ht4` en la misma carpeta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-RR-Halogen (este) | 35B totales / 3B activos | no disponible | halogen `.hgn` (ht4) | Apache-2.0 con atribucion a nokeep | Hugging Face, experimental |
| Qwen4-35B-A3B-Unbound-RR | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 con atribucion a nokeep | Hugging Face (modelo base de este) |
| Qwen4-35B-A3B-Unbound v1.4 (nokeep) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 con atribucion a nokeep | Hugging Face |
| Qwen4-35B-A3B (Alibaba Cloud) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |

Los datos de rendimiento comparativo no estan disponibles porque el autor no ha publicado metricas de calidad para esta compilacion.

## Limitaciones y advertencias

- Estado experimental: la calidad (KL frente a BF16, precision) y la tasa de bucles no se han medido; no se recomienda produccion sin evaluacion propia.
- Sin censura: Unbound tiene los rechazos eliminados y sigue instrucciones daninas; es obligatorio mantener moderacion y comprobaciones de aprobacion en la aplicacion.
- Caracteres chinos en japones: en 64 historias cortas en japones, 7 respuestas contenian al menos un caracter solo chino (por ejemplo 么, 给, 开) y otras 12 contenian solo kanji de forma antigua como 每 por 毎.
- Restriccion de licencia: aunque la licencia es Apache-2.0, el NOTICE exige que cualquiera que ofrezca el modelo o un derivado como servicio alojado, API o parte de un producto acredite "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- Dependencia de plataforma: el formato `.hgn` y el servidor halogen estan orientados a AMD Strix Halo (gfx1151); no hay informacion de soporte en otras GPU.
- El drafter para decodificacion especulativa no esta incluido en el repo y hay que obtenerlo de otro repositorio.
- La model card no detalla la longitud de contexto ni los idiomas soportados, lo que limita la planificacion de despliegues multi-turno o multilingues.
- La edicion RR anula cabezales de atencion de la ultima capa; su efecto sobre tareas distintas de la generacion creativa no esta documentado.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR-Halogen
- Modelo base de esta compilacion: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR
- Revision anterior (Unbound anterior): https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR-Halogen/tree/46deead071f36b0bb617115e197003d9552a0cb2
- Modelo origen Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Web de nokeep: https://nokeep.ai
- Servidor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Repo con el drafter: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Discusion sobre ablacion de cabezales: discussion #130 en `Qwen/Qwen4-35B-A3B`
