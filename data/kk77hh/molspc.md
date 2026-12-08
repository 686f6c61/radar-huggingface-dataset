# kk77hh/MolSPC

## Resumen

MolSPC es un modelo de fundamentos moleculares (molecular foundation modeling) desarrollado por el usuario kk77hh y publicado en Hugging Face. Combina el modelado de grafos moleculares con el modelado de lenguaje para abordar dos tareas principales: la generacion de moleculas de novo y la optimizacion multiobjetivo de compuestos candidatos (lead optimization). El modelo permite condicionar la generacion a uno o varios descriptores quimicos simultaneamente, como QED, LogP, peso molecular (MW), aceptores y donadores de enlaces de hidrogeno (HBA/HBD), area de superficie polar topologica (TPSA) y numero de enlaces rotables (RB).

La propuesta tecnica se apoya en el enfoque MolCA (Molcule-Text Contrastive Alignment), que integra un codificador de grafos (GIN) con un modelo de lenguaje (Galactica 1.3B) mediante proyecciones y ajuste fino con LoRA. Sobre esta base, MolSPC anade un mecanismo de "reparacion del espacio quimico aprendido" (learned chemical-space repair) que selecciona ediciones estructurales y asigna etiquetas objetivo, concebido como una capa de aumento de datos y correccion de estructuras generadas.

El modelo se distribuye como un repositorio de 16 GB con checkpoints por etapas, scripts de entrenamiento y evaluacion, y un entorno Conda especifico (Python 3.8, PyTorch 2.0, PyTorch Geometric 2.3, CUDA 11.7). La informacion publica disponible es limitada: no se declaran licencia, idiomas ni pipeline, y no se han publicado resultados de benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida grafo-lenguaje: codificador GIN (GraphCL) + LLM Galactica 1.3B con alineamiento tipo MolCA |
| Parametros totales | no disponible (el LLM base Galactica 1.3B aporta 1.300 millones; el total del sistema no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de Galactica 1.3B, no declarada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dominio principal es notacion SMILES y descriptores quimicos) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.ckpt`); tokenizer y pesos SciBERT en `bert_pretrained/`; encoder GIN en `gin_pretrained/graphcl_80.pth` |

## Arquitectura y entrenamiento

MolSPC sigue una arquitectura hibrida de tres componentes: un codificador de grafos moleculares GIN preentrenado con GraphCL, un modelo de lenguaje Galactica 1.3B de Meta y un mecanismo de alineamiento entre ambos espacios de representacion inspirado en MolCA. El ajuste fino del LLM se realiza con LoRA, mientras que el encoder GNN se entrena de forma completa (`--tune_gnn`). La entrada se formula con una plantilla de prompt del tipo `[START_I_SMILES]{}[END_I_SMILES]`, y el entrenamiento se organiza en tres etapas: una etapa 1 y 2 heredadas del enfoque MolCA, y una etapa 3 especifica de MolSPC que parte de un checkpoint de etapa 2.

El entrenamiento utiliza pares de moleculas de optimizacion incluidos en `datasets/dataset_train.csv` y `datasets/dataset_test.csv`. Los scripts de preparacion generan directorios numerados por par molecular y muestrean 2.000 y 1.000 filas del conjunto de test para validacion (con `random_state=42`), seguidas de una permutacion sin semilla. El preentrenamiento de etapa 3 se ejecuta con 20 epocas y batch de 8, y el ajuste fino de lead optimization con 8 epocas y batch de 16, en ambos casos sobre dos GPU. La innovacion destacable es el modulo de reparacion del espacio quimico, que aplica ediciones estructurales sobre moleculas generadas y asigna etiquetas objetivo, documentado en `molecule_augmentation/ALGORITHM.md` y verificable mediante una suite de tests unitarios.

## Capacidades

- Generacion de moleculas de novo en notacion SMILES condicionada a descriptores quimicos.
- Optimizacion multiobjetivo de leads: permite combinar varios objetivos en una misma peticion (por ejemplo, `QED+MW`).
- Control de propiedades fisicoquimicas: QED, LogP, peso molecular, HBA, HBD, TPSA y enlaces rotables.
- Razonamiento sobre estructura molecular mediante el codificador de grafos, complementario a la representacion textual SMILES.
- Reparacion y aumento de datos quimicos: seleccion de ediciones estructurales y asignacion de etiquetas objetivo.
- Evaluacion contra oraculos: el sistema puede recibir el descriptor calculado correspondiente para tareas de oracle.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dominio esta acotado a quimica computacional.
- Capacidades especiales: modo de reparacion del espacio quimico integrado en el pipeline de datos.

## Casos de uso

- Generacion de candidatos en descubrimiento temprano de farmacos: el modelo permite solicitar moleculas con un QED objetivo y un peso molecular acotado, lo que sirve para poblar librerias iniciales con compuestos farmacologicamente plausibles antes del filtrado experimental.
- Optimizacion de leads multiobjetivo: un equipo de quimica medicinal puede condicionar la generacion a combinaciones como `LogP+TPSA` para explorar analogos que mantengan la permeabilidad y la solubilidad dentro de rangos deseados.
- Aumento de datos para modelos predictivos de propiedades: el modulo de reparacion genera estructuras editadas con etiquetas objetivo asignadas, util para ampliar conjuntos de entrenamiento de modelos QSAR con supervision controlada.
- Filtrado y correccion de librerias generadas: dado un conjunto de SMILES producidos por otro generador, MolSPC puede aplicar reparaciones estructurales y verificar la validez mediante RDKit antes de incorporarlos a un pipeline interno.
- Exploracion de espacio quimico en torno a un lead conocido: partiendo de pares moleculares de entrenamiento, el modelo propone variantes que modifican HBA/HBD o enlaces rotables, facilitando el analisis de relaciones estructura-actividad.
- Investigacion metodologica en modelos de fundamentos moleculares: el repositorio incluye scripts de preentrenamiento, ajuste fino y evaluacion reproducibles, lo que permite replicar experimentos y comparar politicas de reparacion con semillas y particiones documentadas.
- Generacion condicionada para cribado virtual previo: las moleculas generadas con descriptores controlados pueden priorizarse antes de pasar a docking o a calculos de energia libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de generacion molecular (validez, unicidad, novedad, similitud al lead o exito en objetivos multiples).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el LLM base Galactica 1.3B en precision de 16 bits requiere del orden de 3 GB solo para pesos, a los que se suman el encoder GIN, el tokenizer SciBERT y las activaciones; el ajuste fino con LoRA y batch 16 sobre dos GPU exige bastante mas.
- GPU recomendadas: los comandos de entrenamiento del autor usan dos GPU (`--devices 0,1`) sin especificar modelo; por el tamano del sistema, GPU de 24 GB o superiores (RTX 3090/4090, A100, H100) son el rango razonable.
- Cabe en GPU de consumo: previsiblemente si para inferencia en precision reducida en GPU de 24 GB; no confirmado por el autor.
- Opciones de despliegue: el repositorio esta orientado a ejecucion con PyTorch y PyTorch Geometric mediante `stage2.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolSPC | LLM base 1.3B + GIN | no disponible | Grafo + lenguaje con reparacion quimica | no disponible | Hugging Face (repo de 16 GB) |
| MolCA | LLM base + GNN | no disponible | Alineamiento molecula-texto | no disponible en esta ficha | Codigo publico en GitHub |
| Galactica 1.3B | 1.3B | no disponible en esta ficha | LLM cientifico | no disponible en esta ficha | Pesos publicos |

La comparacion cuantitativa con alternativas de generacion molecular condicionada no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- No se han publicado benchmarks ni metricas de validez, unicidad o novedad de las moleculas generadas, por lo que el rendimiento real es desconocido.
- Las comprobaciones de validez con RDKit no garantizan accesibilidad sintetica; las moleculas generadas requieren evaluacion quimica adicional.
- Las estimaciones de riesgo del profesor (teacher) no garantizan calibracion fuera de distribucion, segun advierte el propio autor.
- El pipeline de reparacion debe aplicarse unicamente sobre la particion de entrenamiento externa; aplicarlo sobre validacion o test invalidaria la evaluacion.
- La reproducibilidad exige registrar version del checkpoint, semilla, identidad de las particiones, politica de reparacion, numero real de generaciones, modo de supervision y directorio de auditoria.
- Los scripts de preparacion usan una permutacion sin semilla tras el muestreo, lo que introduce variabilidad no controlada en el orden de las filas.
- El entorno esta fijado a Python 3.8, PyTorch 2.0, PyTorch Geometric 2.3 y CUDA 11.7, lo que puede dificultar la integracion en stacks modernos.
- No hay informacion sobre sesgos, comportamiento multilingue ni robustez frente a entradas fuera de dominio.
- El repositorio no incluye los datos generados, checkpoints de resultados ni ficheros de prediccion, que se escriben en directorios especificos de cada experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kk77hh/MolSPC
- Arbol de datos y checkpoints: https://huggingface.co/kk77hh/MolSPC/tree/main
- Implementacion de MolCA: https://github.com/acharkq/MolCA
- Guia de aumento de datos: `molecule_augmentation/README.md` (dentro del repositorio)
- Algoritmo de reparacion: `molecule_augmentation/ALGORITHM.md` (dentro del repositorio)
- Entorno Conda: `environment.yml` (dentro del repositorio)
- Modelo base Galactica 1.3B: https://huggingface.co/facebook/galactica-1.3b
