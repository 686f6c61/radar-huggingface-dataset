# Danielkgr/Muse-Glimmer-1.5-30B-IQ4R-Radiance

## Resumen

Muse-Glimmer-1.5-30B-IQ4R-Radiance es una cuantizacion comunitaria en formato RAD2 del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por el usuario Danielkgr. El paquete integra en un unico archivo el modelo objetivo en BF16 cuantizado a IQ4R, la torre de vision en BF16, el tokenizador y un modelo asistente DFlash2 para decodificacion especulativa, disenado para el motor de inferencia Radiance 2.10.0.

El modelo resuelve el problema de desplegar un modelo de 30.000 millones de parametros con capacidad de vision y contexto de 262.144 tokens en una unica GPU de 32 GiB. Para ello aplica cuantizacion GPTQ de 4 bits con codigos trellis sobre una base Hadamard de 128 dimensiones en las 364 proyecciones del transformer, con 5 bits en las proyecciones de salida de atencion. El resultado ocupa 22,44 GiB en disco y permite inferencia con KV cache en int8 y decodificacion especulativa en una tarjeta Radeon AI PRO R9700.

Su relevancia actual radica en que demuestra un flujo completo de cuantizacion agresiva combinada con decodificacion especulativa y vision integrada, con mediciones reproducibles de rendimiento en tareas de codigo de casi 95.000 tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (target + torre de vision BF16 + asistente DFlash2 para decodificacion especulativa) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuracion probada) |
| Tipos de cuantizacion | IQ4R (4 bits trellis en base Hadamard de 128, 5 bits en proyecciones de salida de atencion), head de salida int8 sin rotar, asistente DFlash2 en IQ8R con draft head de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RAD2 (archivo unico `.rad`, 22,44 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Meta Superintelligence Labs con torre de vision. Esta version cuantizada aplica GPTQ sobre las 364 proyecciones del transformer, ajustadas contra estadisticas de activacion registradas del modelo BF16 sobre 79.065 tokens de codigo, documentacion y dialogo sintetico con herramientas. Las proyecciones usan codigos trellis de 4 bits en una base Hadamard de 128 dimensiones (IQ4R), con 5 bits reservados para las proyecciones de salida de atencion. La head de salida permanece en int8 sin rotar.

El paquete incorpora un asistente DFlash2 (proyecciones IQ8R y draft head de 2 bits) que actua como modelo borrador para decodificacion especulativa, con un limite de 15 tokens propuestos por paso. La torre de vision se mantiene en BF16 y la plantilla Jinja se adapto para desactivar el modo de razonamiento en peticiones de chat simples. Los pesos del asistente y de la torre de vision son identicos byte a byte a los de la release IQ8R del mismo autor.

## Capacidades

- Generacion de texto y razonamiento en contextos muy largos (hasta 262.144 tokens).
- Procesamiento de imagen y video en modo image-text-to-text (identificacion de colores en imagen fija y orden temporal en video corto).
- Tool calling y function calling, con ejecucion de herramientas verificada sin errores en sesiones de codigo.
- Razonamiento multi-paso y uso de agentes en tareas de programacion.
- Decodificacion especulativa integrada mediante asistente DFlash2 (30,95% de propuestas aceptadas en un R9700).
- Modo de razonamiento configurable (`reasoning-effort-map` con niveles como `xhigh`).
- Capacidad de recuperacion conjunta en prompts de 254.305 tokens (recupero tres hechos clave a profundidades del 10%, 50% y 90%).
- Nota: esta version carece del nuevo camino de pooling espacial de video de Muse 1.5.

## Casos de uso

- Sesiones de programacion agente de contexto largo: el modelo gestiona sesiones de codigo de mas de 90.000 tokens con tool calling, como demuestra la medicion de 94.901 tokens resuelta en 62,05 s en una R9700, lo que lo hace adecuado para asistentes de IDE con historial extenso.
- Analisis de repositorios completos: con 262.144 tokens de ventana y recuperacion verificada a 254.305 tokens, puede responder preguntas sobre bases de codigo grandes sin trocear el contexto.
- Atencion al cliente multimodal: admite entrada de imagen y texto, por lo que puede gestionar conversaciones multi-turno con capturas o fotos adjuntas (mediana de 0,92 s por prompt de retorno en cuatro turnos).
- Revision de documentacion tecnica y sintesis: el ajuste GPTQ se realizo sobre tokens de codigo y documentacion, lo que favorece tareas de resumen y extraccion sobre manuales y especificaciones.
- Despliegue en hardware de gama profesional de un solo slot: cabe en una GPU de 32 GiB con KV cache int8, util para entornos con presupuesto de VRAM limitado que necesitan un modelo de 30B con vision.
- Prototipado de agentes con decodificacion especulativa: el asistente DFlash2 integrado permite medir y ajustar el numero de tokens propuestos (15 en la configuracion probada) para equilibrar latencia y tasa de aceptacion.
- Verificacion de orden temporal en video corto: util en pipelines de inspeccion o clasificacion de secuencias visuales simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones publicadas son de sistema en una Radeon AI PRO R9700 con Radiance 2.10.0:

| Medicion | IQ4R una tarjeta | IQ4R dos tarjetas | IQ8R dos tarjetas |
|---|---:|---:|---:|
| Sesion de codigo (94.901 tokens) | Resuelta en 62,05 s | Resuelta en 78,94 s | Resuelta en 104,28 s |
| Primer prompt | 43,50 s | 66,08 s | 65,63 s |
| Mediana de prompt de retorno (4 turnos) | 0,923 s | 1,142 s | 1,271 s |
| Generacion agrupada | 56,04 tokens/s | 77,62 tokens/s | 48,74 tokens/s |
| Mediana de generacion por peticion | 57,72 tokens/s | no disponible | no disponible |
| Propuestas de borrador aceptadas | 30,95% | 41,40% | no disponible |
| VRAM pico en tarjeta | 31,49 GiB | 20,57 / 20,52 GiB | no disponible |

Configuracion: TP1 (o TP2 exact con `p2p: auto`), KV cache i8, contexto de 262.144 tokens, ocho slots, lotes de 2.048 tokens, limite de 15 tokens especulativos, temperatura 1, top-p 0,95, top-k 64, esfuerzo medio. Con una tarjeta se colocaron 19,93 GiB de pesos en GPU, 2,50 GiB de embedding en memoria host y 9,82 GiB para KV cache (5,7 sesiones a contexto completo). Las sesiones usaron distinto numero de peticiones, por lo que los tiempos no son directamente comparables.

## Requisitos de hardware

- VRAM estimada: 22,44 GiB de pesos en disco; en una tarjeta de 32 GiB el servidor coloco 19,93 GiB en GPU y 2,50 GiB de embedding en host, dejando 9,82 GiB para KV cache.
- GPU recomendadas: Radeon AI PRO R9700 (32 GiB, probada); dos R9700 con TP2 exact; la release IQ8R requiere dos tarjetas de 32 GiB.
- Tarjetas consumer: no se probaron tarjetas mas pequenas; el autor indica que pueden requerir contexto reducido.
- Opciones de despliegue: servidor Radiance 2.10.0 con archivo `.rad` montado en solo lectura; configuracion YAML con `tp: 1`, `max-model-len: 262144`, `kv-cache-dtype: i8`, `num-speculative-tokens: 15`, `prefix-cache-mib: 4096`, `mm-max-patches: 16384`.
- Latencia y throughput: 56,04 tokens/s agrupados en una R9700; 77,62 tokens/s con dos tarjetas; primer prompt de 43,50 s para 94.901 tokens; mediana de retorno de 0,923 s.
- Headroom: 256 MiB de GPU reservados por el servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-IQ4R-Radiance | 30B | 262.144 | IQ4R (RAD2) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-IQ8R-Radiance | 30B | 262.144 | IQ8R (RAD2) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-IQ4R-Radiance | 30B | no disponible | IQ4R (RAD2) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (BF16 base) | 30B | no disponible | BF16 | Apache 2.0 | Hugging Face |

La variante IQ8R se acerca mas al BF16 original pero exige dos tarjetas de 32 GiB y rinde 48,74 tokens/s frente a 56,04 tokens/s de IQ4R en una tarjeta. La variante Uncensored IQ4R es una release separada sin mediciones publicadas en la informacion disponible. No se dispone de comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- Los checks de seguridad publicados tienen cobertura estrecha: dos escenarios repetidos con resultados 10/10 y 5/5.
- Las mediciones son ejecuciones unicas y las sesiones comparadas usaron distinto numero de peticiones, por lo que los tiempos no son estrictamente comparables.
- Esta version carece del camino de pooling espacial de video de Muse 1.5, lo que limita el analisis de video a casos simples.
- El modelo base es de Meta Superintelligence Labs; se incluyen la licencia y la politica de uso originales, que deben revisarse antes de uso comercial.
- La cuantizacion IQ4R introduce perdida de precision respecto al BF16; el ajuste GPTQ se realizo sobre un conjunto de 79.065 tokens de codigo, documentacion y dialogo con herramientas, por lo que el rendimiento en otros dominios puede degradarse.
- El despliegue esta atado al motor Radiance 2.10.0 y al formato RAD2; no se mencionan conversiones a GGUF u otros formatos.
- La ventana de 262.144 tokens exige KV cache int8 y limita el numero de sesiones concurrentes (5,7 sesiones a contexto completo en una tarjeta de 32 GiB).
- No se han publicado datos de sesgos, idiomas soportados ni evaluaciones de alucinacion.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ4R-Radiance
- Archivo de pesos: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ4R-Radiance/resolve/main/Muse-Glimmer-1.5-30B-IQ4R.rad
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c
- Release IQ8R: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ8R-Radiance
- Variante Uncensored IQ4R: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-Uncensored-IQ4R-Radiance
