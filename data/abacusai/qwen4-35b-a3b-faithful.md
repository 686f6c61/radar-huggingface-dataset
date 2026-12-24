# abacusai/Qwen4-35B-A3B-Faithful

## Resumen

Qwen4-35B-A3B-Faithful es un ajuste fino de Qwen/Qwen4-35B-A3B publicado por Abacus.AI, orientado a la generacion de resumenes extractivos y fieles al documento fuente. El modelo aplica un mecanismo denominado Dial: una ganancia por unidad MLP que reescala las columnas de entrada de las proyecciones `down_proj` de los 40 expertos enrutados y del experto compartido de cada una de las 40 capas del decodificador de texto. El resultado es un modelo que reduce drasticamente la tasa de alucinacion en tareas de resumen sin modificar la arquitectura, el tokenizador, la plantilla de chat ni la longitud de contexto del modelo base.

La relevancia del modelo reside en su enfoque quirurgico: en lugar de reentrenar todos los pesos, solo se entrenan 5,26 millones de numeros (40 capas x 131.584 columnas) que actuan como ganancias de activacion. Segun las mediciones del autor con HHEM-2.1-Open sobre el conjunto publico de Vectara, la tasa de alucinacion baja del 5,49% del base al 0,60% del modelo ajustado, manteniendo una tasa de respuesta del 100% y un rendimiento equivalente en GSM8K (196 frente a 195). El modelo se distribuye bajo licencia Apache 2.0 y requiere `trust_remote_code` para el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE (qwen4_moe) |
| Parametros totales | 56.823.261.843 (metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | No disponible de forma explicita; el nombre A3B sugiere ~3B activos |
| Longitud de contexto | No disponible (sin cambios respecto al base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 113,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (revision c93e56b88723044caa5fb44d752795e41f7a0cc8) |
| Pipeline | summarization |
| Dial (ganancias entrenadas) | 5,26M numeros (40 x 131.584), limitadas a +/-0,85 |
| Fuerza del Dial | 1,0 |

## Arquitectura y entrenamiento

El modelo conserva intacta la arquitectura MoE del base: 40 capas de decodificador de texto con 256 expertos enrutados y un experto compartido por capa. La unica modificacion son los pesos `down_proj` de las capas MLP, reescalados por columna de entrada (80 grupos de pesos en total). El resto de tensores es byte a byte identico al base en la revision indicada. El mecanismo Dial aplica un factor `1 + s * gain` a la activacion de cada unidad MLP, donde `s` es la fuerza (1,0 en este checkpoint) y `gain` es la ganancia aprendida.

El entrenamiento de las ganancias se realizo con 3.573 documentos propios (noticias, facturas, Wikipedia), descartando los que solapaban con el conjunto publico de Vectara mediante comprobacion de 8-gramas. Los resumenes objetivo fueron generados por dos modelos profesores abiertos, `google/gemma-4-31B-it` y `Qwen/Qwen3.6-27B`, que produjeron borradores extractivos verificados frase a frase. Un juez LLM independiente (gpt-5.4-mini) filtro los resumenes con cero afirmaciones no soportadas. El entrenamiento uso 2.086 filas con el prompt actual de Vectara como unico turno de usuario, sin system prompt, durante dos epocas (se conservo la primera por menor perdida de validacion). La fuerza se selecciono sobre 471 documentos propios retenidos con el mismo juez: el base presento un 22,9% de afirmaciones no soportadas frente al 7,9% de este modelo. Las fuerzas 1,25 y 1,5 reducian aun mas la tasa (7,0% y 4,7%) pero no superaron la guarda de completitud.

## Capacidades

- Generacion de resumenes extractivos estrictamente fieles al pasaje fuente, sin hechos externos ni numeros, nombres o causas inferidos.
- Reduccion de alucinacion en tareas de resumen: 0,60% de tasa de alucinacion frente al 5,49% del base en el conjunto publico de Vectara.
- Razonamiento matematico equivalente al base: 196 frente a 195 en GSM8K (200 items).
- Capacidad de respuesta completa: 100% de tasa de respuesta en el conjunto de prueba, sin rechazos ni bucles.
- Soporte de documentos largos: 0,22% de alucinacion en articulos largos propios frente al 4,24% del base.
- Rendimiento en FACTS Grounding (split publico, 860 items, configuracion propia del autor): 58,3 frente a 41,1 del base.
- Compatibilidad con el tokenizador y la plantilla de chat del base, con necesidad de `trust_remote_code`.
- Modo de pensamiento desactivado obligatoriamente (`enable_thinking=False`); el modo con pensamiento no fue medido.
- Capacidades de tool calling y agentes: no disponibles de forma especifica en la informacion proporcionada (heredadas del base, no verificadas).

## Casos de uso

- Resumen de noticias y articulos periodisticos: el modelo puede resumir pasajes informativos priorizando la fidelidad al texto fuente, con una tasa de alucinacion del 0,60% en el conjunto publico de Vectara, lo que lo hace adecuado para entornos donde la deformacion de hechos es critica.
- Resumen de documentos legales y facturas: el entrenamiento incluyo facturas y documentos legales, y el modelo evita inferir cifras, nombres o causas no presentes en el original, reduciendo el riesgo de errores en contextos regulatorios.
- Resumen de articulos largos: con un 0,22% de alucinacion en articulos largos propios frente al 4,24% del base, es adecuado para condensar documentos extensos manteniendo la trazabilidad de las afirmaciones.
- Generacion de resumenes en pipelines de atencion al cliente: el modelo mantiene una tasa de respuesta del 100% sin rechazos ni bucles, lo que permite integrarlo en flujos automatizados donde se requiere cobertura completa de la consulta.
- Verificacion de contenido generado: puede usarse como extractor fiel en tareas de grounding, donde se necesita que cada afirmacion del resumen tenga respaldo literal en el pasaje de origen.
- Evaluacion comparativa de fidelidad: el checkpoint sirve como referencia para investigacion en reduccion de alucinacion, dado que el autor documenta el proceso de entrenamiento, las fuerzas evaluadas y las metricas con intervalos de confianza bootstrap.
- Resumen de documentacion tecnica y encyclopedica: el entrenamiento incluyo Wikipedia y documentos propios, y el modelo mantiene el rendimiento matematico del base (196/200 en GSM8K), por lo que puede combinarse con tareas de razonamiento sobre el contenido resumido.

## Benchmarks y rendimiento

Conjunto de prueba: conjunto publico de Vectara (1.006 documentos), prompt actual de Vectara como unico turno de usuario, decodificacion greedy, bf16, modo de pensamiento desactivado, checkpoint fusionado servido con vLLM. Evaluado con HHEM-2.1-Open con umbral 0,5 e intervalos de confianza bootstrap al 95%.

| Modelo | Tasa de alucinacion | Tasa de respuesta | Palabras medias | GSM8K (200) | Utilidad rechazos / bucles (150) |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B | 5,49% [4,20; 6,99] (55/1001) | 99,5% | 79 | 195 | 0 / 0 |
| **Este modelo** | **0,60% [0,20; 1,09] (6/1006)** | 100% | 72 | 196 | 0 / 0 |

- Comparacion pareada frente al base en los mismos documentos: -4,90 puntos [-6,29; -3,50].
- Documentos largos propios: 0,22% frente a 4,24% del base (448 de 500 puntuados; el resto fallo por memoria del evaluador, mismas filas para ambos modelos).
- FACTS Grounding, split publico (860 items, configuracion propia del autor, no el leaderboard oficial): 58,3 [55,0; 61,5] frente a 41,1 [37,8; 44,4] del base; pareado +17,1 [+13,6; +20,6]. Las respuestas fueron un 18% mas cortas (239 frente a 290 palabras), lo que no cumplio la condicion de longitud fijada para declarar mejora, por lo que el autor no la reclama. En una comprobacion posterior sobre 352 items aleatorios, un juez LLM califico el 88,6% de las respuestas de este modelo como completas frente al 91,5% del base (-2,8 puntos [-6,2; +0,3]). Las respuestas correctas y completas subieron del 42,3% al 56,5% (+14,2 puntos [+8,8; +19,3]). El Dial no se entreno ni selecciono sobre FACTS.

Advertencia sobre el evaluador: el leaderboard oficial usa HHEM-2.3 comercial sobre un conjunto privado; aqui se uso HHEM-2.1 abierto sobre el conjunto publico, por lo que estas cifras no son puntuaciones del leaderboard. Qwen4-35B-A3B no estaba en el tablero cuando se comprobo (tabla fechada el 30 de noviembre de 2026), por lo que no se puede mapear a el; para otros modelos medidos, la tasa del tablero fue de 1,1 a 3,6 veces la suya. Solo la ejecucion de Vectara cuenta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 56,8 mil millones de parametros totales en bf16, el peso completo ocupa aproximadamente 113,7 GB, por lo que la inferencia en precision completa requiere al menos dos GPU de 80 GB o cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, se necesitarian A100 80GB, H100 80GB o configuraciones multi-GPU equivalentes para bf16; no se documenta soporte en GPU de consumo.
- Cabe en GPU de consumo: no disponible; el tamano del repositorio (113,7 GB) sugiere que no cabe en una unica GPU de consumo sin cuantizacion agresiva.
- Opciones de despliegue: vLLM (utilizado por el autor para las mediciones con el checkpoint fusionado). No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.
- Reconstruccion del checkpoint: `python dial/merge_dial.py --model Qwen4-35B-A3B --dial dial/dial_tune_gain.pt --position 1.0 --out OUT`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Tasa de alucinacion (Vectara publico, HHEM-2.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8B (metadatos Hub) | No disponible | 5,49% | Apache 2.0 | Hugging Face |
| **Qwen4-35B-A3B-Faithful** | 56,8B (metadatos Hub) | No disponible | 0,60% | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | No disponible | No disponible | No disponible | No disponible | Usado como profesor en el entrenamiento |
| Qwen/Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible | Usado como profesor en el entrenamiento |

No se dispone de datos comparativos de otros modelos de resumen fiel en la informacion proporcionada. El autor menciona que un primer Dial sobre este mismo base puntuo 4,08% en el conjunto publico, y que este es el cuarto intento de entrenamiento y el segundo Dial puntuado en el conjunto publico.

## Limitaciones y advertencias

- Los resultados de resumen corresponden a documentos en ingles de noticias, legales, encyclopedicos y resumenes cortos, con el modo de pensamiento desactivado.
- Los resumenes son aproximadamente un 9% mas cortos que los del base en el conjunto publico.
- La completitud, juzgada por un LLM sobre documentos propios retenidos, fue del 22,7% frente al 24,2% del base; el juez es estricto con la regla de longitud del prompt, por lo que ambos valores son bajos.
- En preguntas sobre documentos (FACTS), las respuestas son aproximadamente un 18% mas cortas que las del base; hay que comprobar que cubren lo necesario.
- Incluso en resumenes que HHEM aprueba pueden quedar errores: el juez LLM del autor encontro una afirmacion no soportada en el 7,9% de los resumenes retenidos.
- El modo de pensamiento (`enable_thinking=True`) no fue medido; el modelo debe usarse con `enable_thinking=False`.
- Requiere `trust_remote_code` para el tokenizador.
- El checkpoint es una version modificada de Qwen/Qwen4-35B-A3B y no esta respaldado por Alibaba ni por el equipo de Qwen.
- Licencia Apache 2.0 con aviso de modificacion (seccion 4b): los pesos `down_proj` de las 40 capas del decodificador de texto fueron reescalados por columna de entrada.
- Las cifras de HHEM-2.1 sobre el conjunto publico no son puntuaciones del leaderboard oficial, que usa HHEM-2.3 comercial sobre un conjunto privado.
- No se han publicado datos de sesgos conocidos ni de rendimiento multilingue en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/Qwen4-35B-A3B-Faithful
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del base referenciada: c93e56b88723044caa5fb44d752795e41f7a0cc8
- Profesor 1: https://huggingface.co/google/gemma-4-31B-it
- Profesor 2: https://huggingface.co/Qwen/Qwen3.6-27B
- Script de reconstruccion: `dial/merge_dial.py` (incluido en el repositorio del modelo)
- Ganancia del Dial: `dial/dial_tune_gain.pt` (incluida en el repositorio del modelo)
