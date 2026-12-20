# kojima-r/molscaletransfer-chemlm-203.65m-E2-CAM

## Resumen

`molscaletransfer-chemlm-203.65m-E2-CAM` es un modelo de lenguaje quimico basado en BERT, con 205.545.473 parametros, afinado para la tarea de regresion `E2-CAM` del conjunto de datos MoleculeNet. Lo publica el usuario `kojima-r` y deriva del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m`, perteneciente al estudio de escalado de Sagawa y Kojima (*How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?*, arXiv:2602.11618, 2026).

El modelo toma moleculas representadas como cadenas SMILES y devuelve un unico valor continuo estandarizado, que se reescala a hartree mediante los parametros `scaling_factor` y `offset` almacenados en `task_meta.json`. Es relevante porque forma parte de una comparativa sistematica sobre hasta que punto los modelos quimicos de gran escala transfieren bien a tareas predictivas pequenas, y porque la tarea E2-CAM tiene una longitud maxima de secuencia de solo 22 tokens, lo que lo convierte en un caso de estudio de transferencia con entradas muy cortas.

La arquitectura es un codificador Transformer de tipo BERT con una cabeza de clasificacion/regresion especifica (`BertForSequenceClassificationMolecule`), dependiente del codigo del repositorio MolScaleTransfer en lugar de `AutoModel`. La licencia es Apache-2.0, la misma que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador tipo BERT (configuracion `PretrainedBertConfig` propia de MolScaleTransfer) con cabeza de regresion `BertForSequenceClassificationMolecule` |
| Parametros totales | 205.545.473 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 22 tokens (longitud maxima de secuencia de la tarea E2-CAM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre SMILES, no sobre lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`; tamano del repo 0,8 GB) |

## Arquitectura y entrenamiento

El modelo es un codificador Transformer de tipo BERT preentrenado con un objetivo de modelado de lenguaje quimico sobre SMILES (chemlm) y despues afinado de forma supervisada para regresion. La configuracion se carga con `PretrainedBertConfig` y el modelo con `BertForSequenceClassificationMolecule`, ambos definidos en el paquete `molscaletransfer` del repositorio MolScaleTransfer. El tokenizador no forma parte del checkpoint: la model card indica usar `ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`.

El preentrenamiento corresponde al checkpoint de 203,65 millones de parametros del estudio de escalado de Sagawa y Kojima. El afinado para E2-CAM sigue el Apendice B.4 del articulo y los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW con tasa de aprendizaje 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, recorte de gradiente a 1,0, hasta 500 epocas con parada temprana (paciencia 10) segun la metrica de validacion y autocast en bf16. El resultado publicado (MAE de 0,0046) corresponde a una unica ejecucion con semilla 0 sobre la particion oficial de MoleculeNet distribuida con MolScaleTransfer; el articulo informa de la media sobre tres semillas.

## Capacidades

- Prediccion de propiedades moleculares por regresion: devuelve un unico valor escalar estandarizado a partir de un SMILES.
- Procesamiento de moleculas como cadenas SMILES canonizadas, con truncado y relleno a 22 tokens.
- Extraccion de representaciones de moleculas mediante el codificador BERT subyacente (utilizable para tareas derivadas si se reemplaza la cabeza).
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo discriminativo de regresion.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades multilingues en el sentido habitual: su dominio de entrada son cadenas SMILES.
- No dispone de modo de razonamiento (thinking) ni de capacidades de vision o audio.

## Casos de uso

- Prediccion de propiedades energeticas en cribado virtual: dado un conjunto de SMILES canonizados, el modelo devuelve valores estandarizados que se reescalan a hartree con `scaling_factor` y `offset`, lo que permite ordenar candidatos antes de calculos de mayor coste.
- Filtrado previo en pipelines de descubrimiento de farmacos: al ser un modelo de 205 millones de parametros con secuencias de 22 tokens, la inferencia es barata y puede aplicarse a lotes grandes de moleculas para descartar las que se alejan del rango objetivo.
- Integracion en flujos de aprendizaje por transferencia: sirve como punto de partida o como referencia para comparar el efecto del escalado del modelo preentrenado en tareas de MoleculeNet.
- Validacion de modelos quimicos en investigacion: permite reproducir la puntuacion E2-CAM del articulo con la particion oficial y el script de afinado, util para verificar resultados de escalado.
- Analisis de sensibilidad a la canonicalizacion: el modelo exige `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`, por lo que puede usarse para medir cuanto cambia la prediccion segun el preprocesado de entrada.
- Extraccion de embeddings para modelos secundarios: las representaciones del codificador pueden alimentar clasificadores o regresores ligeros en tareas relacionadas cuando la cabeza original no es adecuada.
- Evaluacion comparativa de checkpoints: al existir variantes del mismo estudio para otras tareas y escalas, se puede usar como una de las referencias en tablas comparativas de transferencia.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado | Notas |
|---|---|---|---|---|---|
| E2-CAM | Regresion | E2-CAM | MAE (menor es mejor) | 0,0046 | Una ejecucion con semilla 0 sobre la particion oficial de MoleculeNet de MolScaleTransfer; el articulo informa de la media de tres semillas |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales, ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en fp32 para los pesos (205,5 millones de parametros), alrededor de 0,4 GB en fp16/bf16. Con el tokenizador y el codigo de modelado, el consumo total en GPU es inferior a 2 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 4090, una RTX 3090 o incluso una GPU integrada moderna pueden ejecutar la inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es personalizada y requiere el codigo de MolScaleTransfer. El uso previsto es `transformers` con `PretrainedBertConfig` y `BertForSequenceClassificationMolecule` importados del repositorio clonado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano y la longitud de secuencia (22 tokens), se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kojima-r/molscaletransfer-chemlm-203.65m-E2-CAM` | 205,5 M | 22 tokens | Regresion E2-CAM (MoleculeNet) | Apache-2.0 | Hugging Face, requiere codigo de MolScaleTransfer |
| `sagawa/molscaletransfer-chemlm-203.65m` | 203,65 M (segun nombre del checkpoint) | no disponible | Modelo base preentrenado (chemlm) | Apache-2.0 (heredada) | Hugging Face |
| `ibm-research/MoLFormer-XL-both-10pct` | no disponible | no disponible | Codificador quimico y tokenizador SMILES | no disponible | Hugging Face (usado aqui solo como tokenizador) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de MAE entre ellos.

## Limitaciones y advertencias

- El modelo predice un unico objetivo (E2-CAM) y no es reutilizable directamente para otras propiedades sin reentrenar la cabeza.
- La entrada debe canonicalizarse exactamente como en el entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`); cualquier otra forma de SMILES puede degradar la prediccion.
- La longitud maxima de secuencia es de 22 tokens, por lo que moleculas mas grandes se truncan y las predicciones sobre ellas no son fiables.
- El resultado publicado (MAE 0,0046) proviene de una unica ejecucion con semilla 0; el articulo reporta la media de tres semillas, de modo que la cifra de la model card puede no ser representativa de la varianza real.
- La salida esta estandarizada: es obligatorio aplicar `scaling_factor` y `offset` de `task_meta.json` para obtener hartree; omitirlo produce valores sin sentido fisico.
- La arquitectura es personalizada y no se carga con `AutoModel`; es necesario clonar MolScaleTransfer e importar sus clases, lo que anade una dependencia de codigo externo al despliegue.
- El tokenizador se toma de un repositorio distinto (`ibm-research/MoLFormer-XL-both-10pct`) con `trust_remote_code=True`, lo que implica ejecutar codigo remoto.
- No hay informacion sobre sesgos, riesgo de alucinacion en el sentido habitual (el modelo no genera texto) ni sobre el dominio de aplicabilidad quimica mas alla de MoleculeNet.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia del codigo de MolScaleTransfer y del tokenizador de terceros debe verificarse por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-E2-CAM
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Tokenizador: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
- Repositorio de codigo: https://github.com/sagawatatsuya/MolScaleTransfer
- Articulo: https://arxiv.org/abs/2602.11618
