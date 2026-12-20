# kojima-r/molscaletransfer-chemlm-203.65m-u298

## Resumen

molscaletransfer-chemlm-203.65m-u298 es un modelo de lenguaje quimico (chemical language model, ChemLM) basado en arquitectura BERT, desarrollado por kojima-r como ajuste fino del checkpoint de 203,65 millones de parametros de sagawa/molscaletransfer-chemlm-203.65m. Forma parte del estudio de escala de Sagawa y Kojima titulado "How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?" (arXiv:2602.11618, 2026), que evalua como los modelos de lenguaje quimico de gran escala transfieren a tareas quimicas concretas.

El modelo resuelve una tarea de regresion de propiedades moleculares sobre el conjunto de datos MoleculeNet `u298` (una tarea de solubilidad acuosa). Recibe como entrada cadenas SMILES tokenizadas y devuelve un unico valor escalar de regresion, con un error absoluto medio (MAE) de 0,4316 en el split de test oficial. Su relevancia radica en que demuestra el uso de transfer learning desde un ChemLM preentrenado a gran escala hacia una tarea downstream de prediccion de propiedades con datos limitados, y en que publica el checkpoint junto con el codigo de modelado necesario para reproducirlo.

El modelo esta pensado para investigadores y desarrolladores de quimioinformatica que necesitan un predictor de propiedades moleculares reproducible, con licencia permisiva (Apache-2.0) y entrenado con un protocolo documentado (AdamW, lr 3e-5, bf16, early stopping).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), arquitectura personalizada `BertForSequenceClassificationMolecule` del repositorio MolScaleTransfer |
| Parametros totales | 205.545.473 (205,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24 tokens (longitud maxima de secuencia de la tarea `u298`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,8 GB) |
| Idiomas soportados | no disponible (entrada: cadenas SMILES; no es un modelo de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tarea | Regresion de propiedad molecular `u298` (MoleculeNet) |
| Metrica | MAE (menor es mejor) |
| Resultado en test | 0,4316 (una ejecucion, semilla 0) |
| Tokenizer | `ibm-research/MoLFormer-XL-both-10pct` (trust_remote_code=True) |
| Modelo base | sagawa/molscaletransfer-chemlm-203.65m |
| Tamano del repositorio | 0,8 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo emplea un encoder BERT bidireccional de 203,65 millones de parametros, implementado como arquitectura personalizada (`PretrainedBertConfig` y `BertForSequenceClassificationMolecule`) que requiere el codigo de modelado del repositorio MolScaleTransfer en lugar de `AutoModel` estandar. La cabeza de clasificacion produce un unico valor de regresion sobre la escala estandarizada del objetivo `u298`. La tokenizacion se realiza con el tokenizer de MoLFormer-XL (10 %), y las cadenas SMILES deben canonicalizarse exactamente como en entrenamiento mediante `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`.

El ajuste fino parte del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m` y se realiza sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer. El protocolo de entrenamiento sigue el Apendice B.4 del paper y los scripts `scripts/transfer/finetune_*.sh`: optimizador AdamW con learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. El resultado reportado (0,4316 de MAE) corresponde a una unica ejecucion con semilla 0; el paper reporta la media sobre tres semillas. No se detalla en la informacion disponible el numero de tokens de preentrenamiento ni la composicion del dataset.

## Capacidades

- Prediccion de propiedades moleculares por regresion: devuelve un valor escalar estandarizado para la tarea `u298` (solubilidad acuosa de MoleculeNet).
- Procesamiento de representaciones moleculares en formato SMILES (tokenizacion con MoLFormer-XL, maximo 24 tokens).
- Transfer learning desde un ChemLM preentrenado a gran escala hacia tareas downstream con datos limitados.
- Inferencia por lotes (batch) sobre listas de moleculas con padding y truncado.
- Conversion a escala original mediante el factor `scaling_factor` de `task_meta.json`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues de lenguaje natural: es un modelo especializado de regresion quimica.

## Casos de uso

- Cribado virtual de solubilidad acuosa: dado un conjunto de candidatos en SMILES, el modelo predice su solubilidad en una sola pasada por lote, lo que permite priorizar moleculas antes de sintesis o ensayos experimentales.
- Filtrado temprano en pipelines de descubrimiento de farmacos: integrar el predictor como paso de descarte de compuestos con solubilidad estimada fuera de rango, reduciendo el coste de evaluaciones experimentales posteriores.
- Analisis de series quimicas: evaluar el efecto de modificaciones estructurales (sustituciones, grupos funcionales) sobre la solubilidad predicha comparando SMILES canonicalizados de la serie.
- Reproduccion de benchmarks academicos: validar resultados del paper arXiv:2602.11618 sobre el split oficial de MoleculeNet `u298` con la semilla 0 y comparar frente a la media de tres semillas.
- Punto de partida para fine-tuning adicional: reutilizar el checkpoint como inicializacion para otras tareas de regresion de MoleculeNet o propiedades relacionadas, aprovechando el preentrenamiento de 203,65 M de parametros.
- Generacion de caracteristicas para modelos aguas abajo: usar las representaciones del encoder como embedding molecular en modelos de QSAR o clasificacion de toxicidad, combinando la salida de regresion con las activaciones internas.
- Docencia e investigacion en quimioinformatica: ejemplo reproducible de transfer learning con codigo de modelado abierto y licencia Apache-2.0 para cursos y experimentos de laboratorio.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado | Notas |
|---|---|---|---|---|---|
| u298 (MoleculeNet) | Regresion | u298 | MAE | 0,4316 | Una ejecucion, semilla 0; el paper reporta media de 3 semillas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un LLM de proposito general sino un regresor quimico especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,0 GB en fp32 para los 205,5 M de parametros (0,82 GB solo en pesos), mas activaciones; en bf16/fp16 alrededor de 0,4-0,5 GB de pesos. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). Para lotes grandes o fine-tuning, se recomienda RTX 3090/4090 o superiores.
- Cabe en consumer GPU: si, en practicamente todas las GPU modernas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: inferencia directa con PyTorch y transformers cargando el codigo de MolScaleTransfer (`PretrainedBertConfig`, `BertForSequenceClassificationMolecule`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints, aunque la arquitectura personalizada puede requerir el codigo del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (205,5 M de parametros) y la longitud maxima de 24 tokens, se espera una latencia de milisegundos por lote pequeno en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-u298 | 205,5 M | 24 tokens | Regresion u298 (MoleculeNet) | MAE 0,4316 (semilla 0) | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65 M | no disponible | ChemLM preentrenado (base) | no disponible | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | ChemLM preentrenado (tokenizer reutilizado) | no disponible | no disponible | Hugging Face |

No se dispone de resultados comparativos de otros modelos en la misma tarea `u298` dentro de la informacion proporcionada; la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea (`u298`): no debe usarse para generacion de texto, razonamiento general ni otras tareas fuera de la regresion de solubilidad para la que fue ajustado.
- Longitud maxima de secuencia de 24 tokens: las moleculas con SMILES mas largos se truncan, lo que puede degradar la prediccion en estructuras grandes.
- Requiere canonicalizacion exacta de SMILES (`isomericSmiles=False`) y el tokenizer de MoLFormer-XL; cualquier discrepancia con el preprocesamiento de entrenamiento invalida las predicciones.
- El resultado publicado corresponde a una unica ejecucion con semilla 0; no se reporta varianza ni intervalos de confianza en la model card.
- La salida esta en escala estandarizada: es obligatorio multiplicar por `scaling_factor` de `task_meta.json` para volver a unidades originales; el offset de la media no se distribuye con el benchmark, lo que impide recuperar la escala original completa.
- Arquitectura personalizada: no funciona con `AutoModel` estandar; requiere clonar el repositorio MolScaleTransfer e importar clases especificas, lo que complica el despliegue en infraestructuras que solo admiten transformers estandar.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones poco fiables fuera de la distribucion quimica del conjunto de entrenamiento (dominio de aplicabilidad limitado).
- Sesgos conocidos: no disponibles en la informacion proporcionada; el conjunto MoleculeNet `u298` tiene un sesgo de dominio propio de los datos de solubilidad publicados.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Cero descargas y cero likes en el Hub en el momento de la consulta: modelo recien publicado, sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-u298
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio de codigo: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizer (MoLFormer-XL): https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
