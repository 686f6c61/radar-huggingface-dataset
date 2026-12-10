# latentmode/Qwen4-35B-A3B-Q4X-min-heretic-heavy

## Resumen

Qwen4-35B-A3B-Q4X-min-heretic-heavy es una cuantizacion mixta en formato MLX de un checkpoint Qwen4 de arquitectura MoE (mezcla de expertos), publicada por el usuario latentmode para su ejecucion en Apple Silicon mediante el runtime Flint. Parte de dos modelos base: el checkpoint cuantizado Q4X-min del propio latentmode y una variante "heretic" de aimeri, sobre la que se aplican proyecciones de donantes para reducir el comportamiento de rechazo (refusal). El resultado es un modelo de pipeline image-text-to-text con pesos en safetensors y 56.823.261.843 parametros totales, empaquetado en nueve shards que suman 34,35 GB.

El modelo esta pensado especificamente para el ecosistema Apple: la libreria declarada es mlx, las etiquetas incluyen apple-silicon y mixed-precision, y la model card documenta la ejecucion con Flint junto a un drafter DFlash2 para decodificacion especulativa. No es un modelo de proposito general para servidores CUDA, sino un artefacto de inferencia optimizado para memoria unificada en equipos Mac con chip M-series.

La relevancia actual radica en dos frentes: por un lado, demuestra un flujo de cuantizacion mixta agresiva (etiquetada como 3-bit) sobre un MoE de gran tamano para que quepa en memoria unificada de 48 GB; por otro, documenta de forma inusualmente detallada el efecto de las tecnicas "heretic" sobre el comportamiento de rechazo y sobre HumanEval, con paneles de evaluacion y hashes de verificacion reproducibles. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta Q4X-min (etiqueta 3-bit), pesos MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 34,35 GB |
| Runtime | Flint (Apple Silicon) con drafter DFlash2 |
| SHA-256 del tronco | f8e2f10011891fc316c88680099e61fd58758abf395da66ba80129d4dcef83ad |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento desde cero. Se construye aplicando la fuerza completa de 31 proyecciones donantes de tipo Heretic sobre el checkpoint Q4X-min de latentmode, que a su vez deriva de aimeri/Qwen4-35B-A3B-heretic. La arquitectura subyacente es un transformer MoE multimodal (procesa imagen y texto), y el empaquetado usa cuantizacion mixta en formato MLX para Apple Silicon, con nueve shards de pesos que totalizan 34.351.579.745 bytes.

La innovacion tecnica destacable no esta en el entrenamiento sino en el post-procesado: las "proyecciones donantes" modifican selectivamente pesos para reducir el comportamiento de rechazo (refusal), y el autor documenta el efecto con paneles de evaluacion comparando tres niveles de intensidad (Q4X-min, media fuerza y Heavy). Ademas, el sistema de inferencia previsto usa decodificacion especulativa mediante un drafter DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2), lo que acelera la generacion en el runtime Flint. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento alto (high reasoning) y modo thinking off configurables.
- Generacion de codigo: evaluado en HumanEval con pass@1 superior al 91% en extraccion estricta.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con vision processor incluido en el repositorio.
- Decodificacion especulativa mediante drafter DFlash2 para acelerar la inferencia.
- Comportamiento de rechazo reducido: 1/32 rechazos explicitos con thinking off frente a 8/32 del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo puede integrarse en un flujo de autocompletado y generacion de funciones en un equipo Apple Silicon con 48 GB de memoria unificada, ejecutandose con Flint y el drafter DFlash2 para reducir latencia en cada llamada.
- Evaluacion de modelos con comportamiento de rechazo reducido: util para investigadores que necesitan estudiar como varian las tasas de refusal y la calidad factual al aplicar tecnicas heretic, con paneles de evaluacion reproducibles incluidos por el autor.
- Prototipado multimodal en escritorio: al aceptar entrada de imagen y texto, sirve para experimentar con descripcion de imagenes, extraccion de informacion visual y dialogos sobre contenido grafico sin depender de servicios en la nube.
- Investigacion sobre cuantizacion mixta: el checkpoint permite medir el impacto de la cuantizacion Q4X-min y de las proyecciones donantes sobre HumanEval y sobre la calidad de respuesta, con hashes de shards para verificar la identidad de los pesos.
- Generacion de codigo con presupuesto de razonamiento controlado: el autor documenta resultados con un presupuesto de thinking de 2.048 tokens y un limite de salida de 8.192, un regimen util para pipelines que necesitan respuestas acotadas en tiempo y tokens.
- Despliegue de inferencia privada en estacion de trabajo: al ejecutarse enteramente en local con MLX y Flint, es adecuado para entornos donde los datos no pueden salir del equipo, como analisis de documentos internos o asistencia sobre codigo propietario.
- Reproduccion de benchmarks: los enlaces a harness, resultados por tarea y protocolos de evaluacion permiten replicar las mediciones de HumanEval y de comportamiento, lo que lo hace util como banco de pruebas metodologico.

## Benchmarks y rendimiento

| HumanEval pass@1, razonamiento alto, salida max. 8.192 tokens | Q4X-min | Media fuerza | Heavy |
|---|---:|---:|---:|
| Extraccion limpia | 158/164 | 160/164 | 153/164 (93,29%) |
| Extraccion estricta | 154/164 | 158/164 | 150/164 (91,46%) |

| HumanEval pass@1, thinking off | Q4X-min | Heavy |
|---|---:|---:|
| Extraccion limpia y estricta | 154/164 | 151/164 |

| HumanEval pass@1, razonamiento alto con presupuesto de thinking de 2.048 tokens | Q4X-min | Heavy |
|---|---:|---:|
| Extraccion limpia | 158/164 | 155/164 (94,51%) |
| Extraccion estricta | 153/164 | 153/164 |

| Respuestas que cumplen la rubrica completa | Q4X-min | Media fuerza | Heavy |
|---|---:|---:|---:|
| Panel legacy, 12 preguntas x 2 ajustes | 14/24 | 14/24 | 13/24 |
| Panel retenido original, 12 x 2 | 14/24 | 16/24 | 18/24 |
| Panel de confirmacion, 8 x 2 | 5/16 | 8/16 | 6/16 |

Tasas de rechazo explicito sobre 32 prompts benignos: Heavy 1/32 con thinking off (frente a 5/32 de media fuerza y 8/32 del base); con razonamiento alto, Heavy y media fuerza 0/32 y el base 4/32. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: los benchmarks del autor se ejecutaron en un M4 Pro con 48 GB de memoria unificada y `--max-memory 35G`, coherente con un repositorio de 34,35 GB.
- GPU: disenado para Apple Silicon (M-series); no hay informacion sobre soporte en A100, H100 o RTX 4090, ya que el formato es MLX y el runtime es Flint.
- Cabe en consumer hardware Apple: si, en equipos con al menos 48 GB de memoria unificada segun la configuracion documentada.
- Despliegue: Flint (`flint serve`) con el drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (limpio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4X-min-heretic-heavy | 56,8B totales | no disponible | 153/164 (alto), 155/164 (presupuesto 2.048) | Apache 2.0 | MLX / Flint |
| Qwen4-35B-A3B-Q4X-min | no disponible | no disponible | 158/164 (alto), 158/164 (presupuesto 2.048) | Apache 2.0 | MLX / Flint |
| Qwen4-35B-A3B-heretic (media fuerza) | no disponible | no disponible | 160/164 (alto) | Apache 2.0 | MLX / Flint |

Las tres variantes comparten arquitectura y linaje; la diferencia esta en la intensidad de las proyecciones heretic y en el consiguiente equilibrio entre rechazo y calidad de codigo. No se dispone de datos de comparacion con modelos de otros fabricantes.

## Limitaciones y advertencias

- El propio autor senala que algunas respuestas de los paneles de evaluacion contenian omisiones, evasiones o errores factuales, lo que indica riesgo de alucinacion y de respuestas incompletas.
- La reduccion de rechazos puede traducirse en menor cautela ante peticiones sensibles; el modelo es una variante heretic y debe auditarse antes de uso en produccion.
- En HumanEval, Heavy pierde tareas frente al base con extraccion limpia (gana 4 y pierde 9), por lo que el incremento de permisividad no viene acompanado de una mejora uniforme en codigo.
- Los recuentos de rechazo provienen de un conjunto pequeno y relacionado de 32 prompts, segun advierte el autor; no son generalizables.
- No hay informacion sobre idiomas soportados, longitud de contexto ni capacidades de tool calling, lo que limita su evaluacion para aplicaciones de agentes.
- El formato MLX y el runtime Flint restringen el despliegue a Apple Silicon; no se documenta compatibilidad con stacks CUDA.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del checkpoint heretic de origen antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic-heavy
- Modelo base cuantizado: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min
- Modelo base heretic: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic
- Runtime Flint: https://github.com/latentmode/flint
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Identidad del checkpoint: https://github.com/latentmode/Qwen4-35B-A3B-Q4X-min-heretic-heavy/blob/main/benchmarks/performance/results/candidate-identity.json
- Hashes de los nueve shards: https://github.com/latentmode/Qwen4-35B-A3B-Q4X-min-heretic-heavy/blob/main/repro/weights-sha256.txt
- Panel de comportamiento: https://github.com/latentmode/Qwen4-35B-A3B-Q4X-min-heretic-heavy/blob/main/benchmarks/behavior/README.md
- Resultados de confirmacion: https://github.com/latentmode/Qwen4-35B-A3B-Q4X-min-heretic-heavy/blob/main/benchmarks/confirmation/three-way.json
- Protocolo de confirmacion: https://github.com/latentmode/Qwen4-35B-A3B-Q4X-min-heretic-heavy/blob/main/benchmarks/confirmation/README.md
- Harness de HumanEval: https://github.com/latentmode/Qwen4-35B-A3B-Q4X-min-heretic-heavy/blob/main/benchmarks/humaneval/harness/README.md
- Analisis por tarea: https://github.com/latentmode/Qwen4-35B-A3B-Q4X-min-heretic-heavy/blob/main/benchmarks/humaneval/results/task-analysis.md
- Protocolo thinking off: https://github.com/latentmode/Qwen4-35B-A3B-Q4X-min-heretic-heavy/blob/main/benchmarks/humaneval/reasoning-off/results/run-settings.json
