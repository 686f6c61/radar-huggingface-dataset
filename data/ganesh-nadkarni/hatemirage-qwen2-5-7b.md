# Ganesh-Nadkarni/hatemirage-Qwen2.5-7B

## Resumen

HateMirage-Qwen2.5-7B es un adaptador LoRA entrenado con QLoRA sobre Qwen/Qwen2.5-7B-Instruct, desarrollado por Ganesh-Nadkarni para la tarea compartida HateMirage de ICON 2026. El modelo genera tres anotaciones estructuradas sobre comentarios de odio basados en narrativas falsas o desmentidas (faux hate) en ingles y texto code-mixed hindi-ingles: el objetivo del comentario (Target), el motivo subyacente (Intent) y su posible consecuencia social (Implication). Un unico adaptador cubre los tres campos, seleccionados mediante la instruccion del prompt.

El repositorio contiene unicamente los pesos del adaptador (unos 173 MB), no el modelo base. Se trata de un modelo de comparacion: fue entrenado con exactamente la misma receta que el adaptador Mistral-7B del mismo autor y obtuvo puntuaciones inferiores en todos los campos sobre el split de validacion local, por lo que no se uso para el envio final a la competicion. Su interes es, por tanto, como referencia metodologica y como artefacto reproducible para investigacion sobre deteccion de discurso de odio en contextos multilingues y code-mixed.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct y su ventana de contexto, aunque el entrenamiento se realizo con una longitud maxima de 768 tokens. La licencia Apache 2.0 permite uso comercial, si bien el modelo esta disenado especificamente para anotacion de faux hate y no como un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre Qwen2.5-7B-Instruct |
| Parametros totales | 7.655.986.688 (modelo base); 40.370.176 entrenables en el adaptador (0,53 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; entrenamiento con maximo de 768 tokens |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 con doble cuantizacion (BitsAndBytes); adaptador en safetensors |
| Idiomas soportados | Ingles (en) e hindi-ingles code-mixed (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se descarga aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.656 millones de parametros. La tecnica de ajuste es QLoRA: el modelo base permanece congelado en 4-bit NF4 con doble cuantizacion y se entrenan modulos LoRA con r = 16, alpha = 32 y dropout de 0,05 sobre las proyecciones down_proj, gate_proj, k_proj, o_proj, q_proj, up_proj y v_proj. El entrenamiento uso el split etiquetado de HateMirage: de las 3.162 filas totales, 316 (10 %, semilla 42) se reservaron para validacion y las 2.846 restantes generaron 8.538 ejemplos de entrenamiento (hasta uno por campo y comentario). La perdida se calculo unicamente sobre los tokens de respuesta, con los tokens del prompt enmascarados y longitud maxima de 768 tokens.

La optimizacion consistio en 1 epoca (534 pasos), batch por dispositivo de 2 con 8 pasos de acumulacion (batch efectivo 16), tasa de aprendizaje 2e-4 con decaimiento lineal, AdamW 8-bit paginado, fp16 y gradient checkpointing. Todo el entrenamiento se ejecuto en una sola GPU de Google Colab en aproximadamente 2 horas y 2 minutos. El formato de prompt es fijo (introduccion mas instruccion por campo mas el comentario) y el autor advierte que anadir ejemplos few-shot o contexto recuperado degrada las puntuaciones. Cargar el adaptador sobre un modelo base distinto no produce error pero genera texto degenerado.

## Capacidades

- Generacion de anotaciones estructuradas de faux hate: extraccion del Target (entidad o entidades objetivo, separadas por comas si hay varias), descripcion del Intent en una frase y de la Implication en una frase.
- Procesamiento de texto code-mixed hindi-ingles, habitual en redes sociales de la India.
- Un unico adaptador conmutable entre los tres campos mediante la instruccion del prompt, sin necesidad de pesos separados.
- Generacion determinista configurable (do_sample=False en el ejemplo de la model card) para anotacion reproducible.
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct (generacion de texto, conversacion, instrucciones), aunque el ajuste LoRA las especializa hacia la tarea de anotacion.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento extendido en el adaptador.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede anotar comentarios sospechosos de odio basado en narrativas falsas con el objetivo, el motivo y la consecuencia social, facilitando la revision humana priorizada por gravedad.
- Investigacion en ciencias sociales y comunicacion: permite anotar a escala corpus de comentarios sobre desinformacion y discurso de odio, generando variables estructuradas (Target, Intent, Implication) para analisis cuantitativo.
- Monitorizacion de campanas de desinformacion: al identificar el objetivo y la narrativa implicita, ayuda a detectar patrones coordinados de faux hate dirigidos a grupos concretos.
- Sistemas de alerta temprana en redes sociales en hindi-ingles: su soporte de code-mixed lo hace adecuado para moderar comunidades donde el ingles y el hindi se mezclan, un escenario poco cubierto por modelos genericos.
- Anotacion asistida en proyectos de etiquetado: como preanotador que reduce el coste de anotacion humana en tareas de tres campos, con revision posterior por anotadores.
- Reproducibilidad de la tarea compartida ICON 2026: sirve como linea base publica y comparativa frente al adaptador Mistral-7B del mismo autor para quienes quieran replicar o mejorar los resultados.
- Filtrado previo en pipelines de datasets: descartar o marcar comentarios de odio con narrativas falsas antes de usarlos en entrenamiento de otros modelos.

## Benchmarks y rendimiento

Resultados sobre el split de validacion local (316 comentarios nunca usados en entrenamiento). La metrica de la tarea es la media de similitud Sentence-BERT y ROUGE-L F1; Task A corresponde a Target y Task B a la media de Intent e Implication.

| Campo | SBERT | ROUGE-L F1 | Overall |
|---|---|---|---|
| Target (Task A) | 0,8059 | 0,7172 | 0,7616 |
| Intent | 0,7320 | 0,4637 | 0,5978 |
| Implication | 0,6503 | 0,3215 | 0,4859 |
| Task B (media de Intent e Implication) | - | - | 0,5419 |

Resultados reportados por la plataforma de la tarea compartida sobre el conjunto de validacion con etiquetas ocultas:

| Campo | SBERT | ROUGE-L F1 | Overall |
|---|---|---|---|
| Task A (Target) | 0,82 | 0,71 | 0,76 |
| Task B (Intent + Implication) | - | - | No disponible |

El autor indica que este adaptador obtuvo puntuaciones inferiores al adaptador Mistral-7B en todos los campos del split local, pero no se incluyen las cifras concretas de esa comparacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con el base en 4-bit NF4 y el adaptador en fp16, el modelo completo ocupa aproximadamente 4-5 GB de VRAM; en fp16 completo, en torno a 15-16 GB.
- GPU recomendadas: cualquier GPU con 16 GB o mas para fp16 (RTX 4090, A100, H100); con cuantizacion 4-bit cabe en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 3070, RTX 4060 Ti).
- Cabe en GPU consumer: si, tanto en 4-bit como en fp16 en tarjetas de gama alta.
- Opciones de despliegue: transformers con PEFT y BitsAndBytes (metodo documentado en la model card); tambien es posible fusionar el adaptador en el base y servir con vLLM, TGI o llama.cpp tras conversion a GGUF, aunque estas rutas no estan documentadas por el autor.
- Latencia y throughput: no disponibles. El entrenamiento completo se ejecuto en una GPU de Colab en unas 2 horas y 2 minutos, dato que no informa sobre inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HateMirage-Qwen2.5-7B (este) | 7,66 B (0,53 % entrenable) | No disponible (entrenamiento a 768 tokens) | QLoRA sobre Qwen2.5-7B-Instruct | Apache 2.0 | Hugging Face, 82 descargas |
| HateMirage-Mistral-7B-QLoRA | 7 B (aprox.) | No disponible | QLoRA sobre Mistral-7B-Instruct-v0.3 | No disponible | Hugging Face (modelo final del autor) |
| Qwen2.5-7B-Instruct (base) | 7,66 B | 32.768 tokens (ampliable) | Transformer denso con RLHF | Apache 2.0 | Hugging Face |

El adaptador Mistral-7B del mismo autor supero a este modelo en todos los campos del split local segun la model card, pero no se publican las cifras exactas en la informacion disponible. No se dispone de comparaciones con otros sistemas de la tarea compartida HateMirage.

## Limitaciones y advertencias

- Es un modelo de comparacion: no fue el envio final del autor y rindio por debajo del adaptador Mistral-7B en todos los campos evaluados.
- El adaptador solo funciona correctamente sobre Qwen/Qwen2.5-7B-Instruct; cargarlo sobre otro base no da error pero produce texto degenerado.
- El formato de prompt es estricto: anadir ejemplos few-shot o contexto recuperado degrada las puntuaciones segun los experimentos del autor.
- Las puntuaciones dependen de un post-procesado especifico: Intent e Implication se recortan a las dos primeras frases y cada token de Target se ajusta a la cadena mas cercana entre las 712 vistas en entrenamiento (similitud de cadena con umbral 0,72). Sin ese post-procesado los resultados no son directamente comparables.
- El campo Implication es el mas debil (ROUGE-L F1 de 0,3215), lo que refleja la dificultad de predecir consecuencias sociales y un mayor riesgo de respuestas genericas o alucinadas.
- Cobertura linguistica limitada a ingles e hindi-ingles; no se documenta rendimiento en otras lenguas ni en variantes code-mixed distintas.
- Entrenado con solo 2.846 comentarios y 1 epoca, lo que limita la generalizacion a dominios o plataformas distintas del corpus HateMirage.
- Riesgo de sesgo heredado del corpus de entrenamiento y del modelo base; no se documentan evaluaciones de sesgo ni de robustez adversarial.
- Aunque la licencia es Apache 2.0, el uso en produccion para moderacion debe acompanarse de revision humana por la sensibilidad del dominio y el riesgo de falsos positivos y negativos.
- No se documentan resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ganesh-Nadkarni/hatemirage-Qwen2.5-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Adaptador Mistral-7B complementario: https://huggingface.co/Ganesh-Nadkarni/hatemirage-mistral-7b-qlora
- Repositorio de codigo (entrenamiento, inferencia y evaluacion): https://github.com/GANESH-NADKARNI/HATEMIRAGE-ICON-2026
- Paper de referencia citado en los tags: arXiv:2603.02684 (referencia incluida en los metadatos del repositorio; no se dispone de URL verificada en la informacion proporcionada)
