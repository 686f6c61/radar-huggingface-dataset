# BurnyCoder/collider-ml-validation-controls

## Resumen

`BurnyCoder/collider-ml-validation-controls` es un repositorio de estados de pesos (checkpoints) en PyTorch publicados por Libor "Burny" Burian (Hypercurious Lab) como controles negativos para un estudio de metodologia de evaluacion en machine learning aplicado a fisica de colisionadores. No es un modelo de lenguaje ni un modelo generativo: es un conjunto de clasificadores de jet-tagging entrenados deliberadamente con asignaciones de etiquetas permutadas (shuffled labels) para medir sesgos de evaluacion, no para producir predicciones utiles.

El modelo subyacente es un clasificador acoplado L-GATr-slim (arquitectura de graph attention sobre jets simulados de Top, sin identificadores extra de particulas), entrenado sobre datos publicados en Zenodo. El repositorio contiene estados tensoriales, configuraciones, registros de medicion y predicciones de ejemplo por cada celda experimental, con dos paneles de validacion (A y B) de 32.000 jets cada uno.

Su relevancia es metodologica: sirve para auditar como se disenan y reportan evaluaciones en ML cientifico, y advierte explicitamente de que los pesos son inadecuados para tagging cientifico o despliegue en produccion. El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | L-GATr-slim acoplado (graph attention transformer sobre jets) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion, no de secuencia de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento, `.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (state dict tensorial) |

## Arquitectura y entrenamiento

El clasificador es un L-GATr-slim acoplado que opera sobre jets de Top simulados, sin identificadores adicionales de particulas. El entrenamiento se realiza con asignaciones de etiquetas permutadas de forma deliberada, de modo que el modelo aprende a ajustarse a ruido etiquetado y permite estudiar como se comportan las metricas de evaluacion ante controles negativos. Cada celda experimental se define por una semilla de entrenamiento y una semilla de permutacion (por ejemplo, `s42_p1337`), y el repositorio guarda estados en los pasos 0, 1000 y 2000, junto con la configuracion, el registro completo de medicion y predicciones de ejemplo.

El diseno experimental separa dos paneles de validacion: el panel A usa los primeros 32.000 jets originales de validacion (31.615 tras filtrado de sensibilidad) y el panel B usa los siguientes 32.000 jets elegibles hasta el indice original 64.418, con descarte de jets cuyo cuadrimomento coincida de forma redondeada con filas de entrenamiento o de validacion previa. El autor advierte de que los eventos subyacentes podrian seguir compartiendose. No se aplica calibracion ni fine-tuning sobre test; las puntuaciones guardadas usan un batching fijo en GPU y un forward en CPU puede diferir por redondeo. Para obtener la probabilidad de clase uno se aplica softmax sobre los dos logits y se toma la columna uno.

## Capacidades

- Clasificacion binaria de jets (Top frente a QCD) sobre datos simulados de colisionadores.
- Generacion de probabilidades crudas por jet en los pasos 0, 1000 y 2000 de cada celda.
- Evaluacion controlada con etiquetas permutadas para estudiar metodologia de validacion.
- Reproduccion de estados tensoriales con verificacion de digest SHA-256.
- Carga en CPU con `torch.load(..., weights_only=True)` y `strict=True`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Auditoria de metodologia de evaluacion: usar los controles negativos para comprobar si un pipeline de evaluacion produce AUC infladas cuando las etiquetas son ruido, comparando el AUC del panel B frente al comportamiento esperado bajo permutacion.
- Docencia en ML cientifico: ilustrar con un caso real de fisica de colisionadores por que un modelo con etiquetas permutadas no debe interpretarse como senal fisica, usando los registros de medicion y las predicciones de ejemplo.
- Validacion de pipelines de reproducibilidad: verificar que el entorno bloqueado y la comprobacion de digest SHA-256 reproducen los estados tensoriales publicados en cada celda.
- Estudios de sensibilidad al filtrado de datos: comparar el panel A completo (32.000 jets) con su version filtrada (31.615) para medir el impacto del filtrado en las metricas.
- Analisis de fuga de datos entre splits: emplear el criterio de coincidencia de cuadrimomento del panel B para detectar solapamientos entre validacion y entrenamiento en conjuntos propios.
- Referencia negativa en benchmarks internos: incluir estos checkpoints como linea base corrupta al comparar clasificadores de jet-tagging reales, de modo que cualquier modelo que no supere claramente el control permutado quede marcado como sospechoso.
- Revision de articulos y tesis: aportar evidencia reproducible de que una decision de test original no puede modificarse por un analisis de seguimiento, tal como documenta el protocolo enlazado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de probabilidades crudas de ejemplo para la celda `validation_c1a_s42_p1337` (fila 0 del panel A, verdad QCD): P(top) = 0,32563 en el paso 0, 0,51200 en el paso 1000 y 0,50163 en el paso 2000, con AUC del panel B marcada como pendiente. No hay cifras de MMLU, HumanEval, GSM8K ni equivalentes, porque el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el ejemplo de carga se ejecuta en CPU con `map_location="cpu"`.
- GPU recomendadas: no disponible; la model card menciona un batching fijo en GPU para las puntuaciones guardadas, sin especificar modelo de GPU.
- Cabe en GPU de consumo: no disponible; el tamano del repo es 0,0 GB y el ejemplo oficial corre en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`), `huggingface_hub.hf_hub_download` y el paquete `collider_ml` del autor (`build_model_phase`, `release_inputs`, `digest`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/collider-ml-validation-controls | no disponible | no disponible | probabilidades de ejemplo; AUC panel B pendiente | no disponible | Hugging Face (0 descargas, 0 likes) |
| Modelos L-GATr de jet-tagging (estudio original) | no disponible | no disponible | no disponible | no disponible | coleccion Hugging Face enlazada por el autor |
| Clasificadores de jet-tagging en Zenodo Top jets | no disponible | no disponible | no disponible | no disponible | Zenodo (dataset) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los pesos estan entrenados con etiquetas permutadas de forma deliberada y son inadecuados para tagging cientifico o despliegue en produccion, segun el propio autor.
- El estudio es de validacion: 1 de 9 ajustes esta congelado y 0 evaluaciones completas; el endpoint fijo esta pendiente y este seguimiento no puede cambiar la decision de test original.
- El panel B puede compartir eventos subyacentes con entrenamiento o validacion previa pese al descarte por coincidencia de cuadrimomento.
- No se aplica calibracion ni fine-tuning sobre test; un forward en CPU puede diferir de las puntuaciones guardadas por redondeo.
- La licencia no esta declarada, por lo que el uso comercial queda sin marco explicito.
- No hay datos de sesgos, alucinacion ni cobertura idiomatica porque el modelo no es de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, lo que limita el soporte de la comunidad.
- Para trabajo de archivo se recomienda fijar una revision inmutable del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-validation-controls
- Protocolo: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/validation-control-protocol.md
- Resultados e intervalos: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/validation-controls.md
- Guia de datos y evidencia: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/controls/README.md
- Codigo de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/src/collider_ml/training/control_fit.py
- Arquitectura y caveats de precision: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Reproducibilidad: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/reproducibility.md
- Estudio original (coleccion): https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Dataset Top jets: https://zenodo.org/records/2603256
