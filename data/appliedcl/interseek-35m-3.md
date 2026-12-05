# appliedCL/interseek-35m-3

## Resumen

InterSeek 35M es un predictor de interacciones entre proteínas (protein-protein interaction, PPI) desarrollado por el usuario appliedCL y publicado en Hugging Face. El modelo determina, a partir de las secuencias de aminoácidos de dos proteínas, si estas interaccionan, un problema clásico de biología computacional con relevancia directa en descubrimiento de dianas y priorización experimental. Técnicamente, es un fine-tuning completo del modelo ESM-2 de 35 millones de parámetros de Meta (esm2_t12_35M_UR50D), al que se añade una cabeza de clasificación de pares basada en el token CLS.

La relevancia del modelo radica en su enfoque metodológico riguroso: se entrena y evalúa sobre la partición gold-standard de Bernett et al., que controla la fuga de homología entre pares de proteínas, un problema conocido que infla artificialmente las métricas en muchos predictores de PPI. Incluye además una evaluación de transferencia cruzada a levadura (S. cerevisiae) mediante el dataset de D-SCRIPT, lo que permite valorar la generalización a otro organismo.

El release actual corresponde a un experimento de semilla única completado (checkpoint seleccionado en la actualización 18.000 de un entrenamiento de tres épocas con 30.600 actualizaciones) y es independiente de un entrenamiento paralelo con el backbone de 650M que, según la model card, sigue en curso. La licencia es MIT y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 (encoder transformer proteico de 12 capas) + cabeza de interaccion CLS |
| Parametros totales | 33.518.687 (33,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens por par (tokenizacion conjunta [CLS] A [EOS] B [EOS]) |
| Tipos de cuantizacion | no disponible (pesos BF16 en entrenamiento; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de secuencias proteicas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder de lenguaje proteico enmascarado ESM-2 en su variante de 35M parametros y 12 capas (esm2_t12_35M_UR50D). Para la tarea de pares, las dos secuencias se tokenizan conjuntamente con el esquema `[CLS] A [EOS] B [EOS]`, con un maximo de 1.024 tokens y dos vistas de ventana por par. Los logits de ambas vistas se agrupan mediante log-mean-exp y, en inferencia, se promedian los logits de los dos ordenes posibles del par antes de aplicar la sigmoide, lo que hace la prediccion invariante al orden de las proteinas.

El entrenamiento combina una perdida de entropia cruzada binaria para la clasificacion del par con un 10 por ciento de peso para el modelado de lenguaje enmascarado (con enmascaramiento del 15 por ciento de los residuos elegibles). Se ajustaron las 12 capas del encoder y la cabeza CLS con AdamW (tasa de aprendizaje 2e-5 para el encoder y 1e-4 para la cabeza, weight decay 0,01, 100 actualizaciones de calentamiento y batch efectivo de 16 pares). La ejecucion uso la semilla 17, precision BF16 y una RTX 4090, con PyTorch 2.8.0+cu128 y Transformers 5.12.1. El checkpoint final se selecciono por AUROC en validacion.

Los datos de entrenamiento proceden de la particion gold-standard de Bernett et al. (Briefings in Bioinformatics, 2024), version corregida 4 publicada en Figshare: 163.192 pares humanos derivados de HIPPIE para entrenamiento (prevalencia de positivos del 50 por ciento), 59.260 pares para validacion (particion Intra0) y 52.048 pares para el test final humano (Intra2). La evaluacion independientes incluye 55.000 pares de S. cerevisiae del benchmark D-SCRIPT (prevalencia del 9,09 por ciento). La model card declara comprobaciones locales de ausencia de identificadores compartidos o secuencias exactas repetidas entre las cuatro particiones de datos.

## Capacidades

- Prediccion de interaccion entre pares de proteinas a partir de sus secuencias de aminoacidos, devolviendo una puntuacion entre 0 y 1.
- Salida invariante al orden de las proteinas del par (promediado de logits de ambos ordenes).
- Umbral de decision predefinido (0,48556941747665405) fijado con MCC sobre validacion humana antes de las pruebas finales.
- Backbone ESM-2 estandar incluido en el subdirectorio `esm2/`, utilizable por separado con la clase `EsmForMaskedLM` de Transformers para tareas de lenguaje proteico enmascarado.
- Script de inferencia propio (`predict.py`) con soporte de CPU, GPU NVIDIA (CUDA) y Apple Silicon (MPS).
- No soporta generación de texto, razonamiento general, codigo, vision ni tool calling: es un modelo de clasificacion especializado en bioinformatica.

## Casos de uso

- Priorizacion de candidatos para experimentos de validacion: tras un cribado de coexpresion o genetica, el modelo puede ordenar pares de proteinas candidatas por puntuacion de interaccion, reduciendo el numero de ensayos de co-inmunoprecipitacion o doble hibridacion a realizar.
- Anotacion funcional de proteinas mal caracterizadas: para una proteina con secuencias conocidas pero interacciones poco documentadas, se puede contrastar contra un panel de proteinas de referencia y obtener hipotesis de interaccion para revision bibliografica posterior.
- Estudios comparativos entre organismos: dado que se incluye una evaluacion de transferencia a levadura, es util como baseline en estudios de generalizacion cross-species de predictores de PPI entrenados con datos humanos.
- Investigacion metodologica sobre fugas de datos: al seguir la particion gold-standard de Bernett et al. y publicar huellas digitales de las particiones y auditoria de datos, sirve como punto de comparacion reproducible para nuevos metodos de prediccion de PPI.
- Integracion en pipelines de bioinformatica: la interfaz por CSV (`sequence_a`, `sequence_b` y `pair_id` opcionales) permite procesar lotes de pares generados por otros scripts sin adaptacion.
- Analisis de redes de interaccion en proyectos de biologia sintetica: las puntuaciones pueden alimentar la construccion de grafos de interaccion candidatos para analisis de topologia y deteccion de modulos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por terceros), obtenidos con el checkpoint fijo y el umbral de validacion humana:

| Test final | AUROC | Average precision | MCC | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| Humano (Bernett HIPPIE Intra2, 52.048 pares) | 0,6800 | 0,6700 | 0,2487 | 0,6091 | 0,6882 |
| Levadura (D-SCRIPT S. cerevisiae, 55.000 pares) | 0,7207 | 0,2269 | 0,1792 | 0,1441 | 0,7674 |

Metricas adicionales, incluyendo el umbral alternativo de 0,5, estan en el fichero `evaluation.json` del repositorio. La propia model card advierte que los resultados de semilla unica no establecen superioridad sobre otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 33,5 millones de parametros en BF16 (unos 0,3 GB de pesos en el repositorio), la carga es trivial para cualquier GPU moderna y el autor confirma ejecucion viable en CPU.
- GPUs recomendadas: el entrenamiento se realizo en una NVIDIA RTX 4090; para inferencia basta cualquier GPU con soporte CUDA o Apple Silicon (MPS).
- Consumer GPUs: sobradamente suficiente; el modelo cabe con holgura en tarjetas de 4 GB o menos.
- Despliegue: el predictor completo requiere la rueda Python incluida en el repositorio (InterSeek 0.3.0) y no es un modelo estandar de Transformers de clasificacion de secuencias; el backbone del subdirectorio `esm2/` si es cargable con `EsmForMaskedLM` de Transformers. Requiere Python 3.10 o posterior y PyTorch con CUDA para GPU NVIDIA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Alternativas en la categoria de predictores de PPI basados en embeddings de ESM-2:

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| InterSeek 35M | 33,5 M | Fine-tuning completo de ESM-2 35M con cabeza CLS de par | MIT | Publico en Hugging Face |
| D-SCRIPT | no disponible | Red profunda sobre embeddings de proteinas, benchmark de referencia en levadura | no disponible | Publico (repositorio original del benchmark) |
| ESM-2 650M (facebook) | 650 M | Backbone de lenguaje proteico preentrenado, sin cabeza de PPI; base de una version InterSeek en curso | no disponible | Publico en Hugging Face |

Nota: la model card no aporta cifras comparativas directas de rendimiento frente a D-SCRIPT u otros predictores, y advierte explicitamente que los resultados de semilla unica no permiten afirmar superioridad.

## Limitaciones y advertencias

- Una puntuacion de interaccion no establece union fisica ni causalidad entre las proteinas; los propios autores indican que las puntuaciones no estan establecidas como probabilidades calibradas de union fisica.
- Los resultados provienen de un experimento de semilla unica y no demuestran superioridad sobre otros metodos existentes.
- Rendimiento desigual en dominios con baja prevalencia de positivos: en el test de levadura (prevalencia del 9,09 por ciento), la precision al umbral fijo cae a 0,1441 pese a un recall de 0,7674, lo que implica una tasa alta de falsos positivos en escenarios desbalanceados; puede requerir recalibrado del umbral por dominio.
- El umbral de decision publicado (0,4855...) fue fijado sobre validacion humana; su transferencia a otros organismos o datasets no esta validada.
- El release de inferencia no incluye los datos de entrenamiento ni los checkpoints del optimizador.
- Los pesos raiz no son un modelo estandar de Transformers de clasificacion de secuencias: requieren la implementacion incluida, lo que limita la interoperabilidad con pipelines genericos de Hugging Face.
- La model card menciona controles de fuga por identificadores y secuencias exactas, pero no una auditoria exhaustiva de homologia global ni de exposicion por preentrenamiento de ESM (el texto queda truncado en la model card), por lo que persiste cierto riesgo de fuga por homologia no auditada.
- Metricas declaradas por el autor, marcadas como no verificadas en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appliedCL/interseek-35m-3
- Modelo base (Meta ESM-2 35M): https://huggingface.co/facebook/esm2_t12_35M_UR50D
- Articulo de Bernett et al. (particion gold-standard): https://doi.org/10.1093/bib/bbae076
- Datos corregidos de Bernett et al. (Figshare v4): https://doi.org/10.6084/m9.figshare.21591618.v4
- Articulo de D-SCRIPT (benchmark de levadura): https://doi.org/10.1016/j.cels.2021.08.010
