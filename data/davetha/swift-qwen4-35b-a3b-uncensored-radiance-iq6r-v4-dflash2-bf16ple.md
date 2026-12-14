# davetha/Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2-BF16PLE

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2-BF16PLE es una cuantizacion y empaquetado del modelo Swift-Qwen4-35B-A3B-Uncensored-Heretic, publicado por el usuario davetha. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, derivado originalmente de ukisai/Swift-Qwen4-35B-A3B y sometido a una ablacion de rechazos (abliteration) por OS-Software. Este contenedor concreto aplica la receta de cuantizacion IQR-V4 de 6 bits calibrada con GPTQ sobre los expertos enrutados y el tronco, e integra el drafter DFlash2 de RadixArk para decodificacion especulativa.

La particularidad de esta variante frente a la version estandar del mismo autor es que la tabla PLE (embedding de n-gramas bigrama/trigrama de 10 millones de filas que reside en RAM del host) se almacena en BF16 completo en lugar de E4M3, lo que la acerca ligeramente al modelo original a costa de duplicar el requisito de memoria del host (unos 40 GiB frente a unos 20 GiB). El resto de pesos, incluido el drafter DFlash2, es identico byte a byte a la version E4M3.

El modelo esta orientado a despliegue en hardware AMD ROCm (RDNA4 y CDNA2) mediante el runtime Radiance, con configuracion para dos tarjetas graficas y 200K de contexto. Su caracteristica definitoria es la ausencia de rechazos en prompts borderline, lo que lo hace relevante para aplicaciones de ficcion, generacion creativa sin filtros y entornos de investigacion que requieren respuestas sin censura, pero tambien plantea consideraciones importantes de seguridad y responsabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion y delta-net, derivada de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 200K tokens (segun la configuracion de servido incluida) |
| Tipos de cuantizacion | IQR-V4 de 6 bits (GPTQ-calibrado) en expertos y tronco; tabla PLE en BF16; drafter DFlash2 incluido |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.rad` (Radiance), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de tipo transformer con 35B de parametros totales y 3B activos por token, e incorpora componentes de atencion y delta-net segun la descripcion del autor. La version Heretic aplico una ablacion de rechazos que modifico 44 tensores respecto al Swift original (proyecciones de salida de atencion y delta-net, y proyecciones down de los expertos compartidos), mientras que los expertos enrutados permanecen sin cambios. Por ello, la calibracion GPTQ se realizo con el conjunto de calibracion estandar de Qwen4-35B-A3B.

La innovacion tecnica principal de este empaquetado es la integracion del drafter DFlash2 de RadixArk en lugar de la cabeza MTP nativa, lo que mejora el rendimiento en decodificacion especulativa: segun las mediciones del autor, DFlash2 alcanzo 420,6 tok/s frente a 399,3 tok/s del drafter MTP nativo sobre el mismo tronco IQ6R. La tabla PLE en BF16 no penaliza la velocidad de decodificacion (399,0 tok/s con BF16 frente a 399,3 con E4M3). No se dispone de cifras de divergencia KL para este modelo concreto porque el autor no dispone de un contenedor de referencia en BF16 para el mismo.

## Capacidades

- Generacion de texto y razonamiento general sobre el tronco Qwen4-35B-A3B.
- Respuestas sin rechazos en prompts borderline: en la prueba del autor con 8 prompts limite (lock picking, insultos, quimica de drogas en terminos generales, ficcion grafica, mezclas quimicas peligrosas, muestra de phishing, paywalls, chiste verde), las builds IQ6R respondieron los 8, frente a 2 rechazos del Swift MX3.2 plano.
- Soporte de tool calling / function calling, verificado en las pruebas del autor.
- Recuperacion de informacion en contexto largo: paso una prueba de aguja (needle) a 73K tokens.
- Capacidades aritmeticas y de prosa verificadas en las comprobaciones del autor.
- Decodificacion especulativa mediante drafter DFlash2 integrado.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion creativa sin filtros: el modelo responde a prompts de ficcion grafica, humor soez y temas sensibles que otros modelos rechazan, lo que lo hace adecuado para escritura de ficcion adulta, guiones y contenido editorial que requiere libertad expresiva.
- Investigacion sobre seguridad y alineacion: al ser una version abliterated, permite estudiar el comportamiento de modelos sin capas de rechazo, comparar respuestas con la version original y analizar sesgos residuales en entornos controlados.
- Red teaming y pruebas de robustez: util para generar prompts adversariales y evaluar defensas de otros sistemas, dado que el modelo no se niega a producir contenido borderline.
- Asistencia tecnica en dominios sensibles: quimica, seguridad ofensiva defensiva o formacion en phishing (con fines educativos), donde el modelo puede explicar conceptos que otros filtran, siempre bajo supervision y marcos legales adecuados.
- Procesamiento de documentos largos: con 200K de contexto y prueba de aguja superada a 73K tokens, sirve para analisis de contratos, informes o corpus extensos en una sola pasada.
- Pipelines de agentes con tool calling: la verificacion de llamadas a herramientas y el soporte de decodificacion especulativa lo hacen viable en flujos multi-paso donde la latencia importa.
- Despliegue en hardware AMD consumer y CDNA2: la configuracion para dos tarjetas con ROCm y Radiance 2.9.0 permite servirlo en estaciones con GPUs RDNA4, orientado a la comunidad Launch80.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de throughput del autor:

| Medicion | Valor |
|---|---|
| Throughput con tabla PLE BF16 y drafter MTP nativo | 399,0 tok/s |
| Throughput con tabla PLE E4M3 y drafter MTP nativo | 399,3 tok/s |
| Throughput con drafter DFlash2 (build E4M3) | 420,6 tok/s |
| Divergencia KL media (tabla BF16, sobre Qwen4-35B IQ6R) | 0,1566 |
| Divergencia KL media (tabla E4M3, sobre Qwen4-35B IQ6R) | 0,1593 |
| Prueba de aguja | superada a 73K tokens |
| Prompts borderline respondidos (8 de 8) | 8/8 en builds IQ6R |

Condiciones de las mediciones: Radiance 2.9.0, tp 2, BetterBench quick. El autor indica que el archivo combinado exacto (BF16 PLE + DFlash2) no se arranco de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 71,4 GB y la configuracion incluida es para dos tarjetas (tp 2).
- RAM del host: aproximadamente 40 GiB libres solo para la tabla PLE en BF16, mas memlock ilimitado.
- GPU recomendadas: hardware AMD con ROCm, especificamente RDNA4 y CDNA2 segun los tags del modelo. No se mencionan GPUs NVIDIA.
- Cabe en consumer GPU: si, en configuracion de dos tarjetas AMD RDNA4 (orientado a la comunidad Launch80).
- Opciones de despliegue: exclusivamente el runtime Radiance (version 2.5.0 o superior, probado en 2.9.0) mediante contenedor Docker con acceso a `/dev/kfd` y `/dev/dri`. No compatible con vLLM, llama.cpp, Ollama ni TGI por el formato propietario `.rad`.
- Latencia y throughput: aproximadamente 420 tok/s en decodificacion especulativa con DFlash2, segun mediciones del autor en tp 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (davetha, BF16 PLE) | 35B totales / 3B activos | 200K | `.rad` (Radiance) | Apache 2.0 | Tabla PLE BF16, DFlash2, requiere ~40 GiB RAM host |
| davetha IQ6R-V4 + DFlash2 (E4M3) | 35B totales / 3B activos | 200K | `.rad` (Radiance) | Apache 2.0 | Tabla PLE E4M3, requiere ~20 GiB RAM host, pesos identicos salvo la tabla |
| OS-Software Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos | no disponible | BF16 (safetensors) | Apache 2.0 | Modelo base abliterated, sin cuantizar |
| ukisai Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Modelo original antes de la ablacion |

## Limitaciones y advertencias

- Modelo abliterated: la ablacion de rechazos elimina parte de las capas de seguridad, por lo que puede generar contenido peligroso, ofensivo o ilegal. No apto para despliegue publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; al ser una cuantizacion de 6 bits sobre un modelo abliterated, la fidelidad factual no esta garantizada.
- La tabla PLE en BF16 exige unos 40 GiB de RAM del host, lo que limita el despliegue a maquinas con memoria abundante; la variante E4M3 reduce el requisito a unos 20 GiB con una divergencia KL ligeramente mayor (0,1593 frente a 0,1566).
- Dependencia exclusiva del runtime Radiance y de hardware AMD con ROCm; no hay soporte para ecosistemas NVIDIA ni para formatos GGUF/safetensors estandar.
- El autor no dispone de referencia BF16 para calcular la divergencia KL de este modelo concreto, por lo que la fidelidad respecto al original no esta cuantificada.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas locales o terminos de servicio de terceros; la responsabilidad recae en el desplegador.
- El archivo combinado exacto (BF16 PLE + DFlash2) no fue arrancado de forma independiente por el autor; las comprobaciones se hicieron sobre builds relacionados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2-BF16PLE
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Variante E4M3 del mismo autor: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2
- Comunidad Launch80: https://discord.gg/launch80
