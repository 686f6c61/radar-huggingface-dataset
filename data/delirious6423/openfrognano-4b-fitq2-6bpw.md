# delirious6423/OpenFrogNano-4B-FITQ2-6bpw

## Resumen

OpenFrogNano-4B-FITQ2-6bpw es un checkpoint cuantizado del modelo base Tiiny/OpenFrogNano-4B, publicado por el usuario delirious6423 en Hugging Face. Se trata de una version comprimida mediante el formato FITQ 2.0 con una tasa efectiva de 6,17 bits por peso (bpw), que reduce el peso en disco a 4,134 GB frente a los pesos en precision completa del modelo original.

El modelo resuelve el problema de desplegar un modelo de aproximadamente 1.745 millones de parametros en entornos con recursos limitados de GPU, manteniendo una fidelidad muy alta respecto al modelo sin cuantizar: la divergencia KL forward agregada es de 0,00202, con un 98,33% de coincidencia en el token top-1 y un 0,0000% de cambios en predicciones de alta confianza. La verificacion de integridad se realizo con la herramienta FITQ (commit 96a9c262) y pasa los controles `fitq verify`, `reader2` y `tensorfold verify --audit-weights`.

Es relevante ahora porque demuestra una cuantizacion de 6 bits por peso con impacto funcional minimo verificable mediante metricas reproducibles, y porque el autor afirma compatibilidad con tensor parallelism nativo (TP=1, 2, 4 y 8), lo que facilita su despliegue distribuido. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (etiqueta de arquitectura del Hub); descripcion detallada no disponible |
| Parametros totales | 1.745.629.104 (pesos en completa segun metadatos del Hub; el nombre indica 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (`v2`, 1 shard, `rot_in_max = 128`), tasa efectiva 6,17 bpw; codigos `fq6` (6,00 bpw, 270 tensores, 93,2% del peso) y `plain8` (8,00 bpw, 30 tensores, 6,8% del peso); torre de vision en `fq6`; activaciones A8 dinamicas por bloque de 128 |
| Idiomas soportados | no disponible (la model card no lista idiomas; la evaluacion incluye un dominio `multilingual`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un shard, 4,134 GB en disco; pesos GPU 3,850 GiB / 4,133 GB) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura mediante la etiqueta `qwen3_5` del Hub y menciona una torre de vision cuantizada a `fq6`, lo que indica que el modelo base incorpora componentes multimodales de vision. No se proporcionan detalles sobre el numero de capas, dimensiones de atencion, mecanismo de atencion ni datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se documenta si las etiquetas think estan soportadas en el modelo base.

La innovacion tecnica destacable es el proceso de cuantizacion FITQ 2.0, que aplica el codigo `fq6` al 93,2% de los tensores y `plain8` al 6,8% restante, con cuantizacion de activaciones A8 por bloque de 128. El autor ejecuto `fitq heal` y conservo la variante B0 tras una regresion registrada del 0,00%. La verificacion cubre 952 tensores y 10 ficheros fuente, con hashes SHA-256 de manifiesto y pesos publicados. El checkpoint declara compatibilidad nativa con tensor parallelism TP=1, TP=2, TP=4 y TP=8.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de tareas en dominios evaluados: `agentic`, `code`, `stem`, `structured`, `long_context`, `chat`, `multilingual` y `raw_anchor`.
- Generacion y comprension de codigo: el dominio `code` alcanza un 99,08% de coincidencia top-1 respecto al modelo sin cuantizar.
- Capacidad multimodal de vision: la model card indica que la torre de vision ha sido cuantizada a `fq6`, lo que confirma la existencia de un componente de vision en el modelo base; el alcance exacto no esta detallado.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible, aunque la evaluacion incluye un dominio `agentic` con 11 documentos y KLD forward de 0,00183.
- Capacidades multilingues: no disponible en detalle; el dominio `multilingual` de la evaluacion obtuvo 98,25% de coincidencia top-1.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en GPU de gama media o consumo: con 3,850 GiB de pesos GPU cuantizados, el modelo puede cargarse en una tarjeta consumer de 8 GB o superior, lo que lo hace adecuado para prototipado local de aplicaciones conversacionales sin infraestructura dedicada.
- Servicios de inferencia multiusuario: la compatibilidad declarada con TP=1, 2, 4 y 8 permite repartir el modelo entre varias GPU en despliegues tipo vLLM para servir peticiones concurrentes de chat.
- Asistentes de codigo de bajo coste: el dominio `code` mantiene un 99,08% de coincidencia top-1 con el modelo sin cuantizar y un KLD de 0,00111, por lo que es razonable usarlo en tareas de autocompletado o generacion de fragmentos de codigo donde se quiera minimizar la huella de memoria.
- Procesamiento de documentos extensos y conversaciones de contexto largo: el dominio `long_context` muestra un KLD de 0,00184 y un 98,30% de coincidencia top-1, indicando que la cuantizacion no degrada significativamente el comportamiento en ventanas largas.
- Extraccion y generacion de datos estructurados: el dominio `structured` obtiene el KLD mas bajo (0,00094) y un 98,97% de coincidencia top-1, lo que lo hace adecuado para tareas de extraccion a JSON, clasificacion y transformacion de tablas.
- Aplicaciones multimodales basicas: al incluir una torre de vision cuantizada a `fq6`, el checkpoint puede emplearse en tareas que requieran describir imagenes o responder preguntas sobre ellas, aunque la model card no detalla la interfaz exacta ni ejemplos de uso.
- Investigacion en metodos de cuantizacion: los datos de evaluacion (KLD forward y reverse, coincidencias top-1 y top-5, cambios en predicciones de alta confianza) y los hashes publicados permiten reproducir y auditar tecnicas de cuantizacion de 6 bpw en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona una evaluacion comparativa frente al modelo base sin cuantizar Tiiny/OpenFrogNano-4B sobre un corpus disjunto de 8 dominios (84 documentos, 94.417 tokens puntuados):

| Metrica | Valor |
|---|---:|
| Forward KLD (media agrupada) | 0,00202 |
| Forward KLD (media macro) | 0,00184 |
| KLD geometrico por dominio | 0,00173 |
| KLD de razonamiento (`agentic`/`code`/`stem`) | 0,00130 |
| Forward KLD p95 / p99 | 0,0075 / 0,0188 |
| Reverse KLD (media agrupada) | 0,00195 |
| Reverse KLD p95 / p99 | 0,0075 / 0,0189 |
| Coincidencia top-1 / top-5 | 98,33% / 100,00% |
| Cambios en predicciones de alta confianza (p >= 0,90) | 0,0000% (0 / 54.950) |
| Perplejidad (original -> cuantizado) | 3,199 -> 3,198 (-0,024%) |

Desglose por dominio (coincidencia top-1 y KLD forward medio):

| Dominio | Documentos | Tokens | Fwd KLD | Top-1 |
|---|---:|---:|---:|---:|
| `agentic` | 11 | 10.975 | 0,00183 | 98,43% |
| `chat` | 11 | 8.163 | 0,00251 | 97,30% |
| `code` | 10 | 7.580 | 0,00111 | 99,08% |
| `long_context` | 12 | 12.073 | 0,00184 | 98,30% |
| `multilingual` | 10 | 15.383 | 0,00224 | 98,25% |
| `raw_anchor` | 10 | 15.622 | 0,00380 | 97,43% |
| `stem` | 10 | 19.170 | 0,00107 | 99,07% |
| `structured` | 10 | 5.451 | 0,00094 | 98,97% |

No hay comparaciones publicadas frente a otros modelos de la misma familia o cuantizaciones alternativas.

## Requisitos de hardware

- VRAM para inferencia: los pesos GPU del checkpoint ocupan 3,850 GiB (4,133 GB). Con activaciones A8, cache KV y overhead de ejecucion, se estima una huella practica entre 5 y 6 GiB, aunque la model card no publica esta cifra.
- GPU recomendadas: no disponible; el autor no especifica modelos. Por tamano, el checkpoint es apto para GPU consumer de 8 GB en adelante (RTX 3060 Ti, 3070, 4060 Ti, 4070, etc.) y para GPU de datacenter (A10, L4, A100, H100) con TP=1.
- Compatibilidad con GPU consumer: si, previsiblemente en tarjetas con al menos 8 GB de VRAM, aunque no esta confirmado por el autor.
- Tamano en disco: 4,134 GB (un unico shard safetensors); conviene reservar margen adicional para el runtime y los ficheros de configuracion.
- Tensor parallelism: TP=1, TP=2, TP=4 y TP=8 declarados compatibles, lo que permite distribuir el modelo entre varias GPU.
- Opciones de despliegue: no disponible. La model card solo documenta la descarga con `hf download` y las utilidades FITQ (`fitq verify`, `fitq heal`, `fitq eval`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato FITQ 2.0 no parece ser GGUF, por lo que no es directamente compatible con llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| delirious6423/OpenFrogNano-4B-FITQ2-6bpw (este) | 1.745.629.104 segun metadatos (nombre indica 4B) | no disponible | FITQ 2.0, 6,17 bpw | apache-2.0 | 0 descargas, 0 likes en el Hub; verificacion de integridad con hashes publicados |
| Tiiny/OpenFrogNano-4B | no disponible en la informacion (nombre indica 4B) | no disponible | pesos sin cuantizar (base) | no disponible | Modelo base de referencia; la cuantizacion mantiene KLD 0,00202 y 98,33% top-1 |
| Otros modelos de 4B cuantizados | no disponible | no disponible | GGUF/AWQ/GPTQ | no disponible | No se han identificado alternativas concretas en la informacion disponible |

La comparativa detallada con modelos de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La model card no documenta sesgos ni datos de entrenamiento del modelo base.
- Riesgo de alucinacion: no se documenta de forma especifica. La evaluacion de KLD muestra una fidelidad alta frente al modelo base, pero no mide calidad absoluta ni tasas de alucinacion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta declarada y los idiomas soportados no se especifican. El dominio `multilingual` de la evaluacion presenta una coincidencia top-1 del 98,25% frente al original, pero no confirma cobertura real de idiomas.
- Restricciones de licencia: apache-2.0, que permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios. El modelo base Tiiny/OpenFrogNano-4B no tiene licencia declarada en la informacion disponible, lo que conviene verificar antes de produccion.
- Advertencia sobre el nombre: el identificador indica "4B", pero los metadatos del Hub cifran los parametros totales en 1.745.629.104. Conviene validar el numero real de parametros antes de dimensionar el despliegue.
- Trazabilidad baja: el repositorio no tiene descargas ni likes y la model card no detalla el esquema de configuracion del modelo, por lo que se recomienda validar la compatibilidad con el runtime elegido.
- Compatibilidad de herramientas: el formato FITQ 2.0 no es GGUF, por lo que no habilitar directamente llama.cpp u Ollama; es necesario un runtime que soporte este formato.
- Requisito de verificacion: antes de usar en produccion se recomienda ejecutar `fitq verify .` y comprobar los hashes SHA-256 del manifiesto (`d36183474ee2487b9572879d28647f77758e951ecc6b673e990a920720dfd569`) y de los pesos (`0c82bd54e2ac15418b407caa554626bff5ef6dc8a9aaf7d96341241717a883fc`).

## Enlaces

- [Hugging Face: delirious6423/OpenFrogNano-4B-FITQ2-6bpw](https://huggingface.co/delirious6423/OpenFrogNano-4B-FITQ2-6bpw)
- [Modelo base: Tiiny/OpenFrogNano-4B](https://huggingface.co/Tiiny/OpenFrogNano-4B)
- [Repositorio de la herramienta FITQ](https://github.com/Morrowmake/fitq)
