# kojima-r/molscaletransfer-chemlm-203.65m-f1-CC2

## Resumen

molscaletransfer-chemlm-203.65m-f1-CC2 es un modelo de lenguaje quimico basado en arquitectura BERT de 203,65 millones de parametros, afinado para la tarea de regresion `f1-CC2` del benchmark MoleculeNet. Lo publica el usuario kojima-r como fine-tuning del checkpoint base `sagawa/molscaletransfer-chemlm-203.65m`, desarrollado por Tatsuya Sagawa y Ryosuke Kojima en el estudio sobre transferencia de modelos quimicos a gran escala (arXiv:2602.11618, 2026).

El modelo resuelve un problema concreto de quimioinformatica: predecir una propiedad molecular continua (el objetivo `f1-CC2`) a partir de la representacion SMILES de una molecula. Es relevante porque forma parte de una linea de investigacion que evalua sistematicamente como escalan los modelos de lenguaje quimico preentrenados (ChemLM) cuando se transfieren a tareas downstream de MoleculeNet, y porque el checkpoint permite reproducir el resultado del paper con un pipeline de inferencia bien definido.

Su uso esta orientado a investigacion y evaluacion de modelos quimicos, no a un chatbot generico: el modelo es un encoder de clasificacion/regresion de secuencias, no un modelo generativo de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con codigo de modelado propio de MolScaleTransfer (`BertForSequenceClassificationMolecule`) |
| Parametros totales | 205.545.473 (metadatos del Hub); 203,65 M segun el nombre del checkpoint base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 22 tokens (longitud maxima de secuencia de la tarea `f1-CC2`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada en notacion SMILES, no texto natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: tamano del repo 0,8 GB, creado y actualizado el 20 de diciembre de 2026, 0 descargas y 0 likes en el momento de la consulta. El tokenizador recomendado en la model card es `ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`.

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT especializado en quimica, con una cabeza de regresion para una unica salida escalar. No usa `AutoModel` estandar: requiere las clases `PretrainedBertConfig` y `BertForSequenceClassificationMolecule` del repositorio MolScaleTransfer, lo que indica una implementacion de atencion y embedding adaptada a SMILES. La entrada se procesa como secuencia de tokens SMILES con longitud maxima de 22, lo que limita el modelo a moleculas pequenas.

El preentrenamiento proviene del checkpoint base `sagawa/molscaletransfer-chemlm-203.65m`, del estudio de Sagawa y Kojima sobre transferencia de ChemLM a tareas downstream. El fine-tuning para `f1-CC2` se hizo con AdamW, learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. Estos hiperparametros siguen el Apendice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`. El resultado reportado es una unica ejecucion con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el paper reporta la media de tres semillas.

Un detalle operativo importante: el modelo predice el objetivo estandarizado. Para recuperar el valor adimensional hay que multiplicar por `scaling_factor` y sumar `offset`, ambos en `task_meta.json`. Ademas, los SMILES deben canonicalizarse exactamente como en entrenamiento: `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`.

## Capacidades

- Regresion de propiedades moleculares a partir de SMILES: salida escalar unica para el objetivo `f1-CC2`.
- Procesamiento de secuencias SMILES cortas (hasta 22 tokens), adecuado para moleculas pequenas.
- Inferencia por lotes con `padding="max_length"` y `truncation=True` mediante el tokenizador MoLFormer.
- No es un modelo generativo: no produce texto, codigo ni conversacion.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades multimodales.
- No hay soporte multilingue en el sentido habitual: la unica "lengua" de entrada es la notacion SMILES.

## Casos de uso

- Prediccion de propiedades fisicoquimicas en cribado virtual: dado un conjunto de moleculas candidatas en SMILES, el modelo devuelve el valor estandarizado de la propiedad `f1-CC2` en una sola pasada, lo que permite priorizar compuestos antes de simulaciones o ensayos costosos.
- Reproduccion de resultados de investigacion: el checkpoint permite replicar la puntuacion de test (MAE 0,0101) del estudio de Sagawa y Kojima sobre el split oficial de MoleculeNet, util para validar pipelines de evaluacion.
- Baseline para comparativas de transfer learning: al ser un fine-tuning de un checkpoint de 203,65 M, sirve como referencia frente a modelos quimicos de mayor o menor escala en la misma tarea.
- Filtrado previo en pipelines de descubrimiento de farmacos: integrar el modelo como etapa de scoring en un flujo que descarte moleculas con valores predichos fuera de rango antes de pasar a docking molecular.
- Analisis de sensibilidad al tokenizador y a la canonicalizacion: el modelo permite estudiar como afectan variaciones en la canonicalizacion de SMILES o en la longitud maxima de secuencia a la precision de la regresion.
- Docencia y formacion en quimioinformatica: ejemplo autocontenido de fine-tuning de un ChemLM con codigo de modelado propio, util para ensenar transfer learning en dominios cientificos.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado | Notas |
|---|---|---|---|---|---|
| f1-CC2 (MoleculeNet) | Regresion | f1-CC2 | MAE (menor es mejor) | 0,0101 | Una ejecucion, semilla 0, split oficial de MolScaleTransfer |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos similares. El paper reporta la media de tres semillas, pero ese valor no aparece en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB de pesos mas activaciones; en bf16 o fp16, alrededor de 0,4 GB. Con lotes pequenos cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo esta sobredimensionado para GPUs de datacenter.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al requerir codigo de modelado propio (`BertForSequenceClassificationMolecule`), no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa; el despliegue recomendado es via `transformers` con el repositorio MolScaleTransfer clonado y anadido al `sys.path`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano (203,65 M) y la longitud de secuencia (22 tokens), se espera una latencia muy baja por molecula en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molscaletransfer-chemlm-203.65m-f1-CC2 | 203,65 M | 22 tokens | Regresion f1-CC2 (MoleculeNet) | Apache-2.0 | Hugging Face, requiere codigo MolScaleTransfer |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65 M | no disponible | Checkpoint base de ChemLM (preentrenamiento) | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible en la informacion | no disponible | Modelo quimico preentrenado; se usa aqui solo como tokenizador | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de precision.

## Limitaciones y advertencias

- El modelo solo predice el objetivo `f1-CC2`; no es un predictor general de propiedades moleculares ni un modelo generativo.
- La longitud maxima de secuencia es de 22 tokens, lo que excluye moleculas grandes o complejas.
- Los resultados reportados corresponden a una unica ejecucion con semilla 0; el paper usa la media de tres semillas, por lo que el 0,0101 puede no ser representativo de la varianza entre semillas.
- La salida esta estandarizada: omitir la multiplicacion por `scaling_factor` y la suma de `offset` produce valores sin sentido fisico.
- La canonicalizacion de SMILES debe coincidir exactamente con la de entrenamiento (`isomericSmiles=False`); cualquier desviacion puede degradar la precision.
- Requiere codigo de modelado propio del repositorio MolScaleTransfer; no funciona con `AutoModel` estandar, lo que complica su integracion en stacks de produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion en el sentido habitual (no genera texto) ni cobertura de dominios quimicos fuera de MoleculeNet.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el tokenizador de terceros pueden tener condiciones adicionales que deben verificarse antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-f1-CC2
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador MoLFormer: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
