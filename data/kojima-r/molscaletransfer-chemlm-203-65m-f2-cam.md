# kojima-r/molscaletransfer-chemlm-203.65m-f2-CAM

## Resumen

`molscaletransfer-chemlm-203.65m-f2-CAM` es un modelo de lenguaje quimico basado en arquitectura BERT, con 205,5 millones de parametros, afinado para regresion sobre la tarea `f2-CAM` del conjunto de datos MoleculeNet. Lo publica el usuario `kojima-r` como derivado del checkpoint de 203,65M de `sagawa/molscaletransfer-chemlm-203.65m`, perteneciente al estudio de escalado de modelos quimicos de Sagawa y Kojima (arXiv:2602.11618).

El modelo recibe cadenas SMILES canonizadas y devuelve un unico valor escalar de regresion, que debe desestandarizarse con los campos `scaling_factor` y `offset` de `task_meta.json`. Su relevancia radica en que demuestra el paradigma de transfer learning en quimica computacional: un encoder preentrenado sobre lenguaje quimico se reutiliza para predecir propiedades moleculares con muy pocos datos etiquetados.

La longitud maxima de secuencia durante el afinado es de 22 tokens, lo que restringe su uso a moleculas pequenas. La metrica reportada es MAE de 0,0207 en la particion de test oficial, obtenida en una unica ejecucion con semilla 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de clasificacion/regresion para moleculas |
| Parametros totales | 205.545.473 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 22 tokens (longitud maxima de secuencia en la tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dominio es SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT con una cabeza `BertForSequenceClassificationMolecule` que produce una salida de regresion de un unico valor. La arquitectura es personalizada y no se carga con `AutoModel` estandar: requiere el codigo de modelado del repositorio MolScaleTransfer (`PretrainedBertConfig` y `BertForSequenceClassificationMolecule`). El tokenizador empleado es el de `ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`.

El preentrenamiento procede del checkpoint base `sagawa/molscaletransfer-chemlm-203.65m`, entrenado como modelo de lenguaje quimico sobre SMILES. El afinado se realizo sobre la tarea `f2-CAM` de MoleculeNet con AdamW, learning rate 3e-5, betas (0.9, 0.98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1.0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. La receta sigue el Apendice B.4 del articulo y los scripts `scripts/transfer/finetune_*.sh` del repositorio.

## Capacidades

- Prediccion de una propiedad molecular escalar a partir de SMILES canonizados (regresion).
- Procesamiento de moleculas pequenas, con longitud maxima de 22 tokens.
- Inferencia por lotes mediante tokenizacion con padding y truncado a `max_seq_length`.
- Salida estandarizada que se desestandariza con `scaling_factor` y `offset`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Cribado virtual de moleculas pequenas: evaluar propiedades quimicas de compuestos candidatos en lotes, usando la regresion directa sobre SMILES con secuencia inferior a 22 tokens.
- Priorizacion en pipelines de descubrimiento de farmacos: integrar el modelo como filtro rapido en una etapa temprana para descartar compuestos con valores desfavorables antes de simulaciones costosas.
- Analisis de bibliotecas combinatorias: procesar lotes de SMILES generados por herramientas de enumeracion y ordenar por la propiedad predicha.
- Validacion de modelos de generacion molecular: usar las predicciones como metrica auxiliar para evaluar la calidad quimica de moleculas generadas por otros modelos.
- Investigacion en transfer learning quimico: servir como punto de partida para nuevos afinados en tareas de MoleculeNet con el codigo de MolScaleTransfer.
- Reproduccion de experimentos: validar los resultados del articulo arXiv:2602.11618 en la tarea `f2-CAM` usando la semilla 0 y la particion oficial.

## Benchmarks y rendimiento

| Tarea | Categoria | Metrica | Resultado (test) | Notas |
|---|---|---|---|---|
| f2-CAM | regresion | MAE (menor es mejor) | 0.0207 | Ejecucion unica, semilla 0; el articulo reporta la media de tres semillas |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,8 GB en fp32 para los pesos (205,5M parametros), aproximadamente 0,4 GB en bf16/fp16. Con activaciones y lotes pequenos, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, ya que requiere el codigo de modelado personalizado de MolScaleTransfer. El despliegue se realiza con `transformers` y el repositorio MolScaleTransfer en Python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molscaletransfer-chemlm-203.65m-f2-CAM | 205,5M | 22 tokens | Regresion f2-CAM | Apache-2.0 | Hugging Face (kojima-r) |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M | no disponible | Modelo base preentrenado | Apache-2.0 | Hugging Face (sagawa) |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Modelo quimico base / tokenizador | no disponible | Hugging Face (IBM Research) |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Longitud maxima de secuencia de 22 tokens: no puede procesar moleculas grandes, sales, complejos o cadenas largas sin truncado.
- Requiere canonicalizacion exacta de SMILES con `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`; cualquier desviacion degrada las predicciones.
- La salida es un valor estandarizado: si no se aplica `scaling_factor` y `offset`, los resultados no tienen sentido fisico.
- El resultado reportado (MAE 0.0207) proviene de una unica ejecucion con semilla 0; la variabilidad entre semillas no se detalla en la informacion disponible.
- Arquitectura personalizada: no funciona con `AutoModel` ni con herramientas de inferencia estandar; requiere cargar el codigo de MolScaleTransfer.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de entrenamiento de MoleculeNet.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el codigo asociado deben verificarse por separado.
- No se especifican sesgos conocidos ni cobertura de dominios quimicos fuera de la tarea `f2-CAM`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-f2-CAM
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Articulo: https://arxiv.org/abs/2602.11618
- Tokenizador: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
