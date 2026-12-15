# d33bs/morphcerna

## Resumen

morphcerna es un repositorio de modelos de decisión de pequeño tamano desarrollado por el usuario d33bs para analizar campos de microscopia de fluorescencia. El sistema lee 11 mediciones extraidas de una imagen y toma tres decisiones encadenadas: si la imagen esta enfocada o desenfocada, que algoritmo de segmentacion de nucleos ejecutar (umbral de Otsu con componentes conexas o umbral de Otsu con watershed) y que configuracion de parametros usar para ese algoritmo. No es un modelo generativo ni multimodal: es un conjunto de clasificadores tabulares y adaptadores sobre modelos de lenguaje pequenos que actuan como cabezas de decision.

El repositorio agrupa multiples implementaciones comparadas: una receta fija heuristica, arboles gradient-boosted (LightGBM, CatBoost), modelos tabulares de aprendizaje en contexto (TabPFN v2, TabICL v2), MLP tabulares (RealMLP, TabM) y adaptadores sobre Kev-0.8B y Nimble-9B. El objetivo es evaluar si el aprendizaje automatico supera a una receta manual fija en la seleccion de pipeline de segmentacion. La conclusion del propio autor es que ningun modelo entrenado supera a la receta fija en el cohorte independiente Aitslab (0,833 frente a 0,792), lo que convierte al repositorio en un estudio de reproducibilidad mas que en un artefacto listo para produccion.

El tamano total del repositorio es de 1,2 GB, dominado por los checkpoints de TabICL v2 (3 x 331 MB) y el adaptador LoRA de Nimble (166 MB). La licencia es por carpeta y el adaptador de Nimble es exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: arboles gradient-boosted, modelos tabulares en contexto (TabPFN v2, TabICL v2), MLP tabulares (RealMLP, TabM), cabezas de decision sobre LLM (Kev-0.8B sobre Qwen3.5-0.8B-Base, adaptador LoRA sobre Nimble-9B) y receta heuristica fija |
| Parametros totales | No disponible como cifra unica; el repositorio contiene 13 carpetas con modelos de 8 KB a 331 MB cada uno (1,2 GB en total) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada tabular de 11 caracteristicas por imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la entrada son 11 numeros, no texto) |
| Licencia | Por carpeta ("per-folder", "other"); el adaptador de Nimble es solo no comercial; enlace a LICENSES.md |
| Formato de pesos | safetensors, Python pickles (realmlp, tabm), ficheros .pt y .ckpt (solo tensores), JSON de contexto (tabpfn-context), configuracion y recibos de entrenamiento |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo sino una comparativa de familias. La receta fija (`fixed`, 8 KB) es una regla manual por tarea y actua como linea base. Los modelos de arboles (`lightgbm`, 150 KB; `catboost`, 46 KB) son gradient-boosted trees, uno por tarea. Los modelos tabulares en contexto (`tabpfn-context`, 24 KB; `tabicl-fine-tuned`, 3 x 331 MB) usan aprendizaje en contexto: TabPFN v2 lee las filas de entrenamiento en tiempo de prediccion y no almacena sus pesos en el repositorio; TabICL v2 se ajusta por tarea con un checkpoint por tarea que incluye estado de entrenamiento. `realmlp` (1,9 MB) y `tabm` (8,6 MB) son MLP tabulares de pytabkit, un modelo ajustado por tarea. `mitra-results` (0,9 MB) no contiene pesos: Mitra-v2 se ajusta dentro de cada prediccion.

Las variantes sobre LLM incluyen `kev-fine-tuned` (1,7 MB, tres cabezas de decision y cambios de adaptador sobre Kev-0.8B, basado en Qwen3.5-0.8B-Base), `kev-frozen-backbone` (66 KB, mismas tres cabezas con el backbone congelado), `kev-pointer` (2,1 MB, cabeza que elige entre las opciones permitidas) y `kev-residual` (16 KB, capas de correccion residual y control lineal sobre las probabilidades del puntero). El adaptador `nimble-fine-tuned-adapter` (166 MB) es un LoRA que ensena a Nimble a elegir el algoritmo, con base en Bespoke-Nimble-9B-v3 (adaptador Nimble fusionado sobre Qwen3.5-9B).

Los datos de entrenamiento son BBBC006v1 para la tarea de foco (particion por pocillo) y BBBC039v1 para algoritmo y configuracion (particion por placa). Los cohortes de test independientes son Aitslab-bioimaging1, Kromp (S-BSST265), BBBC038v1, HeLaCytoNuc y un barrido z de light-sheet, ninguno usado para ajuste ni seleccion. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre etiquetas de las tareas.

## Capacidades

- Clasificacion de foco en imagenes de microscopia de fluorescencia (enfocada o desenfocada).
- Seleccion de algoritmo de segmentacion de nucleos entre dos opciones: Otsu con componentes conexas u Otsu con watershed.
- Seleccion de configuracion de parametros para el algoritmo elegido.
- Entrada tabular de 11 caracteristicas numericas extraidas de la imagen; no procesa la imagen directamente.
- Encadenamiento de las tres decisiones (foco, algoritmo, configuracion) para producir una puntuacion F1 de cadena de segmentacion.
- Capacidad de aprendizaje en contexto en las variantes TabPFN v2 y TabICL v2 (sin reentrenamiento de pesos en el primer caso).
- No soporta tool calling, generacion de texto, vision directa, audio ni razonamiento multi-paso en el sentido de un LLM general.

## Casos de uso

- Seleccion automatica de pipeline en cribado de alto contenido: dado un campo de microscopia, el modelo decide que algoritmo de segmentacion ejecutar y con que parametros, evitando busqueda exhaustiva de hiperparametros por imagen en experimentos de cribado con miles de campos.
- Control de calidad de adquisicion: el paso de foco permite descartar imagenes desenfocadas antes de la segmentacion, reduciendo falsos positivos en el conteo de nucleos en pipelines de microscopia automatizada.
- Investigacion reproducible en bioimagen: el repositorio sirve como referencia metodologica para comparar recetas heuristicas frente a modelos tabulares y adaptadores sobre LLM en tareas de decision de pipeline, con cohortes independientes documentados.
- Prototipado de asistentes de analisis de imagen: las cabezas sobre Kev-0.8B y el adaptador de Nimble pueden integrarse en un asistente que recomiende configuracion de segmentacion a partir de estadisticas de la imagen, siempre como evidencia y no como decision de produccion.
- Evaluacion de modelos tabulares en contexto: `tabpfn-context` permite probar TabPFN v2 sobre las 11 caracteristicas sin reentrenar, util para validar si el aprendizaje en contexto aporta sobre arboles en un dominio cientifico concreto.
- Benchmarking de adaptadores LoRA en dominios cientificos: el adaptador de Nimble y las variantes de Kev permiten estudiar si el ajuste fino de un LLM pequeno aporta sobre un clasificador tabular en tareas de decision estructurada con entrada numerica.

## Benchmarks y rendimiento

| Modelo | Puntuacion tres tareas (piloto) | F1 de cadena (piloto) | F1 de cadena Aitslab (10 campos) |
|---|---|---|---|
| Receta fija | 0,709 | 0,797 | 0,833 |
| LightGBM | 0,723 | 0,804 | 0,792 |
| CatBoost | 0,774 | 0,800 | 0,792 |
| TabPFN v2 | 0,774 | 0,801 | 0,792 |
| TabICL v2 (ajustado donde la validacion lo eligio) | 0,774 | 0,801 | 0,792 |
| Kev fine-tuned | 0,600 | 0,790 | 0,792 |
| Kev frozen backbone | 0,589 | 0,790 | 0,792 |
| Kev original pointer | 0,631 | 0,795 | 0,821 |
| Kev + residual entrenado (diagnostico) | 0,773 | 0,794 | 0,792 |
| Kev prior, control lineal (diagnostico) | 0,774 | 0,799 | 0,684 |
| Nimble, adaptador ajustado | sin paso de foco | 0,797 | 0,833 |
| Nimble de serie, sin entrenamiento (fuera del repo) | sin paso de foco | 0,746 | 0,687 |

Observaciones del autor: en los campos de test piloto la mayoria de modelos entrenados superan a la receta fija en la puntuacion de tres tareas, pero la mayor parte de la brecha proviene del paso de foco, no de las decisiones de segmentacion. En Aitslab ningun modelo supera a la receta fija (0,833 frente a 0,792); diez campos es un test pequeno y muchos modelos empatan porque tomaron las mismas decisiones. Kev fine-tuned queda por debajo de la receta fija en el piloto (0,600 frente a 0,709) por su paso de foco (F1 macro de foco 0,23 frente a 0,54 de la receta fija). El adaptador de Nimble iguala a la receta fija en ambos cohortes pero no la supera. Las filas de residual y control lineal son diagnosticas porque los campos de test piloto se miraron antes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; los modelos tabulares pequenos (8 KB a 8,6 MB) caben en CPU y en cualquier GPU consumer. Los checkpoints de TabICL v2 (331 MB cada uno) y el adaptador de Nimble (166 MB) requieren cargar el modelo base correspondiente (TabICL v2 y Nimble-9B sobre Qwen3.5-9B), cuyo peso no esta en el repositorio.
- GPU recomendadas: no disponible; para las variantes sobre LLM (Kev-0.8B, Nimble-9B) se requiere una GPU con VRAM suficiente para el modelo base, no especificada en la informacion.
- Cabe en GPU consumer: si para los modelos tabulares; para Kev-0.8B y Nimble-9B depende del modelo base, no cuantificado en la informacion.
- Opciones de despliegue: no disponible; la libreria declarada es `morphcerna`, y los formatos incluyen safetensors, .pt, .ckpt y pickles de Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrada | Puntuacion tres tareas (piloto) | F1 de cadena Aitslab | Licencia |
|---|---|---|---|---|---|
| Receta fija | Regla manual | 11 medidas | 0,709 | 0,833 | Por carpeta |
| LightGBM | Arboles GBDT | 11 medidas | 0,723 | 0,792 | Por carpeta |
| CatBoost | Arboles GBDT | 11 medidas | 0,774 | 0,792 | Por carpeta |
| TabPFN v2 | Aprendizaje en contexto | 11 medidas | 0,774 | 0,792 | Por carpeta (pesos no incluidos) |
| Kev fine-tuned | Cabezas sobre LLM 0.8B | 11 medidas | 0,600 | 0,792 | Por carpeta |
| Nimble adaptador | LoRA sobre LLM 9B | 11 medidas | sin paso de foco | 0,833 | No comercial |

No se identifican modelos externos comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio repositorio.

## Limitaciones y advertencias

- Prototipos de investigacion: el autor indica explicitamente que las salidas deben tratarse como evidencia y no como decisiones de produccion.
- Ningun modelo entrenado supera a la receta fija en el cohorte Aitslab (0,833 frente a 0,792); el test de diez campos es pequeno y muchos modelos empatan.
- El paso de foco de Kev fine-tuned es debil (F1 macro 0,23 frente a 0,54 de la receta fija), lo que arrastra su puntuacion global.
- Las filas de residual y control lineal son diagnosticas porque los campos de test piloto se inspeccionaron previamente.
- Riesgo de ejecucion de codigo: los ficheros de `realmlp` y `tabm` son pickles de Python de objetos ajustados; cargarlos puede ejecutar codigo. Solo deben cargarse si se confia en el repositorio y tras verificar SHA256SUMS. Los .pt y .ckpt contienen solo tensores y deben cargarse con `torch.load(path, weights_only=True)`.
- Licencia por carpeta: es obligatorio leer LICENSES.md; el adaptador de Nimble es solo no comercial.
- La licencia de BBBC006v1 no estaba declarada con claridad en el momento de la publicacion.
- No se incluyen los pesos base de Qwen3.5, Kev, TabPFN v2, TabICL v2 ni Nimble; deben descargarse de sus paginas originales.
- TabDPT no esta incluido porque su fichero ajustado embebe los pesos originales.
- No hay informacion sobre sesgos, idiomas ni rendimiento fuera de los cohortes de microscopia citados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/d33bs/morphcerna
- Licencias por carpeta: https://huggingface.co/d33bs/morphcerna/blob/main/LICENSES.md
