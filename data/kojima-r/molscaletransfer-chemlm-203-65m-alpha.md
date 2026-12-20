# kojima-r/molscaletransfer-chemlm-203.65m-alpha

## Resumen

`kojima-r/molscaletransfer-chemlm-203.65m-alpha` es un modelo de lenguaje quimico (chemical language model) basado en BERT y afinado para regresion de una propiedad molecular concreta, la tarea `alpha` de MoleculeNet. Lo publica el usuario `kojima-r` como derivado del checkpoint de 203,65 M de parametros del estudio de escalado de Sagawa y Kojima, *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026).

El modelo parte de `sagawa/molscaletransfer-chemlm-203.65m` y se especializa en predecir un unico valor continuo a partir de una cadena SMILES, con una longitud maxima de secuencia de 24 tokens. Su interes practico es que permite evaluar de forma reproducible el rendimiento de transferencia de un chemical language model preentrenado a una tarea downstream concreta, dentro del ecosistema MolScaleTransfer.

Se trata de un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta, pensado para reproducir resultados del paper y para servir de base a otros afinados, no como un modelo listo para produccion. La arquitectura es un encoder BERT personalizado, por lo que requiere el codigo de modelado del repositorio MolScaleTransfer en lugar de `AutoModel` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT personalizado (encoder transformer) para clasificacion/regresion de moleculas |
| Parametros totales | 205.545.473 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24 tokens (longitud maxima de secuencia de la tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada en SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 203,65 M de parametros con una cabeza de regresion de una sola salida (`BertForSequenceClassificationMolecule`). La entrada son cadenas SMILES tokenizadas con el tokenizer de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`), truncadas y con padding a `max_seq_length` = 24. La salida es un unico valor de regresion en la escala estandarizada del objetivo.

El afinado sigue el Apendice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh` de MolScaleTransfer: optimizador AdamW, learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. El resultado reportado corresponde a una unica ejecucion con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el paper reporta la media de tres semillas.

Un detalle operativo importante: el modelo no expone un `AutoModel` estandar, sino que hay que importar las clases `PretrainedBertConfig` y `BertForSequenceClassificationMolecule` desde el repositorio MolScaleTransfer. Ademas, los SMILES deben canonicalizarse exactamente como en entrenamiento mediante `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`.

## Capacidades

- Regresion de una propiedad molecular concreta (tarea `alpha` de MoleculeNet) a partir de SMILES.
- Procesamiento de moleculas codificadas como cadenas SMILES de hasta 24 tokens.
- Encoder BERT reutilizable como base para otros afinados de transferencia dentro de MolScaleTransfer.
- Salida escalar en escala estandarizada, convertible a unidades originales multiplicando por `scaling_factor` de `task_meta.json`.
- No soporta generacion de texto, tool calling, agentes, vision ni capacidades multilingues: es un modelo de regresion especializado.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Prediccion de propiedades fisicoquimicas en cribado virtual: dado un conjunto de SMILES candidatos, el modelo devuelve un valor continuo de la propiedad `alpha` que permite ordenar y priorizar compuestos antes de simulaciones o sintesis.
- Reproduccion de resultados de investigacion: sirve para replicar la puntuacion de test (MAE 0,3015 con semilla 0) del estudio de Sagawa y Kojima sobre el split oficial de MoleculeNet.
- Baseline de transferencia: al ser un checkpoint de 203,65 M dentro de un estudio de escalado, se usa como referencia frente a checkpoints de otros tamanos para medir el efecto de la escala en tareas downstream.
- Punto de partida para nuevos afinados: el encoder preentrenado puede reutilizarse para otras tareas de MoleculeNet (clasificacion o regresion) sustituyendo la cabeza y el objetivo.
- Validacion de pipelines de quimioinformatica: permite comprobar que la canonicalizacion de SMILES, el tokenizer de MoLFormer y el truncado a 24 tokens producen predicciones consistentes antes de integrar el modelo en un flujo mayor.
- Analisis de sensibilidad al preprocesado: al exigir canonicalizacion estricta y una longitud maxima corta, es util para estudiar como afectan estas decisiones al error de regresion en moleculas pequenas.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado (semilla 0) | Referencia del paper |
|---|---|---|---|---|---|
| alpha | regresion | alpha | MAE (menor es mejor) | 0,3015 | media de 3 semillas (valor no disponible en la informacion proporcionada) |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,8-1,5 GB en fp32/bf16 para los 205,5 M de parametros, mas el overhead de activaciones con secuencias de 24 tokens, que es minimo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, porque requiere el codigo de modelado de MolScaleTransfer; el despliegue natural es un script de PyTorch con `transformers` y el repositorio clonado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con secuencias de 24 tokens y 205 M de parametros se espera una latencia muy baja por lote en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-alpha | 205,5 M | 24 tokens | Regresion alpha (MoleculeNet) | Apache-2.0 | Hugging Face, requiere codigo MolScaleTransfer |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65 M | no disponible | Chemical LM preentrenado (base) | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Chemical LM preentrenado (tokenizer reutilizado) | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la informacion disponible; no hay datos de rendimiento de los alternativos para contrastar con el MAE de 0,3015.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion externa.
- El resultado de test (0,3015) proviene de una unica ejecucion con semilla 0, no de la media de tres semillas del paper, por lo que puede variar respecto al valor publicado.
- La salida esta en escala estandarizada y el offset de la media no se distribuye con el benchmark, lo que impide recuperar las unidades originales de forma completa solo con `scaling_factor`.
- Longitud maxima de secuencia de 24 tokens: las moleculas grandes o con SMILES largos se truncan, lo que puede degradar la prediccion.
- Requiere canonicalizacion estricta de SMILES y el tokenizer de MoLFormer con `trust_remote_code=True`; cualquier desviacion en el preprocesado invalida la comparabilidad con los resultados del paper.
- No es compatible con `AutoModel` estandar ni con servidores de inferencia habituales (vLLM, TGI, Ollama) sin adaptacion.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el codigo de MolScaleTransfer deben verificarse por separado.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de MoleculeNet.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-alpha
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizer: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
