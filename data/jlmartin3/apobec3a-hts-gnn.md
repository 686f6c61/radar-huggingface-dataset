# jlmartin3/apobec3a-hts-gnn

## Resumen

APOBEC3A HTS GNN es una red neuronal de grafos (GNN) desarrollada por jlmartin3 para predecir mediciones de actividad de compuestos obtenidas en una campana de cribado de alto rendimiento (HTS) contra APOBEC3A, una citidina desaminasa humana implicada en mutagenesis. El modelo resuelve una tarea de regresion: dado un compuesto representado como grafo molecular, estima el valor del endpoint `SD` del ensayo AID 493011 de PubChem BioAssay.

No es un modelo de lenguaje ni un Transformer de texto: es un modelo de quimioinformatica construido con PyTorch y PyTorch Geometric que combina capas GCN, un componente de autoencoder variacional de grafos (VGAE) y un Set Transformer para la lectura a nivel de grafo. El repositorio ocupa 0,2 GB e incluye el checkpoint de PyTorch Lightning `model.ckpt`, correspondiente a la epoca 22 de entrenamiento.

Su relevancia ahora es acotada pero concreta: se publica como recurso de investigacion reproducible (codigo de descarga, preprocesado, particionado, entrenamiento e inferencia en GitHub) para virtual screening frente a un objetivo terapeutico poco cubierto por modelos publicos de prediccion de actividad. No hay descargas ni likes registrados en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN: 3 capas GCN + componente VGAE + Set Transformer readout + capa de regresion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre grafos moleculares) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en punto flotante) |
| Idiomas soportados | no disponible (tarea de regresion sobre estructura molecular, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`model.ckpt`) |

Dimensiones internas declaradas en la model card: 3 capas GCN, dimension oculta GNN de 256, dimension latente de nodo de 50, dimension latente de grafo de 256, normalizacion por lotes activada, dimension oculta del Set Transformer de 1024, checkpoint de la epoca 22.

## Arquitectura y entrenamiento

El modelo procesa moleculas como grafos y aprende representaciones con tres capas de Graph Convolutional Network de 256 dimensiones ocultas y normalizacion por lotes. El componente de Variational Graph Autoencoder trabaja con representaciones latentes de nodo de 50 dimensiones y de grafo de 256 dimensiones. La agregacion a nivel de molecula se realiza con un Set Transformer de 1024 dimensiones ocultas, seguido de una capa de regresion que produce el valor de actividad estimado. No usa atencion sobre secuencias ni tokenizacion de texto.

El entrenamiento se realizo sobre datos del ensayo primario AID 493011 de la base PubChem BioAssay, con objetivo APOBEC3A, endpoint `SD` y formulacion de tarea de regresion. El repositorio asociado contiene el codigo de obtencion de datos, preprocesado, particionado de conjuntos, entrenamiento e inferencia. No se indica en la informacion disponible el volumen de compuestos, el numero de tokens o muestras procesadas, la composicion exacta del conjunto ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detalla si el VGAE se entrena de forma conjunta o como etapa de preentrenamiento.

## Capacidades

- Prediccion de actividad de compuestos frente a APOBEC3A: regresion del endpoint `SD` por compuesto a partir de su grafo molecular.
- Representacion de moleculas como grafos mediante PyTorch Geometric.
- Aprendizaje de representaciones latentes de nodo y de grafo (componente VGAE).
- Agregacion de nivel de grafo con Set Transformer, adecuada para ensembles de descriptores de molecula.
- Ejecucion de inferencia mediante el script `predict.py` del repositorio GitHub asociado.
- No dispone de generacion de texto, razonamiento verbal, codigo, matematicas, vision ni audio.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues: no hay entrada ni salida de lenguaje natural.

## Casos de uso

- Filtrado previo a ensayo experimental: usar el modelo para puntuar una libreria de compuestos frente a APOBEC3A y priorizar unos cientos de candidatos antes de una campana in vitro, reduciendo coste y tiempo de cribado.
- Virtual screening de librerias comerciales: ejecutar `predict.py` sobre grafos generados a partir de SMILES de librerias de proveedores para ordenar compuestos por actividad estimada en el endpoint `SD`.
- Enriquecimiento de un pipeline de drug discovery: integrar el modelo como etapa de puntuacion intermedia que asigne una probabilidad continua de actividad y alimente modelos posteriores de docking o de prediccion de toxicidad.
- Priorizacion de analogos de compuestos activos: generar analogos estructurales de hits del ensayo y evaluar si el modelo conserva o mejora la prediccion de actividad, guiando campanas de optimizacion de peptidos o moleculas pequenas sinteticas frente a APOBEC3A.
- Reproduccion y benchmarking de metodologia GNN: usar el repositorio como referencia reproducible para comparar arquitecturas GNN (GCN, VGAE, Set Transformer) sobre un dataset publico concreto de PubChem BioAssay.
- Investigacion sobre mutagensis mediada por APOBEC: puntuar compuestos con potencial inhibidor de APOBEC3A en estudios computacionales previos a experimentos de biologia molecular, con validacion experimental obligatoria.
- Deteccion de compuestos despriorizados: aplicar el modelo para descartar compuestos con prediccion muy baja antes de invertir recursos en sintesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numerica; con dimensiones ocultas de 256-1024 y checkpoint de 0,2 GB, la inferencia es viable en GPU de consumo y previsiblemente tambien en CPU para lotes pequenos.
- GPU recomendadas: no se especifican en la model card; por la arquitectura y el tamano del checkpoint, cualquier GPU con soporte CUDA (por ejemplo RTX 3060, RTX 4090, A100, H100) es suficiente, sin que haya datos de rendimiento que justifiquen una en concreto.
- Cabe en GPU de consumo: si, previsiblemente, dado que el checkpoint completo ocupa 0,2 GB; no hay mediciones publicadas.
- Opciones de despliegue: inferencia via PyTorch Lightning y PyTorch Geometric usando `predict.py` del repositorio `jlmartin3/hts-gnn`. No es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria (GNN para HTS de APOBEC3A) ni resultados cuantitativos que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Las predicciones son estimaciones computacionales y no constituyen confirmacion experimental de actividad de un compuesto.
- El rendimiento y la generalizacion dependen del conjunto de cribado, las condiciones del ensayo y la particion de entrenamiento/validacion.
- Las predicciones deben validarse experimentalmente antes de extraer conclusiones sobre actividad inhibidora.
- Modelo destinado a investigacion; no debe usarse en entornos clinicos ni terapeuticos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; cabe esperar sesgo hacia la distribucion quimica del ensayo AID 493011 y hacia las condiciones especificas de ese ensayo.
- Riesgo de alucinacion aplicable a modelos generativos; en este modelo de regresion el riesgo equivalente es la extrapolacion fuera del dominio quimico de entrenamiento, no cuantificada.
- Limitaciones de idioma: no aplica, el modelo no acepta texto; acepta unicamente grafos moleculares.
- Licencia MIT: permisiva y compatible con uso comercial en terminos de licencia, pero el autor restringe explicitamente el uso a investigacion y lo excluye de aplicacion clinica o terapeutica.
- Caveat de produccion: el modelo requiere el codigo externo de PyTorch Geometric y la implementacion custom del repositorio GitHub; no se puede cargar con la libreria `transformers`. Se recomienda fijar versiones de dependencias y validar el checkpoint epoca 22 frente a datos propios antes de desplegarlo.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jlmartin3/apobec3a-hts-gnn
- GitHub (codigo de datos, entrenamiento e inferencia): https://github.com/jlmartin3/hts-gnn
- PubChem BioAssay: https://pubchem.ncbi.nlm.nih.gov/
