# kojima-r/molscaletransfer-chemlm-203.65m-f1-PBE0

## Resumen

`molscaletransfer-chemlm-203.65m-f1-PBE0` es un modelo de lenguaje quimico (chemical language model) basado en arquitectura BERT, con 205,5 millones de parametros, afinado para predecir la propiedad molecular `f1-PBE0` a partir de cadenas SMILES. Lo publica el usuario `kojima-r` en Hugging Face como fine-tuning del checkpoint de 203,65M de parametros del estudio de escalado de Sagawa y Kojima, *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026).

El modelo resuelve una tarea de regresion supervisada sobre el conjunto de datos MoleculeNet: recibe una molecula codificada en SMILES y devuelve un unico valor escalar estandarizado que, tras aplicar el factor de escala y el desplazamiento indicados en `task_meta.json`, corresponde a la propiedad `f1-PBE0`. Su relevancia radica en que demuestra la transferibilidad de modelos quimicos preentrenados a escala moderada (203,65M de parametros) hacia tareas de prediccion de propiedades, con un error absoluto medio (MAE) de 0,0083 en el split de test oficial.

Al tratarse de un checkpoint de investigacion con 0 descargas y 0 likes, su interes es principalmente academico y de reproducibilidad: requiere el codigo de modelado del repositorio MolScaleTransfer (no funciona con `AutoModel` estandar) y un tokenizador externo de MoLFormer-XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT quimico (encoder transformer con arquitectura custom de MolScaleTransfer) |
| Parametros totales | 205.545.473 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 22 tokens (longitud maxima de secuencia de la tarea `f1-PBE0`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada en SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT adaptado al dominio quimico, denominado `BertForSequenceClassificationMolecule` en el codigo de MolScaleTransfer. La entrada son cadenas SMILES tokenizadas con el tokenizador de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`), y la salida es una cabeza de clasificacion/regresion que produce un unico logit por molecula. La arquitectura no es compatible con las clases estandar de `transformers`, por lo que es necesario clonar el repositorio MolScaleTransfer e importar `PretrainedBertConfig` y `BertForSequenceClassificationMolecule`.

El preentrenamiento parte de `sagawa/molscaletransfer-chemlm-203.65m`, un checkpoint de 203,65M de parametros del estudio de escalado de modelos quimicos de Sagawa y Kojima. El fine-tuning se realizo sobre la tarea `f1-PBE0` de MoleculeNet con el split oficial distribuido en MolScaleTransfer. Los hiperparametros documentados son: optimizador AdamW, learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping 1.0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. El checkpoint publicado corresponde a una unica ejecucion con semilla 0; el articulo reporta la media sobre tres semillas.

## Capacidades

- Prediccion de propiedades moleculares: regresion de la propiedad `f1-PBE0` a partir de SMILES canonicos.
- Procesamiento de moleculas pequenas: la longitud maxima de secuencia es de 22 tokens, adecuada para farmacos y compuestos de baja masa molecular.
- Inferencia por lotes: acepta tensores con `input_ids` y `attention_mask` y devuelve logits por muestra.
- Desestandarizacion de salidas: el modelo predice un valor estandarizado que debe transformarse con `scaling_factor` y `offset` de `task_meta.json`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues: es un encoder de regresion de proposito especifico.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Cribado virtual de compuestos: el modelo permite puntuar rapidamente bibliotecas de moleculas en SMILES para priorizar candidatos segun la propiedad `f1-PBE0`, reduciendo el numero de compuestos que pasan a calculos DFT o experimentos.
- Integracion en pipelines de quimioinformatica: al ser un encoder de 205M de parametros con salida escalar, puede insertarse como paso de puntuacion dentro de flujos RDKit que canonicalizan SMILES antes de la inferencia.
- Reproduccion de resultados academicos: sirve para verificar el MAE de 0,0083 reportado en el split oficial de MoleculeNet con semilla 0, util en estudios de transferencia de modelos quimicos.
- Comparacion de estrategias de transfer learning: al ser un checkpoint de una escala concreta (203,65M) del estudio de Sagawa y Kojima, permite contrastar el rendimiento frente a otros tamanos del mismo linaje.
- Filtrado previo en generacion molecular: combinado con modelos generativos de moleculas, puede actuar como filtro de propiedades para descartar candidatos generados que no cumplan el umbral de `f1-PBE0`.
- Docencia e investigacion en modelos de lenguaje quimico: su tamano moderado y su licencia Apache-2.0 facilitan su uso en entornos academicos para ilustrar fine-tuning de encoders BERT sobre datos moleculares.

## Benchmarks y rendimiento

| Tarea | Categoria | Metrica | Resultado | Notas |
|---|---|---|---|---|
| f1-PBE0 (MoleculeNet) | Regresion | MAE (menor es mejor) | 0,0083 | Semilla 0, split oficial de MolScaleTransfer; el articulo reporta media de 3 semillas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB para los pesos (205,5M de parametros), mas overhead de activaciones para lotes pequenos.
- VRAM estimada en bf16/fp16: alrededor de 0,4-0,5 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas consumer como RTX 3060, RTX 4060 o superiores son mas que adecuadas. Tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: no es compatible con `AutoModel` estandar; requiere el codigo de MolScaleTransfer. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. El despliegue recomendado es mediante un script de Python con PyTorch y `transformers` para el tokenizador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-f1-PBE0 | 205,5M | 22 tokens | Regresion f1-PBE0 | Apache-2.0 | Hugging Face (0 descargas) |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M | no disponible | Preentrenamiento quimico (base) | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Representaciones moleculares (tokenizador usado) | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de MAE entre ellos.

## Limitaciones y advertencias

- El modelo solo predice la propiedad `f1-PBE0`; no es un modelo de proposito general ni soporta otras tareas sin reentrenamiento.
- La longitud maxima de secuencia es de 22 tokens, lo que excluye moleculas grandes, polimeros o estructuras con SMILES largos.
- Requiere canonicalizacion exacta de los SMILES con `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`; cualquier desviacion respecto al preprocesado de entrenamiento degrada la prediccion.
- La salida esta estandarizada: es obligatorio aplicar `scaling_factor` y `offset` de `task_meta.json` para obtener el valor en unidades adimensionales.
- El checkpoint publicado corresponde a una unica semilla (0); el articulo reporta la media de tres semillas, por lo que el MAE de 0,0083 puede no ser representativo de la varianza entre ejecuciones.
- No es compatible con `AutoModel` de `transformers`; requiere clonar MolScaleTransfer e importar clases custom, lo que complica su integracion en pipelines estandar.
- El tokenizador proviene de un modelo externo (`ibm-research/MoLFormer-XL-both-10pct`) con `trust_remote_code=True`, lo que implica ejecutar codigo remoto.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero si existe riesgo de extrapolacion incorrecta fuera de la distribucion quimica del conjunto de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el tokenizador externo pueden tener condiciones adicionales que deben verificarse.
- Al tener 0 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-f1-PBE0
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Articulo: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
