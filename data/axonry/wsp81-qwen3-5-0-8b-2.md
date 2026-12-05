# Axonry/wsp81-qwen3.5-0.8b

## Resumen

`Axonry/wsp81-qwen3.5-0.8b` es una edicion de solo pesos (weight-only edit) del modelo base `Qwen/Qwen3.5-0.8B`. No anade parametros nuevos ni detectores en tiempo de inferencia: modifica 96 de los 488 tensores del checkpoint original en BF16 para alterar el comportamiento de razonamiento del modelo. La edicion proviene de la submission ganadora del UID 56 en la subred Axonry 99, publicada como WeightSpaceProgramming PR #81, y se presenta como una reconstruccion verificada tensor a tensor contra la cadena de edicion publicada.

El objetivo concreto de la edicion es el control de la longitud del razonamiento en dos etapas: primero suprime el cierre prematuro del bloque de pensamiento (aplicando con coeficiente negativo un delta de pesos obtenido por policy gradient con RLOO sobre tokens de alta entropia), y despues introduce un mecanismo de cierre condicional que sustituye hasta cuatro neuronas MLP de bajo uso por unidades que elevan la probabilidad de emitir el token de fin de pensamiento y arrancar la respuesta final en formato boxed.

Con 873.438.784 parametros y un repositorio de 1,8 GB, es un modelo pequeno orientado a razonamiento matematico y conversacion multimodal (pipeline `image-text-to-text`), distribuido bajo licencia Apache-2.0 heredada del modelo base. Su relevancia es doble: por un lado demuestra tecnicas de programacion en el espacio de pesos aplicadas a un modelo compacto; por otro, publica un archivo de evaluacion inusualmente detallado con protocolos, semillas y correcciones de scorer que permiten auditar cada cifra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B), edicion de solo pesos |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens en las evaluaciones publicadas; contexto de servidor de 73.728 tokens en vLLM |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-0.8B) |
| Formato de pesos | safetensors (BF16) |
| Tensores editados | 96 de 488 |
| Commit base | `2fc06364715b967f1860aea9cf38778875588b17` |
| Commit de edicion | `74f2fe90a1600a32c6beaa435b0a41ac7067566a` |
| SHA-256 del archivo reconstruido | `d8d4736de602603cc52d448a84b9716899bdf3d031706bb1416f0b841a4f7af2` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Qwen3.5-0.8B y no introduce capas ni cabezas adicionales. La edicion se realiza exclusivamente sobre los pesos: un primer delta se obtiene mediante policy gradient con RLOO, puntuando cuatro muestras por problema matematico y ajustando solo sobre tokens de alta entropia; ese delta se aplica con coeficiente negativo para penalizar el cierre temprano del razonamiento. En una segunda etapa, hasta cuatro neuronas MLP de bajo uso se reemplazan por unidades condicionalmente activadas (denominadas `Wrap-up`, `BF` y `BX` en la model card) que, cuando el razonamiento ya es tardio y especialmente tras un salto de linea, incrementan la probabilidad de emitir el token de fin de pensamiento y comenzar la respuesta en caja.

No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales sobre el modelo base. La model card detalla el protocolo de evaluacion pero no el corpus de ajuste. La innovacion tecnica destacable es precisamente el enfoque de programacion en el espacio de pesos con verificacion criptografica: se publica un digest de competicion calculado sobre la lista declarada de tensores editados y se verifica la reconstruccion tensor a tensor contra la cadena de edicion.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento explicito (etiquetas think) activable mediante `enable_thinking`.
- Razonamiento matematico: resolucion de problemas de competicion con respuesta final en formato boxed.
- Control de longitud del razonamiento: supresion del cierre prematuro y cierre condicional cuando el razonamiento ya es tardio.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base.
- Respuesta a instrucciones con formato estricto (evaluado con IFBench e IFStruct, incluida salida JSON/YAML sin restricciones).
- Capacidades conversacionales multi-turno.
- No se menciona soporte de tool calling ni function calling; la model card indica explicitamente "no tool calls".
- No se menciona soporte de agentes ni de audio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Resolucion de problemas matematicos paso a paso: el modelo mantiene el bloque de razonamiento abierto hasta agotar la verificacion y cierra con respuesta boxed, lo que lo hace util en pipelines de correccion automatica de ejercicios donde el proceso intermedio importa tanto como el resultado.
- Tutoria educativa con trazas auditables: al suprimir el cierre prematuro, las explicaciones conservan mas pasos intermedios, lo que permite revisar el razonamiento del alumno o del propio modelo en plataformas de aprendizaje.
- Evaluacion comparativa de tecnicas de edicion de pesos: sirve como caso de estudio reproducible para investigadores que quieran validar la metodologia de WeightSpaceProgramming contra el checkpoint base con los mismos prompts y semillas.
- Clasificacion y decision con probabilidades de etiqueta: la evaluacion Typed Decisions mide probabilidades nativas de etiqueta (accuracy, KL, Brier, ECE), de modo que el modelo puede emplearse en tareas de decision tipada donde se requiera calibracion, no solo texto generado.
- Extraccion de estructuras JSON/YAML: con temperatura 0 y salida no restringida, puede integrarse en tareas de formateo de datos estructurados, aunque su rendimiento medido en IFStruct es bajo y conviene validar la salida.
- Prototipado en hardware de consumo: con menos de 900 millones de parametros en BF16, cabe en GPUs consumer para experimentacion rapida con vLLM o transformers antes de escalar a modelos mayores.
- Descripcion de imagenes y dialogo multimodal: al heredar el pipeline `image-text-to-text`, puede usarse en prototipos de asistencia visual conversacional, siempre que se validen las capacidades reales del modelo base.

## Benchmarks y rendimiento

Resultados medidos el 2026-11-22 con el checkpoint reconstruido en BF16. Los benchmarks generativos se ejecutaron en 8x RTX 5090 con vLLM 0.33.0 (data parallel de 8 vias, contexto de servidor de 73.728 tokens). Valores en porcentaje salvo indicacion.

| Benchmark | Resultado | Tareas / muestras | Protocolo |
|---|---:|---|---|
| GSM8K | 78,923400 | 1.319 x 4 = 5.276 | 0-shot, prompt oficial de HF Inspect, scorer determinista math-verify, pass@1 sobre 4 epocas, thinking on, T=0,6, top_p=0,95, top_k=20, presence 1,5, 32.768 tokens |
| MMLU-Pro | 47,007979 | 12.032 x 1 | Test completo, zero-shot, Inspect multiple_choice |
| GPQA Diamond | 34,722222 | 198 x 4 = 792 | Config gpqa_diamond, scorer nativo choice, thinking on, pass@1 sobre 4 muestras |
| HLE (solo texto) | 6,532898 | 2.158 x 1 | Juez deepseek/deepseek-chat via OpenRouter, rubrica oficial HLE |
| IFBench | 35,000000 | 300 x 1 | 300 prompts held-out oficiales, prompt_level_loose, thinking on, temperatura 0 |
| IFStruct v1.0 | 16,850000 | 2.000 x 1 | Cliente nativo del autor, JSON/YAML sin restricciones, T=0, 16.000 tokens, sin thinking |
| Typed Decisions | accuracy 0,414000; KL 1,22394048 nats; Brier 0,46348944; ECE 0,33047390 | 400 casos / 2.000 decisiones | Probabilidades nativas de etiqueta |
| AIME 2026 | 4,791667 | 30 x 16 = 480 | Prompt y grading de MathArena, T=1,0, top_p=0,95, top_k=20, presence 1,5, 65.500 tokens, avg@16 |
| HMMT February 2026 | 5,113636 | 33 x 16 = 528 | Mismo protocolo que AIME 2026 |
| LEXam (cuatro opciones) | 32,809668 | 1.655 x 1 | Split mcq_4_choices/test, scorer choice de Inspect, thinking on, T=0,6 |

Control pareado thinking / no-thinking con preguntas, semillas y parametros de muestreo identicos:

| Benchmark | Thinking | Por defecto (sin thinking) | Delta |
|---|---:|---:|---:|
| AIME 2026 | 4,791667 % | 0,416667 % (2/480) | −4,375 pp |
| HMMT Feb 2026 | 5,113636 % | 0,946970 % (5/528) | −4,167 pp |

Advertencia del autor sobre GSM8K: el juez por defecto `model_graded_fact` (el propio modelo) dio 84,03 %, pero acepta respuestas claramente erroneas como correctas; la cifra principal es la del scorer determinista math-verify sobre las mismas 5.276 generaciones. No se publican resultados de benchmarks comparativos directos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en BF16 para los pesos; el repo ocupa 1,8 GB, de modo que con overhead de activaciones y cache KV conviene reservar 4-6 GB segun la longitud de contexto.
- GPU recomendadas: el autor evaluo en 8x RTX 5090 con vLLM 0.33.0; para uso individual basta una GPU consumer moderna.
- Cabe en GPU consumer: si, con cualquier GPU de 8 GB o mas en BF16; en cuantizaciones de 4 bits cabria en GPUs de 4-6 GB, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: vLLM (probado por el autor), transformers (libreria declarada), y previsiblemente llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles. El autor menciona un contexto de servidor de 73.728 tokens y una longitud media de respuesta de 6.120 tokens en GSM8K, lo que da una idea del coste en tokens por consulta con thinking activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU-Pro | Licencia | Notas |
|---|---:|---|---:|---:|---|---|
| Axonry/wsp81-qwen3.5-0.8b | 873 M | 32.768 (eval) | 78,92 | 47,01 | Apache-2.0 | Edicion de solo pesos, 96 tensores modificados |
| Qwen/Qwen3.5-0.8B (base) | 873 M | no disponible | no disponible | no disponible | Apache-2.0 | Modelo de partida; la model card no publica sus cifras en la informacion disponible |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se han publicado en la informacion disponible resultados de benchmarks de modelos alternativos de la misma categoria que permitan una comparacion directa fiable.

## Limitaciones y advertencias

- Riesgo de alucinacion: los resultados en HLE (6,53 %) y AIME 2026 (4,79 %) indican una capacidad de razonamiento avanzado muy limitada; no debe usarse como oraculo en dominios cientificos o matematicos de alta dificultad.
- El juez automatico por defecto en GSM8K sobreacepta respuestas erroneas; cualquier evaluacion propia debe usar un scorer determinista como math-verify.
- Rendimiento bajo en instrucciones estructuradas: IFStruct v1.0 con 16,85 % y calibracion pobre en Typed Decisions (ECE 0,3305) desaconsejan su uso en produccion para extraccion de datos o decisiones calibradas sin validacion adicional.
- El modo thinking degrada el rendimiento en algunos benchmarks frente al modo por defecto (delta de −4,375 pp en AIME 2026 y −4,167 pp en HMMT Feb 2026), un comportamiento contraintuitivo que conviene testear en cada caso de uso.
- La edicion es de solo pesos y no incluye detector en tiempo de inferencia ni tool calls; no hay soporte documentado de function calling ni de agentes.
- Idiomas soportados no disponibles; no se confirma cobertura multilingue.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar el LICENSE enlazado en la model card.
- El checkpoint es una reconstruccion de una submission de competicion; la verificacion se limita a los 96 tensores editados declarados, no al archivo completo.
- No se publican cuantizaciones oficiales ni datos de latencia/throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Axonry/wsp81-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Pull request de la competicion: https://github.com/AxOrganization/WeightSpaceProgramming/pull/81
- Resultados de evaluacion: https://huggingface.co/Axonry/wsp81-qwen3.5-0.8b/tree/main/.eval_results
