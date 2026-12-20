# kojima-r/molscaletransfer-chemlm-203.65m-E1-CAM

## Resumen

`kojima-r/molscaletransfer-chemlm-203.65m-E1-CAM` es un modelo de lenguaje quimico (chemical language model) basado en arquitectura BERT, afinado para la tarea de regresion `E1-CAM` del conjunto de datos MoleculeNet. Lo publica el usuario `kojima-r` como fine-tune del checkpoint de 203,65 millones de parametros `sagawa/molscaletransfer-chemlm-203.65m`, desarrollado por Tatsuya Sagawa y Ryosuke Kojima en el estudio *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026).

El modelo resuelve un problema concreto de quimica computacional: predecir una propiedad molecular continua (E1-CAM) a partir de la representacion SMILES de una molecula. Es relevante porque forma parte de un estudio sistematico sobre como escalan los modelos de lenguaje quimico preentrenados cuando se transfieren a tareas downstream de MoleculeNet, y porque demuestra que un encoder de ~200M de parametros puede alcanzar un MAE de 0,0038 en la tarea objetivo.

El modelo tiene 205.545.473 parametros, un tamano de repositorio de 0,8 GB y una longitud maxima de secuencia de 22 tokens. Se publica bajo licencia Apache-2.0 y en formato safetensors, con la libreria `transformers`, aunque requiere codigo de modelado personalizado del repositorio MolScaleTransfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT personalizado (encoder tipo transformer) |
| Parametros totales | 205.545.473 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 22 tokens (longitud maxima de secuencia de la tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | sagawa/molscaletransfer-chemlm-203.65m |
| Tarea | E1-CAM (regresion) |
| Metrica | MAE (menor es mejor) |
| Puntuacion de test | 0,0038 (ejecucion unica, semilla 0) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de arquitectura personalizada (`PretrainedBertConfig` y `BertForSequenceClassificationMolecule` del paquete `molscaletransfer`), no un `AutoModel` estandar de `transformers`. Toma como entrada secuencias de SMILES tokenizadas con el tokenizador de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`) y produce un unico valor de regresion por molecula. La salida esta estandarizada: para recuperar la unidad original en hartree hay que multiplicar por `scaling_factor` y sumar `offset`, ambos disponibles en `task_meta.json` del repositorio.

El afinado parte del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m` y se realiza sobre la tarea E1-CAM del split oficial de MoleculeNet distribuido con MolScaleTransfer. El entrenamiento usa AdamW con learning rate 3e-5, betas (0.9, 0.98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1.0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. Estos hiperparametros siguen el apendice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`. El resultado reportado (0,0038 de MAE) corresponde a una unica ejecucion con semilla 0; el paper reporta la media sobre tres semillas.

## Capacidades

- Prediccion de propiedades moleculares: regresion de un valor continuo (E1-CAM) a partir de SMILES.
- Procesamiento de representaciones SMILES: entrada de texto quimico tokenizado con el tokenizador de MoLFormer.
- Clasificacion/regresion de moleculas: la cabeza `BertForSequenceClassificationMolecule` produce un unico logit de regresion.
- Transfer learning: el checkpoint esta afinado desde un modelo preentrenado de mayor escala, lo que permite reutilizar la representacion aprendida.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especializado de regresion, no un asistente conversacional.
- Sin capacidades multilingues en el sentido de lenguaje natural: opera sobre SMILES, no sobre texto en idiomas humanos.
- Sin modo de pensamiento (etiquetas think), vision ni audio.

## Casos de uso

- Prediccion de propiedades energeticas de moleculas: dado un SMILES canonico, el modelo devuelve el valor E1-CAM escalado, util para cribado rapido de candidatos en pipelines de quimica computacional.
- Cribado virtual de bibliotecas quimicas: se pueden evaluar miles de moleculas en lote con el tokenizador de MoLFormer y el modelo en modo `eval()` para priorizar compuestos antes de calculos DFT mas costosos.
- Integracion en pipelines de descubrimiento de farmacos: el modelo sirve como estimador rapido de una propiedad concreta dentro de un flujo mayor que combine varios predictores de MoleculeNet.
- Validacion de modelos de transferencia: como checkpoint de referencia para reproducir o comparar resultados del estudio MolScaleTransfer en la tarea E1-CAM.
- Fine-tuning adicional: al estar bajo Apache-2.0 y con codigo abierto en MolScaleTransfer, se puede reentrenar sobre otros splits o tareas de regresion molecular.
- Investigacion academica en modelos de lenguaje quimico: permite estudiar el efecto del escalado (203,65M de parametros) en la transferencia a tareas downstream.
- Generacion de caracteristicas para modelos aguas abajo: el encoder puede usarse para extraer representaciones de moleculas que alimenten clasificadores o modelos de regresion adicionales.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| E1-CAM | MAE | 0,0038 | Ejecucion unica, semilla 0, split oficial de MoleculeNet con MolScaleTransfer |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos similares. El paper reporta la media sobre tres semillas, pero la model card solo indica el resultado de una ejecucion con semilla 0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 205,5M de parametros en bf16 el peso ocupa aproximadamente 0,4 GB, y en fp32 unos 0,8 GB, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM libre para inferencia en bf16/fp16; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, dado el tamano del modelo (205,5M de parametros) y la longitud de secuencia maxima de 22 tokens.
- Opciones de despliegue: el modelo requiere el codigo de modelado de MolScaleTransfer (`molscaletransfer.pretraining.modeling`), por lo que no funciona con `AutoModel` estandar; se puede ejecutar con PyTorch y `transformers` cargando el tokenizador de MoLFormer. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-E1-CAM | 205.545.473 | 22 tokens | E1-CAM (regresion) | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M (segun nombre) | no disponible | Preentrenamiento quimico | Apache-2.0 (segun model card) | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Tokenizador/encoder quimico | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad. No se conocen otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido conversacional, pero el modelo puede producir predicciones erroneas fuera de la distribucion de entrenamiento de E1-CAM.
- Limitaciones de contexto: la longitud maxima de secuencia es de 22 tokens, lo que restringe el tamano de las moleculas que puede procesar; moleculas mas grandes se truncan.
- Preprocesamiento obligatorio: los SMILES deben canonicalizarse exactamente como en entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`); no hacerlo invalida las predicciones.
- Salida estandarizada: el modelo predice un objetivo estandarizado; es imprescindible aplicar `scaling_factor` y `offset` de `task_meta.json` para obtener hartree.
- Dependencia de codigo externo: requiere clonar el repositorio MolScaleTransfer y usar clases personalizadas; no es compatible con `AutoModel` estandar.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y sin garantias; el modelo base tambien es Apache-2.0 segun la model card.
- Caveat para produccion: el resultado de 0,0038 corresponde a una unica ejecucion con semilla 0; el paper reporta la media sobre tres semillas, por lo que la variabilidad entre semillas no se refleja en la model card.
- Idiomas: no disponible; el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-E1-CAM
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador MoLFormer: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
