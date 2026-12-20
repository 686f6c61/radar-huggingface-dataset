# kojima-r/molscaletransfer-chemlm-203.65m-freesolv

## Resumen

`kojima-r/molscaletransfer-chemlm-203.65m-freesolv` es un modelo de lenguaje quimico basado en BERT, con 205,5 millones de parametros, especializado en la prediccion de una propiedad molecular concreta: la solubilidad acuosa (tarea `freesolv` de MoleculeNet). Lo publica el usuario `kojima-r` como un checkpoint derivado del modelo base `sagawa/molscaletransfer-chemlm-203.65m`, que forma parte del estudio de escala de Sagawa y Kojima publicado en arXiv:2602.11618.

El modelo recibe moleculas en formato SMILES y devuelve un unico valor de regresion que representa la energia libre de solvatacion estandarizada. Su relevancia radica en que demuestra que un modelo quimico de lenguaje preentrenado a escala media (203,65M parametros) puede transferirse a tareas de prediccion de propiedades con un ajuste fino relativamente sencillo, alcanzando un RMSE de 0,2666 en la particion de test oficial de MoleculeNet.

La arquitectura es un transformer encoder de tipo BERT con una cabeza de clasificacion/regresion (`BertForSequenceClassificationMolecule`) implementada en un paquete propio, `MolScaleTransfer`, por lo que no es compatible con `AutoModel` de forma directa. La licencia es Apache-2.0 y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (`BertForSequenceClassificationMolecule`, implementacion custom de MolScaleTransfer) |
| Parametros totales | 205.545.473 (~205,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 46 tokens (longitud maxima de secuencia usada en la tarea) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | No aplica (entrada en SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT con 203,65M parametros de backbone y una cabeza de regresion de una sola salida. Hereda el preentrenamiento del checkpoint `sagawa/molscaletransfer-chemlm-203.65m`, un modelo de lenguaje quimico entrenado sobre SMILES dentro del estudio *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (Sagawa y Kojima, arXiv:2602.11618, 2026). El detalle del corpus de preentrenamiento y del numero de tokens no se especifica en la model card.

El ajuste fino se realizo sobre la tarea `freesolv` de MoleculeNet, con el objetivo `expt` y metrica RMSE, usando la particion oficial distribuida con el repositorio MolScaleTransfer. La configuracion de entrenamiento es: optimizador AdamW, learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, clipping de gradiente 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. El resultado publicado corresponde a una unica ejecucion con semilla 0; el articulo reporta la media de tres semillas.

El tokenizador empleado es el de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`), y las moleculas deben canonicalizarse exactamente como en entrenamiento mediante `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`. La salida del modelo es un valor en la escala estandarizada del objetivo; debe multiplicarse por el `scaling_factor` de `task_meta.json` para volver a unidades originales, aunque el offset medio no se distribuye con el checkpoint.

## Capacidades

- Prediccion de propiedades moleculares: regresion de una unica propiedad a partir de un SMILES (en este checkpoint, solubilidad acuosa `freesolv`).
- Procesamiento de moleculas en formato SMILES con longitud maxima de 46 tokens.
- Inferencia por lotes (`padding="max_length"`, `truncation=True`) mediante el tokenizador de MoLFormer.
- Integracion con el ecosistema Hugging Face Hub a traves de `snapshot_download`, aunque requiere el codigo de modelado de MolScaleTransfer.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues: es un modelo discriminativo de regresion.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Cribado virtual de solubilidad en descubrimiento de farmacos: el modelo predice la solubilidad acuosa de candidatos a partir de su SMILES, lo que permite descartar moleculas con baja solubilidad antes de sintetizarlas. Es adecuado porque la tarea `freesolv` mide exactamente esa propiedad con un RMSE de 0,2666 sobre la escala estandarizada.
- Priorizacion de compuestos en pipelines de quimica computacional: se puede integrar como filtro previo en un flujo que genere moleculas (por ejemplo, con modelos generativos) y ordenar los candidatos por solubilidad prevista.
- Analisis de series quimicas: dado un conjunto de analogos estructurales, el modelo puntua cada variante y permite identificar tendencias de solubilidad dentro de una familia de compuestos.
- Validacion de modelos de QSAR: sirve como linea base de transfer learning para comparar frente a descriptores clasicos o modelos especificos de la tarea en `freesolv`.
- Etiquetado automatico de moleculas no etiquetadas: se puede usar para generar predicciones preliminares de solubilidad sobre grandes librerias de SMILES, siempre que la longitud no supere los 46 tokens.
- Investigacion en modelos de lenguaje quimico: permite reproducir el resultado del articulo de Sagawa y Kojima y analizar el efecto de la escala del modelo (203,65M) en la transferencia a tareas de regresion.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| freesolv (MoleculeNet) | RMSE (menor es mejor) | 0,2666 | Ejecucion unica con semilla 0; el articulo reporta la media de tres semillas |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB para los pesos (205,5M parametros x 4 bytes) mas activaciones; en bf16/fp16, en torno a 0,4 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe con holgura en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, porque requiere el codigo de modelado custom de MolScaleTransfer. El despliegue recomendado es mediante `transformers` con el repositorio clonado y `sys.path.insert(0, "MolScaleTransfer")`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-freesolv | 205,5M | 46 tokens | Regresion freesolv | Apache-2.0 | Hugging Face Hub |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M | No disponible | Modelo base preentrenado (SMILES) | Apache-2.0 | Hugging Face Hub |
| MoLFormer-XL-both-10pct (IBM) | No disponible | No disponible | Modelo quimico de lenguaje (tokenizador usado) | No disponible | Hugging Face Hub |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa de RMSE.

## Limitaciones y advertencias

- El resultado de RMSE (0,2666) corresponde a una unica ejecucion con semilla 0; no es la media de tres semillas que reporta el articulo, por lo que puede no ser representativo del rendimiento esperado.
- La salida esta en escala estandarizada; es imprescindible multiplicar por `scaling_factor` de `task_meta.json` para obtener unidades originales, y el offset medio no se distribuye con el checkpoint, lo que impide recuperar la escala absoluta completa.
- La longitud maxima de secuencia es de 46 tokens, lo que limita el modelo a moleculas pequenas o medianas; moleculas mas grandes se truncan y las predicciones pierden fiabilidad.
- Requiere canonicalizacion exacta de los SMILES con `isomericSmiles=False`; cualquier desviacion respecto al preprocesamiento de entrenamiento degrada las predicciones.
- No es compatible con `AutoModel` ni con herramientas de despliegue estandar (vLLM, llama.cpp, Ollama, TGI); depende del codigo custom de MolScaleTransfer.
- El modelo esta especializado en una unica propiedad (`freesolv`) y no generaliza a otras tareas sin un nuevo ajuste fino.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de moleculas de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del tokenizador de IBM (MoLFormer) por si imponen requisitos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-freesolv
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Articulo: https://arxiv.org/abs/2602.11618
- Tokenizador MoLFormer: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
