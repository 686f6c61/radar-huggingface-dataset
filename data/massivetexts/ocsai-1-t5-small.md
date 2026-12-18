# massivetexts/ocsai-1-t5-small

## Resumen

Ocsai 1 T5-small es un modelo encoder de 35,3 millones de parámetros derivado de google-t5/t5-small y ajustado por massivetexts para estimar la originalidad de respuestas en inglés a tareas de usos alternativos (alternate uses). Concretamente, recibe un par pregunta-respuesta y devuelve una puntuación continua en una escala aproximada de 1 a 5 que pretende correlacionar con juicios humanos de creatividad. Forma parte del estudio Ocsai 1, del que también existe una variante T5-base.

El modelo resuelve un problema muy concreto: la evaluación automática de pruebas de pensamiento divergente, donde tradicionalmente se usaban métricas de distancia semántica y ahora se emplean modelos de lenguaje ajustados como regresores. Su relevancia práctica radica en que es extremadamente pequeño (0,2 GB de repositorio, 35,3 M de parámetros), se exporta a ONNX y está pensado para ejecutarse íntegramente en el navegador mediante Transformers.js, de modo que las respuestas evaluadas no salen del equipo del usuario.

No es un modelo generativo ni un asistente conversacional: es un regresor de un solo valor por fila, con una ventana de contexto de 512 tokens y entrenado únicamente con datos en inglés. Su utilidad está acotada a la tarea de puntuación de creatividad para la que fue ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (T5-small encoder) con masked mean pooling y cabeza lineal de regresión |
| Parametros totales | 35,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado explícito) |
| Tipos de cuantizacion | FP32 y INT8 dinámica por tensor con signo (MatMul y Gather) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); checkpoint PyTorch referenciado en la model card; tokenizer.json propio |

## Arquitectura y entrenamiento

El modelo parte del encoder de google-t5/t5-small (revisión df1b051c49625cf57a3d0d8d3863ed4d13564fe4) y le añade un pooling de media enmascarado seguido de una cabeza lineal inicializada en la media del conjunto de entrenamiento. La salida es un único valor `score` por fila, con el offset de la media de entrenamiento ya incorporado en el grafo ONNX. El `model_type` del config está deliberadamente sin registrar para que `AutoModel` de Transformers.js use su cargador genérico de encoder.

El ajuste se realizó sobre el split de entrenamiento de prompts familiares del estudio Ocsai 1, con pérdida de error cuadrático medio, AdamW (learning rate 3 × 10⁻⁴, batch efectivo 64, gradient clipping 1.0, semilla 987) y actualización de todos los parámetros. Se seleccionó el checkpoint con menor error de validación tras 1.512 actualizaciones (6 épocas), entrenado en un Apple M6 Mac mini. El export ONNX (opset 17) reproduce las predicciones de PyTorch con una diferencia máxima de 4 × 10⁻⁶ en las 3.030 respuestas del test de prompts familiares, y la variante INT8 mantiene r = 0,757 con una diferencia media absoluta de 0,047 respecto a FP32. En Chromium headless con Transformers.js 3.8.1 (WASM monohilo) los IDs de token coincidieron con Python en 32 de 32 respuestas muestreadas y las puntuaciones FP32 coincidieron con onnxruntime.

## Capacidades

- Regresión de originalidad: devuelve una puntuación continua (no acotada, puede salir ligeramente fuera de 1–5) para un par pregunta-respuesta en inglés.
- Formato de entrada específico: `autscore question: {question} </s> response: {response} </s>`, con limpieza de los caracteres `. ; : ! ' ? , " ( ) [ ]` y truncado a 512 tokens.
- Ejecución en navegador mediante Transformers.js 3.8.1 (`AutoTokenizer` + `AutoModel`, dtype `fp32` o `q8`) y en Python vía onnxruntime con el `tokenizer.json` del repositorio.
- No soporta generación de texto, tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No tiene capacidades multimodales (ni visión ni audio).
- Multilingüe: no; únicamente inglés.
- Integración prevista en la página de puntuación en navegador de Open Creativity Scoring (openscoring.du.edu).

## Casos de uso

- Evaluación automática de pruebas de pensamiento divergente en investigación psicológica: el modelo puntúa respuestas de participantes a tareas de usos alternativos y permite sustituir o complementar la codificación manual por jueces humanos, con una correlación de r = 0,757 en prompts familiares.
- Puntuación en el navegador sin fuga de datos: al ejecutarse con Transformers.js en WASM, las respuestas de los sujetos nunca salen del equipo, lo que facilita cumplimiento de requisitos de privacidad en estudios con participantes.
- Investigación educativa y evaluación formativa: un docente o investigador puede puntuar baterías de respuestas de alumnos a preguntas de creatividad y obtener una métrica cuantitativa reproducible con coste computacional mínimo.
- Filtrado y priorización de respuestas en estudios a gran escala: dado su tamaño (35,3 M de parámetros) y su ejecución en CPU, permite procesar miles de respuestas por lotes antes de una revisión humana selectiva.
- Integración en pipelines de investigación reproducibles: el export ONNX con SHA256SUMS y la verificación frente a PyTorch permiten fijar versiones exactas en cuadernos y scripts de análisis.
- Comparación de métodos de scoring: al existir la variante T5-base del mismo estudio (r = 0,756 en prompts familiares, 0,47 en no vistos), el modelo small sirve como línea base ligera para contrastar coste y precisión en experimentos de evaluación de creatividad.
- Aplicaciones de evaluación de creatividad en productos o plataformas educativas: puede incrustarse como componente de puntuación en formularios web que recojan respuestas abiertas y devuelvan una estimación inmediata de originalidad.

## Benchmarks y rendimiento

Datos publicados en la model card (correlación de Pearson frente a valoraciones humanas de originalidad, de una única ejecución de entrenamiento):

| Conjunto de test | r | r dentro de fuente y prompt | MAE | RMSE |
|---|---:|---:|---:|---:|
| Prompts familiares (3.030 respuestas retenidas de los 21 prompts de entrenamiento) | 0,757 | 0,686 | 0,445 | 0,587 |
| Prompts no vistos (3.390 respuestas a 5 prompts nunca vistos en entrenamiento) | 0,414 | 0,379 | 0,803 | no disponible |

Nota de la model card: la fila de prompts no vistos proviene de un ajuste separado sobre el split de entrenamiento de prompts no vistos, con los mismos ajustes y número de actualizaciones; ese ajuste no está en el repositorio. Para comparar, la variante archivada T5-base obtuvo r = 0,756 en prompts familiares y r = 0,47 en prompts no vistos. La cuantización INT8 mantiene r = 0,757 en las 3.030 respuestas del test de prompts familiares, con diferencia media absoluta de 0,047 y máxima de 0,39 frente a FP32.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo tiene 35,3 M de parámetros (aproximadamente 140 MB en FP32 y unos 35 MB en INT8), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU, en Apple Silicon y en navegador con WASM. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo, incluidos portátiles integrados.
- Opciones de despliegue: Transformers.js 3.8.1 en navegador (WASM, monohilo) con dtype `fp32` o `q8`; onnxruntime en Python cargando `onnx/model.onnx` y el `tokenizer.json` del repositorio. No está pensado para vLLM, TGI ni llama.cpp, ya que no es un modelo generativo.
- Latencia y throughput estimados: no se han publicado cifras concretas de latencia o throughput en la información disponible; el entrenamiento se realizó en un Apple M6 Mac mini y la verificación en Chromium headless con Transformers.js 3.8.1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (r en prompts familiares / no vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocsai 1 T5-small (este modelo) | 35,3 M | 512 tokens | 0,757 / 0,414 | Apache 2.0 | Hugging Face, ONNX, Transformers.js |
| Ocsai 1 T5-base | no disponible en la información proporcionada | no disponible | 0,756 / 0,47 | no disponible en la información proporcionada | Hugging Face (massivetexts/ocsai-1-t5-base) |
| google-t5/t5-small (base) | 60 M (T5-small estándar) | 512 tokens | no aplica (no es regresor de creatividad) | Apache 2.0 | Hugging Face |

La comparación directa más relevante es con la variante T5-base del mismo estudio: el modelo small iguala prácticamente la correlación en prompts familiares (0,757 frente a 0,756) con un tamaño mucho menor, aunque queda por detrás en prompts no vistos (0,414 frente a 0,47), que es el escenario más habitual en uso real según la propia model card.

## Limitaciones y advertencias

- Las puntuaciones son estimaciones de juicios humanos, no medidas objetivas de creatividad; la model card indica explícitamente que el rendimiento en otras tareas, idiomas y poblaciones requiere evaluación separada.
- Caída notable de rendimiento en prompts no vistos (r = 0,414, MAE = 0,803), que según la model card es el caso más frecuente en usos reales.
- Las puntuaciones no están acotadas y pueden caer ligeramente fuera del rango 1–5.
- Entrenado solo en inglés; no hay soporte ni evaluación en castellano ni en otros idiomas.
- Ventana de contexto de 512 tokens con truncado explícito: respuestas o preguntas más largas se recortan.
- Requiere un preprocesado muy específico (prefijo `autscore question:` y `response:`, separador literal `</s>`, eliminación de caracteres de puntuación); no aplicarlo degrada las puntuaciones.
- El `model_type` del config está deliberadamente sin registrar, lo que obliga a usar el cargador genérico de encoder de Transformers.js o a ejecutar el ONNX directamente.
- El ajuste para prompts no vistos no está incluido en el repositorio, por lo que no se puede reproducir ese resultado con los pesos publicados.
- Licencia Apache 2.0 en los pesos ajustados y exports; el modelo base y el tokenizer derivan de google-t5/t5-small, también Apache 2.0.
- No es un modelo generativo: no debe usarse para generación de texto, chat, código ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/massivetexts/ocsai-1-t5-small
- Variante T5-base del mismo estudio: https://huggingface.co/massivetexts/ocsai-1-t5-base
- Modelo base: https://huggingface.co/google-t5/t5-small
- Open Creativity Scoring: https://openscoring.du.edu
- Paper del estudio Ocsai 1: https://doi.org/10.1016/j.tsc.2023.101356
- Materiales del estudio (GitHub): https://github.com/massivetexts/llm_aut_study
