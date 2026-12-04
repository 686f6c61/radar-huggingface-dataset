# BioVisionLab/run_v72

## Resumen

BioVisionLab/run_v72 es un modelo generativo de representacion implicita de formas 3D, concretamente un decodificador de funciones de distancia con signo (SDF) basado en la arquitectura NSM (Neural Shape Model) con un TriplanarDecoder. Lo desarrolla BioVisionLab y esta entrenado sobre 2896 mallas de vertebras presacras procedentes de 95 especimenes que cubren todas las familias de lagartos y algunas serpientes (escamosos). El modelo no procesa texto ni imagenes: su dominio es la geometria 3D de vertebras de reptiles, tanto actuales como fosiles.

El problema que resuelve es la reconstruccion y clasificacion de vertebras incompletas o desconocidas. Dado un fragmento de malla, el modelo puede completar la forma (shape completion) y asignar una clasificacion taxonomica, lo que resulta directamente util en paleontologia, colecciones de historia natural y morfologia comparada. Es relevante porque automatiza tareas que habitualmente requieren especialistas en anatomia esqueletica y porque permite trabajar con material fragmentario de museo.

El repositorio pesa 2,1 GB y contiene unicamente pesos del modelo (no hay pipeline declarado en Hugging Face). El modelo esta etiquetado en ingles y publicado bajo licencia OpenRAIL. No se dispone de informacion publica sobre numero de parametros, longitud de contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neural Shape Model (NSM) con DeepSDF y TriplanarDecoder; representacion implicita de forma 3D mediante funciones de distancia con signo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre mallas 3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa lenguaje natural) |
| Licencia | OpenRAIL |
| Formato de pesos | no disponible (repositorio de 2,1 GB; presumiblemente checkpoints de PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de las redes neuronales de forma (NSM) con decodificacion implicita: en lugar de predecir vóxeles o mallas de forma directa, aprende una funcion de distancia con signo que asigna a cada punto del espacio 3D su distancia a la superficie de la vertebra. El componente TriplanarDecoder proyecta las caracteristicas latentes sobre tres planos ortogonales, lo que reduce el coste computacional frente a decodificadores volumetricos completos y permite reconstrucciones de alta frecuencia geometrica. La base DeepSDF aporta el esquema de autoencoder condicionado por codigos latentes por forma.

El entrenamiento se realizo sobre 2896 mallas de vertebras presacras de 95 especimenes, con cobertura de todas las familias de lagartos y algunas serpientes, segun la model card. No se especifican el numero de tokens (no aplica), la composicion exacta del dataset, ni si hubo etapas de refinamiento tipo RLHF (no procede en este dominio). Los datasets asociados son BioVisionLab/vertebrae_meshes_v72 y BioVisionLab/train_data. No se detalla en la informacion disponible ninguna innovacion adicional como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Generacion y reconstruccion de formas 3D de vertebras de escamosos como campos de distancia con signo.
- Shape completion: reconstruccion de la geometria completa a partir de fragmentos incompletos de malla.
- Clasificacion taxonomica de vertebras desconocidas, modernas o fosiles, segun la model card.
- Modelado de variabilidad morfologica intra e inter-familiar gracias al entrenamiento sobre 95 especimenes de todas las familias de lagartos.
- Representacion implicita continua, lo que permite muestrear la superficie a cualquier resolucion sin reentrenar.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: no es un modelo de lenguaje.
- No dispone de capacidades de vision 2D, audio ni procesamiento de lenguaje natural.
- Capacidades multilingues: no aplica; la etiqueta "en" es meramente administrativa.

## Casos de uso

- Reconstruccion de vertebras fosiles fragmentarias: a partir de un fragmento escaneado, el modelo completa la geometria faltante y permite estimar dimensiones y morfologia originales, algo habitual en material de yacimiento incompleto.
- Clasificacion taxonomica asistida en colecciones de museo: dada una vertebra sin identificar, el modelo puede asignarla a familia o grupo de escamosos, acelerando el inventariado de lotes grandes.
- Morfologia comparada y morfometria geometrica: generar superficies continuas y muestrear puntos para analisis estadistico de forma entre especies y familias.
- Documentacion 3D de colecciones: producir mallas completas y normalizadas de especimenes para catalogos digitales y repositorios abiertos.
- Paleontologia de reptiles cuaternarios: comparar vertebras fosiles con el morfoespacio aprendido para evaluar afinidades con lagartos actuales.
- Docencia y divulgacion: generar reconstrucciones de vertebras para materiales didacticos y visualizaciones interactivas.
- Control de calidad de digitalizacion: detectar escaneos incompletos o anomalos comparando la malla original con la reconstruccion del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio de pesos ocupa 2,1 GB, por lo que un checkpoint en fp32 podria requerir del orden de varios GB de VRAM, pero no se confirma el numero de parametros.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del repositorio, es plausible que quepa en GPUs de consumo, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no se documentan en la model card; el codigo de referencia esta en el repositorio de GitHub https://github.com/3D-fossils-Haag/nsm. No hay integracion conocida con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioVisionLab/run_v72 | NSM/DeepSDF con TriplanarDecoder para vertebras de escamosos | no disponible | no aplica | OpenRAIL | Hugging Face, 0 descargas |
| DeepSDF (referencia original) | Autoencoder SDF para formas 3D genericas | no disponible | no aplica | codigo abierto (repositorio original) | GitHub |
| Modelos NSM genericos de vertebrados | SDF para morfologia osea | no disponible | no aplica | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo vertebras presacras de escamosos (lagartos y algunas serpientes); su uso con otros huesos o taxones no esta validado.
- Sesgo de muestreo: 95 especimenes y 2896 mallas pueden no representar toda la variabilidad morfologica, especialmente de grupos raros o extintos.
- Riesgo de reconstrucciones plausibles pero incorrectas en fragmentos muy incompletos; conviene validar con criterio anatomico experto.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni agentes; cualquier descripcion en ese sentido seria un mal uso.
- La licencia OpenRAIL impone restricciones de uso (clausulas de uso responsable); debe revisarse antes de uso comercial o de redistribucion de pesos.
- No se documentan formatos de pesos ni instrucciones de inferencia en la model card; la reproducibilidad depende del repositorio de GitHub.
- Fecha de creacion y actualizacion inusualmente futuras en los metadatos (2026), lo que sugiere posible desfase o error de registro; conviene verificar la version antes de citar.
- Sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BioVisionLab/run_v72
- Repositorio GitHub (NSM): https://github.com/3D-fossils-Haag/nsm
- Repositorio GitHub citado (Vert-NSM): https://github.com/3D-fossils-Haag/vert-nsm
- Dataset de mallas: https://huggingface.co/datasets/BioVisionLab/vertebrae_meshes_v72
- Dataset de entrenamiento: https://huggingface.co/datasets/BioVisionLab/train_data
