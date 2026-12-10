# 329H/pi-0.5-base

## Resumen

π₀.₅-LIBERO (publicado como `329H/pi-0.5-base`) es un modelo de vision-language-action (VLA) para control robotico, resultado del ajuste fino del checkpoint original π₀.₅ de Physical Intelligence sobre el benchmark LIBERO. Lo distribuye el usuario 329H como espejo del baseline empleado en el curso Stanford CS 329H, con el objetivo de ofrecer un punto de partida reproducible para experimentos de manipulacion robotica. El modelo combina entrada visual y textual con salida de acciones motoras de bajo nivel, en lugar de generar texto libre.

El checkpoint contiene 3.616.757.520 parametros (aproximadamente 3,6 mil millones) en formato safetensors, con un tamano de repositorio de 14,5 GB, lo que sugiere pesos en FP32 (4 bytes por parametro). La conversion a PyTorch en FP32, la configuracion y las estadisticas de normalizacion de LIBERO provienen del repositorio de Fisher-Wang, mientras que los pesos originales fueron entrenados por Physical Intelligence y liberados a traves de OpenPI.

Su relevancia actual radica en que materializa un baseline funcional y verificable (checksums publicados) para tareas de manipulacion en LIBERO, con resultados reportados de exito del 100% en 260 rollouts sobre una mision concreta. Resulta util como referencia para comparar metodos de investigacion (por ejemplo, πFPL o πLAD) que parten de la misma base π₀.₅.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π₀.₅; detalles internos no disponibles |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (instrucciones en ingles en la evaluacion) |
| Licencia | Apache 2.0 (con terminos de Gemma y politica de uso prohibido de Gemma) |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de vision-language-action (VLA) basado en π₀.₅, la politica de Physical Intelligence. El modelo original fue entrenado por Physical Intelligence y liberado como checkpoint OpenPI (`pi05_libero`). Este repositorio no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones internas como decodificacion especulativa o mecanismos de atencion especificos.

Lo que si se documenta es el proceso de adaptacion: el checkpoint se convirtio a PyTorch en precision FP32, se acompanaron la configuracion y las estadisticas de normalizacion de LIBERO (procedentes del repositorio de Fisher-Wang en la revision evaluada), y los tres ficheros de inferencia son identicos byte a byte a las entradas de evaluacion del proyecto. El ajuste fino se realizo sobre el benchmark LIBERO, orientado a tareas de manipulacion robotica con instrucciones en lenguaje natural.

## Capacidades

- Control robotico mediante vision-language-action: recibe observaciones visuales e instrucciones en lenguaje natural y produce acciones motoras.
- Ejecucion de tareas de manipulacion en entornos LIBERO (por ejemplo, misiones con objetos como pudin de chocolate).
- Seguimiento de instrucciones en ingles (perfil `pi05-libero-english` usado en la evaluacion).
- Integracion con el ecosistema OpenPI para carga y ejecucion de politicas.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, tool calling ni agentes multi-paso.
- No se documentan capacidades de audio ni modo de razonamiento explicito.

## Casos de uso

- Baseline de investigacion en manipulacion robotica: sirve como referencia reproducible para comparar nuevos metodos (por ejemplo, πFPL o πLAD) que se inicializan desde la misma base π₀.₅, gracias a los checksums publicados y a la equivalencia byte a byte con las entradas de evaluacion.
- Reproduccion de experimentos del curso CS 329H: permite a estudiantes y docentes cargar exactamente la politica empleada en la evaluacion del proyecto mediante OpenPI y el perfil `pi05-libero-english`.
- Evaluacion estandarizada en LIBERO: al incluir las estadisticas de normalizacion y la configuracion del benchmark, facilita ejecutar barridos de evaluacion sobre tareas LIBERO con resultados comparables.
- Desarrollo de pipelines de politica robotica: se integra en el entorno fijado de OpenPI mediante `create_trained_policy` y `get_config("pi05_libero")`, lo que simplifica la puesta en marcha de un bucle de inferencia.
- Verificacion de integridad de artefactos: los hashes SHA-256 de `model.safetensors`, `config.json` y `norm_stats.json` permiten auditar que los pesos y estadisticas no han sido alterados en despliegues o replicas.
- Estudio de conversiones de formato: el paso de checkpoint original a PyTorch FP32 documentado aqui sirve como caso practico para validar conversiones de pesos y su impacto en la inferencia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion del proyecto:

| Metrica | Resultado |
|---|---|
| Rollouts evaluados | 260 |
| Tasa de exito en tarea | 100% |
| Satisfaccion de preferencia discreta (media, condicionada al exito) | 28,73/100 |
| Perfil de evaluacion | `pi05-libero-english` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es de control robotico y no de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,6 mil millones de parametros en FP32, los pesos ocupan aproximadamente 14,5 GB; se necesita VRAM adicional para activaciones y buffers de inferencia, por lo que se recomienda al menos 16-24 GB de VRAM en FP32.
- GPU recomendadas: A100 o H100 para despliegues comodos en FP32; en GPUs de consumo seria necesario evaluar cuantizacion, que no esta documentada en la informacion disponible.
- Cabe en GPU de consumo: no confirmado; en FP32 probablemente ajustado en tarjetas de 24 GB (RTX 3090/4090) y no viable en tarjetas de 8-12 GB sin cuantizacion no documentada.
- Opciones de despliegue: entorno OpenPI (carga via `create_trained_policy`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO (este) | 3,6 mil millones | no disponible | 100% exito en 260 rollouts (mision unica) | Apache 2.0 + terminos Gemma | Hugging Face |
| π₀.₅ base (Physical Intelligence) | no disponible | no disponible | no disponible | no disponible | OpenPI |
| πFPL | no disponible | no disponible | no disponible | no disponible | no disponible |
| πLAD | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la informacion solo menciona que πFPL y πLAD usan una base π₀.₅ separada para inicializacion.

## Limitaciones y advertencias

- El resultado del 100% de exito corresponde a una unica mision (pudin de chocolate) con instrucciones en ingles; no debe extrapolarse a otras tareas o entornos.
- La metrica de satisfaccion de preferencia (28,73/100) es baja pese al exito de la tarea, lo que sugiere que la calidad de ejecucion no equivale al exito binario.
- No hay informacion sobre sesgos, riesgo de alucinacion en el sentido textual (el modelo no genera texto libre) ni comportamiento fuera de distribucion.
- El modelo esta especializado en LIBERO; su uso en robots o entornos reales distintos no esta validado en la informacion disponible.
- La licencia es Apache 2.0, pero se anaden los terminos de Gemma y la politica de uso prohibido de Gemma, que pueden restringir ciertos usos comerciales; conviene revisarlos antes de un despliegue en produccion.
- No se documentan cuantizaciones ni optimizaciones para despliegue en hardware limitado.
- El repositorio tiene muy poca traccion (15 descargas, 0 likes) y fue creado recientemente, por lo que su mantenimiento no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/329H/pi-0.5-base
- Checkpoint original OpenPI: https://github.com/Physical-Intelligence/openpi
- Conversion PyTorch de referencia: https://huggingface.co/Fisher-Wang/pi05-libero-pytorch/tree/ab107fbe6661e8abfec0f13dc27bfd3fafe24c69
- Entorno OpenPI fijado: https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479
- Evaluacion del proyecto: https://github.com/jt701/329H/tree/5cc88b26d75b91753495562f0ae28b4b74d167bf/artifacts/evaluation/pi05-libero-english
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
