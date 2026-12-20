# kojima-r/molscaletransfer-chemlm-203.65m-tox21

## Resumen

`molscaletransfer-chemlm-203.65m-tox21` es un modelo de lenguaje quimico (chemical language model) basado en arquitectura BERT, desarrollado por kojima-r como fine-tuning del checkpoint de 203,65 millones de parametros de `sagawa/molscaletransfer-chemlm-203.65m`. El modelo resuelve una tarea de clasificacion multitarea sobre moleculas representadas como cadenas SMILES: predecir 12 actividades toxicas distintas del conjunto de datos tox21 de MoleculeNet (receptores nucleares, respuesta al estres y vias de toxicidad).

El modelo es relevante como ejemplo de transfer learning en el dominio quimico: parte de un modelo preentrenado con enmascaramiento de tokens sobre SMILES y se ajusta a una tarea concreta de prediccion de propiedades moleculares. La model card reporta un ROC-AUC de 82,8752 % en el split oficial de MoleculeNet (una sola ejecucion con semilla 0), y el articulo asociado (arXiv:2602.11618) estudia como escalan los modelos quimicos de lenguaje al transferir a tareas downstream. Su licencia Apache-2.0 y su tamano moderado (0,8 GB en el repositorio) lo hacen practicable en infraestructura de investigacion convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con arquitectura personalizada de MolScaleTransfer |
| Parametros totales | 205.556.748 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 242 tokens (longitud maxima de secuencia en la tarea) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (el modelo opera sobre cadenas SMILES, no sobre lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT adaptado al dominio quimico, con una cabeza de clasificacion multitarea (`BertForSequenceClassificationMolecule`) que produce 12 logits, uno por cada sub-tarea de tox21: `NR-AR`, `NR-AR-LBD`, `NR-AhR`, `NR-Aromatase`, `NR-ER`, `NR-ER-LBD`, `NR-PPAR-gamma`, `SR-ARE`, `SR-ATAD5`, `SR-HSE`, `SR-MMP` y `SR-p53`. La entrada son cadenas SMILES tokenizadas con el tokenizador de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`), canonizadas mediante `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`.

El preentrenamiento parte del checkpoint de 203,65 M de parametros del estudio de Sagawa y Kojima (*How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?*, arXiv:2602.11618), que investiga la transferencia de modelos quimicos de lenguaje a gran escala. El fine-tuning sobre tox21 emplea AdamW con learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. Los hiperparametros siguen el Apendice B.4 del articulo y los scripts oficiales `scripts/transfer/finetune_*.sh` del repositorio MolScaleTransfer.

## Capacidades

- Prediccion de toxicidad multitarea: genera 12 logits (uno por sub-tarea de tox21) a partir de una cadena SMILES; debe aplicarse sigmoid a cada logit.
- Clasificacion de propiedades moleculares: el modelo esta especializado en la tarea tox21, no en generacion de texto.
- Procesamiento de moleculas en formato SMILES: requiere canonizacion consistente con el entrenamiento.
- Inferencia por lotes: acepta listas de SMILES con padding y truncamiento hasta `max_seq_length` (242).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de lenguaje natural.
- No es un modelo generativo: no produce texto ni SMILES nuevos, solo puntuaciones de clasificacion.

## Casos de uso

- Cribado temprano de toxicidad en descubrimiento de farmacos: el modelo puntua 12 endpoints toxicos de tox21 en una sola pasada, lo que permite priorizar compuestos candidatos antes de ensayos experimentales costosos. Es adecuado porque cubre simultaneamente receptores nucleares y vias de respuesta al estres.
- Filtrado de librerias quimicas virtuales: dado un conjunto de SMILES generados o recuperados de bases de datos, se aplica el modelo por lotes para descartar moleculas con alta probabilidad de actividad toxica en cualquiera de los 12 sub-tareas.
- Priorizacion en pipelines de QSAR: el modelo puede actuar como caracterizador base cuyos logits se combinan con descriptores clasicos en modelos downstream, aprovechando su preentrenamiento sobre SMILES.
- Analisis de series quimicas: al evaluar analogos de un compuesto lider, las diferencias en los 12 logits indican que modificaciones estructurales reducen la senal toxica.
- Investigacion en transfer learning quimico: sirve como punto de partida para fine-tuning en otras tareas de MoleculeNet, dado que la arquitectura y los scripts de entrenamiento son publicos.
- Validacion de modelos generativos de moleculas: se usa como evaluador externo de toxicidad para comprobar si las moleculas generadas por modelos generativos cumplen criterios de seguridad.
- Docencia y reproduccion de experimentos: el modelo y el codigo de MolScaleTransfer permiten reproducir el estudio de escalado de modelos quimicos de lenguaje con un checkpoint de 203,65 M de parametros.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| tox21 | ROC-AUC (%) | 82,8752 | Ejecucion unica con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el articulo reporta la media de tres semillas |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1 GB en precision completa (fp32) para los 205,56 M de parametros; alrededor de 0,4-0,5 GB en bf16/fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Tambien es viable la inferencia en CPU para lotes pequenos, dado el tamano moderado del modelo.
- Opciones de despliegue: el modelo requiere el codigo de modelado del repositorio MolScaleTransfer (`PretrainedBertConfig`, `BertForSequenceClassificationMolecule`), por lo que no funciona con `AutoModel` estandar. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molscaletransfer-chemlm-203.65m-tox21 | 205,56 M | 242 tokens | tox21 (12 subtareas) | Apache-2.0 | Hugging Face, requiere codigo MolScaleTransfer |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65 M | no disponible | preentrenamiento quimico (SMILES) | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | representaciones moleculares | no disponible | Hugging Face (tokenizador usado por este modelo) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en tox21; no debe esperarse buen rendimiento en otras tareas de propiedades moleculares sin fine-tuning adicional.
- El resultado de 82,8752 % ROC-AUC corresponde a una unica ejecucion con semilla 0; la variabilidad entre semillas no se documenta en la model card.
- Requiere canonizacion de SMILES identica a la del entrenamiento (`isomericSmiles=False`); una canonizacion distinta puede degradar las predicciones.
- Requiere el codigo de modelado de MolScaleTransfer y un tokenizador externo (`ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`), lo que anade dependencias y riesgo de ejecucion de codigo remoto.
- La longitud maxima de secuencia es de 242 tokens; moleculas mas grandes se truncan.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las predicciones son probabilidades de clasificacion y no deben interpretarse como determinaciones experimentales de toxicidad.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo hereda los posibles sesgos del dataset tox21 y del preentrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias.
- Para produccion, conviene validar el modelo contra datos propios y considerar la calibracion de los logits antes de usar umbrales de decision.

## Enlaces

- Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-tox21
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Articulo: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
