# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc es un ajuste fino de tipo piloto sobre el modelo insraq/MiniCPM5-2B-heretic-abliterated, publicado por el usuario Lucasgitguy-co en Hugging Face. Se trata de un modelo de generacion de texto de 2.516.756.480 parametros (aproximadamente 2,5 mil millones) que conserva la arquitectura densa de su modelo base, al que se le fusionaron adaptadores LoRA de atencion entrenados para tareas de tipo Pi (interaccion conversacional con llamadas a herramientas en entornos de software aislados).

El rasgo mas relevante de esta publicacion es que el propio autor declara que la puerta de publicacion ha fallado (release gate: FAILED). El entrenamiento no mejoro el rendimiento del modelo base en las tareas retenidas de evaluacion: paso 1 de 3 tareas Pi, frente a 1 de 3 del modelo sin entrenar, y ademas empeoro en las metricas de cuestionario civico (de 9 a 4 aciertos sobre 14) y de respuestas directas en formato de eleccion forzada (de 9 a 4 sobre 14). Por tanto, el modelo se publica como resultado inspeccionable, no como una mejora recomendada.

La relevancia de esta ficha es doble: por un lado documenta un experimento de ajuste fino con adaptadores de atencion sobre un modelo pequeno (2,5B) orientado a agentes con tool calling; por otro, sirve como caso de estudio de buenas practicas de evaluacion, ya que el autor publica abiertamente un resultado negativo y advierte de que el modelo base es la opcion mas segura. No se dispone de informacion sobre licencia, idiomas soportados ni longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia MiniCPM5, derivado de insraq/MiniCPM5-2B-heretic-abliterated) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (build publicado); variantes MLX-4bit y OpenVINO disponibles; cuantizaciones dinamicas GGUF con calibracion |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor remite a las tarjetas del modelo base y de los datasets) |
| Formato de pesos | safetensors (repo principal), GGUF, MLX-4bit, OpenVINO |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura densa de su padre MiniCPM5-2B. Sobre esa base se entrenaron adaptadores LoRA exclusivamente en las capas de atencion, que posteriormente se fusionaron en los pesos finales. El entrenamiento consistio en 96 actualizaciones (updates) utilizando 11 turnos Pi verificados y 896 ejemplos filtrados del dataset NousResearch/arete-data-pairs. Los rollouts de Pi se realizaron sobre tareas de software aisladas con verificadores ocultos, y el checkpoint emplea respuestas de profesor existentes (destilacion de respuestas ya generadas).

El modelo base es una variante "heretic-abliterated" de MiniCPM5-2B, lo que implica que hereda las modificaciones de alineacion y refusal de ese linaje. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre la composicion completa del dataset original. El autor documenta el proceso de calibracion y entrenamiento en los directorios `calibration/` y `training/` del repositorio, y la herramienta de calibracion empleada es lvw-calibrate. No se menciona el uso de RLHF ni DPO en esta fase de ajuste.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Llamadas a herramientas (tool calling): el modelo fue entrenado especificamente para emitir llamadas Pi validas; en la medicion piloto genero 11 llamadas validas frente a 12 del modelo denso base.
- Razonamiento de tipo "thinking": el modelo dispone de modo de razonamiento interno (etiquetas think), aunque en las mediciones el presupuesto de 128 tokens se consumio en razonamiento oculto, dejando respuestas vacias en varios casos.
- Ejecucion de tareas de software en entornos aislados con verificadores ocultos (capacidad objetivo del ajuste, aunque el resultado medido no supero al modelo base).
- Respuestas en formato de eleccion forzada (direct letter answers), aunque con degradacion medida respecto al modelo base.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles (modelo text-only segun la model card).

## Casos de uso

- Investigacion de ajuste fino con LoRA en capas de atencion: el repositorio documenta el proceso completo (calibracion, entrenamiento, evaluacion) y sirve como referencia metodologica para experimentos similares sobre modelos de 2,5B.
- Estudio de evaluacion de modelos: el caso ilustra como disenar una puerta de publicacion con reglas predefinidas y como reportar un resultado negativo de forma transparente, incluyendo la advertencia de que el modelo base es preferible.
- Pruebas de tool calling en entornos de software aislados: el modelo puede integrarse en harnesses de evaluacion tipo termgrade para medir la tasa de llamadas validas y la resolucion de tareas.
- Despliegue local en hardware modesto: con 2,5B parametros y cuantizacion Q4_K_M, es viable en GPUs de consumo y en CPU, lo que permite experimentar con agentes conversacionales sin infraestructura dedicada.
- Analisis de calibracion de cuantizaciones dinamicas GGUF: el repositorio incluye conjuntos de calibracion y resultados que permiten estudiar el impacto de la cuantizacion en tareas de razonamiento y eleccion forzada.
- Comparacion de linajes "abliterated" frente a modelos alineados: util para estudiar como las modificaciones de refusal del modelo base afectan al comportamiento en tareas de formato directo y cuestionarios.
- Prototipado de asistentes conversacionales con formato de respuesta controlado: aunque con rendimiento degradado, permite validar pipelines de inferencia con llama-server, MLX u OpenVINO antes de migrar a un modelo base mas fiable.

## Benchmarks y rendimiento

Los unicos datos disponibles son las mediciones piloto locales del autor, realizadas sobre la build GGUF Q4_K_M servida con llama-server (version 1.0.0-dev, build 1, commit ad9d9e8). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Medicion piloto local | Denso (base) | Esta release |
|---|---:|---:|
| Tareas Pi superadas / 3 | 1 | 1 |
| Cuestionario civico correcto / 14 | 9 | 4 |
| Respuestas directas en formato de eleccion forzada / 14 | 9 | 4 |
| Llamadas Pi validas | 12 | 11 |

| Regla de publicacion (fijada antes del entrenamiento) | Inicio | Esta release | Resultado |
|---|---:|---:|---|
| Mas tareas Pi retenidas superadas que el inicio sin entrenar | 1/3 | 1/3 | FAIL |
| Al menos una tarea resuelta editando y luego probando | — | 0 | FAIL |
| Cuestionario civico correcto no inferior | 9 | 4 | FAIL |
| Respuestas directas no inferiores | 9 | 4 | FAIL |

Nota del autor: las filas de cuestionario subestiman el rendimiento porque el razonamiento no se desactivo durante la medicion, por lo que 5 de 14 respuestas (modelo denso) y 10 de 14 respuestas (esta release) volvieron vacias al consumirse el presupuesto de 128 tokens en razonamiento oculto. La fila de tareas Pi no se ve afectada. El rendimiento observado de extremo a extremo en respuestas civicas abiertas fue de 17,717 tokens generados por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q4_K_M, aproximadamente 1,5-2 GB de pesos; con safetensors en FP16, alrededor de 5 GB. La VRAM total depende del contexto y del backend.
- GPUs recomendadas: cualquier GPU con 8 GB o mas para FP16 (RTX 3060/4060, RTX 4090, A100, H100); para Q4_K_M basta con 4 GB de VRAM o incluso CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs consumer modernas con 6-8 GB de VRAM, y en CPU con llama.cpp.
- Opciones de despliegue: transformers (`transformers serve`), llama.cpp / llama-server (build usada en las mediciones), TGI (tag text-generation-inference), MLX (variante MLX-4bit) y OpenVINO (variante OpenVINO).
- Latencia y throughput: el autor reporta 17,717 tokens generados por segundo de extremo a extremo en respuestas civicas abiertas con Q4_K_M sobre llama-server. No se dispone de datos de latencia por token ni de throughput en otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas Pi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc | 2,52B | no disponible | 1/3 tareas Pi; 4/14 cuestionario | no disponible | Hugging Face |
| insraq/MiniCPM5-2B-heretic-abliterated (base) | ~2,5B | no disponible | 1/3 tareas Pi; 9/14 cuestionario; 12 llamadas validas | no disponible | Hugging Face |
| Otros modelos MiniCPM5-2B de la familia | ~2,5B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks de alternativas de la misma categoria en la informacion proporcionada. El modelo base obtiene mejores resultados en cuestionario civico y respuestas directas, y un numero ligeramente superior de llamadas Pi validas, por lo que es la opcion recomendada por el propio autor.

## Limitaciones y advertencias

- La puerta de publicacion ha fallado: el ajuste no mejora al modelo base en las tareas objetivo y degrada el rendimiento en cuestionario civico y respuestas directas (de 9 a 4 sobre 14 en ambas metricas).
- El modelo base es la opcion mas segura segun el autor; esta release se publica unicamente para inspeccion del resultado.
- Las mediciones son pilotos pequenos (3 tareas Pi, 14 preguntas de cuestionario) y no establecen neutralidad politica general, capacidad de codigo general ni comportamiento de rechazo global.
- El modo de razonamiento (etiquetas think) puede consumir el presupuesto de tokens y devolver respuestas vacias si no se desactiva; el autor recomienda `--reasoning off` al servir el modelo.
- El linaje "heretic-abliterated" implica modificaciones de alineacion y refusal heredadas del modelo base, con posibles implicaciones eticas y de seguridad en produccion.
- Licencia no disponible: el autor remite a las tarjetas del modelo base y de los datasets; es necesario verificar los terminos antes de cualquier uso comercial.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar su uso en conversaciones de contexto largo sin verificacion previa.
- Riesgo de alucinacion: inherente a modelos de 2,5B, agravado por el deterioro medido en tareas de eleccion forzada.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF
- Variante MLX-4bit: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO
- Modelo base: https://huggingface.co/insraq/MiniCPM5-2B-heretic-abliterated
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Dataset NousResearch/arete-data-pairs: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset harness-hub/termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset ai-and/termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
