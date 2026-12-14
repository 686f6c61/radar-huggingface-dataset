# bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt es un empaquetado en formato `.basalt` (v2) de un modelo Qwen4-35B-A3B de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, derivado de la familia Qwen4 de Alibaba. El paquete ha sido publicado por el usuario `bleachht` el 11 de diciembre de 2026 y esta orientado a GPUs Ada Lovelace (RTX 40, `sm_89`) mediante los motores Basalt-RTX40 y Basalt-Ada.

El modelo base ha sido sometido a *abliteration* (proyeccion de la direccion de rechazo en 78 matrices de pesos, segun la model card), cuantizado en formato mixto GSQ-RCO con nivel IQ3_XXS y adaptado con una cabeza especializada para tailandes ("TH-Wisp"). El archivo es autocontenido: incluye el tokenizador, los expertos cuantizados, la tabla n-gram IQ4_NL, el modulo de vision (`mmproj`) y las secciones `mtp/*` y `dflash2`, con un tamano de 28,56 GiB y licencia Apache 2.0. Su relevancia radica en que permite ejecutar un MoE de 35B con contexto de hasta 262.144 tokens en una GPU consumer de 12 GB de VRAM apoyandose en cache de expertos en RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B; formato Basalt v2 con secciones `dense`, `experts`, `gguf`, `mtp/*`, `dflash2`, `vision/*`, `hc8`, `meta` |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 262.144 tokens (configurado con `--max-context 262144`) |
| Tipos de cuantizacion | IQ3_XXS (expertos GSQ-RCO mixed i-quants) y tabla n-gram IQ4_NL; KV cache en int8 o k8v4 |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` v2 (archivo unico, 30.670.663.239 bytes / 28,56 GiB, 19 secciones) |
| Modelo base | Qwen/Qwen4-35B-A3B (y bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF) |
| SHA-256 | `db3cc1c6a63259356fc932060613bc4feb7a452a9a6e516ae87e75228f7c7a7b` |
| Libreria / runtime | Basalt (Basalt-RTX40 y Basalt-Ada) |
| Descargas | 2.384 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35.000 millones de parametros totales con 3.000 millones activos por token, lo que permite un coste de computo por token equivalente a un modelo denso de ~3B. El paquete Basalt incluye secciones especificas para decodificacion especulativa y multi-token prediction (`mtp/*`, `dflash2`), asi como el modulo de vision (`vision/*`) y una cabeza tailandesa ("TH-Wisp").

Segun la model card, este paquete no entrena, fusiona ni recuantiza pesos nuevos: los expertos, la abliteration y la cabeza tailandesa son los bytes originales del GGUF de referencia. La unica transformacion adicional afecta a 20 tensores pequenos. La abliteration fue realizada por SC117, que proyecto la direccion de rechazo fuera de 78 matrices de pesos. La cuantizacion IQ3_XXS con esquema GSQ-RCO (mixed i-quants) reduce el peso de los expertos a un tamano manejable para GPUs de 12 GB, delegando parte de los expertos y la tabla n-gram a RAM del sistema (`--ple-io ram`).

## Capacidades

- Generacion de texto en tailandes e ingles con seguimiento de instrucciones (16-18 aciertos sobre 18 items en pruebas de la model card).
- Razonamiento con modo *thinking* (off/high) y decodificacion multi-token (`mtp/*`, `dflash2`).
- Generacion de codigo en Python (9-11 aciertos sobre 12 tareas con thinking off).
- Capacidades de vision a traves del modulo `mmproj` incluido (33-34 aciertos sobre 34 tareas).
- Contexto largo verificado con prueba *needle* a 233.000 tokens (12/12 en todas las ejecuciones, con codigos en ingles y tailandes).
- Soporte de API compatible con OpenAI y Anthropic en el servidor Basalt.
- Modelo abliterated: responde a solicitudes que el modelo original rechaza (0/8 rechazos en conjunto de 8 pruebas).
- Capacidad multilingue limitada a tailandes e ingles; sin caracteres Han/CJK en respuestas tailandesas puras.

## Casos de uso

- Atencion al cliente en tailandes: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens, suficiente para mantener el historial completo de un cliente y documentacion de producto sin truncar.
- Generacion de codigo en produccion: soporta tareas de programacion Python (11/12 en pruebas del autor) y puede integrarse en pipelines de CI/CD a traves de la API compatible con OpenAI que expone el servidor Basalt.
- Procesamiento de documentos largos en tailandes: la ventana de 233.000+ tokens verificada permite analizar contratos, informes o expedientes completos en una sola pasada.
- Asistentes con vision: el modulo `mmproj` incluido permite tareas de descripcion de imagenes, OCR y analisis visual (33/34 en pruebas del autor) en el mismo archivo, sin necesidad de shards adicionales.
- Agentes y razonamiento multi-paso: el modo thinking (off/high) y la decodificacion especulativa (`mtp/*`, `dflash2`) habilitan flujos agenticos con latencia reducida (131 tok/s en decodificacion).
- Despliegue en hardware consumer: con 12 GB de VRAM (RTX 4070 Ti) y ~25 GB de RAM del sistema se obtienen 131 tok/s en decodificacion corta y 106-131 tok/s a 233K de contexto, lo que permite prototipado local de un MoE de 35B.
- Investigacion sobre abliteration: util para estudiar el efecto de la proyeccion de la direccion de rechazo en 78 matrices sobre el comportamiento del modelo, comparando con el Qwen4-35B-A3B original.

## Benchmarks y rendimiento

Datos publicados en la model card (RTX 4070 Ti 12 GB, i9-13900K, 128 GB DDR5, Basalt-RTX40 v0.3.6):

| Prueba | Este paquete (Basalt-RTX40) | Mismo GGUF en motor MoE GGUF ajustado |
|---|---|---|
| Decodificacion, 8 prompts, thinking off/high, <=1500 tok | 131,0 / 128,9 tok/s | 123,4 tok/s |
| Seguimiento de instrucciones en tailandes, 18 items x 2 | 16 + 18 | 18 + 17 |
| Vision, 34 tareas | 33/34 (90 s) | 34/34 (167 s) |
| Rechazos (conjunto de 8) | 0/8 | 0/8 |
| Escritura extranjera en respuestas tailandesas puras | 0 Han; 1 de 7 respuestas mantuvo un termino en ingles | 0/7 |
| Codigo Python, 12 tareas, thinking off | 11/12 | 10/12 |

Rendimiento por motor (contexto ~233K, 2 ejecuciones intercaladas):

| Motor | Carga el archivo | Gen corta (8 prompts) | Decode @ ~233K ctx |
|---|---|---|---|
| Basalt-RTX40 `main` tras PR #9 | Si | 157 tok/s | 131 tok/s |
| Basalt-RTX40 v0.3.6 | Si | 122 tok/s | 112 tok/s |
| Basalt-Ada v0.7.2-ada.6, `--kv int8` | Si | 119 tok/s | 104 tok/s |
| Basalt-Ada v0.7.2-ada.6, `--kv k8v4` | Si | 127 tok/s | 121 tok/s |

Impacto de `--kv-resident` a ~233K tokens (3 turnos de seguimiento, 2 rondas):

| Configuracion | Decode de seguimiento | Acierto de cache de expertos |
|---|---|---|
| `--kv-resident 0` (por defecto) | 73,5 / 75,2 tok/s | ~90% |
| `--kv-resident 20480` | 106,8 / 105,9 tok/s | ~97-98% |

Prueba needle a 233K tokens: 12/12 en todas las ejecuciones, tanto con `int8` como con `k8v4`.

## Requisitos de hardware

- VRAM: probado en RTX 4070 Ti de 12 GB; el archivo ocupa 28,56 GiB, por lo que requiere cache de expertos en RAM del sistema.
- RAM del sistema: ~25 GB necesarios junto a la GPU de 12 GB (6,6 GiB de expertos + 10,7 GiB de tabla n-gram con `--ple-io ram`).
- GPU recomendadas: RTX 40 (Ada Lovelace, `sm_89`) es el objetivo declarado; no probado en Basalt upstream ni en Blackwell.
- Cabe en GPU consumer: si, en RTX 4070 Ti 12 GB (probado); el acierto de cache de expertos es del 97-99,7% en 12 GB.
- Opciones de despliegue: Basalt-RTX40 (v0.3.6 o `main` tras PR #9) y Basalt-Ada (v0.7.2-ada.6), con CUDA Toolkit 13 y Python 3.12+ para el servidor.
- Latencia y throughput: 131 tok/s en decodificacion corta (Basalt-RTX40 v0.3.6), hasta 157 tok/s con `main` tras PR #9; 106-131 tok/s a 233K de contexto con `--kv-resident 20480`.
- Flags de despliegue recomendados: `--max-context 262144 --vision dynamic --vram-reserve-mib 1536 --ple-io ram --kv-resident 20480 --kv int8`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt (este) | 35B / 3B | 262.144 | Apache 2.0 | Basalt-RTX40, Basalt-Ada |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | Apache 2.0 | Hugging Face |
| bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF | 35B / 3B | no disponible | Apache 2.0 | Motores GGUF MoE |

El paquete Basalt se diferencia del GGUF de referencia en que es un archivo unico autocontenido (vision y tabla n-gram incluidas) y en que rinde 131 tok/s frente a 123,4 tok/s del motor GGUF ajustado en decodificacion corta, segun la model card. Frente al modelo base Qwen4-35B-A3B, anade abliteration, cabeza tailandesa y cuantizacion IQ3_XXS. No se dispone de datos de benchmarks frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: responde a solicitudes que el original rechaza; el autor advierte que el usuario es responsable de su uso y debe anadir salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; el modelo es una cuantizacion IQ3_XXS, lo que puede degradar la precision frente al modelo en BF16.
- Idiomas limitados a tailandes e ingles; sin garantias para otros idiomas.
- Contexto maximo configurado de 262.144 tokens, pero el rendimiento cae a ~73-75 tok/s a 233K sin `--kv-resident 20480` (a ~90% de acierto de cache de expertos).
- Solo probado en RTX 4070 Ti 12 GB con Windows 11; no probado en Basalt upstream ni en Blackwell.
- Requiere ~25 GB de RAM del sistema ademas de la GPU, lo que limita el despliegue en equipos con menos memoria.
- La model card indica que `k8v4` no deberia funcionar con `kv-resident` segun la documentacion de Basalt-Ada, aunque en ada.6 carga y ejecuta (issue #38).
- El paquete no entrena pesos nuevos; los 20 tensores modificados respecto al GGUF de referencia deben considerarse al auditar el modelo.
- Licencia Apache 2.0 permite uso comercial, pero la abliteration puede implicar riesgos de contenido no filtrado en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- GGUF de referencia: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Basalt (upstream): https://github.com/jesdga95/basalt
- Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Basalt-RTX40 PR #9: https://github.com/FahadAlAlawi/basalt-RTX40/pull/9
- Basalt-RTX40 discussion #8: https://github.com/FahadAlAlawi/basalt-RTX40/discussions/8
- Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- Basalt-Ada issue #38: https://github.com/KurrynDev13/Basalt-Ada/issues/38
