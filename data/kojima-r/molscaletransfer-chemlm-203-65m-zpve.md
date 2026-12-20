# kojima-r/molscaletransfer-chemlm-203.65m-zpve

## Resumen

`kojima-r/molscaletransfer-chemlm-203.65m-zpve` es un modelo de lenguaje quimico (chemical language model) basado en arquitectura BERT, afinado para la tarea de regresion `zpve` (energia vibracional de punto cero) del conjunto de datos MoleculeNet. Lo desarrolla el usuario de Hugging Face kojima-r a partir del checkpoint de 203,65 millones de parametros de `sagawa/molscaletransfer-chemlm-203.65m`, perteneciente al estudio de escalado de modelos quimicos de Sagawa y Kojima (arXiv:2602.11618).

El modelo trabaja sobre cadenas SMILES canonizadas y devuelve un unico valor de regresion en escala estandarizada. Es relevante porque forma parte de una linea de investigacion que evalua sistematicamente como transfieren los modelos de lenguaje quimicos preentrenados a tareas downstream de prediccion de propiedades moleculares, un campo con aplicaciones directas en descubrimiento de farmacos y diseno computacional de materiales.

El checkpoint publicado corresponde a una unica ejecucion con semilla 0 sobre el split oficial de MoleculeNet distribuido por el repositorio MolScaleTransfer, con una longitud maxima de secuencia de 24 tokens y una puntuacion de test declarada de 0,0004 en MAE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) con cabeza de clasificacion/regresion molecular, arquitectura personalizada |
| Parametros totales | 205.545.473 (segun metadatos del Hub) |
| Parametros activos | no aplica |
| Longitud de contexto | 24 tokens (longitud maxima de secuencia para esta tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: cadenas SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 203,65 millones de parametros con una cabeza de regresion (`BertForSequenceClassificationMolecule`) que emite un unico logit escalar. No se trata de una arquitectura estandar de `AutoModel`: requiere el codigo de modelado del repositorio MolScaleTransfer (`PretrainedBertConfig` y `BertForSequenceClassificationMolecule`) para cargarse. El tokenizador utilizado es el de `ibm-research/MoLFormer-XL-both-10pct`, cargado con `trust_remote_code=True`.

El afinado parte del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m` y se realiza sobre la tarea `zpve` de MoleculeNet, con `max_seq_length` de 24. La configuracion de entrenamiento declarada es: optimizador AdamW, tasa de aprendizaje 3e-5, betas (0,9, 0,98), decaimiento polinomico, sin warmup, sin weight decay, recorte de gradiente de 1,0, hasta 500 epocas con parada temprana (paciencia 10) sobre la metrica de validacion y autocast en bf16. Estos hiperparametros siguen el apendice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`.

Un detalle tecnico relevante es el preprocesado: las cadenas SMILES deben canonizarse exactamente como en el entrenamiento mediante `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`. La salida esta en escala estandarizada y debe multiplicarse por `scaling_factor` (disponible en `task_meta.json`) para recuperar la escala original; el desplazamiento de la media no se distribuye con el benchmark.

## Capacidades

- Prediccion de propiedades moleculares por regresion: emite un valor continuo de `zpve` a partir de una cadena SMILES.
- Representacion de moleculas como secuencias de tokens SMILES mediante un encoder BERT.
- Inferencia por lotes con `padding` y `truncation` hasta 24 tokens.
- No dispone de generacion de texto ni de capacidades conversacionales.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta soporte multilingue ni capacidades de vision o audio.
- Capacidad especifica: salida en escala estandarizada convertible a unidades originales mediante factor de escalado.

## Casos de uso

- Cribado virtual de propiedades termoquimicas: el modelo permite estimar `zpve` de forma rapida sobre listas de moleculas candidatas en formato SMILES, lo que resulta util para priorizar compuestos antes de calculos DFT costosos.
- Integracion en pipelines de descubrimiento de materiales: al ser un modelo de regresion ligero (0,8 GB de repositorio), puede desplegarse como paso de filtrado dentro de flujos automatizados que evaluan estabilidad termodinamica de candidatos.
- Reproduccion de resultados de investigacion: el checkpoint con semilla 0 y el split oficial de MoleculeNet permiten reproducir y comparar frente a la media de tres semillas reportada en el paper.
- Punto de partida para transfer learning adicional: al derivar de un checkpoint preentrenado de 203,65M, puede reafinarse sobre otras tareas de MoleculeNet o sobre datasets propios de propiedades moleculares.
- Analisis comparativo de escalado de modelos quimicos: sirve como referencia empirica para estudiar como transfieren modelos de lenguaje quimico de distinto tamano a tareas downstream.
- Docencia y prototipado en quimioinformatica: su tamano moderado y su licencia permisiva lo hacen adecuado para entornos de investigacion con recursos limitados que quieran experimentar con modelos de lenguaje quimico sin infraestructura de gran escala.

## Benchmarks y rendimiento

| Tarea | Categoria | Metrica | Resultado |
|---|---|---|---|
| `zpve` (MoleculeNet) | Regresion | MAE (menor es mejor) | 0,0004 |

El resultado corresponde a una unica ejecucion con semilla 0 sobre el split oficial distribuido con MolScaleTransfer. El paper reporta la media sobre tres semillas. No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 205,5 millones de parametros en bf16 el peso del modelo ocupa aproximadamente 0,4 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en precision reducida; no se documentan requisitos especificos de A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna, dado el tamano del checkpoint (repositorio de 0,8 GB).
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la carga requiere el codigo de modelado de MolScaleTransfer junto con `transformers` y `huggingface_hub`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-zpve | 205,5M | 24 tokens | Regresion `zpve` | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M | no disponible | Preentrenamiento quimico (base) | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Modelo quimico (tokenizador reutilizado) | no disponible | Hugging Face |

No se dispone de datos numericos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea `zpve`; no es un modelo de proposito general ni genera texto.
- Requiere canonizacion exacta de los SMILES con `isomericSmiles=False`; cualquier desviacion en el preprocesado degrada la prediccion.
- La salida esta en escala estandarizada y el desplazamiento de la media no se distribuye, lo que impide recuperar la escala original completa solo con los archivos publicados.
- La longitud maxima de secuencia es de 24 tokens, lo que limita el tamano de las moleculas representables.
- El resultado reportado proviene de una unica semilla (0); la variabilidad entre semillas no se documenta en este checkpoint.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de robustez fuera del split oficial.
- La licencia Apache-2.0 permite uso comercial, pero la carga depende de codigo externo del repositorio MolScaleTransfer y de un tokenizador con `trust_remote_code=True`, lo que introduce dependencias de terceros en produccion.
- No hay informacion sobre cuantizacion ni sobre despliegue en motores de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-zpve
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador MoLFormer-XL: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
