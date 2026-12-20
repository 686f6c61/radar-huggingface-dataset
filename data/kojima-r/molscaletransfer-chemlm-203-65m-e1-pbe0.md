# kojima-r/molscaletransfer-chemlm-203.65m-E1-PBE0

## Resumen

`kojima-r/molscaletransfer-chemlm-203.65m-E1-PBE0` es un modelo de lenguaje quimico basado en arquitectura BERT, con 205,5 millones de parametros, afinado para la tarea de regresion E1-PBE0 del benchmark MoleculeNet. Lo publica el usuario `kojima-r` como derivado del checkpoint de 203,65M de parametros del estudio de escala de Sagawa y Kojima, *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026), cuyo codigo y splits oficiales se distribuyen en el repositorio MolScaleTransfer.

El modelo recibe moleculas codificadas como cadenas SMILES y devuelve un unico valor de regresion estandarizado que, tras aplicar el factor de escala y el offset de `task_meta.json`, se interpreta como una prediccion de la energia E1-PBE0 en hartree. La metrica de evaluacion es MAE (menor es mejor) y el autor reporta 0,0045 sobre el split de test oficial, con una unica ejecucion y semilla 0.

Su relevancia practica es acotada pero clara: sirve como referencia reproducible de transferencia desde un modelo quimico preentrenado a una tarea de prediccion de propiedades cuanticas, y como ejemplo de hasta que punto el ajuste fino de un encoder quimico de ~200M de parametros compite en tareas de regresion molecular. La licencia Apache-2.0 y el formato safetensors facilitan su reutilizacion, aunque requiere codigo de modelado propio del repositorio MolScaleTransfer y no funciona con `AutoModel` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, arquitectura personalizada `BertForSequenceClassificationMolecule` del repositorio MolScaleTransfer) |
| Parametros totales | 205.545.473 (~205,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 22 tokens (longitud maxima de secuencia de la tarea E1-PBE0) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada en cadenas SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 0,8 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT de 203,65M de parametros (205,5M incluyendo la cabeza de clasificacion/regresion) que se inicializa desde `sagawa/molscaletransfer-chemlm-203.65m`, checkpoint de un estudio de escala sobre modelos de lenguaje quimico. La entrada son cadenas SMILES tokenizadas con el tokenizador de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`), truncadas a una longitud maxima de 22 tokens. La cabeza de salida emite un unico logit de regresion; el valor predicho esta estandarizado y debe desestandarizarse con `scaling_factor` y `offset` de `task_meta.json` para obtener hartree.

El ajuste fino sobre la tarea E1-PBE0 sigue la configuracion del apendice B.4 del paper y de los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW, learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. El split oficial es el distribuido por MolScaleTransfer, y el resultado publicado corresponde a una unica ejecucion con semilla 0 (el paper reporta la media de tres semillas). No se dispone de informacion sobre el corpus de preentrenamiento del checkpoint base ni sobre el numero de tokens utilizados.

## Capacidades

- Prediccion de propiedades moleculares por regresion: devuelve un valor escalar estandarizado para la tarea E1-PBE0 (energia en hartree tras desestandarizar).
- Procesamiento de moleculas en formato SMILES, con canonicalizacion obligatoria mediante RDKit (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`).
- Clasificacion/regresion de secuencia corta: ventana maxima de 22 tokens, adecuada para moleculas pequenas.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta flujos de agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de lenguaje natural.
- No dispone de modo de pensamiento (no hay etiquetas think en la model card).
- No dispone de soporte de audio.

## Casos de uso

- Cribado virtual de moleculas pequenas: el modelo puntua moleculas de hasta 22 tokens SMILES y permite ordenar candidatos por energia E1-PBE0 predicha antes de un calculo cuantico costoso, reduciendo el numero de evaluaciones DFT.
- Priorizacion en pipelines de descubrimiento de farmacos: integrado como filtro de regresion en una etapa previa a la sintesis, descarta compuestos con propiedades energeticas fuera de rango usando el MAE reportado (0,0045) como referencia de error.
- Validacion de modelos de transferencia: sirve como punto de comparacion reproducible para investigaciones sobre ajuste fino de encoders quimicos, ya que el split, la semilla y la configuracion de entrenamiento estan documentados.
- Generacion de features para modelos aguas abajo: el encoder puede usarse para extraer representaciones de moleculas pequenas que alimenten clasificadores o modelos de regresion adicionales.
- Analisis de sensibilidad a la canonicalizacion SMILES: al requerir una canonicalizacion concreta con RDKit, el modelo permite estudiar el impacto de la representacion de entrada en la precision de la prediccion.
- Docencia y benchmarking de modelos quimicos: por su tamano moderado (~0,8 GB) y licencia Apache-2.0, es adecuado para reproducir experimentos de transfer learning en entornos academicos con recursos limitados.
- Filtrado de bibliotecas combinatorias: aplicable a conjuntos de moleculas pequenas generadas por reglas, donde la ventana de 22 tokens cubre la mayoria de los fragmentos.

## Benchmarks y rendimiento

| Tarea | Categoria | Metrica | Resultado | Notas |
|---|---|---|---|---|
| E1-PBE0 (MoleculeNet) | Regresion | MAE | 0,0045 | Semilla 0, split oficial de MolScaleTransfer; el paper reporta media de 3 semillas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,85 GB solo para pesos (205,5M parametros x 4 bytes), mas activaciones y overhead; en bf16/fp16 baja a unos 0,45 GB.
- En cuantizacion de 8 bits el peso ocuparia unos 0,21 GB; en 4 bits, unos 0,11 GB (estimacion teorica; no se han publicado cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090); en entornos de servidor, A100, H100 o L4 no aportan ventaja significativa por el tamano reducido.
- Cabe en GPU consumer sin problemas, incluso en GPUs de portatil con 4 GB.
- Opciones de despliegue: no es compatible con `AutoModel` de transformers por usar una arquitectura personalizada; requiere clonar `https://github.com/sagawatatsuya/MolScaleTransfer` y usar `BertForSequenceClassificationMolecule` con `PretrainedBertConfig`. No se ha verificado compatibilidad con vLLM, TGI, llama.cpp ni Ollama (al no ser un modelo generativo, estas herramientas no son aplicables).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano y la longitud de secuencia (22 tokens), la inferencia por molecula es del orden de milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-E1-PBE0 | 205,5 M | 22 tokens | Regresion E1-PBE0 | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65 M | no disponible | Modelo base quimico (preentrenado) | Apache-2.0 (segun model card) | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Modelo quimico (tokenizador reutilizado) | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa de MAE entre ellos.

## Limitaciones y advertencias

- Ventana de contexto muy corta (22 tokens): las moleculas mas grandes se truncan, lo que puede degradar la prediccion o invalidarla.
- Requiere canonicalizacion SMILES exacta con RDKit (`isomericSmiles=False`); una canonicalizacion distinta produce entradas fuera de distribucion.
- El resultado reportado (0,0045 MAE) proviene de una unica ejecucion con semilla 0; la varianza entre semillas no se detalla en la model card, aunque el paper reporta media de tres semillas.
- La salida esta estandarizada: es obligatorio aplicar `scaling_factor` y `offset` de `task_meta.json` para obtener hartree; omitirlo da valores sin sentido fisico.
- No es compatible con `AutoModel` estandar: requiere el codigo de modelado del repositorio MolScaleTransfer, lo que anade una dependencia externa al pipeline de produccion.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de extrapolacion erronea fuera del dominio de entrenamiento (moleculas pequenas y familia quimica del split de MoleculeNet).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; el modelo base tambien es Apache-2.0 segun la model card.
- Caveat para produccion: el modelo es de proposito unico (regresion E1-PBE0); no debe usarse para otras propiedades sin reajuste.
- La fecha de creacion y actualizacion del repositorio (2026-12-20) y el numero de descargas y likes (0) indican un modelo recien publicado y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-E1-PBE0
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio de codigo: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador utilizado: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
