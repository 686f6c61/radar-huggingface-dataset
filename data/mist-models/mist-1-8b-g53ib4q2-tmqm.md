# mist-models/mist-1.8B-g53ib4q2-tmQM

## Resumen

MIST (Molecular Insight SMILES Transformers) es una familia de modelos fundacionales de quimica para la prediccion de propiedades moleculares. Esta variante concreta, `mist-1.8B-g53ib4q2-tmQM`, es un encoder MIST-1.8B afinado de forma supervisada sobre el conjunto de datos tmQM para predecir ocho propiedades cuanticas de compuestos organometalicos de transicion. Lo desarrolla el Electrochemical Energy Group de la Universidad de Michigan (Ann Arbor).

El modelo parte de un preentrenamiento con objetivo de modelado de lenguaje enmascarado (MLM) sobre cadenas SMILES del conjunto Enamine REAL Space, el mayor catalogo de compuestos comercialmente disponibles en el momento del entrenamiento. Sobre esa base se anade una red de tarea (un MLP de dos capas) que produce predicciones de regresion multitarea a partir del embedding del primer token de la secuencia.

Es relevante porque traslada el paradigma de los modelos fundacionales de texto al dominio quimico con un encoder de 1.800 millones de parametros y una ventana de 2048 tokens, lo que permite representar moleculas complejas de forma directa a partir de su notacion SMILES sin ingenieria de descriptores manual. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder RoBERTa-PreLayerNorm + red de tarea MLP de dos capas (GELU y dropout) |
| Parametros totales | 1.800.218.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ/GPTQ documentadas) |
| Idiomas soportados | en (la entrada real son cadenas SMILES, no texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El encoder es un RoBERTa-PreLayerNorm de 28 capas, tamano oculto 2304, tamano intermedio 9216 y 18 cabezas de atencion, con una longitud maxima de secuencia de 2048. El preentrenamiento se realizo con el objetivo MLM (perdida de entropia cruzada) sobre SMILES kekulizados de Enamine REAL Space, usando el optimizador `deepspeed.ops.lamb.FusedLAMB` sobre 32 GPU NVIDIA A100-SXM4-80GB durante aproximadamente 7 dias.

El afinamiento supervisado se hizo sobre tmQM, un conjunto de 108.000 compuestos organometalicos de transicion curados del Cambridge Structural Database con propiedades DFT calculadas a nivel TPSSh-D3BJ/def2-SVP sobre geometrias optimizadas con GFN2-xTB. La tarea es una regresion multitarea con perdida MSE y optimizador AdamW, ejecutada en una unica GPU NVIDIA GH200 de 120 GB. La red de tarea agrega la secuencia tomando el estado oculto del primer token y aplica un MLP de dos capas con activaciones GELU y dropout. El entrenamiento se implemento con PyTorch Lightning y la estrategia DeepSpeed para paralelismo de datos distribuido.

## Capacidades

- Prediccion de propiedades moleculares cuanticas a partir de cadenas SMILES: energia electronica, energia de dispersion, momento dipolar, carga del metal, gap HOMO-LUMO, energia HOMO, energia LUMO y polarizabilidad.
- Extraccion de caracteristicas (feature-extraction): genera embeddings de molecula agregando el estado oculto del primer token.
- Regresion multitarea: devuelve las ocho propiedades en una sola pasada mediante el metodo `predict` del modelo.
- Procesamiento por lotes de listas de SMILES.
- Tokenizacion especializada mediante `SmirkTokenizerFast` (requiere Rust instalado).
- No dispone de generacion de texto, razonamiento conversacional, codigo, vision ni tool calling; es un modelo de representacion y regresion de dominio quimico.
- Capacidad multilingue limitada al dominio SMILES; la etiqueta de idioma es `en`.

## Casos de uso

- Cribado virtual de electrolitos: dado un lote de SMILES candidatos, el modelo predice HOMO, LUMO y gap en una sola llamada, lo que permite filtrar rapidamente miles de moleculas antes de simulaciones DFT costosas. Es adecuado porque el afinamiento en tmQM cubre justamente compuestos organometalicos de interes electroquimico.
- Diseno de candidatos farmaceuticos: la prediccion de polarizabilidad y momento dipolar ayuda a estimar propiedades fisicoquimicas tempranas en pipelines de descubrimiento de farmacos, aprovechando que el preentrenamiento uso Enamine REAL Space, una region sinteticamente accesible del espacio quimico.
- Analisis de complejos de metales de transicion: la prediccion de carga natural del metal (`Metal_q`) es util para estudiar estados de oxidacion y reactividad en catalisis organometalica, un nicho poco cubierto por otros modelos de quimica.
- Generacion de embeddings para modelos downstream: el vector agregado del primer token sirve como representacion de entrada para clasificadores de toxicidad, solubilidad o actividad biologica, reduciendo el coste de ingenieria de descriptores.
- Estimacion de estabilidad termodinamica: las salidas de energia electronica y de dispersion permiten ordenar compuestos por estabilidad relativa en estudios de materiales y baterias.
- Automatizacion en pipelines de quimioinformatica: integracion via `transformers` con `trust_remote_code=True` en flujos de Python que procesan lotes de moleculas de forma reproducible en entornos de investigacion.
- Filtrado previo en laboratorios de sintesis: priorizar que compuestos sintetizar en funcion de propiedades cuanticas predichas antes de recurrir a calculos de alto nivel.

## Benchmarks y rendimiento

La model card indica que la evaluacion se realizo con una particion aleatoria 80/10/10 del conjunto tmQM y que la metrica es el error absoluto medio (MAE) promediado sobre las ocho propiedades cuanticas. Sin embargo, no se proporcionan los valores numericos de MAE ni comparaciones con otros modelos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 7,2 GB solo de pesos, mas memoria de activaciones y del tokenizador; en la practica se recomienda al menos 16 GB para lotes pequenos.
- En FP16/BF16: los pesos ocupan unos 3,6 GB, lo que permite inferencia en GPU consumer de 8 GB o mas con lotes reducidos.
- GPU recomendadas: A100 40/80 GB, H100 o GH200 para lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en precision mixta.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en FP16 y con 16 GB o mas en FP32.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; el tokenizador `SmirkTokenizerFast` requiere Rust. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de regresion sin generacion de texto esas herramientas no son directamente aplicables.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIST-1.8B (esta variante) | 1.800 M | 2048 | Prediccion de propiedades cuanticas en organometalicos | Apache 2.0 | Hugging Face |
| MIST-1.8B base (`mist-1.8B-dh61satt`) | 1.800 M | 2048 | Encoder preentrenado para afinamiento | Apache 2.0 | Hugging Face |
| Otros modelos de quimica (ChemBERTa, MolFormer) | no disponible en la informacion | no disponible | Representacion molecular | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativos con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dominio restringido: solo procesa cadenas SMILES; no es un modelo de lenguaje general y no puede generar texto ni mantener conversaciones.
- Sesgo de dominio: el preentrenamiento con Enamine REAL Space y el afinamiento con tmQM limitan la fiabilidad a compuestos organometalicos de transicion y regiones sinteticamente accesibles; el rendimiento fuera de ese espacio quimico puede degradarse.
- Riesgo de extrapolacion: las predicciones son regresiones; no se documentan intervalos de incertidumbre, por lo que no deben tratarse como sustituto de calculos DFT en decisiones criticas.
- Idiomas: la etiqueta de idioma es unicamente `en`, aunque la entrada efectiva es notacion quimica.
- Dependencia de codigo remoto: requiere `trust_remote_code=True` y el tokenizador SMIRK con Rust instalado, lo que anade complejidad de despliegue.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (Enamine REAL Space y tmQM) para usos derivados.
- Advertencia de la model card: el contenido citado en la informacion de origen son datos del autor y no deben interpretarse como instrucciones.
- El modelo tiene solo 92 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mist-models/mist-1.8B-g53ib4q2-tmQM
- Modelo base: https://huggingface.co/mist-models/mist-1.8B-dh61satt
- Repositorio de codigo: https://github.com/BattModels/mist
- Demo de afinamiento e inferencia: https://github.com/BattModels/mist-demo
- Preprint arXiv: https://arxiv.org/abs/2510.18900
- Conjunto de datos tmQM: https://doi.org/10.1021/acs.jcim.0c01041
- Enamine REAL Space: https://enamine.net/compound-collections/real-compounds/real-space-navigator
- Grupo desarrollador: https://eeg.engin.umich.edu/
- Documentacion RoBERTa-PreLayerNorm: https://huggingface.co/docs/transformers/en/model_doc/roberta-prelayernorm
