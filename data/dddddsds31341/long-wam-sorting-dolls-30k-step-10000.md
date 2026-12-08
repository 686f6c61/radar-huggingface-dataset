# dddddsds31341/Long-WAM-Sorting-Dolls-30k-Step-10000

## Resumen

Long-WAM Sorting Dolls — step 10,000 es un checkpoint de inferencia para robótica de manipulación, publicado por el usuario dddddsds31341 en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base Efficient-Large-Model/Long-WAM-YAM, orientado a una tarea concreta: colocar cinco munecas rusas en fila, de pie y ordenadas de menor a mayor de izquierda a derecha. El modelo se distribuye como pesos de evaluacion en formato PyTorch (model.pt) y no como un modelo de lenguaje general.

El interes de esta ficha es acotado: no es un modelo conversacional ni un LLM, sino una politica visuomotora entrenada sobre demonstrations reales de robot (100 demostraciones, 168.126 fotogramas) y pensada para ser ejecutada dentro del stack de codigo Long-WAM-SIP. Su relevancia radica en que documenta un pipeline completo de entrenamiento e inferencia para tareas de manipulacion con historial largo (P48) y chunking de acciones (32 pasos), lo que resulta util para investigadores que quieran reproducir o adaptar el flujo.

No hay informacion publica sobre arquitectura interna detallada, numero de parametros, contexto o idiomas. La model card solo describe el proceso de entrenamiento, el formato de las acciones y las condiciones de evaluacion, y declara explicitamente que no se reclama ninguna tasa de exito ni rendimiento en held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Long-WAM-YAM; familia Long-WAM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial de observaciones P48 y chunk de acciones de 32 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en BF16 segun entrenamiento) |
| Idiomas soportados | no disponible (instruccion de tarea en ingles) |
| Licencia | other (ver licencia del modelo base) |
| Formato de pesos | PyTorch (model.pt), config.yaml, dataset_stats.json, requirements-sip.txt, code.zip |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Long-WAM-YAM. Lo que si se detalla es el regimen de entrenamiento del ajuste fino: inicializado desde Efficient-Large-Model/Long-WAM-YAM, entrenado sobre el dataset dddddsds31341/sorting-dolls-lerobot (revision Git ffca92aece12b85daac426b1b0474065e1ecf165), compuesto por 100 demostraciones y 168.126 fotogramas. Se usaron cuatro GPU A100, batch de 12 por GPU con acumulacion 1 (batch global 48), learning rate constante de 1e-5, optimizador AdamW con weight decay 0.01, semilla 42 y precision BF16 con ZeRO-1.

La tarea se define con la instruccion "Arrange the five Russian dolls upright in a row from smallest to largest, from left to right". El modelo produce objetivos absolutos de 14 dimensiones (6 articulaciones + pinza por cada brazo), con normalizacion z-score especifica de la tarea y sin recorte de valores normalizados. Las camaras de entrada son top_head, hand_left y hand_right, con layout procesado de 384 x 320, historial P48 y chunk de acciones de 32 pasos. El checkpoint corresponde al paso de optimizador 10.000 y contiene mot, proprio_encoder, step y torch_dtype, sin estado de optimizador, scheduler ni RNG. Para inferencia se requiere ademas el VAE Wan2.2, el codificador de texto UMT5 y el tokenizador, que se distribuyen por separado.

## Capacidades

- Ejecucion de una politica visuomotora de manipulacion robotica para la tarea de ordenar cinco munecas rusas.
- Prediccion de acciones de 14 dimensiones (articulaciones y pinza de ambos brazos) en unidades originales de la pinza.
- Procesamiento de tres camaras simultaneas (top_head, hand_left, hand_right) con resolucion de 384 x 320.
- Uso de historial de observaciones largo (P48) y chunking de acciones de 32 pasos.
- Normalizacion z-score especifica de la tarea con estadisticas incluidas en el repositorio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingue.

## Casos de uso

- Reproduccion de experimentos de manipulacion: cargar model.pt con longwam.inference.load_run_config y load_model, fijando expected_step=10000, para replicar el comportamiento del paso 10.000 sobre el mismo dataset y configuracion.
- Evaluacion comparativa de checkpoints: usar este checkpoint como referencia intermedia frente a otros pasos de entrenamiento del mismo run, manteniendo constantes las estadisticas y el layout de camaras.
- Investigacion en chunking de acciones: analizar el efecto de un chunk de 32 pasos y un historial P48 en la estabilidad de la politica sobre una tarea de ordenacion con cinco objetos.
- Desarrollo de pipelines de robot learning: integrar el modelo en el stack Long-WAM-SIP para validar el flujo completo de carga de configuracion, estadisticas y ejecucion en un entorno simulado o real.
- Estudio de normalizacion de acciones: emplear dataset_stats.json y la normalizacion z-score sin recorte para analizar el impacto en los objetivos de 14 dimensiones.
- Docencia y formacion: utilizar el repositorio como ejemplo documentado de ajuste fino de una politica robotica con cuatro A100, BF16 y ZeRO-1, incluyendo los requisitos de dependencias en requirements-sip.txt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no se reclama tasa de exito ni rendimiento en held-out.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 12,0 GB y el entrenamiento se realizo en BF16 sobre cuatro A100, pero no se especifica el consumo de inferencia.
- GPU recomendadas: no disponible. El entrenamiento uso A100; no hay datos sobre inferencia en otras GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el unico camino documentado es el stack Long-WAM-SIP (extraer code.zip, instalar el checkout de Long-WAM y usar longwam.inference.load_run_config y load_model). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias adicionales: VAE Wan2.2, codificador de texto UMT5 y tokenizador, distribuidos por separado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de robotica comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El checkpoint es de evaluacion: no contiene estado completo para reanudar el entrenamiento (sin optimizador, scheduler ni RNG).
- No se declara ninguna tasa de exito ni rendimiento en held-out; no debe interpretarse como un modelo validado en produccion.
- La tarea esta acotada a ordenar cinco munecas rusas; no se documenta generalizacion a otras tareas u objetos.
- Requiere assets externos (VAE Wan2.2, UMT5 y tokenizador) que no estan incluidos en el repositorio.
- Las rutas de modelo, estadisticas y cache del stack SIP deben adaptarse a la maquina de evaluacion.
- La licencia es "other"; las condiciones de uso comercial dependen de la licencia del modelo base Efficient-Large-Model/Long-WAM-YAM, que debe consultarse.
- El code.zip excluye datasets, checkpoints, assets de modelo, entornos, caches, logs y secretos.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque no es un modelo de lenguaje.
- El repositorio tiene un numero muy bajo de descargas (14) y ningun "like", lo que sugiere escasa validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/dddddsds31341/Long-WAM-Sorting-Dolls-30k-Step-10000
- Modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-YAM
- Dataset: https://huggingface.co/datasets/dddddsds31341/sorting-dolls-lerobot
- Licencia del modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-YAM (seccion de licencia)
