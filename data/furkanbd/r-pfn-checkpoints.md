# furkanbd/r-pfn-checkpoints

## Resumen

`furkanbd/r-pfn-checkpoints` es un repositorio de checkpoints de investigación, no un modelo generativo de propósito general. Contiene los pesos entrenados para reproducir los resultados de un artículo sobre *Prior-Data Fitted Networks* (PFN) aplicados a inferencia causal, con especial énfasis en los modelos Do-PFN y en variantes de control de resolución y etiquetado. Lo publica el usuario `furkanbd` y el repositorio ocupa 2,5 GB en total, distribuidos en ficheros individuales de entre 29 MB y 226 MB.

El problema que aborda es la inferencia causal a partir de datos tabulares: estimar efectos causales (intervenciones tipo *do*) sin asumir un modelo paramétrico concreto, sino aprendiendo un prior sobre grafos causales y mecanismos estructurales y aproximando la inferencia bayesiana posterior mediante una red neuronal entrenada con datos simulados. La innovación que sugiere el título del repositorio es el aprendizaje conjunto de mundos factuales y contrafactuales, junto con experimentos de *fixed-SCM* (modelos causales estructurales fijos) en varios *setups*.

Es relevante ahora porque los PFN causales son una línea activa de investigación que compite con métodos clásicos de inferencia causal (DoWhy, EconML, *double machine learning*) y con enfoques de *meta-learning* causal. El repositorio no incluye una model card convencional con arquitectura, contexto o idiomas: es un artefacto de reproducibilidad que remite al repositorio de GitHub del autor para el código de entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo PFN (prior-data fitted network) para datos tabulares; detalles exactos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible (los checkpoints individuales pesan entre 29 MB y 226 MB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`, no se documentan cuantizaciones) |
| Idiomas soportados | no aplica / no disponible (modelo para datos tabulares, no linguistico) |
| Licencia | `other` (licencia no estandar; consultar terminos del autor) |
| Formato de pesos | `.pt` (PyTorch), mas ficheros `.yaml` de configuracion y `MANIFEST.txt` con sumas sha256 |

## Arquitectura y entrenamiento

El repositorio agrupa varias familias de checkpoints. La familia Do-PFN incluye `dopfn2d_joint_step262144.pt` (modelo 2D del articulo), `dopfn1d_J10_step262144.pt` (resolucion emparejada) y `dopfn1d_botharms_step262144.pt` (etiqueta emparejada), todos alrededor de 87-88 MB y entrenados hasta el paso 262144. La familia UWYK incluye variantes 2D, binaria, de resolucion emparejada y de etiqueta emparejada, con checkpoints de 132-168 MB entrenados hasta el paso 50000. La familia CausalPFN-C incluye variantes 1D y 2D, de resolucion emparejada y de etiqueta emparejada, con ficheros de 217-226 MB entrenados hasta el paso 50000.

Ademas, se incluye una inicializacion de *backbone* compartida (`dopfn_backbone_init_s0.pt`, 29 MB) para Do-PFN 262k y fixed-SCM, y una serie de experimentos *fixed-SCM* en cuatro *setups* (natural, setup1, setup2, setup3) con ejecuciones cortas de 10k pasos y ejecuciones largas de 300k pasos (setup3 solo alcanza el paso 40000). El repositorio no documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset; el autor remite al repositorio de GitHub para el codigo y los procedimientos. El titulo indica aprendizaje conjunto de mundos factuales y contrafactuales, lo que sugiere un objetivo de entrenamiento que cubre tanto la prediccion observacional como la intervencional.

## Capacidades

- Estimacion de efectos causales (intervenciones *do*) sobre datos tabulares, en lugar de generacion de lenguaje.
- Aprendizaje *in-context*: el modelo PFN recibe un conjunto de datos de entrenamiento como contexto y produce predicciones sobre consultas, sin reentrenamiento por tarea.
- Manejo de escenarios factuales y contrafactuales de forma conjunta, segun el titulo del repositorio.
- Variantes con control de resolucion y de etiquetado (resolucion emparejada, etiqueta emparejada, ambos brazos) para analisis de ablacion.
- Experimentos con modelos causales estructurales fijos (*fixed-SCM*) en varios *setups*.
- No se documentan capacidades de generacion de texto, codigo, vision, audio, *tool calling* ni agentes; no aplica.

## Casos de uso

- Reproduccion de resultados academicos: cargar los checkpoints y el codigo del repositorio de GitHub para replicar las tablas y figuras del articulo sobre PFN causales.
- Analisis de ablacion de diseno: comparar las variantes de resolucion emparejada y etiqueta emparejada para aislar el efecto de cada decision de entrenamiento en la calidad de la estimacion causal.
- Evaluacion de estimadores causales en datos tabulares: usar los checkpoints como linea base frente a metodos clasicos (regresion ajustada, *propensity score matching*, *double machine learning*) en conjuntos con estructura causal conocida.
- Investigacion en *prior-data fitted networks*: estudiar como el prior sintetico sobre SCM afecta a la calibracion de las predicciones intervencionales.
- Desarrollo de metodos de inferencia causal *in-context*: partir de estos pesos como inicializacion para nuevos experimentos con priors distintos.
- Docencia y formacion: ilustrar el paradigma PFN aplicado a causalidad con artefactos pequenos (29-226 MB) que caben en un portatil, sin necesidad de infraestructura de GPU grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo y al repositorio de GitHub para las metricas, pero no incluye tablas numericas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints individuales pesan entre 29 MB y 226 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (incluso en CPU para los modelos mas pequenos).
- GPU recomendadas: no se especifican; por tamano, una RTX 3060 o superior es mas que suficiente. Para entrenamiento desde cero o *fine-tuning* se requeriria una GPU de mayor capacidad, no documentada.
- Cabe en GPU consumer: si, en todas las gamas actuales, dado el tamano de los pesos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser pesos PyTorch `.pt` para un modelo tabular, el despliegue se hace cargando los tensores con PyTorch y el codigo del repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de checkpoint | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `furkanbd/r-pfn-checkpoints` (este) | PFN causal, checkpoints de investigacion | 29-226 MB por fichero | no disponible | `other` | Hugging Face (repo de 2,5 GB) |
| Do-PFN (Robertson et al., 2025) | PFN causal | no disponible | no disponible | no disponible | GitHub `jr2021/Do-PFN` |
| UWYK (Reuter et al., 2026) | PFN causal sobre grafos | no disponible | no disponible | no disponible | GitHub `ArikReuter/Graphs4CausalFoundationModels` |
| CausalPFN (Balazadeh et al., 2025) | PFN causal en dos etapas | no disponible | no disponible | no disponible | Hugging Face `vdblm/causalpfn` |

Los tres modelos de comparacion son los que el propio repositorio identifica como evaluados en el articulo; los checkpoints originales no se rehostean aqui y deben descargarse de sus releases respectivos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; cualquier uso en ese sentido es un error de categoria.
- La licencia es `other`, no estandar; es imprescindible revisar los terminos del autor antes de cualquier uso, incluido el comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto en la informacion disponible; al tratarse de un modelo estadistico sobre datos tabulares, los sesgos dependeran del prior sintetico de entrenamiento y de la distribucion de los datos de entrada.
- Los checkpoints estan pensados para reproducir experimentos de investigacion; no hay evidencia de validacion en produccion ni de robustez fuera de las distribuciones simuladas del articulo.
- El repositorio mezcla checkpoints de varias familias y pasos de entrenamiento; es facil cargar el fichero equivocado. Se recomienda verificar las sumas sha256 contra `MANIFEST.txt`.
- Algunas ejecuciones *fixed-SCM* estan incompletas (setup3 llega solo al paso 40000 frente a los 300000 de los demas *setups*), lo que puede sesgar comparaciones.
- No se proporcionan datos de arquitectura, contexto ni idiomas; la ficha no puede completarse en esos campos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furkanbd/r-pfn-checkpoints
- Do-PFN (Robertson et al., 2025): https://github.com/jr2021/Do-PFN
- UWYK (Reuter et al., 2026): https://github.com/ArikReuter/Graphs4CausalFoundationModels
- CausalPFN (Balazadeh et al., 2025), pesos: https://huggingface.co/vdblm/causalpfn
- CausalPFN, codigo: https://github.com/vdblm/CausalPFN
- Repositorio de GitHub con el codigo de entrenamiento y evaluacion: no disponible en la informacion proporcionada (la model card lo menciona sin enlace explicito)
