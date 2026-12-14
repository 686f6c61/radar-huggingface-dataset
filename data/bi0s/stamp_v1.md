# bi0s/STAMP_V1

## Resumen

STAMP_V1 es una coleccion de quince checkpoints publicados por el autor bi0s (trabajo de Yuxuan Ren, Jiatong Li, Ziqiao Meng y Yatao Bian, National University of Singapore) que implementan STAMP (Sequential Tree Attachment-based Motif-Preserving representation), un lenguaje molecular topologico disenado para aprendizaje y edicion a nivel de fragmento. El repositorio no es un unico modelo cargable con `AutoModel.from_pretrained`, sino un conjunto de artefactos con tareas y formatos distintos: generacion de novo, infill de fragmentos, decoracion de scaffolds, encoders moleculares, adaptaciones MolT5 molecula-texto y ocho modelos de comparacion controlada de cuatro capas.

La relevancia del release esta en la representacion: STAMP codifica la molecula preservando motivos y topologia, lo que permite tareas de edicion fragment-level (linker design, extension de motivos, superestructuras) que las representaciones lineales como SMILES o SELFIES abordan con mas dificultad. En la comparacion controlada publicada, STAMP alcanza un 97,38 % de validez y un 75,54 % de calidad con 10.000 muestras generadas, frente a valores notablemente inferiores en SMILES, SELFIES, SAFE, fragSMILES, t-SMILES y MOLCANO.

El repositorio ocupa 9,4 GB e incluye pesos en formato PyTorch personalizado (`.pt`) y safetensors para las adaptaciones MolT5. La licencia es "other", lo que obliga a revisar los terminos concretos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelos any-order y controlados) y encoder-decoder T5 (MolT5); encoder tipo RoBERTa para representaciones moleculares |
| Parametros totales | Variable por checkpoint; los controlados van de 3.244.032 a 13.193.216 parametros (STAMP: 13.193.216) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de secuencia maxima en los modelos controlados; no disponible para el resto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | `.pt` (clases PyTorch personalizadas de STAMP) y `.safetensors` (MolT5) |

## Arquitectura y entrenamiento

Los ocho modelos `controlled_*` son Transformers causales estandar de 4 capas, hidden size 256, 8 cabezas de atencion, feed-forward de 1.024, activacion GELU, normalizacion post-capa, embeddings posicionales aprendidos, dropout 0,1 y longitud maxima de secuencia 256. Cada uno se entrena sobre su propia representacion (STAMP, SMILES, SELFIES, group-SELFIES, SAFE, fragSMILES, t-SMILES y MOLCANO) con el mismo split de 100.000/10.000/10.000 moleculas, AdamW, learning rate 3e-4, weight decay 0,01, batch 256, 10 epocas y semilla 42. El checkpoint STAMP usa un vocabulario de 19.469 tokens.

El resto de artefactos incluyen un modelo AO-GPT de generacion any-order (paso 300.000), adaptaciones de infill balanceado (3 epocas) y decoracion de scaffolds (10 epocas), encoders RoBERTa preentrenados con MLM y con regresion de descriptores sobre PubChem, y dos adaptaciones MolT5 sobre ChEBI-20 (molecula-a-texto y texto-a-molecula) partiendo de un padre de 350k. Los encoders conservan las cabezas de preentrenamiento MLM/MTR, no las cabezas especificas de MoleculeNet o MoleculeACE. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de moleculas de novo y mutacion con PMO congelado (checkpoint `ao_generation`).
- Diseno de linkers, extension de motivos y generacion de superestructuras mediante infill de fragmentos.
- Decoracion de scaffolds moleculares.
- Extraccion de embeddings moleculares y fine-tuning supervisado de propiedades con los encoders `encoder_mlm` y `encoder_mtr`.
- Molecular captioning (molecula a texto) con `molt5_mol2text_valid_best`.
- Generacion de moleculas condicionada por texto con `molt5_text2mol_valid_best`.
- Generacion controlada comparativa en ocho representaciones distintas (STAMP, SMILES, SELFIES, group-SELFIES, SAFE, fragSMILES, t-SMILES, MOLCANO).
- Carga programatica via un loader PyTorch standalone incluido en la raiz del Hub que devuelve logits de tokens para las ocho arquitecturas.
- Soporte de tool calling, agentes y modo thinking: no disponible.

## Casos de uso

- Diseno de linkers en drug discovery: el checkpoint `fragment_infill` permite conectar dos fragmentos conocidos generando el linker, lo que acelera la exploracion de series quimicas sin reescribir el resto de la molecula.
- Decoracion de scaffolds en quimica medicinal: `scaffold_decoration` anade sustituyentes sobre un nucleo fijo, util para generar librerias enfocadas manteniendo el esqueleto farmacoforico.
- Generacion de novo con preservacion de motivos: `ao_generation` produce moleculas nuevas manteniendo motivos definidos por el usuario, adecuado para campanas de hit expansion donde ciertos fragmentos deben conservarse.
- Busqueda por similitud y cribado virtual: los encoders `encoder_mlm` y `encoder_mtr` generan embeddings moleculares que pueden indexarse en bases vectoriales para recuperar compuestos proximos a una consulta.
- Fine-tuning de propiedades: sobre los encoders se pueden anadir cabezas supervisadas para predecir solubilidad, toxicidad o actividad, reutilizando el preentrenamiento sobre PubChem.
- Descripcion automatica de moleculas: `molt5_mol2text_valid_best` convierte una estructura en una descripcion textual en ingles, util para enriquecer bases de datos quimicas con anotaciones legibles.
- Generacion condicionada por texto: `molt5_text2mol_valid_best` permite pasar de una descripcion en lenguaje natural a una molecula candidata, aplicable en interfaces de busqueda conversacional sobre repositorios quimicos.
- Investigacion comparativa de representaciones: los ocho modelos `controlled_*` sirven como baseline reproducible para estudiar el efecto de la representacion molecular en validez y calidad de generacion.

## Benchmarks y rendimiento

Resultados archivados de la comparacion controlada de cuatro capas, con 10.000 muestras generadas, temperatura 1,0 y top-k 50, ejecucion unica:

| Representacion | Vocabulario | Parametros | Validez (%) | Calidad (%) |
|---|---|---|---|---|
| STAMP | 19.469 | 13.193.216 | 97,38 | 75,54 |
| SMILES | 37 | 3.244.032 | 79,66 | 55,21 |
| SELFIES | 95 | 3.273.728 | 100,00 | 43,21 |
| group-SELFIES | 90 | 3.271.168 | 100,00 | 46,40 |
| SAFE | 65 | 3.258.368 | 47,81 | 32,77 |
| fragSMILES | 4.303 | 5.428.224 | 91,87 | 66,76 |
| t-SMILES | 50 | 3.250.688 | 87,71 | 58,42 |
| MOLCANO | 349 | 3.403.776 | 40,21 | 31,37 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general, dado que el modelo es especifico de quimica molecular.

## Requisitos de hardware

- VRAM estimada: los modelos controlados (entre 3,2 y 13,2 millones de parametros) caben holgadamente en cualquier GPU consumer con 4 GB o mas; los checkpoints MolT5 adaptados desde un padre de 350k requieren mas memoria, aunque no se especifica la cifra exacta.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4090) es suficiente para los modelos controlados; para los checkpoints MolT5 y los encoders conviene una RTX 4090 o una A100 si se procesan lotes grandes.
- Cabe en GPU consumer: si, al menos los modelos controlados y previsiblemente los encoders.
- Opciones de despliegue: los `.pt` requieren el loader PyTorch standalone incluido en la raiz del Hub; los MolT5 pueden cargarse con Transformers (T5). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STAMP_V1 (controlado) | 13,2 M | 256 | Generacion molecular fragment-level | other | Hugging Face |
| SMILES baseline (controlado) | 3,2 M | 256 | Generacion molecular lineal | other | Hugging Face (mismo repo) |
| SELFIES baseline (controlado) | 3,3 M | 256 | Generacion molecular con representacion robusta | other | Hugging Face (mismo repo) |
| MolT5 adaptado | no disponible | no disponible | Molecula-texto y texto-molecula | other | Hugging Face (mismo repo) |

No se dispone de comparaciones con modelos externos a este release en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un unico modelo cargable: cada checkpoint debe descargarse completo con su vocabulario y configuracion, y el root no funciona con `AutoModel.from_pretrained`.
- Los `.pt` usan clases PyTorch personalizadas de STAMP, lo que impide cargarlos con herramientas estandar sin el loader incluido.
- Los encoders incluyen solo las cabezas de preentrenamiento MLM/MTR, no las cabezas especificas de MoleculeNet o MoleculeACE.
- Los pesos de preentrenamiento MolT5 standalone no estan incluidos en el release.
- Los sistemas de API con language model congelado usados en el paper no forman parte de esta coleccion.
- Los adaptadores publicos para t-SMILES y MOLCANO requieren sincronizacion con el codigo experimental original.
- Los resultados de la comparacion controlada son de una sola ejecucion, no de cinco semillas como los resultados de modelos grandes.
- El modelo esta orientado exclusivamente al ingles y al dominio quimico; no es un modelo de proposito general.
- La licencia "other" exige revisar los terminos antes de uso comercial.
- Riesgo de alucinacion estructural: las moleculas generadas pueden ser invalidas o no sintetizables; la validez reportada del 97,38 % en STAMP implica que una fraccion no despreciable de muestras no es valida.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bi0s/STAMP_V1
- Dataset: https://huggingface.co/datasets/bi0s/STAMP_V1-data
- Paper: https://arxiv.org/abs/2610.18438
- Codigo y ejemplos ejecutables: https://github.com/YuX-Ren/STAMP_V1
- Manifest con tamanos y SHA-256: https://huggingface.co/bi0s/STAMP_V1/blob/main/manifest.json
