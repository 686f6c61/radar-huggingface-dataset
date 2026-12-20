# kojima-r/molscaletransfer-chemlm-203.65m-g298

## Resumen

`molscaletransfer-chemlm-203.65m-g298` es un modelo de lenguaje quimico (Chemical Language Model, ChemLM) basado en BERT y ajustado para regresion de propiedades moleculares sobre la tarea `g298` del benchmark MoleculeNet. Lo publica el usuario `kojima-r` como fine-tune del checkpoint de 203,65 millones de parametros de `sagawa/molscaletransfer-chemlm-203.65m`, perteneciente al estudio de escala de Sagawa y Kojima *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026).

El modelo recibe cadenas SMILES canonicalizadas y devuelve un unico valor escalar de regresion correspondiente a la energia libre de solvatacion en agua (tarea `g298`), evaluada con MAE. Con una longitud maxima de secuencia de 24 tokens, esta disenado exclusivamente para inferencia de una propiedad concreta, no para generacion de texto ni para conversacion.

Su relevancia radica en que forma parte de un estudio sistematico sobre como escalan los modelos quimicos preentrenados al transferirlos a tareas downstream, y en que publica el codigo de modelado y los pesos bajo licencia Apache-2.0, lo que permite reproducir el resultado y reutilizar el backbone para otras tareas de MoleculeNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de clasificacion/regresion molecular (`BertForSequenceClassificationMolecule`) |
| Parametros totales | 205.545.473 (~205,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24 tokens (longitud maxima de secuencia para la tarea `g298`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dominio de entrada es SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 203,65 millones de parametros preentrenado como modelo de lenguaje quimico sobre SMILES y posteriormente ajustado con transfer learning para la tarea de regresion `g298`. La arquitectura es personalizada: no se carga con `AutoModel`, sino con las clases `PretrainedBertConfig` y `BertForSequenceClassificationMolecule` del repositorio MolScaleTransfer. El tokenizador empleado es el de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`), y las entradas deben canonicalizarse con `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`.

El ajuste fino se realizo con AdamW, learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomico, sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. Estos hiperparametros siguen el apendice B.4 del paper y los scripts `scripts/transfer/finetune_*.sh`. La model card no detalla el numero de tokens de preentrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

## Capacidades

- Regresion de una unica propiedad molecular (`g298`) a partir de SMILES canonicalizados.
- Prediccion de energia libre de solvatacion en agua en escala estandarizada; la salida debe multiplicarse por `scaling_factor` de `task_meta.json` para volver a la escala original.
- Procesamiento de moleculas de hasta 24 tokens SMILES; las secuencias mas largas se truncan.
- No es un modelo generativo: no produce texto ni SMILES nuevos.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multimodales.
- No hay soporte multilingue en el sentido habitual: la unica "lengua" de entrada es la notacion SMILES.

## Casos de uso

- Cribado virtual de solubilidad: dado un conjunto de candidatos en SMILES, el modelo estima la energia libre de solvatacion en agua para priorizar compuestos con mayor probabilidad de solubilidad aceptable antes de sintetizarlos.
- Filtrado en pipelines de descubrimiento de farmacos: integrado como etapa de scoring en un flujo que descarta moleculas con valores predichos fuera de rango, reduciendo el numero de candidatos que pasan a simulaciones costosas.
- Analisis de series quimicas: aplicar el modelo a una familia de analogos para estimar tendencias de solvatacion y guiar modificaciones estructurales.
- Benchmarking y reproduccion: servir como referencia reproducible del ajuste de transferencia sobre MoleculeNet `g298`, comparando el resultado (MAE 0,4576 en una ejecucion con semilla 0) con la media de tres semillas del paper.
- Generacion de caracteristicas para modelos aguas abajo: usar las representaciones del encoder como embedding molecular en modelos de prediccion de toxicidad o actividad, reutilizando el backbone de 203,65 M de parametros.
- Validacion de calidad de datos: detectar discrepancias entre valores experimentales de solvatacion y predicciones del modelo en bases de datos internas, marcando registros sospechosos para revision.

## Benchmarks y rendimiento

| Tarea | Categoria | Metrica | Resultado | Notas |
|---|---|---|---|---|
| `g298` (MoleculeNet) | Regresion | MAE (menor es mejor) | 0,4576 | Ejecucion unica con semilla 0 sobre el split oficial distribuido con MolScaleTransfer; el paper reporta la media de tres semillas |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas de MoleculeNet para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,85 GB solo de pesos (205,5 M de parametros), mas activaciones; en bf16/fp16, alrededor de 0,45 GB de pesos.
- Cabe con holgura en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) y en CPU para lotes pequenos.
- GPU recomendadas para lotes grandes o evaluacion masiva: A100, H100, L40S o RTX 4090.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura personalizada, la via soportada es cargar el modelo con las clases del repositorio MolScaleTransfer sobre PyTorch y `transformers`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kojima-r/molscaletransfer-chemlm-203.65m-g298` | 205,5 M | 24 tokens | Regresion `g298` | Apache-2.0 | Hugging Face, requiere codigo de MolScaleTransfer |
| `sagawa/molscaletransfer-chemlm-203.65m` | ~203,65 M | no disponible | Modelo base preentrenado (ChemLM) | Apache-2.0 | Hugging Face |
| `ibm-research/MoLFormer-XL-both-10pct` | no disponible | no disponible | Modelo quimico preentrenado; aqui solo se usa su tokenizador | no disponible | Hugging Face |

No hay en la informacion proporcionada resultados comparativos de rendimiento frente a otros modelos en la tarea `g298`, por lo que no es posible establecer una comparativa numerica fiable.

## Limitaciones y advertencias

- El resultado publicado (MAE 0,4576) corresponde a una unica ejecucion con semilla 0; el paper reporta la media de tres semillas, por lo que la variabilidad entre ejecuciones no esta cuantificada en esta ficha.
- La salida esta en escala estandarizada; si no se multiplica por `scaling_factor`, los valores no tienen unidades fisicas. El desplazamiento de la media no se distribuye con este benchmark, lo que impide recuperar la escala original completa.
- La longitud maxima de 24 tokens trunca moleculas grandes; los resultados en compuestos fuera de esa distribucion son poco fiables.
- Requiere canonicalizacion exacta de SMILES y el tokenizador de MoLFormer-XL; cualquier desviacion en el preprocesado degrada las predicciones.
- Arquitectura personalizada: no funciona con `AutoModel` ni con herramientas de despliegue estandar sin adaptacion.
- Riesgo de extrapolacion: es un modelo de regresion especifico de una tarea, no un predictor general de propiedades; usarlo en otra propiedad sin reentrenar la cabeza no es valido.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre MoleculeNet, hereda los sesgos de composicion y cobertura de ese dataset.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del modelo base y del tokenizador de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-g298
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio de codigo MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Paper: https://arxiv.org/abs/2602.11618
- Tokenizador MoLFormer-XL: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
