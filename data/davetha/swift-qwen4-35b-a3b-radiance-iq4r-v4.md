# davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4

## Resumen

Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4 es un contenedor cuantizado en formato Radiance del modelo MoE ukisai/Swift-Qwen4-35B-A3B, con 35B parámetros totales y A3B (aproximadamente 3B activos por token). Lo publica el usuario davetha el 25 de diciembre de 2026 bajo licencia Apache 2.0 y reempaqueta el modelo base con expertos cuantizados a 4 bits mediante IQR-V4 calibrado con GPTQ.

La particularidad de este build es que sustituye el drafter DFlash2 por la cabeza MTP (Multi-Token Prediction) nativa de Qwen, pensada para GPUs donde DFlash2 aún presenta problemas (hay usuarios que reportan un fallo de DFlash2 en RDNA3 con Radiance 2.9.0). Viene acompañado de una configuración de servicio de una sola tarjeta con 200K de contexto y KV en int8, y se ha validado en Radiance 2.9.0 con 2x R9700 en tensor parallel 2.

Su relevancia práctica es doble: reduce el peso del modelo MoE a un contenedor de 43,1 GB con decodificación especulativa por MTP, y ofrece una alternativa operativa para desplegarlo en GPUs AMD consumer (RDNA4) que no pueden usar el camino DFlash2 todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), con cabeza MTP para decodificacion especulativa; contenedor Radiance |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | 200K en la configuracion de servicio incluida (KV en int8) |
| Tipos de cuantizacion | Expertos en IQR-V4 4 bits (IQR-V4, calibrado con GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`); recetas `.recipe` y YAML de servicio |

Datos del repositorio: tamano 43,1 GB, 18 descargas, 1 like, creado el 2026-12-25, actualizado el 2026-12-25.

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales con aproximadamente 3B activos por token. Sobre ese tronco, el build cuantiza los expertos a IQR-V4 de 4 bits calibrado con GPTQ y los empaqueta en un contenedor Radiance generado con `rad-convert` de Radiance 2.13.0. La cabecera MTP nativa de Qwen actua como drafter de decodificacion especulativa, en lugar de DFlash2, con el objetivo de mejorar la latencia en GPUs donde DFlash2 no funciona correctamente, sin cambiar el tronco ni los expertos respecto al build IQ4R-V4 + DFlash2 del mismo autor.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO) en la informacion proporcionada. Como evaluacion de calidad del proceso de cuantizacion, el autor reporta divergencia KL frente a un contenedor bf16 sobre 48 documentos reservados y 106.780 posiciones puntuadas (codigo, Q&A de codigo, tool calling, prosa tecnica y documentos de aproximadamente 24K tokens).

## Capacidades

- Generacion de texto y codigo: la model card indica que el modelo responde correctamente a pruebas aritmeticas y produce codigo funcional.
- Razonamiento aritmetico: verificado en las comprobaciones del autor (prueba de humo, no benchmark).
- Tool calling: aparece como dominio en el conjunto de evaluacion de cuantizacion, lo que indica que el modelo base se evalua en este escenario.
- Decodificacion especulativa mediante MTP: reduce la latencia en inferencia en streaming, con un rendimiento medido de 488,3 tok/s en un prompt de codigo corto (un solo stream, MTP, tensor parallel 2).
- Contexto largo: la configuracion incluida admite 200K tokens con KV en int8.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de asistencia de codigo o CI/CD con un contenedor de 43,1 GB y contexto de 200K para revisar ficheros completos y repositorios medianos; la cuantizacion IQR-V4 mantiene un 93,6% de coincidencia top-1 respecto al bf16.
- Asistentes con tool calling: participa en el dominio de tool calling evaluado por el autor; su perfil MoE de 3B activos reduce el coste por token en flujos multi-paso con llamadas a funciones.
- Atencion al cliente automatizada: la ventana de 200K con KV int8 permite conversaciones multi-turno con historial extenso y documentos de referencia sin reentrenamiento.
- Razonamiento de codigo y Q&A tecnica en documentos largos: la muestra de evaluacion incluye documentos de unos 24K tokens en codigo y prosa tecnica, escenario adecuado para analisis de issues, revision de contratos o documentacion extensa.
- Servicio local en GPUs AMD consumer (RDNA4): es el caso al que apunta el build, porque usa la cabeza MTP en lugar de DFlash2 y se ha probado en 2x R9700 con tensor parallel 2; la configuracion tp1 permite un solo equipo.
- Prototipado economico frente a una GPU datacenter: como contenedor cuantizado que corre sobre Radiance, sirve para validar prompts y flujos agenticos antes de pasar a una version bf16.
- Tareas aritmeticas y de razonamiento corto: el autor confirma respuestas aritmeticas correctas en la prueba de humo, util para tareas de calculo o extraccion estructurada de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica una evaluacion de calidad de cuantizacion y una prueba de humo de velocidad:

| Build | Mean KL | p99 | Top-1 match |
|---|---:|---:|---:|
| Este build (vs Swift bf16) | 0,0306 | 0,298 | 93,6% |
| Swift IQ4R-V4 + DFlash2 (referencia) | 0,0306 | 0,308 | 93,6% |

Criterio: divergencia KL del evaluador integrado de Radiance (top-512 + cola) frente a un contenedor bf16, 48 documentos reservados y 106.780 posiciones puntuadas; cuanto menor, mejor. Velocidad reportada: 488,3 tok/s en un prompt de codigo corto (un stream, MTP, tensor parallel 2, Radiance 2.9.0). El propio autor lo califica de prueba de humo, no de benchmark.

## Requisitos de hardware

- Contenedor de 43,1 GB; el autor indica que en una tarjeta de 24 GB hay que reducir `max-model-len` o dejar que Radiance ubique parte de los expertos en RAM de host.
- Hardware de validacion: 2x AMD Radeon R9700 con tensor parallel 2, en Radiance 2.9.0 (la propia model card senala que 2.9.0 o superior funciona).
- Cabe en GPU consumer RDNA4 (R9700) y, con ajuste de contexto, en tarjetas de 24 GB.
- Opciones de despliegue: contenedor `stilldeadcode/radiance:2.9.0` con la configuracion tp1 incluida mediante `--config`; existe una receta estandar (`qwen4-35b-a3b-iq4r-v4.recipe`) y otra de MTP (`mtp8.recipe`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para el formato `.rad`.
- Latencia y throughput: 488,3 tok/s reportados en la prueba de humo (un stream, MTP, tp 2); no hay datos de TPOT, TTFT ni concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (IQ4R-V4 + MTP) | 35B tot. / 3B act. | 200K en la config tp1 | KL 0,0306 / top-1 93,6%; 488,3 tok/s (prueba de humo) | Apache 2.0 | Hugging Face, contenedor Radiance |
| davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 | 35B tot. / 3B act. | no disponible | KL 0,0306 / top-1 93,6% (p99 0,308) | Apache 2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B tot. / 3B act. | no disponible | referencia bf16 del calculo de KL | Apache 2.0 | Hugging Face |

Diferencia clave frente al build DFlash2: mismo tronco, mismos expertos y calidad equivalente, pero con MTP nativo de Qwen en lugar de DFlash2, lo que lo hace preferible en GPUs donde DFlash2 falla (caso reportado en RDNA3 con Radiance 2.9.0).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta analisis de sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion a 4 bits introduce una divergencia KL media de 0,0306 (p99 0,298) frente al bf16, con un 6,4% de desacuerdo top-1 que puede aflorar en tareas sensibles a los tokens exactos.
- El paquete es de un tercero (davetha) sobre un modelo base tambien de terceros (ukisai): conviene verificar la procedencia y el linaje de licencias antes de uso comercial.
- Formato propietario: el contenedor `.rad` solo es cargable con Radiance (version 2.9.0 o posterior); no se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Aviso del autor sobre DFlash2: existe un bug reportado en RDNA3 con Radiance 2.9.0 que motiva este build; si se cambia de version de Radiance, conviene revalidar.
- En tarjetas de 24 GB no cabe con la configuracion por defecto de 200K: hay que bajar `max-model-len` o aceptar offload de expertos a RAM de host, con la consiguiente caida de rendimiento.
- Validacion limitada: las comprobaciones publicadas son una prueba de humo (aritmetica y codigo) y el evaluador de KL; no hay benchmarks de referencia ni datos de concurrencia.
- Idiomas soportados y comportamiento multilingue: no disponibles; no asumir cobertura de espanol sin verificar.
- Repositorio recien creado (18 descargas, 1 like): poca validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Build hermano con DFlash2: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
