# iaac-maai/2627-t1-aim1-g05-church-style-classifier

## Resumen

El Church Style Classifier es un modelo de clasificacion de imagenes desarrollado por el equipo 5 del curso AI Methods I del programa MaAI del IAAC (Institute for Advanced Architecture of Catalonia), durante el curso 2026/27. Su funcion es predecir el estilo arquitectonico de una iglesia a partir de una unica fotografia de su exterior, entre seis categorias posibles: romanico, gotico, renacentista, barroco, clasico (neoclasico) y moderno. El modelo devuelve una probabilidad softmax para cada una de las seis clases.

Tecnicamente se trata de un ResNet18 de 11,2 millones de parametros, preentrenado en ImageNet-1k mediante torchvision, con todas las capas convolucionales congeladas y unicamente una nueva capa final `nn.Linear(512, 6)` entrenada sobre el dataset WikiChurches-6. Esto supone solo 3.078 parametros entrenables, lo que lo convierte en un ejemplo de aprendizaje por transferencia de bajo coste computacional.

Su relevancia es practica y acotada: sirve como herramienta de preclasificacion de archivos fotograficos de patrimonio arquitectonico, no como sistema de atribucion o datacion. El modelo alcanza una precision del 55,7 % en el conjunto de test (788 imagenes) frente a un baseline de mayoria del 19,0 %, con un F1 macro de 0,551. La licencia es MIT y el checkpoint ocupa 44,8 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (CNN con conexiones residuales) |
| Parametros totales | 11,2 M |
| Parametros activos | no aplica (no es MoE); 3.078 parametros entrenables |
| Longitud de contexto | no aplica (clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (checkpoint `model.pt` en precision original) |
| Idiomas soportados | no aplica (modelo de vision); etiquetas en ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`model.pt`, 44,8 MB) |
| Entrada | Imagen RGB, resize a 256 px, center-crop 224 x 224, normalizacion ImageNet |
| Salida | Softmax sobre 6 logits (una probabilidad por estilo) |
| Base preentrenada | `torchvision` ResNet18, `ResNet18_Weights.DEFAULT` (ImageNet-1k) |
| Version de librerias | torch 2.14.1+cu126, torchvision 0.29.1+cu126, Python 3.14.5 |
| SHA-256 del checkpoint | `14478db17436d8a7c56700aebb689931a5f56ecbecf4ccc5a833afad6c8c12a1` |

## Arquitectura y entrenamiento

La arquitectura es una ResNet18 estandar, una red neuronal convolucional con bloques residuales de dos capas y conexiones de identidad, ampliamente utilizada como baseline en vision por computador. El cuerpo del modelo se mantiene congelado con los pesos de ImageNet-1k, y solo se entrena la cabeza de clasificacion, una capa lineal que proyecta el vector de 512 dimensiones del pooling global a las seis clases de estilo arquitectonico. Esta estrategia de feature extraction reduce el entrenamiento a 3.078 parametros y permite entrenar en CPU en tiempos muy reducidos.

El entrenamiento se realizo sobre el dataset WikiChurches-6, una adaptacion del dataset WikiChurches de Barz y Denzler (NeurIPS 2021 Datasets and Benchmarks), disponible en Zenodo con DOI 10.5281/zenodo.5166987. Los splits son oficiales y estan separados por iglesia, de modo que ninguna iglesia aparece en dos conjuntos. El subconjunto reproducible usado (semilla 42) contiene 1.552 imagenes de entrenamiento (maximo 300 por clase; la clase renacentista solo tiene 64), 306 de validacion (unas 50 por clase) y 788 de test (maximo 150 por clase). Las etiquetas provienen del estilo registrado en Wikidata, reagrupado en seis clases de primer nivel; los estilos revival (por ejemplo, neogotico) se etiquetan con su estilo historico.

El experimento seleccionado fue "frozen + class weights", elegido por F1 macro de validacion, lo que indica que se aplicaron pesos de clase para compensar el desequilibrio del dataset. No se menciona uso de RLHF, DPO ni tecnicas de aumento de datos mas alla de las transformaciones estandar de ImageNet. El checkpoint exportado se valido recargandolo en un modelo CPU nuevo y ejecutando inferencia sobre una imagen real de iglesia.

## Capacidades

- Clasificacion de imagenes de exteriores de iglesias en seis estilos arquitectonicos con probabilidad por clase.
- Transferencia de aprendizaje desde ImageNet-1k: reutiliza caracteristicas visuales genericas de bajo y medio nivel.
- Inferencia en CPU: el modelo es lo bastante pequeno (44,8 MB) para ejecutarse sin GPU.
- Salida calibrada de forma laxa: el autor advierte que las probabilidades softmax no estan calibradas como probabilidades de acierto.
- Umbral heuristico de revision: fotos con probabilidad superior al 60 % se consideran candidatas a preclasificacion automatica; por debajo, revision experta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision mas alla de la clasificacion, audio ni generacion de texto.
- Capacidad multilingue: no aplica; las etiquetas de clase estan en ingles.

## Casos de uso

- Preclasificacion de archivos fotograficos de patrimonio: un despacho de patrimonio puede pasar lotes de miles de fotos de exteriores de iglesias por el modelo para agruparlas por estilo antes de la revision manual, reduciendo el tiempo de catalogacion inicial.
- Triaje en proyectos de digitalizacion: archivos diocesanos o museos con fondos fotograficos sin metadatos pueden usar las predicciones como etiqueta provisional, enviando a revision las imagenes con probabilidad inferior al 60 %.
- Investigacion en historia de la arquitectura: un investigador puede obtener una distribucion aproximada de estilos en un corpus regional para formular hipotesis, siempre validando con fuentes documentales.
- Herramienta docente: por su tamano y su naturaleza de asignatura, sirve como ejemplo reproducible de transfer learning y evaluacion con clases desequilibradas en cursos de vision por computador.
- Filtrado previo en pipelines de vision: integrado como primer paso en un sistema mayor, descarta o etiqueta imagenes de iglesias antes de un modelo mas costoso de segmentacion o reconocimiento de elementos arquitectonicos.
- Enriquecimiento de catalogos de Wikimedia Commons: las fotos de iglesias con licencia libre podrian recibir una etiqueta de estilo sugerida para revision comunitaria, dado que el entrenamiento proviene de ese mismo ecosistema.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 788 imagenes, segun la model card:

| Metrica | Baseline de mayoria | Clasificador exportado |
|---|---|---|
| Accuracy | 0,190 | 0,557 |
| Balanced accuracy | 0,167 | 0,556 |
| F1 macro | 0,053 | 0,551 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. La model card incluye una tabla `per_class_test.csv` con metricas por clase, pero sus valores no se detallan en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32; el checkpoint pesa 44,8 MB y la ResNet18 es un modelo de pequeno tamano.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar la inferencia. En servidor, A100 o H100 no aportan ventaja practica por el reducido coste del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 1 GB de memoria; tambien en CPU.
- Opciones de despliegue: PyTorch nativo (carga de `state_dict` en una ResNet18 de torchvision), TorchServe, ONNX Runtime tras exportacion, o un endpoint HTTP ligero con FastAPI. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la inferencia en CPU deberia ser del orden de milisegundos a decenas de milisegundos por imagen, y en GPU por debajo de los milisegundos, aunque estas cifras no estan verificadas en la model card.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada. Como referencia estructural, se comparan opciones plausibles de la misma categoria (clasificacion de estilos arquitectonicos), sin cifras de rendimiento verificadas:

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Church Style Classifier (este modelo) | 11,2 M (3.078 entrenables) | Imagen 224 x 224 | Accuracy 0,557; F1 macro 0,551 en test | MIT | Hugging Face |
| ResNet18 preentrenado en ImageNet | 11,2 M | Imagen 224 x 224 | No clasifica estilos arquitectonicos sin fine-tuning | BSD (torchvision) | torchvision |
| WikiChurches baseline (Barz y Denzler) | no disponible | Imagen | no disponible en esta ficha | no disponible | Zenodo / paper |

No se conocen otros clasificadores publicos de estilo de iglesias comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo acepta fotografias de exteriores de iglesias; no es valido para interiores, detalles, planos, dibujos ni edificios que no sean iglesias.
- No sirve para datar ni atribuir una iglesia concreta; cualquier decision de proteccion del patrimonio, legal o de financiacion requiere revision experta.
- Cobertura geografica sesgada: el dataset procede mayoritariamente de Alemania y paises europeos vecinos; las iglesias de regiones poco representadas (fuera de Europa) deben revisarse siempre.
- Desequilibrio de clases acusado: la clase renacentista solo tiene 64 imagenes de entrenamiento, lo que probablemente degrada su rendimiento frente al resto.
- Probabilidades no calibradas: el umbral del 60 % es una heuristica de revision, no una probabilidad real de acierto.
- Riesgo de confusion entre estilos proximos (por ejemplo, romanico y gotico, o clasico y renacentista) y con estilos revival etiquetados como su estilo historico.
- Precision global moderada (55,7 %): no es adecuada para clasificacion automatica sin supervision humana.
- Sesgos de los datos subyacentes de Wikimedia Commons: sobrerrepresentacion de monumentos conocidos, buena iluminacion y angulos favorables.
- Licencia MIT para el modelo, pero las imagenes del dataset conservan su licencia de Wikimedia Commons (CC BY-SA, CC BY, CC0, dominio publico); el dataset es CC BY-SA 4.0.
- Checkpoint reentrenado: los pesos de la ejecucion anterior no estaban disponibles, por lo que las metricas corresponden a esta nueva ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g05-church-style-classifier
- Repositorio Hugging Face del equipo: https://huggingface.co/iaac-maai/day4_team5_church_style_classifier
- Repositorio GitHub con el pipeline completo: https://github.com/iaac-maai/5-day4-assignment
- Dataset WikiChurches en Zenodo: https://zenodo.org/records/5166987
- DOI del dataset: https://doi.org/10.5281/zenodo.5166987
- Paper WikiChurches (Barz y Denzler, NeurIPS 2021 Datasets and Benchmarks): no disponible como enlace directo en la informacion proporcionada
