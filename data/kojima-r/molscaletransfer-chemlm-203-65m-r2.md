# kojima-r/molscaletransfer-chemlm-203.65m-r2

## Resumen

`kojima-r/molscaletransfer-chemlm-203.65m-r2` es un modelo de lenguaje quimico (chemical language model) basado en arquitectura BERT, afinado para la tarea de regresion `r2` del benchmark MoleculeNet. Lo publica el usuario `kojima-r` como un checkpoint derivado de `sagawa/molscaletransfer-chemlm-203.65m`, el modelo de 203,65 millones de parametros del estudio de escalado de Sagawa y Kojima titulado *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026).

El modelo recibe cadenas SMILES canonicalizadas y devuelve un unico valor de regresion sobre la escala estandarizada del objetivo. Su relevancia radica en que forma parte de un estudio sistematico sobre la transferencia de modelos quimicos preentrenados a tareas downstream, y en que demuestra que un encoder de ~205 millones de parametros puede resolver prediccion de propiedades moleculares con un coste computacional modesto.

El checkpoint se distribuye en formato safetensors con un tamano de repositorio de 0,8 GB, bajo licencia Apache-2.0. No requiere GPU de gran formato para inferencia y esta pensado para integrarse en pipelines de quimioinformatica mas que para uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de clasificacion/regresion para moleculas (`BertForSequenceClassificationMolecule`) |
| Parametros totales | 205.545.473 (~205,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 24 tokens (longitud maxima de secuencia de la tarea) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo opera sobre SMILES, no sobre lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT con 203,65 millones de parametros, adaptado a quimica mediante una cabeza de regresion (`BertForSequenceClassificationMolecule`). La arquitectura es personalizada: no se carga con `AutoModel` estandar, sino con las clases `PretrainedBertConfig` y `BertForSequenceClassificationMolecule` del repositorio MolScaleTransfer. El tokenizador empleado es el de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`), lo que indica que la tokenizacion de SMILES sigue el esquema de MoLFormer.

El checkpoint parte del modelo preentrenado `sagawa/molscaletransfer-chemlm-203.65m` y se afina en la tarea `r2` de MoleculeNet (regresion, metrica MAE, menor es mejor). El entrenamiento sigue el Apendice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW con learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. La puntuacion de test reportada es 20,3396 de MAE en una unica ejecucion con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el paper reporta la media de tres semillas.

## Capacidades

- Prediccion de propiedades moleculares por regresion a partir de SMILES canonicalizados.
- Salida de un unico valor escalar en la escala estandarizada del objetivo; se convierte a unidades originales multiplicando por `scaling_factor` de `task_meta.json`.
- Procesamiento de moleculas hasta 24 tokens de longitud (limite de la tarea).
- No soporta generacion de texto, razonamiento conversacional ni codigo.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de agente.
- No dispone de capacidades de vision ni audio.
- Capacidades multilingues: no aplica; el dominio de entrada son cadenas SMILES.

## Casos de uso

- Cribado virtual de propiedades en quimioinformatica: el modelo evalua lotes de SMILES y devuelve un valor de regresion por molecula, lo que permite priorizar compuestos en fases tempranas de descubrimiento de farmacos sin ejecutar simulaciones costosas.
- Integracion en pipelines de MoleculeNet: al seguir exactamente el split y la metrica oficiales, sirve como linea base reproducible para comparar nuevos metodos de transferencia o de preentrenamiento quimico.
- Filtrado de librerias quimicas: con secuencias de hasta 24 tokens, se pueden procesar conjuntos de moleculas pequenas y medianas en CPU o GPU de gama media para descartar candidatos fuera de rango antes de analisis mas profundos.
- Investigacion sobre escalado de modelos quimicos: el checkpoint es uno de los puntos de la curva de escalado del estudio de Sagawa y Kojima, util para analizar como varia el rendimiento de transferencia con el tamano del encoder.
- Generacion de caracteristicas (embeddings) para modelos aguas abajo: el encoder BERT subyacente puede extraerse para alimentar clasificadores o modelos de regresion adicionales sobre propiedades distintas de `r2`.
- Validacion de reproducibilidad: al documentarse semilla, hiperparametros y scripts oficiales, el modelo sirve para verificar la reproducibilidad de resultados publicados en el paper antes de adoptar la metodologia en produccion.
- Prototipado en entornos con recursos limitados: con ~205 M de parametros y 0,8 GB de pesos, cabe en una GPU consumer y permite experimentar con transferencia quimica sin infraestructura de gran escala.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado | Notas |
|---|---|---|---|---|---|
| `r2` (MoleculeNet) | Regresion | `r2` | MAE (menor es mejor) | 20,3396 | Una ejecucion, semilla 0, split oficial de MolScaleTransfer; el paper reporta la media de tres semillas |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,8-1 GB para los pesos (205,5 M de parametros), mas el overhead de activaciones y tokenizador; en bf16/fp16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva; el modelo es adecuado para RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque las GPU de gama alta no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el autor indica que se debe cargar con el codigo de modelado del repositorio MolScaleTransfer (`BertForSequenceClassificationMolecule`) mediante `transformers` y `huggingface_hub.snapshot_download`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kojima-r/molscaletransfer-chemlm-203.65m-r2` | 205,5 M | 24 tokens | Regresion `r2` (MoleculeNet) | Apache-2.0 | Hugging Face |
| `sagawa/molscaletransfer-chemlm-203.65m` | 203,65 M | no disponible | Preentrenamiento quimico (base) | Apache-2.0 (segun modelo base) | Hugging Face |
| `ibm-research/MoLFormer-XL-both-10pct` | no disponible | no disponible | Preentrenamiento quimico; se usa su tokenizador | no disponible en la informacion | Hugging Face |

No se dispone de datos numericos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre MoleculeNet, el modelo hereda los sesgos de composicion y cobertura de ese benchmark.
- Riesgo de alucinacion: no aplica en el sentido conversacional, pero la regresion puede producir valores poco fiables fuera de la distribucion de moleculas vista en entrenamiento.
- Limitaciones de contexto: la longitud maxima de secuencia es de 24 tokens, lo que restringe el modelo a moleculas pequenas; moleculas mayores se truncan.
- Canonicalizacion obligatoria: los SMILES deben canonicalizarse exactamente como en entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`); de lo contrario las predicciones no son validas.
- Escala de salida: el modelo devuelve un valor en escala estandarizada; es necesario multiplicar por `scaling_factor` de `task_meta.json` para obtener unidades originales, y el offset de la media no se distribuye con este benchmark.
- Dependencia de codigo externo: no funciona con `AutoModel` estandar; requiere clonar el repositorio MolScaleTransfer y usar sus clases de modelado y configuracion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `sagawa/molscaletransfer-chemlm-203.65m` y del tokenizador de MoLFormer.
- Caveat de reproducibilidad: el resultado de test corresponde a una unica ejecucion con semilla 0, no a la media de tres semillas del paper, por lo que puede diferir de la cifra publicada.
- Uso en produccion: el modelo esta orientado a investigacion y evaluacion; no se documentan garantias de calibracion ni de robustez fuera del dominio de MoleculeNet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-r2
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Paper (arXiv:2602.11618): https://arxiv.org/abs/2602.11618
- Tokenizador MoLFormer: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
