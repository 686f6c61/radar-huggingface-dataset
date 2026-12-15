# FusionAnything/FAMv1

## Resumen

Fusion Anything Model (FAM) v1 es un modelo fundacional multimodal desarrollado por el grupo FusionAnything (autoria academica: Cui, Han, Ding, Xiao, Yang, Chen, Wang, Hu y Zhang) que resuelve tareas de clasificacion multimodal supervisada mediante aprendizaje en contexto (in-context learning) en un unico pase hacia delante. No es un modelo generativo de texto: es un clasificador tabular/multimodal que acepta de 1 a 8 modalidades representadas como matrices NumPy 2D de caracteristicas preextraidas y predice entre 2 y 10 clases.

El checkpoint publicado (`FAM.safetensors`) ocupa solo 13,25 millones de parametros, lo que lo convierte en un modelo extremadamente ligero (repo de 0,1 GB) orientado a inferencia rapida en GPU de consumo. Su principal innovacion es combinar el paradigma de TabPFN (Prior-Fitted Networks, clasificacion tabular en contexto) con la fusion de multiples modalidades, de modo que el usuario aporta ejemplos etiquetados en el conjunto de contexto y el modelo infiere sobre consultas sin reentrenar pesos.

Es relevante ahora porque propone una alternativa sin ajuste fino a los pipelines clasicos de machine learning tabular y multimodal, con licencia Apache 2.0 y codigo de inferencia publico en GitHub. El modelo no procesa texto, imagen ni audio en bruto: requiere encoders externos que produzcan embeddings numericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional multimodal basado en in-context learning, construido sobre PriorLabs-TabPFN (transformer de atencion en contexto) |
| Parametros totales | 13,25 millones (checkpoint `FAM.safetensors`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en numero de tokens; el contexto se define como conjunto de ejemplos etiquetados (`fit`) |
| Tipos de cuantizacion | no disponible; pesos en safetensors, sin versiones GGUF/INT8/INT4 publicadas |
| Idiomas soportados | no aplica (modelo numerico, no linguistico); no disponible |
| Licencia | Apache 2.0 (con componentes vendor de PriorLabs-TabPFN sujetos a Prior Labs License) |
| Formato de pesos | safetensors (`FAM.safetensors`), libreria PyTorch |

## Arquitectura y entrenamiento

FAM se apoya en el runtime de PriorLabs-TabPFN, un enfoque de redes previas ajustadas (prior-fitted networks) en el que un transformer atiende conjuntamente a las muestras de contexto etiquetadas y a las muestras de consulta para emitir probabilidades de clase. Sobre esa base, Fusion Anything extiende el esquema a multiples modalidades: cada modalidad se pasa como un array 2D `[n_samples, n_features]` con filas alineadas entre modalidades, y el modelo fusiona esas representaciones para clasificar. El metodo `fit` almacena las muestras de contexto sin actualizar pesos y `predict_proba`/`predict` realizan la inferencia.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco probable en un clasificador de este tipo). Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal. El unico dato tecnico concreto es el tamano del checkpoint (13,25 M de parametros) y la dependencia declarada de TabPFN. Existe un paper asociado (arXiv:2609.22107) que no se ha podido consultar en detalle en la informacion proporcionada.

## Capacidades

- Clasificacion multimodal supervisada mediante in-context learning: `fit` con ejemplos etiquetados y `predict`/`predict_proba` sobre consultas.
- Soporte de 1 a 8 modalidades por tarea, siempre que se aporten como arrays NumPy 2D finitos con filas alineadas.
- Clasificacion entre 2 y 10 clases con codificacion entera contigua desde 0; todas las clases deben aparecer en el conjunto de contexto.
- Preprocesado integrado opcional (`preprocessing="pca"`) y distincion de modalidades estructuradas (`structured_modalities=["tabular"]`).
- No realiza generacion de texto, razonamiento simbolico, codigo ni matematicas: es un clasificador.
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje natural).
- No incluye vision, audio ni texto nativos: requiere encoders externos para convertir modalidades crudas en embeddings numericos.

## Casos de uso

- Clasificacion tabular empresarial sin reentrenamiento: en un escenario de scoring de riesgo o churn, se cargan unas decenas o cientos de filas etiquetadas en `fit` y se predicen probabilidades sobre nuevas filas con `predict_proba`, evitando entrenar un gradient boosting desde cero para cada lote.
- Fusion de tabular y embeddings de imagen en inspeccion visual: combinando un array de caracteristicas tabulares (metadatos de producto) con embeddings extraidos por un encoder de imagen, FAM clasifica defectos o categorias en una sola pasada, util en control de calidad.
- Clasificacion multimodal en ciencias de la salud con datos heterogeneos: por ejemplo, fusionar embeddings de imagen medica con variables clinicas tabulares para tareas de 2 a 10 clases, siempre que se disponga de encoders externos y conjuntos de contexto etiquetados.
- Prototipado rapido de tareas de clasificacion con pocos ejemplos: al no requerir ajuste fino de pesos, sirve para validar rapidamente si una combinacion de modalidades es informativa antes de invertir en un pipeline de entrenamiento completo.
- Clasificacion de senales o series temporales previamente embebidas: si un encoder convierte ventanas de audio o sensores en vectores, FAM puede clasificar entre 2 y 10 estados operativos usando ejemplos de contexto etiquetados.
- Sistemas de recomendacion o segmentacion de usuarios con multiples fuentes: fusionar embeddings de comportamiento, perfil tabular y contenido permite asignar categorias de usuario en inferencia, con la ventaja de actualizar el contexto sin reentrenar.
- Evaluacion comparativa de encoders: al mantener fijo el clasificador y variar los embeddings de entrada, se puede medir que encoder aporta mas informacion para una tarea multimodal concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo (13,25 M de parametros, checkpoint de 0,1 GB). Con pesos en FP32 el modelo ocupa del orden de decenas de MB; el consumo dominante sera el de los embeddings de contexto y consulta en memoria.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (el ejemplo usa `device="cuda:0"`); tambien puede ejecutarse en CPU, aunque el README no detalla rendimiento en CPU.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, etc., y en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Opciones de despliegue: paquete Python `fusion_anything` instalado con `pip install -e .` sobre PyTorch 2.9.0 y torchvision 0.24.0 (CUDA cu128 en el ejemplo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| FAM v1 (FusionAnything) | 13,25 M | In-context learning multimodal, 1-8 modalidades, 2-10 clases | Apache 2.0 (con vendor TabPFN bajo Prior Labs License) | Hugging Face + GitHub |
| TabPFN (PriorLabs) | no disponible | In-context learning tabular | Prior Labs License | GitHub / Hugging Face |
| XGBoost / LightGBM | no aplica (no neuronal) | Entrenamiento supervisado tabular clasico | Apache 2.0 / MIT | Ampliamente disponible |
| AutoGluon Multimodal | no aplica (framework) | Ensamblado multimodal con ajuste fino | Apache 2.0 | GitHub |

FAM se diferencia de TabPFN por anadir fusion de multiples modalidades; frente a XGBoost o LightGBM no requiere entrenamiento por tarea pero exige ejemplos de contexto y encoders externos; frente a frameworks como AutoGluon no ajusta pesos, a costa de limitarse a 2-10 clases y a caracteristicas preextraidas.

## Limitaciones y advertencias

- Solo acepta caracteristicas numericas preextraidas: no procesa imagenes, audio ni texto en bruto; la calidad depende por completo de los encoders externos.
- Restriccion de clases: entre 2 y 10 clases contiguas desde 0; para mas de 10 clases hay que descomponer la tarea en subtareas.
- Todas las clases deben estar presentes en el conjunto de contexto; si falta alguna, el comportamiento no esta garantizado.
- Los arrays de entrada deben ser finitos (sin `NaN` ni `Inf`) y con filas alineadas entre modalidades.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de calibracion deficiente en probabilidades cuando el contexto es pequeno o poco representativo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar componentes de TabPFN, podria compartir sesgos de sus datos de preentrenamiento.
- Restricciones de licencia: el modelo es Apache 2.0, pero el runtime vendorizado de TabPFN esta sujeto a la Prior Labs License, que debe revisarse antes de uso comercial en produccion.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo muy reciente y poco validado por la comunidad.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- El pipeline de Hugging Face no esta disponible y el modelo no es compatible con las herramientas habituales de inferencia de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/FusionAnything/FAMv1
- Paper (arXiv): https://arxiv.org/abs/2609.22107
- GitHub: https://github.com/huizi-Cui/Fusion_Anything_Model
- Licencia: https://github.com/huizi-Cui/Fusion_Anything_Model/blob/main/LICENSE
- PriorLabs TabPFN: https://github.com/PriorLabs/TabPFN
- Licencia vendor TabPFN: https://github.com/huizi-Cui/Fusion_Anything_Model/blob/main/fusion_anything/vendor/tabpfn_runtime/LICENSE
