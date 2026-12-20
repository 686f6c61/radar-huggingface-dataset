# kojima-r/molscaletransfer-chemlm-203.65m-lipo

## Resumen

`molscaletransfer-chemlm-203.65m-lipo` es un modelo de lenguaje quimico basado en arquitectura BERT, desarrollado por kojima-r como fine-tuning del checkpoint de 203,65 M de parametros de la familia MolScaleTransfer (sagawa/molscaletransfer-chemlm-203.65m). El modelo resuelve una tarea de regresion de propiedades moleculares: predecir la solubilidad lipofilica (tarea `lipo` del benchmark MoleculeNet) a partir de representaciones SMILES de moleculas.

El modelo forma parte del estudio de escala de Sagawa y Kojima, *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026), que investiga hasta que punto los modelos de lenguaje quimico preentrenados a gran escala transfieren bien a tareas moleculares concretas. La relevancia actual radica en que demuestra un flujo de transfer learning reproducible sobre un encoder quimico de ~205 M de parametros, con licencia Apache-2.0 y pesos en safetensors.

El checkpoint esta especializado exclusivamente en la tarea `lipo` (regresion de un unico objetivo `y`), con una puntuacion de test de 0,5290 en RMSE sobre el split oficial de MoleculeNet, y una longitud maxima de secuencia de 181 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, arquitectura personalizada `PretrainedBertConfig`) |
| Parametros totales | 205.545.473 (~203,65 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 181 tokens (longitud maxima de secuencia en la tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de lenguaje quimico sobre SMILES, no de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 203,65 M de parametros con una cabeza de clasificacion para regresion (`BertForSequenceClassificationMolecule`), definida en el repositorio MolScaleTransfer. No utiliza `AutoModel` estandar de transformers, sino codigo de modelado propio que debe importarse desde el repositorio. El tokenizador asociado es el de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`), lo que indica que el modelo opera sobre secuencias de tokens SMILES.

El entrenamiento parte del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m` y aplica fine-tuning supervisado sobre la tarea `lipo` de MoleculeNet. La configuracion de entrenamiento, segun el autor, es: optimizador AdamW, learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomico, sin warmup, sin weight decay, gradient clipping 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion, y autocast en bf16. Estos hiperparametros siguen el apendice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`. El resultado reportado corresponde a una unica ejecucion con semilla 0 (el paper reporta la media sobre tres semillas).

## Capacidades

- Regresion de propiedades moleculares: predice un valor escalar estandarizado para la tarea `lipo` (solubilidad lipofilica) a partir de SMILES.
- Procesamiento de secuencias SMILES: acepta moleculas representadas como cadenas SMILES canonicas, con truncado y padding hasta 181 tokens.
- Inferencia por lotes: el ejemplo de uso procesa varias moleculas simultaneamente con `padding="max_length"`.
- Salida escalar en escala estandarizada: el valor debe multiplicarse por `scaling_factor` de `task_meta.json` para volver a la escala original.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues; es exclusivamente un encoder de clasificacion/regresion para quimica.

## Casos de uso

- Cribado virtual de solubilidad lipofilica: dado un conjunto de candidatos en SMILES, el modelo predice su valor `lipo` en una sola pasada por lotes, lo que permite filtrar moleculas con baja solubilidad antes de sintetizarlas o probarlas experimentalmente.
- Priorizacion en pipelines de descubrimiento de farmacos: integrar el modelo como filtro intermedio en un flujo que genere moleculas (por ejemplo, con modelos generativos) y descarte las que no cumplan un umbral de lipofilicidad.
- Analisis de series quimicas: evaluar como varia la solubilidad lipofilica al modificar grupos funcionales en una familia de compuestos, usando el modelo para puntuar cada analogo.
- Validacion de modelos de lenguaje quimico: servir como referencia de transfer learning para comparar el rendimiento de checkpoints de distinto tamano de la familia MolScaleTransfer sobre la misma tarea.
- Investigacion reproducible en MoleculeNet: reproducir el resultado de 0,5290 RMSE con el split oficial y la configuracion de entrenamiento documentada, como linea base en estudios de escala.
- Enriquecimiento de bases de datos quimicas: puntuar grandes catalogos de SMILES canonicos con inferencia por lotes para anadir una estimacion de lipofilicidad a cada compuesto.
- Deteccion de moleculas problematicas en control de calidad: marcar compuestos con valores extremos de solubilidad lipofilica que puedan indicar errores de representacion o propiedades no deseadas.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado |
|---|---|---|---|---|
| `lipo` (MoleculeNet) | Regresion | `y` | RMSE (menor es mejor) | 0,5290 (semilla 0, split oficial) |

El autor indica que el paper reporta la media sobre tres semillas, pero en la informacion disponible solo se incluye el resultado de la ejecucion con semilla 0. No se han publicado en la informacion disponible resultados de otros benchmarks ni comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,5 GB en fp32 para el modelo de 205,5 M de parametros (el tamano del repositorio es de 0,8 GB en safetensors); en bf16/fp16 se reduce a unos 0,4-0,8 GB. La memoria adicional depende del tamano de lote y de la longitud de secuencia (maximo 181 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, y tambien en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 2 GB o mas de VRAM; tambien puede ejecutarse en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no se documentan opciones estandar como vLLM, llama.cpp, Ollama o TGI, ya que el modelo requiere codigo de modelado personalizado del repositorio MolScaleTransfer y no es compatible con `AutoModel` de transformers. El despliegue documentado es mediante PyTorch y el codigo del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kojima-r/molscaletransfer-chemlm-203.65m-lipo` | 205,5 M | 181 tokens | Regresion `lipo` (RMSE 0,5290) | Apache-2.0 | Hugging Face |
| `sagawa/molscaletransfer-chemlm-203.65m` | ~203,65 M | no disponible | Preentrenamiento quimico (checkpoint base) | Apache-2.0 | Hugging Face |
| `ibm-research/MoLFormer-XL-both-10pct` | no disponible | no disponible | Modelo de lenguaje quimico (tokenizador compartido) | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de resultados de benchmarks de los modelos comparables para establecer una comparativa numerica de rendimiento.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea `lipo`; no es un modelo de proposito general ni puede usarse para otras tareas de MoleculeNet sin reentrenamiento.
- Requiere codigo de modelado personalizado del repositorio MolScaleTransfer; no funciona con `AutoModel` estandar de transformers, lo que anade friccion al despliegue.
- Los SMILES deben canonicalizarse exactamente como en el entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`); una canonicalizacion distinta puede degradar las predicciones.
- La salida esta en escala estandarizada y debe multiplicarse por `scaling_factor` de `task_meta.json`; el offset de la media no se distribuye con el benchmark, por lo que la conversion a unidades originales es incompleta.
- El resultado reportado (0,5290 RMSE) corresponde a una unica semilla (semilla 0), no a la media de tres semillas del paper; puede haber variabilidad entre ejecuciones.
- Longitud maxima de secuencia de 181 tokens: las moleculas mas grandes se truncan, lo que puede afectar a la prediccion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir predicciones poco fiables fuera de la distribucion de moleculas vista en entrenamiento.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del checkpoint base y del tokenizador de MoLFormer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-lipo
- Checkpoint base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Tokenizador MoLFormer-XL: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Paper: https://arxiv.org/abs/2602.11618
