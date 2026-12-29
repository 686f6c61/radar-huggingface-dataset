# loom-fun/Hy4.1-flash-SPARK-4Bit-loom

## Resumen

Hy4.1-flash-SPARK-4Bit-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario loom-fun para el checkpoint GGUF `Hy4.1-flash-SPARK-4Bit.gguf` del modelo Hy4.1-flash, alojado originalmente en `AngelSlim/Hy4.1-flash-GGUF`. No es un modelo nuevo, sino una reempaquetado optimizado para el motor `loom-serve` sobre GPUs integradas AMD Ryzen AI Max+ 395 «Strix Halo». El objetivo es ofrecer una alternativa a llama.cpp ROCm en ese hardware, con decodificacion especulativa basada en MTP (multi-token prediction) y kernels de atencion optimizados.

El modelo base adopta un diseno hibrido con una tabla Engram de 67 GB que permanece en disco y se consulta durante la inferencia, por lo que requiere almacenamiento rapido y un presupuesto de memoria GPU de 100 GiB en una maquina de 128 GB. La cuantizacion es de 4 bits y el GGUF completo ocupa 163 GB. El repositorio ha recibido 210 descargas y 1 like desde su creacion el 26 de diciembre de 2026.

Su relevancia radica en el despliegue local de un modelo de aproximadamente 120.000 millones de parametros (segun los metadatos del Hub) en hardware de consumo profesional, con mejoras medidas de hasta +333 % en prefill y +99 % en decode a 32k de contexto frente a llama.cpp ROCm b1416 sobre el mismo equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y tabla Engram; decodificacion especulativa MTP (multi-token prediction) |
| Parametros totales | 120.832 (metadatos del Hub; respuesta del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el servidor de referencia configura 36.864 tokens en llama.cpp) |
| Tipos de cuantizacion | 4 bits (GGUF); shard de escalas `unit-scales.gguf` |
| Idiomas soportados | no disponibles |
| Licencia | tencent-hy-license (categoria `other`) |
| Formato de pesos | GGUF empaquetado en paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash emplea una arquitectura hibrida que combina atencion clasica con una tabla Engram de gran tamano (67 GB) almacenada en disco y consultada por filas durante la ejecucion. El checkpoint cuantizado a 4 bits pesa 163 GB, lo que indica una arquitectura de escala muy superior a los 120.000 millones de parametros declarados en metadatos o bien contiene el dispositivo Engram como componente adicional fuera del conteo de pesos del transformer. El paquete Loom anade decodificacion especulativa con profundidad MTP 3 y un mecanismo de compuerta («drafting gate») que decide dinamicamente si redactar tokens candidatos segun su tasa de aceptacion.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de idiomas ni el uso de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable del paquete Loom son los valores de tiling de kernels de atencion (`WIN8_QLDS=1`, `POOL8_QLDS=1`) y los umbrales de confianza de draft (`HY_CONF=0.55,0.5`), que en la rebuild del 27 de diciembre de 2026 redujeron el tiempo de prefill en dispositivo un 2,25 % y los dos kernels de atencion modificados en un 11,6 % y un 16,1 %, manteniendo respuestas identicas byte a byte frente a la build previa.

## Capacidades

- Generacion de texto autoregresiva y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional: la plantilla de chat admite `enable_thinking: true/false` (etiquetas think).
- Decodificacion especulativa con MTP de profundidad 3; tasa de aceptacion medida del 62 % en un flujo y del 33 % en cuatro flujos concurrentes.
- Atencion eficiente en contexto largo, con rendimiento medido hasta 32k tokens de contexto sin degradacion apreciable de prefill.
- Concurrencia multi-flujo: hasta 4 peticiones en paralelo con agregacion de decode a 48,6 tok/s en el banco de pruebas.
- Servicio HTTP local con interfaz compatible con OpenAI.
- Capacidades de tool calling, agentes, vision, audio o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local sobre Strix Halo: uso del endpoint `/v1/chat/completions` con `loom-serve` para atender peticiones de un asistente de codigo o de redaccion en un equipo de sobremesa con GPU integrada, aprovechando los 100 GiB de memoria compartida.
- Procesado de documentos largos (hasta 32k tokens): el prefill sostenido de ~1.000 tok/s permite introducir actas, contratos o transcripciones extensas y obtener resumenes en tiempos razonables sin depender de la nube.
- Desarrollo asistido por IA en estaciones locales: integracion de un servidor compatible con OpenAI que el IDE consume como backend, con un throughput de decode de ~25 tok/s suficiente para autocompletado y chat.
- Analisis offline de logs y codigo en entornos aislados: el modelo no requiere conexion externa, lo que encaja en entornos regulados o con datos sensibles que no pueden salir del equipo.
- Experimentacion en investigacion sobre decodificacion especulativa: el paquete publica tasas de aceptacion y compuerta de drafting, sirviendo como banco de pruebas reproducible para estudiar MTP en hardware AMD.
- Servicio multi-cliente de baja concurrencia (4 flujos): uso en equipos compartidos de un pequeno equipo de investigacion, con decode agregado de 48,6 tok/s en el escenario medido.
- Evaluacion comparativa de motores de inferencia: la propia tarjeta documenta la metodologia A/B frente a llama.cpp ROCm, por lo que puede reproducirse como benchmark interno de Strix Halo.

## Benchmarks y rendimiento

Medidos el 26 de diciembre de 2026 en runners AMD DevLab Dispatch Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S, limite de 85 W). Los valores marcados con † corresponden a la build previa y aun no han sido remedidos para la build del 27 de diciembre:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 27,6 † | +66 % |
| Decode tok/s, contexto 2k | 27,1 † | +69 % |
| Decode tok/s, contexto 32k | 24,5 † | +99 % |
| Prefill tok/s, documento 1k | 783,8 † | +242 % |
| Prefill tok/s, documento 2k | 911,2 † | +286 % |
| Prefill tok/s, documento 8k | 997,4 † | +333 % |
| Prefill tok/s, documento 16k | 1.003,0 † | +330 % |
| Prefill tok/s, documento 32k | 1.001,2 † | +331 % |
| 4 flujos, decode agregado tok/s | 48,6 † | +21 % |
| Tokens borrador aceptados (especulativo) | 62 % † | n/a |

La comparacion se realizo contra llama.cpp ROCm `llamacpp-rocm/b1416` con los mismos GGUF y prompts, configurando `-ngl 99 -cram 0 -fa on --no-warmup -lzm on --shard unit-scales.gguf -c 36864 -np 1`. En las filas de un flujo Loom usa drafting MTP 3 y llama.cpp ROCm no usa drafting (b1416 no soporta MTP con este modelo). En el escenario de 4 flujos llama.cpp ROCm midio sin drafting porque no lo soporta con 4 slots. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria GPU: presupuesto de 100 GiB en una maquina Strix Halo de 128 GB; el servidor se lanza con `--memory_bytes=107000000000` y `--memory_prewarm_bytes=7gib`.
- Configuracion de sistema: hay que ampliar el limite de memoria GTT de la GPU (`sudo amd-ttm --set 100`, paquete `amd-debug-tools`, y reiniciar).
- Disco: 163 GB para el GGUF en SSD rapido; la tabla Engram de 67 GB permanece en disco y se consulta en tiempo de ejecucion, por lo que un disco lento degrada la generacion de texto nuevo.
- GPU: exclusivamente AMD Ryzen AI Max+ 395 «Strix Halo» con graficos Radeon 8060S segun la documentacion; no hay soporte documentado en NVIDIA ni en GPUs de consumo con menos de 100 GiB de memoria.
- Despliegue: motor `loom-serve` (hrx-loom 0.3.0) con flags `--device=amdgpu://?completion_spin_ns=4294967295`, `--memory_bytes`, `--memory_prewarm_bytes` y `--workers=8`. La comparativa usa llama.cpp ROCm b1416.
- Throughput de referencia: 27,6 tok/s de decode en prompt corto, ~1.000 tok/s de prefill a partir de 8k, 48,6 tok/s de decode agregado con 4 flujos. No hay datos de latencia p95 proporcionados.

## Comparativa con modelos similares

La ficha solo dispone de la comparacion frente a llama.cpp ROCm b1416 ejecutando el mismo GGUF, que no es un modelo diferente sino otro motor de inferencia:

| Aspecto | Loom (paquete actual) | llama.cpp ROCm b1416 |
|---|---|---|
| Modelo evaluado | Hy4.1-flash-SPARK-4Bit.gguf | Hy4.1-flash-SPARK-4Bit.gguf |
| Hardware | Strix Halo, 85 W | Strix Halo, 85 W |
| Decode 32k | 24,5 tok/s † | ~12,3 tok/s implicito (+99 % Loom) |
| Prefill 32k | 1.001,2 tok/s † | ~232 tok/s implicito (+331 % Loom) |
| Drafting MTP | Si (profundidad 3) | No soportado en b1416 con este modelo |
| 4 flujos | Si, con compuerta de drafting | Sin drafting con 4 slots |
| Licencia del paquete | tencent-hy-license | licencia del modelo base |

No se dispone de comparativas con otros modelos de tamano o tarea similares (alternativas locales cuantizadas a 4 bits y arquitectura hibrida) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `tencent-hy-license` (categoria `other`): es necesario revisar el archivo `LICENSE` antes de cualquier uso comercial o redistribucion; no se detallan condiciones en la informacion disponible.
- El paquete esta optimizado y documentado unicamente para Strix Halo; en otras GPUs o en entornos con menos de 100 GiB de memoria GPU no hay garantias de funcionamiento.
- Requiere un ajuste de sistema (`amd-ttm`) y reinicio, ademas de 163 GB de disco SSD rapido; la tabla Engram en disco introduce dependencia del rendimiento de almacenamiento.
- Las cifras de rendimiento marcadas con † corresponden a la build anterior y aun no se han remedido tras el cambio de kernels de atencion; los margenes frente a llama.cpp no son exactamente comparables en todas las filas porque los ajustes de drafting difieren entre motores.
- Los benchmarks se obtuvieron en runners DevLab compartidos cuyos equipos varian entre sesiones, con ruido estimado de ±3 %.
- El idioma de soporte no esta documentado; no se puede garantizar calidad multilingue.
- No hay datos de sesgos, tasa de alucinacion ni evaluaciones de seguridad publicadas.
- El repositorio tiene un tamano de 0,0 GB declarado y solo 1 like, lo que sugiere un proyecto de autor unico y poca validacion independiente.
- El modo de razonamiento opcional (etiquetas think) puede alterar el formato de respuesta si el cliente no lo desactiva explicitamente en `chat_template_kwargs`.
- La marca comercial «Loom» no debe confundirse con la plataforma de grabacion de video del mismo nombre, que aparece en los resultados de busqueda.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/Hy4.1-flash-SPARK-4Bit-loom
- Modelo base GGUF: https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- Motor Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Evidencia de la build (REPORT.md): https://huggingface.co/loom-fun/Hy4.1-flash-SPARK-4Bit-loom/blob/main/REPORT.md
- Run DevLab de rendimiento: https://github.com/pwilkin/llama.cpp/actions/runs/51874516322
- Run DevLab de verificacion funcional: https://github.com/pwilkin/llama.cpp/actions/runs/52097899941
