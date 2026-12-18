# LAMDA-Tabular/TabCausal

## Resumen

TabCausal es un modelo de descubrimiento causal para datos tabulares desarrollado por el grupo LAMDA-Tabular (LAMDA, Universidad de Nankín) que predice grafos causales dirigidos a partir de conjuntos de datos tabulares numéricos. La version actual es TabCausal 1.2, publicada en junio de 2026, y sustituye a las versiones 1.0 y 1.1 con los mismos pesos renombrados. El modelo se distribuye como checkpoint PyTorch (`.pt`) de aproximadamente 0,1 GB en el repositorio de Hugging Face, acompanado de un repositorio GitHub con codigo de inferencia, herramientas de benchmark y ejemplos.

El modelo resuelve el problema del descubrimiento causal automatico sobre tablas (inferir que variables causan cuales) sin necesidad de intervenciones experimentales, un paso previo habitual en analisis de datos, estudios epidemiologicos, ingenieria de procesos y seleccion de caracteristicas. El articulo asociado (arXiv:2605.31156) se titula "TabCausal: Pretraining Across Causal Environments for Tabular Causal Discovery" y propone el preentrenamiento a traves de multiples entornos causales como estrategia para generalizar el descubrimiento.

No es un modelo de lenguaje ni un transformer generativo: es un modelo especializado de inferencia estructural sobre datos tabulares, por lo que sus capacidades, requisitos y evaluacion difieren por completo de los LLM. La informacion disponible no detalla la arquitectura interna, el numero de parametros ni los datos de entrenamiento mas alla del titulo del articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de descubrimiento causal para datos tabulares; no se especifica transformer, red neuronal ni familia) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de tokens; opera sobre tablas de variables) |
| Tipos de cuantizacion | no disponible (se distribuye en precision nativa PyTorch `.pt`) |
| Idiomas soportados | no disponible (no procesa texto; entrada numerica tabular) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (checkpoints `tabcausal-v1.2.pt`, `tabcausal-v1.1.pt`, `tabcausal-v1.0.pt`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (tipo de red, numero de capas, dimensiones, mecanismo de atencion o grafo). El titulo del articulo indica que el entrenamiento se basa en preentrenamiento a traves de multiples entornos causales ("Pretraining Across Causal Environments"), lo que sugiere que el modelo se expone a datos generados bajo distintas estructuras causales para aprender a inferir grafos dirigidos generalizables. No se dispone de datos sobre numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas.

El modelo produce como salida logits de aristas dirigidas, probabilidades por arista y una matriz de adyacencia predicha, lo que confirma que la tarea es la estimacion de un grafo causal dirigido sobre las variables de entrada. Existen tres versiones (1.0, 1.1 y 1.2) con pesos distintos; la 1.2 es la recomendada por el autor. Los nombres antiguos (Base, V2, V3) corresponden a copias archivadas con pesos identicos.

## Capacidades

- Descubrimiento causal sobre datos tabulares numericos: predice un grafo causal dirigido a partir de una tabla de variables.
- Salida estructurada: genera logits de aristas dirigidas, probabilidades y matriz de adyacencia predicha en un archivo `.npz`.
- Soporte de multiples formatos de entrada: `.npz` estilo benchmark, `.csv`, `.tsv`, `.npy`, `.parquet` y `.pkl`.
- Ejecucion en CPU o GPU mediante el parametro `--device` (por ejemplo `cuda:0`).
- Herramientas de benchmark incluidas en el repositorio GitHub para generar datasets y evaluar el modelo.
- No dispone de generacion de texto, razonamiento en lenguaje natural, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Analisis exploratorio de datos cientificos: dado un conjunto de variables medidas (por ejemplo, biomarcadores clinicos), TabCausal estima que relaciones son causales y cuales meramente correlacionales, orientando la formulacion de hipotesis antes de disenar experimentos.
- Seleccion de caracteristicas en pipelines de machine learning: la matriz de adyacencia predicha permite identificar variables con relacion causal directa sobre un objetivo, reduciendo dimensionalidad con criterio causal en lugar de correlacional.
- Epidemiologia y salud publica: sobre tablas de factores de riesgo y resultados, el modelo puede proponer grafos causales que ayuden a priorizar intervenciones o a detectar variables de confusion.
- Ingenieria de procesos industriales: con datos de sensores y variables de proceso, el modelo infiere dependencias dirigidas que apoyan el diagnostico de fallos y el ajuste de lazos de control.
- Analisis economico y de politicas publicas: estimacion de relaciones causales entre indicadores socioeconomicos para orientar estudios observacionales y disenos cuasi-experimentales.
- Investigacion metodologica en descubrimiento causal: el repositorio incluye herramientas de benchmark para comparar TabCausal con otros metodos sobre datasets estandar, util en publicaciones y evaluaciones reproducibles.
- Integracion en pipelines de analisis reproducibles: al aceptar `.csv`, `.parquet` y `.pkl` y ejecutarse por linea de comandos, puede incorporarse a flujos automatizados de analisis de datos con un paso de inferencia causal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio GitHub menciona instrucciones para generar datasets y ejecutar evaluaciones, pero no se incluyen cifras en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 0,1 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) y probablemente tambien en CPU para tablas de tamano moderado.
- GPU recomendadas: no se especifican; el ejemplo oficial usa `--device cuda:0`, lo que indica que cualquier GPU CUDA compatible con PyTorch es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, dado el tamano del checkpoint (0,1 GB).
- Opciones de despliegue: inferencia via CLI (`python -m tabcausal.cli predict`) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de TabCausal que permitan una comparativa cuantitativa fiable. Como referencia cualitativa de la categoria (descubrimiento causal tabular), existen metodos clasicos como PC, GES, NOTEARS, GraN-DAG o DECI, pero no se han proporcionado resultados comparativos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TabCausal 1.2 | no disponible | no aplica (tabular) | no disponible | Hugging Face + GitHub |
| PC / GES (metodos clasicos) | no aplica | no aplica | segun implementacion | librerias academicas |
| NOTEARS / GraN-DAG | no disponible | no aplica | segun repositorio | GitHub |
| DECI | no disponible | no aplica | segun repositorio | GitHub |

## Limitaciones y advertencias

- No se especifica la licencia del modelo ni de los pesos: antes de un uso comercial es imprescindible contactar con los autores o revisar el repositorio GitHub para confirmar los terminos.
- No hay informacion sobre sesgos: al operar sobre datos tabulares, el modelo heredara los sesgos y la calidad de los datos de entrada y de los entornos causales usados en el preentrenamiento.
- Riesgo de alucinacion en sentido causal: el modelo predice grafos dirigidos que pueden incluir aristas espurias o invertir la direccion real de una relacion; las salidas deben tratarse como hipotesis, no como causalidad demostrada.
- Limitaciones de formato: solo admite datos tabulares numericos; no procesa texto, imagenes ni series temporales explicitamente (no se menciona soporte para ellas).
- Idiomas: no aplica, pero la documentacion y el codigo estan en ingles.
- No se documentan limitaciones de escalabilidad en numero de variables ni de filas; conviene validar el comportamiento en tablas grandes antes de produccion.
- El modelo se encuentra en una fase temprana (156 descargas, 2 likes en Hugging Face) y la version 1.2 es reciente; la madurez del ecosistema y el soporte comunitario son limitados.
- Los nombres de checkpoint cambiaron entre versiones (Base/V2/V3 a 1.0/1.1/1.2): scripts que descarguen de `main` deben actualizar el nombre de archivo.

## Enlaces

- Hugging Face: https://huggingface.co/LAMDA-Tabular/TabCausal
- Checkpoint TabCausal 1.2: https://huggingface.co/LAMDA-Tabular/TabCausal/resolve/main/checkpoints/tabcausal-v1.2.pt
- Checkpoint TabCausal 1.1: https://huggingface.co/LAMDA-Tabular/TabCausal/resolve/main/checkpoints/tabcausal-v1.1.pt
- Checkpoint TabCausal 1.0: https://huggingface.co/LAMDA-Tabular/TabCausal/resolve/main/checkpoints/tabcausal-v1.0.pt
- Repositorio GitHub: https://github.com/LAMDA-Tabular/TabCausal
- Instrucciones de benchmark: https://github.com/LAMDA-Tabular/TabCausal#benchmark-evaluation
- Articulo arXiv: https://arxiv.org/abs/2605.31156
