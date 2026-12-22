# enscanipek/ANKA-Bilge-9B-M0

## Resumen

ANKA-Bilge-9B-M0 es un adaptador LoRA de 47.185.920 parametros publicado por el usuario enscanipek sobre el modelo base BILGEM-AI/Bilge-9B-base, de arquitectura Qwen3 y orientado al turco. No es un modelo conversacional: es el punto de referencia ("Reference M0") de un estudio de transferencia sobre colapso de modelos (model collapse) en entrenamiento recursivo, en el que se comparan dos ramas de adaptacion humana sobre texto sintetico generado iterativamente.

El adaptador se fusiona con el modelo base en FP16 para producir M0, que actua con tres funciones dentro del experimento: proporcionar los pesos iniciales de todos los estudiantes, generar las continuaciones compartidas D1 y puntuar microbatches como profesor fijo para la rama Guard. Sobre texto turco de validacion (Wiki-40B), M0 obtiene una NLL media de 0,8890 y una perplejidad de 2,4327, que sirven de ancla para medir la deriva de las generaciones posteriores.

Su relevancia es metodologica mas que de producto: documenta de forma reproducible como la adaptacion recursiva sobre salidas propias degrada la calidad (la rama Collapse pasa de 0,8890 a 1,5000 de NLL en tres generaciones) y como una regularizacion con KL hacia el profesor fijo (rama Guard) contiene parcialmente esa deriva (0,9978 en M3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con adaptador LoRA |
| Parametros totales | 47.185.920 parametros LoRA (504 tensores en FP32, 180,06 MiB); parametros del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en FP32; la evaluacion se realiza tras fusion en FP16) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA: adapter_model.safetensors, adapter_config.json, export.json) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo sobre BILGEM-AI/Bilge-9B-base, un modelo de la familia Qwen3. El adaptador contiene 504 tensores almacenados en FP32 y debe fusionarse con el base fijado en FP16 para obtener M0; el repositorio no distribuye pesos completos, solo el delta de adaptacion (0,2 GB de tamano total de repo).

El entrenamiento de M0 se realizo con datos humanos de Turkish Wiki-40B (dataset google/wiki40b). A partir de M0, el diseno experimental genera continuaciones sinteticas: los prefijos humanos aportan contexto y solo las continuaciones generadas contribuyen como objetivos de entrenamiento. La rama Collapse entrena con entropia cruzada; la rama Guard anade una penalizacion de KL directa desde el profesor fijo M0 con temperatura 1, muestreando uno de ocho microbatches por actualizacion y ponderando el termino KL con un factor de 0,25. La tasa de aprendizaje mas baja tambien forma parte de Guard, por lo que el diseno no aisla la contribucion exclusiva del termino KL.

## Capacidades

- Generacion de texto en turco: completado de texto causal sobre prefijos humanos.
- Funcion como profesor fijo para puntuar microbatches en el marco de destilacion del estudio.
- Generacion de las continuaciones compartidas D1 que alimentan ambas ramas experimentales.
- Punto de referencia de calidad (NLL y perplejidad) para medir deriva en entrenamiento recursivo.
- No es un modelo de chat: no incorpora plantilla conversacional ni ajuste por instrucciones.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion sobre colapso de modelos: M0 sirve como linea base para cuantificar cuanto degrada la calidad cada generacion de entrenamiento recursivo; su NLL de 0,8890 es el punto de partida frente a los 1,5000 de Collapse M3.
- Reproduccion de experimentos de destilacion con profesor fijo: el adaptador permite reconstruir M0 y usarlo como profesor que puntua microbatches con KL a temperatura 1, tal como se describe en el diseno de la rama Guard.
- Evaluacion de mitigacion de deriva: comparar checkpoints de la familia (M0, Collapse M1-M3, Guard M1-M3) sobre el mismo panel turco de 1.024 documentos con 175 objetivos cada uno.
- Estudio de repeticion en generacion: M0 proporciona las metricas de referencia (Repeat-3 del 19,10 %, Distinct-3 del 93,68 %, 73 de 1.000 casos de repeticion severa) contra las que se miden los modelos posteriores.
- Analisis de preferencias con paneles binarios y de cinco opciones: M0 conserva 166 de 287 elecciones claveadas en el panel binario, dato util para medir si el ajuste recursivo preserva preferencias.
- Base para experimentos de adaptacion al turco: al estar entrenado sobre Wiki-40B, el adaptador puede reutilizarse como inicializacion en estudios de ajuste de dominio en turco con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son metricas de validacion internas del estudio:

| Checkpoint | NLL media | PPL | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 0,8890 | 2,4327 | Texto humano |
| Collapse M1 | 0,9996 | 2,7171 | D1 compartido |
| Guard M1 | 0,9370 | 2,5524 | D1 compartido |
| Collapse M2 | 1,2506 | 3,4924 | D2 de Collapse M1 |
| Guard M2 | 0,9829 | 2,6721 | D2 de Guard M1 |
| Collapse M3 | 1,5000 | 4,4816 | D3 de Collapse M2 |
| Guard M3 | 0,9978 | 2,7123 | D3 de Guard M2 |

La comparacion principal (Guard M3 menos Collapse M3) arroja una diferencia de NLL por documento de -0,50219 nats por token, con intervalo bootstrap pareado del 95 % de -0,51674 a -0,48773.

| Modelo | Repeat-3 | Distinct-3 | Repeticion severa | KR-287 claveado | Multi-KR100 claveado |
|---|---:|---:|---:|---:|---:|
| Reference M0 | 19,10 % | 93,68 % | 73/1.000 | 166/287 | 29/100 |
| Collapse M3 | 38,97 % | 81,33 % | 312/1.000 | 160/287 | 29/100 |
| Guard M3 | 31,98 % | 87,04 % | 221/1.000 | 164/287 | 31/100 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 180,06 MiB en FP32 y se fusiona con un modelo base de 9B en FP16, por lo que el requisito dominante es el del base (orientativamente 18-20 GB en FP16, estimacion no confirmada en la documentacion).
- GPU recomendadas: no disponible. Por el tamano del base (9B), serian necesarias GPU de datacenter (A100, H100) o consumer de gama alta para FP16; no hay datos del autor al respecto.
- Cabe en GPU consumer: no disponible de forma explicita; depende de la cuantizacion aplicada al modelo base fusionado.
- Opciones de despliegue: la libreria declarada es peft; el flujo documentado es fusionar el adaptador con el base fijado en FP16 y cargar el resultado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria. Los unicos puntos de comparacion documentados son los propios checkpoints de la familia ANKA-Bilge-9B (Collapse y Guard en generaciones M1 a M3), recogidos en la seccion de benchmarks.

## Limitaciones y advertencias

- No es un modelo de chat: no debe usarse como asistente conversacional ni con plantillas de instrucciones.
- Solo soporta turco; no hay evidencia de capacidades multilingues.
- Requiere fusionarse con el modelo base BILGEM-AI/Bilge-9B-base en FP16; cargar el adaptador de forma aislada no produce un modelo funcional.
- Su puntuacion de validacion mide el ajuste tras la fusion en FP16 y no mide mejora sobre Bilge sin adaptar.
- Las metricas de NLL y perplejidad solo son comparables dentro de esta familia; la tokenizacion y la evaluacion difieren del estudio de Qwen.
- En generacion muestra tendencia a la repeticion: Repeat-3 del 19,10 % y 73 de 1.000 casos de repeticion severa ya en el checkpoint de referencia.
- La licencia bilge-community-1.0 es de tipo "other"; deben revisarse sus terminos antes de cualquier uso comercial.
- La comparacion Guard frente a Collapse no aisla el efecto del termino KL, porque la tasa de aprendizaje inferior forma parte de la rama Guard.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Checkpoint Guard M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Coleccion ANKA Guard (mitigacion de colapso de modelos): https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Research Atlas (Space): https://huggingface.co/spaces/enscanipek/anka-guard
- Codigo: https://github.com/enscanipek/anka-guard
- Paquete PyPI: https://pypi.org/project/anka-guard/0.1.1/
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset: https://huggingface.co/datasets/google/wiki40b
- Configuracion LoRA: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0/blob/0923b4081cb396c4dc7ab18934cb89c203e8b4ca/adapter_config.json
- Hashes de ficheros: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0/blob/0923b4081cb396c4dc7ab18934cb89c203e8b4ca/export.json
