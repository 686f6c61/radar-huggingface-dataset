# kojima-r/molscaletransfer-chemlm-203.65m-E2-CC2

## Resumen

`kojima-r/molscaletransfer-chemlm-203.65m-E2-CC2` es un modelo de lenguaje quimico (chemical language model, ChemLM) basado en arquitectura BERT, con 205,5 millones de parametros, afinado por transferencia sobre la tarea de regresion `E2-CC2` del conjunto de datos MoleculeNet. Lo publica el usuario `kojima-r` como derivado del checkpoint de 203,65M de parametros del estudio de escalado de Sagawa y Kojima, *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026).

El modelo recibe cadenas SMILES canonicalizadas y devuelve un unico valor de regresion estandarizado, que se desestandariza con los campos `scaling_factor` y `offset` de `task_meta.json` para recuperar la magnitud fisica en hartree. La tarea `E2-CC2` es una prediccion de propiedad molecular de MoleculeNet con metrica MAE, y el modelo reporta un MAE de 0,0056 en la particion de test oficial con semilla 0.

Su relevancia practica es acotada pero clara: sirve como referencia reproducible de transfer learning en dominios cientificos, con un pipeline de inferencia documentado, licencia Apache-2.0 y un tamano que cabe en GPU de consumo. No es un modelo conversacional ni multilingue: es un encoder especializado en una unica propiedad molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), implementacion propietaria `BertForSequenceClassificationMolecule` |
| Parametros totales | 205.545.473 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 22 tokens (longitud maxima de secuencia de la tarea `E2-CC2`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, GPTQ ni AWQ) |
| Idiomas soportados | no disponible (entrada en SMILES; no es un modelo de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es un encoder tipo BERT con una cabeza de clasificacion/regresion para moleculas (`BertForSequenceClassificationMolecule`). El modelo parte del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m` y se afina por transferencia sobre la tarea de regresion `E2-CC2` de MoleculeNet. El tokenizador no se distribuye con el checkpoint: la model card indica usar el de `ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`.

El ajuste fino sigue el Apendice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW, tasa de aprendizaje 3e-5, betas (0,9; 0,98), decaimiento polinomial, sin warmup, sin weight decay, clipping de gradiente de 1,0, hasta 500 epocas con parada temprana (paciencia 10) sobre la metrica de validacion y autocast en bf16. Los datos de preentrenamiento del modelo base (numero de tokens y composicion del corpus) no se detallan en la informacion disponible. Tampoco se documenta el uso de RLHF ni DPO, algo esperable en un encoder de regresion.

## Capacidades

- Prediccion de una unica propiedad molecular de regresion (`E2-CC2`) a partir de una cadena SMILES.
- Salida de un logit escalar que requiere desestandarizacion con `scaling_factor` y `offset` para obtener hartree.
- Procesamiento de entradas de hasta 22 tokens con relleno y truncado (`padding="max_length"`, `max_length=meta["max_seq_length"]`).
- Requiere canonicalizacion estricta de SMILES: `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues de lenguaje natural.
- No dispone de modo de razonamiento (etiquetas think) ni de entrada de vision o audio.

## Casos de uso

- Filtrado virtual en cribado de moleculas: usar el modelo como estimador rapido de la propiedad `E2-CC2` sobre bibliotecas de SMILES canonicalizados, ordenando candidatos antes de pasar a calculos cuanticos de mayor coste.
- Validacion de pipelines de quimioinformatica: servir como referencia reproducible (semilla 0, MAE 0,0056) para comprobar que la canonicalizacion de SMILES y el preprocesado son correctos antes de escalar a otros modelos.
- Reproduccion de resultados de investigacion: al seguir exactamente la configuracion del Apendice B.4 del paper, permite replicar el punto de la curva de escalado correspondiente a 203,65M de parametros.
- Estimacion de propiedades en entornos con GPU de consumo: con 205,5M de parametros y secuencias de 22 tokens, la inferencia por lotes es viable en tarjetas de gama media para conjuntos de miles de moleculas.
- Generacion de caracteristicas para modelos aguas abajo: extraer representaciones del encoder y usarlas como entrada de modelos de regresion o clasificacion sobre propiedades relacionadas.
- Deteccion de derivas en datos de entrada: al ser un regresor sensible a la canonicalizacion, desviaciones en el MAE sobre un conjunto de control pueden senalar cambios no deseados en el pipeline de curacion de SMILES.
- Docencia y experimentacion en transfer learning cientifico: ejemplo completo y licenciado en Apache-2.0 de ajuste fino de un ChemLM con codigo de modelado propio.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado | Notas |
|---|---|---|---|---|---|
| E2-CC2 | Regresion | E2-CC2 | MAE (menor es mejor) | 0,0056 | Una ejecucion con semilla 0 sobre la particion oficial de MoleculeNet distribuida con MolScaleTransfer; el paper reporta la media de tres semillas |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,0 GB en fp32 para los 205,5M de parametros, mas el overhead de activaciones; con bf16 o fp16 baja a unos 0,4-0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090, A100 o H100 son sobradas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la model card solo describe inferencia con PyTorch y `transformers` cargando el codigo de modelado del repositorio MolScaleTransfer.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-E2-CC2 | 205,5M | 22 tokens | Regresion E2-CC2 (MAE 0,0056) | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M | no disponible | Modelo base preentrenado | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible en la informacion | no disponible | Encoder molecular general (tokenizador usado aqui) | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo predice una unica propiedad (`E2-CC2`) y no es reutilizable directamente para otras tareas sin un nuevo ajuste fino.
- La longitud maxima de secuencia es de 22 tokens, lo que excluye moleculas grandes o SMILES largos.
- La salida esta estandarizada: omitir la multiplicacion por `scaling_factor` y la suma de `offset` produce valores sin significado fisico.
- La canonicalizacion de SMILES debe coincidir exactamente con la del entrenamiento; cualquier diferencia degrada la prediccion sin aviso.
- No se distribuye el tokenizador en el repositorio: depende de `ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`, lo que implica ejecutar codigo remoto.
- No funciona con `AutoModel` estandar: requiere clonar el repositorio MolScaleTransfer e importar `PretrainedBertConfig` y `BertForSequenceClassificationMolecule`.
- El resultado reportado corresponde a una unica semilla (0); la variabilidad entre semillas no se documenta en esta ficha.
- Riesgo de alucinacion: no aplica en el sentido conversacional, pero si existe riesgo de extrapolacion incorrecta fuera de la distribucion quimica de MoleculeNet.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; conviene revisar tambien la licencia del modelo base y del tokenizador externo.
- En produccion, el coste real no esta en la inferencia sino en el preprocesado (RDKit para canonicalizar) y en la gestion del codigo de modelado personalizado.

## Enlaces

- Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-E2-CC2
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio de codigo: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
