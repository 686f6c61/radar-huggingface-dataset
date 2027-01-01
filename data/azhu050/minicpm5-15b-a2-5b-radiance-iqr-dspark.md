# azhu050/MiniCPM5-15B-A2.5B-Radiance-IQR-DSpark

## Resumen

MiniCPM5-15B-A2.5B-Radiance-IQR-DSpark es una cuantizacion de la familia MiniCPM5 de OpenBMB, publicada por el usuario azhu050. Concretamente, ofrece el modelo base `openbmb/MiniCPM5-15B-A2.5B`, un modelo MoE de 15.000 millones de parametros totales y 2.500 millones activos, junto con el drafter especulativo `MiniCPM5-15B-A2.5B-DSpark` de OpenBMB, todo empaquetado en el formato `.rad` del motor Radiance.

El repositorio incluye dos niveles de cuantizacion IQR: IQ4R (9,07 GiB) e IQ6R (12,23 GiB). Ambos comparten receta en el tronco, la capa densa 0, los expertos compartidos, la cabeza de salida y el drafter; IQ6R solo cambia la cuantizacion de los expertos enrutados de 4 a 6 bits. El objetivo es ejecutar un modelo MoE de 15B con decodificacion especulativa en GPUs AMD de consumo, como la RX 7900 XT de 20 GiB, con contexto de hasta 131.072 tokens en VRAM.

Es relevante porque demuestra un flujo de cuantizacion sin datos de calibracion (ruta data-free/identity-Hessian) para arquitecturas MiniCPM5 en Radiance 2.13.0, y porque integra drafter especulativo dentro del mismo contenedor, lo que simplifica el despliegue en hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con drafter especulativo DSpark |
| Parametros totales | 15B (segun el nombre del modelo base) |
| Parametros activos | 2,5B (segun el nombre del modelo base) |
| Longitud de contexto | 131.072 tokens (verificado en IQ6R con `all_vram`) |
| Tipos de cuantizacion | IQ4R (9,07 GiB) e IQ6R (12,23 GiB); KV en `i8` en la verificacion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Radiance `.rad` (contenedor propio del motor Radiance 2.13.0) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de OpenBMB con 15B de parametros totales y 2,5B activos, al que se anade el drafter especulativo DSpark del mismo autor. La cuantizacion se realiza con Radiance 2.13.0. En ambos niveles, el tronco, la capa densa 0, los expertos compartidos, la cabeza de salida y el drafter usan la misma receta IQ4R. IQ6R modifica solo las dos reglas de los expertos enrutados a GPTQ con `codes=u6`, `tcq=16`, `tcq_code=mad`, `block=1x*`, `scale=f32` y `transform=fwht128`, y se construye con `--reuse` desde el contenedor IQ4R: 337 pesos (2,12 GiB) se reutilizan byte a byte.

La arquitectura MiniCPM5 de Radiance 2.13.0 no emite Grams de calibracion, por lo que la conversion de expertos usa la ruta data-free/identity-Hessian del conversor en lugar de hessianos registrados por el modelo. El error relativo de Frobenius medio reportado por `rad-convert` es de 2,230e-02 para los 4.320 pesos gate/up de IQ6R y 2,198e-02 para los 4.320 pesos down; en IQ4R es de 6,924e-02 y 6,897e-02 respectivamente. Son errores de reconstruccion de pesos, no metricas de KL ni de evaluacion de tareas.

## Capacidades

- Generacion de texto y razonamiento basico; la verificacion de carga respondio correctamente a 17 × 23 con 391.
- Soporte de tool calling / function calling: la prueba con `get_weather` devolvio un `finish=tool_calls` limpio con el modo thinking desactivado.
- Decodificacion especulativa integrada mediante el drafter DSpark (siete tokens especulativos en la verificacion).
- Contexto largo de hasta 131.072 tokens con KV en `i8` y una sola secuencia.
- Modo thinking: el modelo base lo contempla, aunque en la verificacion se desactivo para el tool calling.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de codigo en local con GPUs AMD: el modelo puede ejecutarse en una RX 7900 XT de 20 GiB con IQ6R y 131.072 tokens de contexto, util para autocompletado y refactorizacion sin depender de la nube.
- Atencion al cliente automatizada: la ventana de 131.072 tokens permite mantener conversaciones multi-turno largas con historial extenso y documentos de referencia en el mismo prompt.
- Agentes con herramientas: el soporte verificado de tool calling (`finish=tool_calls`) permite integrar el modelo en flujos de agentes que consultan APIs, bases de datos o servicios internos.
- Generacion aumentada por recuperacion (RAG) en entornos con requisitos de privacidad: al caber en una GPU de consumo, se puede desplegar on-premise con documentos sensibles sin salir de la infraestructura.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye recetas de conversion, SHA-256 y errores de reconstruccion, lo que facilita reproducir y comparar IQ4R frente a IQ6R.
- Despliegue con decodificacion especulativa: el drafter DSpark incluido en el contenedor permite reducir la latencia de generacion en hardware AMD, adecuado para aplicaciones interactivas.
- Procesamiento de documentos largos: la combinacion de contexto de 131.072 tokens y bajo consumo de VRAM (13,71 GiB en IQ6R con 2.048 tokens por lote) sirve para resumir o extraer informacion de contratos y expedientes extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es funcional: carga lista en 5,7 s en una RX 7900 XT de 20 GiB con IQ6R, `all_vram`, KV `i8`, una secuencia, contexto de 131.072, 2.048 tokens maximos por lote y siete tokens especulativos, con 13,71 GiB ocupados y cero avisos (`FINDINGS -- 0 warnings`).

## Requisitos de hardware

- VRAM estimada: IQ4R ocupa 9,07 GiB en contenedor (9,05 GiB de pesos) y cabe en tarjetas de 12 a 16 GB segun la carga verificada; IQ6R ocupa 12,23 GiB en contenedor y se verifico en una RX 7900 XT de 20 GiB con 13,71 GiB retenidos en tarjeta con KV `i8` y 131.072 tokens de contexto.
- GPU recomendadas: RX 7900 XT (20 GiB) como objetivo verificado; cualquier GPU AMD con al menos 16 GB para IQ4R.
- GPU de consumo: si cabe, en tarjetas de 12 a 16 GB con IQ4R y en 20 GB con IQ6R segun la verificacion.
- Opciones de despliegue: motor Radiance 2.13.0 con formato `.rad`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; solo se reporta tiempo de carga de 5,7 s y el uso de siete tokens especulativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Radiance-IQR-DSpark (este) | 15B totales / 2,5B activos | 131.072 | `.rad` (Radiance) | apache-2.0 | Hugging Face, 15 descargas |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible | pesos originales | no disponible en la informacion | Hugging Face (OpenBMB) |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (OpenBMB) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de expertos se hizo sin calibracion (ruta data-free/identity-Hessian), por lo que la calidad puede degradarse respecto al modelo original; los errores reportados son solo de reconstruccion de pesos, no de tarea.
- El formato `.rad` requiere el motor Radiance 2.13.0; no es compatible directamente con ecosistemas como llama.cpp, vLLM u Ollama segun la informacion disponible.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- El repositorio tiene muy poca traccion (15 descargas, 2 likes) y fue creado el 29 de diciembre de 2026; conviene validar su calidad antes de usarlo en produccion.
- La licencia apache-2.0 se declara en el repositorio, pero no se detallan restricciones adicionales del modelo base ni del drafter en la informacion disponible.
- La verificacion de carga se realizo en una unica GPU AMD (RX 7900 XT); el comportamiento en otras GPU o en configuraciones multi-GPU no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/azhu050/MiniCPM5-15B-A2.5B-Radiance-IQR-DSpark
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Drafter especulativo: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Organizacion OpenBMB: https://huggingface.co/openbmb
- Autor de Radiance: https://huggingface.co/StillDeadcode
- Motor Radiance: https://radiance.stilldeadco.de/
