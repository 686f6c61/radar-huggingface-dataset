# kojima-r/molscaletransfer-chemlm-203.65m-clearance

## Resumen

`molscaletransfer-chemlm-203.65m-clearance` es un modelo de lenguaje quimico basado en arquitectura BERT, con 205,5 millones de parametros, especializado en la prediccion de la propiedad de aclaramiento (clearance) de moleculas a partir de su representacion SMILES. Lo desarrolla el autor kojima-r como fine-tuning de transferencia del checkpoint `sagawa/molscaletransfer-chemlm-203.65m`, publicado en el estudio de Sagawa y Kojima sobre transferencia de modelos quimicos a gran escala (arXiv:2602.11618, 2026).

El modelo resuelve una tarea concreta de regresion dentro del benchmark MoleculeNet: dado un SMILES canonico, devuelve un valor escalar estandarizado que predice la tasa de aclaramiento de la molecula. Su relevancia radica en que forma parte de un estudio sistematico sobre si los modelos quimicos preentrenados a gran escala transfieren bien a tareas downstream, y en que publica el codigo y los pesos de forma abierta bajo licencia Apache-2.0.

Se trata de un modelo encoder-only de dominio especifico, no de un modelo generativo de proposito general: no produce texto libre ni conversa, sino embeddings y predicciones numericas sobre moleculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder-only personalizada (BertForSequenceClassificationMolecule) |
| Parametros totales | 205.545.473 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 143 tokens (longitud maxima de secuencia de la tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tarea | Regresion de clearance (MoleculeNet) |
| Metrica | RMSE (menor es mejor) |
| Resultado en test | 40,0643 (una ejecucion, semilla 0) |
| Tamano del repo | 0,8 GB |
| Modelo base | sagawa/molscaletransfer-chemlm-203.65m |
| Tokenizador | ibm-research/MoLFormer-XL-both-10pct (trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-only de tipo BERT adaptado al dominio quimico, con una cabeza de clasificacion/regresion (`BertForSequenceClassificationMolecule`) que emite un unico valor escalar. La arquitectura es personalizada, por lo que no se puede cargar con `AutoModel` estandar: requiere el codigo de modelado del repositorio MolScaleTransfer (clases `PretrainedBertConfig` y `BertForSequenceClassificationMolecule`). El tokenizador empleado es el de MoLFormer-XL, que opera sobre cadenas SMILES tokenizadas.

El entrenamiento es un fine-tuning de transferencia desde el checkpoint preentrenado de 203,65M de parametros del mismo estudio. Se usa AdamW con tasa de aprendizaje 3e-5, betas (0,9, 0,98), decaimiento polinomico, sin warmup ni weight decay, recorte de gradiente de 1,0, hasta 500 epocas con parada temprana (paciencia 10) sobre la metrica de validacion y autocast en bf16. Estos hiperparametros siguen el apendice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`. El split utilizado es el oficial de MoleculeNet distribuido con MolScaleTransfer, con una unica ejecucion (semilla 0); el paper reporta la media de tres semillas.

## Capacidades

- Prediccion de regresion de la propiedad de clearance molecular a partir de SMILES canonico.
- Extraccion de representaciones (embeddings) de moleculas mediante el encoder BERT subyacente.
- Procesamiento de secuencias SMILES de hasta 143 tokens.
- Inferencia en bf16 y en CPU/GPU mediante PyTorch y transformers.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multilingue en el sentido de lenguaje natural: su unico "idioma" de entrada es la notacion SMILES.

## Casos de uso

- Filtrado temprano en descubrimiento de farmacos: el modelo predice la tasa de aclaramiento de candidatos a partir de su SMILES antes de sintetizarlos, lo que permite descartar moleculas con farmacocinetica desfavorable y reducir el coste experimental.
- Priorizacion en cribado virtual: integrado en un pipeline que puntua bibliotecas de compuestos, ordena los candidatos por clearance estimado y selecciona los mas prometedores para ensayos in vitro.
- Modelado ADMET en produccion: como componente de un sistema de prediccion de propiedades farmacocineticas, combinado con otros modelos del mismo estudio (toxicidad, solubilidad, permeabilidad) para construir un perfil ADMET completo.
- Analisis de series quimicas: evaluacion comparativa de variantes estructurales de un compuesto lider para entender como afectan modificaciones del esqueleto a la tasa de aclaramiento.
- Investigacion en transfer learning quimico: reproduccion y extension del estudio de Sagawa y Kojima, usando este checkpoint como referencia de fine-tuning de un modelo de 203,65M de parametros en una tarea de regresion concreta.
- Generacion de features para modelos downstream: uso de las representaciones del encoder como entrada de clasificadores o regresores adicionales entrenados sobre datos propios.

## Benchmarks y rendimiento

| Tarea | Categoria | Metrica | Resultado |
|---|---|---|---|
| MoleculeNet clearance | Regresion | RMSE | 40,0643 (semilla 0, una ejecucion) |

El paper de referencia reporta la media de tres semillas, pero no se han proporcionado en la informacion disponible los valores comparativos de otros modelos ni los resultados por semilla. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8-1 GB de pesos mas activaciones, en torno a 1,5-2 GB en total.
- VRAM estimada en bf16: aproximadamente 0,4-0,5 GB de pesos, en torno a 1 GB con activaciones.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: PyTorch + transformers con el codigo de MolScaleTransfer; no se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es personalizada y orientada a clasificacion, no a generacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un encoder de 205M de parametros con secuencias de hasta 143 tokens, se espera inferencia por lotes en milisegundos por molecula en GPU, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-clearance | 205,5M | 143 tokens | Regresion clearance | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M | no disponible | Preentrenamiento quimico (base) | Apache-2.0 | Hugging Face |
| MoLFormer-XL (ibm-research) | no disponible | no disponible | Preentrenamiento quimico y propiedades | no disponible | Hugging Face |
| Modelos MoleculeNet de referencia del paper | no disponible | no disponible | Regresion clearance | no disponible | no disponible |

No se dispone de resultados comparativos de RMSE frente a otros modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El resultado de test (RMSE 40,0643) corresponde a una unica ejecucion con semilla 0; el paper reporta la media de tres semillas, por lo que la cifra puede no ser representativa.
- La salida esta en escala estandarizada: es necesario multiplicar por `scaling_factor` de `task_meta.json` para volver a unidades originales. El offset de la media no se distribuye con el benchmark, lo que impide una desestandarizacion completa.
- Los SMILES deben canonicalizarse exactamente como en entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`); cualquier otra canonicalizacion puede degradar la prediccion.
- La arquitectura es personalizada y requiere el codigo de MolScaleTransfer; no es compatible con `AutoModel` estandar ni con herramientas de despliegue generico.
- Longitud maxima de 143 tokens: moleculas grandes o SMILES largos se truncan, lo que puede afectar a la prediccion.
- Modelo de dominio muy especifico: no es util fuera de tareas de quimica computacional o prediccion de propiedades moleculares.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de MoleculeNet clearance.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre MoleculeNet, hereda los sesgos del dataset (cobertura quimica limitada, posible sesgo hacia familias de compuestos sobrerrepresentadas).
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base y del tokenizador MoLFormer-XL.
- No se han publicado datos de latencia, throughput ni requisitos de hardware medidos; las estimaciones de VRAM son calculadas a partir del tamano de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-clearance
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Paper: https://arxiv.org/abs/2602.11618
- Tokenizador MoLFormer-XL: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
