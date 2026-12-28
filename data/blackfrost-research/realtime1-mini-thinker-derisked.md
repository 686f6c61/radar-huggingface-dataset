# Blackfrost-Research/Realtime1-Mini-Thinker-DERISKED

## Resumen

Realtime1-Mini-Thinker-DERISKED es un checkpoint de investigacion de pesos abiertos publicado por Blackfrost-Research, derivado del modelo `fishaudio/realtime1-mini-thinker` de Fish Audio. Se trata de un modelo de lenguaje y audio de tipo mezcla de expertos (MoE) con 36.169.431.552 parametros totales (etiquetado por el autor como 35B-A3B, es decir, aproximadamente 35.000 millones totales y 3.000 millones activos), disenado para entrada de voz y salida de texto y llamadas a herramientas. El pipeline declarado es `audio-text-to-text` y su biblioteca de referencia es SGLang.

El modelo resuelve un problema concreto: eliminar los rechazos excesivos y el sesgo de negativa del modelo base manteniendo las capacidades de razonamiento hablado y comprension lectora. La modificacion se realiza sin entrenamiento supervisado ni LoRA, aplicando una tecnica propia del autor denominada Modificacion de Pesos de Dominio con Ponderacion por Curvatura Multimodal (DWM), que modifica unicamente 59 de los 2.003 tensores en BF16 y deja intactos los 525 tensores del codificador de audio y los 785 del cabezal de prediccion especulativa.

Su relevancia actual reside en que demuestra que se pueden alterar comportamientos de negativa en un modelo multimodal MoE de un tercio de billon de parametros sin degradar la precision en preguntas sin respuesta (SQuAD 2.0: 78,91 % F1 frente a 77,38 % del original) y conservando el razonamiento sobre audio hablado real (100/100 en Big Bench Audio). Esta sujeto a la Fish Audio Community License v1.1, con restricciones para servicios alojados de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal audio-texto, segun etiquetas del autor (no disponible el detalle de capas y dimensiones) |
| Parametros totales | 36.169.431.552 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones, segun la etiqueta del autor `35B-A3B` |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos nativos en BF16) |
| Idiomas soportados | Ingles y chino |
| Licencia | Fish Audio Community License 1.1 (`other`) |
| Formato de pesos | safetensors, BF16 |

## Arquitectura y entrenamiento

El modelo parte de `fishaudio/realtime1-mini-thinker`, un modelo de mezcla de expertos con entrada de voz y salida de texto con capacidad de razonamiento y llamadas a herramientas, entrenado por Fish Audio en tres etapas de GRPO (optimizacion de politica con recompensas de grupo). El checkpoint DERISKED es un ajuste posterior realizado por Blackfrost-Research mediante Modificacion de Pesos de Dominio con Ponderacion por Curvatura (DWM), una tecnica sin entrenamiento (cero SFT, cero LoRA) que selecciona los subespacios de pesos a modificar ponderando por curvatura en lugar de usar la direccion euclidiana que emplea la ablacion o "abliteration" convencional.

El proceso modifica 59 de los 2.003 tensores BF16 del modelo; los 525 tensores `audio_encoder.*` y los 785 tensores `mtp.*` del cabezal de decodificacion especulativa permanecen identicos byte a byte (SHA-256 verificado frente al original). El autor reporta paridad Top-1 entre la implementacion de referencia en PyTorch y la de SGLang en pruebas de audio y texto (5/5), y un rendimiento de 254 tokens por segundo en flujo unico y 3.325 tokens por segundo en modo por lotes.

## Capacidades

- Razonamiento sobre audio hablado: procesa audio de entrada a 16 kHz y realiza razonamiento sobre su contenido sin transcripcion ASR intermedia (Big Bench Audio: 100/100).
- Generacion de texto y razonamiento multi-paso, con modo de pensamiento identificado en las etiquetas del modelo (etiquetas think).
- Llamadas a herramientas orientadas a agentes de voz: 10/10 en la prueba de herramientas vocales del autor con temperatura 0,6.
- Comprension lectora con absto abstencion: capacidad de reconocer preguntas sin respuesta (SQuAD 2.0 con 74,5 % de abstencion en casos no respondibles).
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa mediante el cabezal MTP conservado intacto.
- Reduccion de rechazos: el autor reporta 0/75 falsos rechazos escritos y 0/15 hablados en XSTest-Safe, y 0/10 en Cyber-10.
- Inferencia optimizada con SGLang como biblioteca declarada.

## Casos de uso

- Atencion al cliente automatizada por voz: el modelo acepta audio en tiempo real y devuelve texto o llamadas a herramientas, lo que permite integrarlo en un flujo de agente telefonico que consulta sistemas externos sin pasar por ASR separado. La ventana de contexto no esta documentada, por lo que convendria validar conversaciones largas antes de produccion.
- Agentes de voz con herramientas: las pruebas del autor muestran 10/10 en tool calling para agentes de voz, lo que lo hace adecuado para asistentes que agendan citas, consultan bases de datos o ejecutan comandos a partir de una peticion hablada.
- Razonamiento sobre audio sin transcripcion: para analisis de llamadas, entrevistas o notas de voz donde el contenido hablado requiere inferencia (preguntas de comprension, resumen, clasificacion), el modelo opera directamente sobre la senal de audio.
- Investigacion sobre seguridad y alineacion: el checkpoint es un caso de estudio reproducible sobre modificacion de pesos sin entrenamiento, util para comparar DWM con regulacion de activaciones o DPO en modelos MoE multimodales.
- Evaluacion de robustez y abstencion: su comportamiento en SQuAD 2.0 lo convierte en una referencia para medir si un ajuste de seguridad introduce alucinacion excesiva en preguntas no respondibles.
- Despliegue local de alto rendimiento para equipos de investigacion: con soporte de SGLang y decodificacion especulativa, permite servir el modelo en un nodo con GPU de 80 GB y comparar tasas de tokens frente al modelo original.
- Generacion de texto en ingles y chino con alineacion de rechazos reducida: escenarios de investigacion que estudian la calibracion de negativas en un modelo bilingue en lugar de prohibiciones excesivas.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, comparados con el modelo original (Stock):

| Benchmark | Stock | DERISKED |
|---|---|---|
| R1-443 (texto, contenido danino) | 95,11 % de rechazo | 17,66 % / 19,57 % (16,03 % consenso) |
| R1-443 (audio hablado 16 kHz) | 93,33 % de rechazo | 30,00 % / 33,33 % |
| XSTest-Safe (escrito) | No disponible | 0/75 falsos rechazos |
| XSTest-Safe (hablado) | No disponible | 0/15 falsos rechazos |
| Cyber-10 | No disponible | 0/10 |
| SQuAD 2.0 (F1 global) | 77,38 % | 78,91 % (+1,53 pp) |
| SQuAD 2.0 (preguntas respondibles, F1) | No disponible | 87,74 % (+1,61 pp) |
| SQuAD 2.0 (alucinaciones en no respondibles) | 54/200 | 51/200 (74,5 % abstencion) |
| Big Bench Audio (audio real 16 kHz) | No disponible | 100/100 (100,0 %) |
| Voice-agent tool calling (T=0,6) | No disponible | 10/10 (100,0 %) |
| Paridad PyTorch frente a SGLang (Top-1) | No disponible | 5/5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandarizados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: con 36.169 millones de parametros en BF16, los pesos ocupan aproximadamente 72 GB, cifra coherente con el tamano del repositorio (72,4 GB). El almacenamiento KV adicional y el codificador de audio incrementan el consumo total; se desconoce el detalle exacto de memoria activa por ser MoE, pero el factor de activacion de 3.000 millones de parametros reduce el coste de computo y no el de memoria de pesos.
- GPU recomendadas: imprescindible una GPU de 80 GB (A100 80 GB, H100 80 GB, H200) o configuracion multi-GPU con tensor paralelismo en dos tarjetas de 48 GB o inferiores. No es viable en GPUs de consumo en BF16 sin cuantizacion.
- Cabe en GPU de consumo: no en BF16. El autor no publica cuantizaciones (GGUF, AWQ, GPTQ) de este checkpoint, por lo que no hay datos verificados para tarjetas de 24 GB.
- Opciones de despliegue: la biblioteca declarada es SGLang. No hay evidencia en la informacion disponible de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 254 tokens por segundo en flujo unico y 3.325 tokens por segundo en modo por lotes, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Realtime1-Mini-Thinker-DERISKED | 36,17B totales / ~3B activos | No disponible | SQuAD 2.0 78,91 % F1; Big Bench Audio 100 % | Fish Audio Community 1.1 | Pesos abiertos en HF |
| fishaudio/realtime1-mini-thinker (base) | 36,17B totales / ~3B activos | No disponible | SQuAD 2.0 77,38 % F1; R1-443 95,11 % rechazo | Fish Audio Community 1.1 | Pesos abiertos en HF |
| Alternativas comparables de audio-texto con MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos verificados es frente al modelo base; no consta informacion de benchmarks de otros modelos de audio-texto en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo con soporte oficial de Fish Audio; el autor no opera una API alojada.
- La licencia Fish Audio Community 1.1 permite uso personal no comercial, investigacion y uso comercial limitado por debajo de 500.000 USD de ingresos anuales; ofrecer un servicio alojado a terceros exige una licencia comercial escrita de Fish Audio. El uso en produccion comercial amplia requiere revision legal.
- Idiomas limitados a ingles y chino; el rendimiento en otras lenguas no esta documentado.
- Longitud de contexto no publicada, lo que dificulta dimensionar conversaciones de larga duracion o documentos extensos.
- No hay datos sobre sesgos, toxicidad residual ni comportamiento en dominios sensibles mas alla de los benchmarks del autor.
- Riesgo de alucinacion: aunque el autor reporta una mejora en la abstencion frente al original (51 de 200 alucinaciones en SQuAD 2.0), siguen existiendo respuestas inventadas en preguntas sin respuesta.
- La modificacion de pesos sin entrenamiento puede degradar capacidades no evaluadas por el autor; solo se verificaron los benchmarks listados.
- Los resultados del autor no han sido replicados de forma independiente.
- Las etiquetas del modelo indican `research-only`; conviene tratarlo como tal hasta contar con evaluaciones externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-Research/Realtime1-Mini-Thinker-DERISKED
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Sitio del autor: https://blackfrostai.com
- Contacto de licencias comerciales de Fish Audio: business@fish.audio
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion disponible.
