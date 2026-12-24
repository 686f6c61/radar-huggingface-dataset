# AntonDergunov/task-icon-glyph-text-siglip2-base

## Resumen

`task-icon-glyph-text-siglip2-base` es un checkpoint de investigacion del autor AntonDergunov que consiste en la torre de texto de `google/siglip2-base-patch16-256` aumentada con una proyeccion lineal a 1.152 dimensiones y ajustada para emparejar el texto de una tarea de una lista de tareas (to-do) con el pictograma de un icono de Material Symbols. El modelo no necesita modelo de imagen en inferencia: proyecta la descripcion textual de la tarea en el espacio de 2.862 vectores de glifos precalculados y la similitud coseno indica el encaje del icono.

Se emplea como segunda etapa de un pipeline de seleccion de iconos: reordena los 20 mejores candidatos producidos por `task-icon-encoder-e5-large-v2`. El modelo se distribuye como ONNX (pesos fp16, salida fp32) y el repositorio incluye el tokenizador, las matrices de glifos y de la primera etapa, un prior aditivo y un manifiesto con la ponderacion del blend.

Su relevancia es acotada pero tecnica: ocupa 0,6 GB, se ejecuta en CPU con `onnxruntime`, y sirve como pieza de recuperacion texto-a-icono en agentes o planificadores de tareas. Se trata de un checkpoint en investigacion, no de un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de texto de SigLIP 2 base (transformer) con proyeccion lineal a 1152 dimensiones, exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (truncado y padding fijo a 64) |
| Tipos de cuantizacion | ONNX fp16 (pesos) con salida fp32 |
| Idiomas soportados | en, es, ru (entrenamiento de la tarea); otros idiomas dependen del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), tokenizer en JSON (`tokenizers`), matrices en `.npy` |

## Arquitectura y entrenamiento

El componente es la torre de texto de SigLIP 2 base patch16-256, seguida de una transformacion lineal que produce un vector de 1.152 dimensiones no normalizado. Los vectores de glifo contra los que se compara se obtuvieron de la torre de vision de un modelo mayor (SigLIP 2 so400m), cuyos ultimos cuatro bloques de vision se ajustaron sobre la misma tarea; esos vectores se mantienen fijos durante el entrenamiento del modelo aqui descrito.

El entrenamiento es de destilacion: el profesor es la propia torre de texto de SigLIP 2 so400m, y el estudiante aprende su distribucion sobre los 2.862 glifos. Los datos de entrenamiento consisten en los 20 mejores iconos de la primera etapa para cada tarea, con etiquetas graduadas de un juez LLM y listas reordenadas por otro LLM a partir de las imagenes de los glifos, mas 40.000 textos sin etiquetar. La salida es un vector de 1.152 dimensiones que se usa, tras normalizacion, para puntuar los glifos.

## Capacidades

- Recuperacion texto-a-icono: dado el texto de una tarea, devuelve una puntuacion de encaje por cada uno de los 2.862 iconos de Material Symbols.
- Reranker en un pipeline de dos etapas: reordena los 20 candidatos de la primera etapa mediante un blend con peso `w = 0.55` y z-scores calculados dentro de esos 20 candidatos.
- Consulta con jerarquia: acepta `<parent>: <title>` cuando la tarea tiene una cabecera padre, o solo el titulo en caso contrario, sin prefijo.
- Multilingue limitado: entrenado con tareas en ingles, espanol y ruso.
- Uso sin modelo de imagen: solo requiere `onnxruntime`, el tokenizador y las matrices `.npy`.
- Salida no normalizada por el modelo; la normalizacion L2 la aplica el codigo de usuario.

## Casos de uso

- Seleccion de iconos en aplicaciones de tareas: dado un titulo como "Health: Book a dentist appointment", se obtiene el top-k de iconos por coseno contra `bundle/glyph.npy`; encaja por el tamano reducido y la ejecucion en CPU.
- Segunda etapa de un pipeline de recuperacion: si ya se dispone de un ranking inicial (por ejemplo, desde `task-icon-encoder-e5-large-v2`), este checkpoint reordena los 20 primeros mediante el blend descrito en `bundle/manifest.json`.
- Agentes y planificadores que generan interfaces: un agente que compone paneles o listas puede pedir un icono para cada paso; el modelo se ejecuta en CPU sin GPU y con latencia baja por batch pequeno.
- Clasificacion de tareas por pictograma en lotes: con `input_ids` de forma `[batch, 64]`, se pueden codificar muchos textos y multiplicar por la matriz de glifos; adecuado para reetiquetar bases de datos existentes.
- Juguetes o entornos sin GPU: el grafo ONNX en fp16 cabe en memoria de CPU y no requiere CUDA, por lo que sirve en entornos de desarrollo y pruebas.
- Filtrado por confianza: el manifiesto incluye un umbral de confianza que permite descartar selecciones de icono dudosas y recurrir a un valor por defecto.
- Evaluacion comparativa de rerankers: al sustituir el cross-encoder previo, sirve como referencia reproducible con nDCG@5 e hit@1 sobre el conjunto dev de 3.230 tareas.

## Benchmarks y rendimiento

Evaluacion sobre 3.230 tareas dev reservadas, etiquetadas por jueces LLM (etiquetas "silver", no humanas), con el peso del blend elegido en una mitad y puntuado en la otra:

| Configuracion | nDCG@5 | hit@1 |
|---|---:|---:|
| Primera etapa sola | 0.661 | 0.782 |
| + el cross-encoder al que sustituye | 0.678 | 0.810 |
| + este modelo | 0.694 | 0.829 |

El propio autor indica que, en solitario, el modelo es ligeramente mas debil que la primera etapa (nDCG@5 0.655); su funcion es el blend. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el grafo `model_fp16.onnx` con `CPUExecutionProvider` de `onnxruntime` es la via documentada; el repo ocupa 0,6 GB.
- VRAM estimada: no disponible en la informacion proporcionada; al ser un modelo ONNX ejecutable en CPU, no se reportan requisitos de GPU.
- GPU: no disponible; el autor no recomienda ninguna GPU concreta.
- Consumer GPU: no disponible; el modelo esta pensado para ejecutarse sin GPU.
- Despliegue: `onnxruntime` (Python) con el tokenizador de `tokenizers`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el codigo de ejemplo procesa un batch de 1 con entrada fija de 64 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `task-icon-glyph-text-siglip2-base` | no disponible | 64 tokens | Reranker texto-a-icono (2.862 glifos) | Apache 2.0 | Hugging Face, ONNX |
| `task-icon-encoder-e5-large-v2` | no disponible | no disponible | Primera etapa de recuperacion de iconos | no disponible | Hugging Face |
| `task-icon-reranker-mminilm` | no disponible | no disponible | Reranker que este modelo sustituye | no disponible | Hugging Face |

No se dispone de datos comparativos de parametros, contexto ni rendimiento de los modelos alternativos en la informacion proporcionada; las dos alternativas citadas son las que el autor referencia en la model card.

## Limitaciones y advertencias

- Las etiquetas de evaluacion provienen de jueces LLM ("silver") y la recogida de etiquetas humanas sigue en curso.
- Las tareas de entrenamiento estan en ingles, espanol y ruso; en otros idiomas el comportamiento depende del modelo base SigLIP 2.
- En solitario rinde por debajo de la primera etapa (nDCG@5 0.655 frente a 0.661); esta disenado para usarse dentro del blend con peso 0,55.
- Es un checkpoint de investigacion: el autor advierte de que puede ser reemplazado; conviene fijar una revision.
- Tres reglas que fallan sin error: pasar el texto a minusculas, rellenar exactamente a 64 tokens y no enviar mascara de atencion.
- La salida del modelo no esta normalizada; hay que aplicar normalizacion L2 antes de calcular el producto escalar con los glifos.
- Los vectores de glifo estan fijos y derivan de un modelo mayor; no se pueden recomputar con este checkpoint.
- Licencia Apache 2.0 para el modelo, los iconos de Material Symbols (Google) y el modelo base SigLIP 2 (Google).

## Enlaces

- Hugging Face: https://huggingface.co/AntonDergunov/task-icon-glyph-text-siglip2-base
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-256
- Primera etapa del pipeline: https://huggingface.co/AntonDergunov/task-icon-encoder-e5-large-v2
- Reranker sustituido: https://huggingface.co/AntonDergunov/task-icon-reranker-mminilm
- Proyecto agentic-org-planner: https://github.com/anton-dergunov/agentic-org-planner
- Material Symbols: https://fonts.google.com/icons
