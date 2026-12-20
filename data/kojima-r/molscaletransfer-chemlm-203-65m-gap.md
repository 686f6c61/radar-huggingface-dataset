# kojima-r/molscaletransfer-chemlm-203.65m-gap

## Resumen

`molscaletransfer-chemlm-203.65m-gap` es un modelo de lenguaje quimico basado en BERT, con 205,5 millones de parametros, afinado para la tarea de regresion `gap` del benchmark MoleculeNet. Lo publica el usuario `kojima-r` como fine-tune del checkpoint de 203,65M de `sagawa/molscaletransfer-chemlm-203.65m`, perteneciente al estudio de escalado de Sagawa y Kojima titulado *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026).

El modelo recibe moleculas codificadas como cadenas SMILES y devuelve un unico valor numerico estandarizado que representa la prediccion de la propiedad `gap` (energia de banda HOMO-LUMO). Es relevante porque forma parte de un estudio sistematico sobre como escalan los modelos de lenguaje quimico preentrenados cuando se transfieren a tareas downstream, y porque publica el codigo y los pesos necesarios para reproducir el ajuste.

La arquitectura es un encoder transformer de tipo BERT con implementacion propia (no compatible con `AutoModel` estandar), con una longitud maxima de secuencia de 24 tokens SMILES y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo BERT (implementacion personalizada `PretrainedBertConfig` / `BertForSequenceClassificationMolecule`) |
| Parametros totales | 205.545.473 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24 tokens (longitud maxima de secuencia SMILES) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada SMILES; metadatos de idioma no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | Regresion (`gap`), metrica MAE |
| Tamano del repositorio | 0,8 GB |
| Modelo base | sagawa/molscaletransfer-chemlm-203.65m |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT con 205,5 millones de parametros, derivado del checkpoint de 203,65M del estudio MolScaleTransfer. La tokenizacion no se realiza con un tokenizer propio del repositorio: la model card indica usar el tokenizer de `ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`, lo que implica que la entrada se segmenta con el vocabulario SMILES de MoLFormer.

El ajuste fino se realizo sobre la tarea `gap` de MoleculeNet con el split oficial distribuido en el repositorio MolScaleTransfer. El procedimiento de entrenamiento sigue el Apendice B.4 del paper y los scripts `scripts/transfer/finetune_*.sh`: optimizador AdamW con learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. La salida es un unico valor de regresion en escala estandarizada; para recuperar la unidad original hay que multiplicar por `scaling_factor` de `task_meta.json` (el offset de la media no se distribuye con el benchmark).

## Capacidades

- Prediccion de propiedades moleculares por regresion: devuelve un escalar para la propiedad `gap` a partir de una cadena SMILES.
- Procesamiento de moleculas en formato SMILES canonico (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`).
- Clasificacion/regresion por secuencia con pooling a nivel de molecula (`BertForSequenceClassificationMolecule`).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No hay soporte documentado de tool calling, function calling ni agentes.
- No hay capacidades multilingues: la unica "lengua" de entrada es SMILES.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Cribado virtual de moleculas: dado un conjunto de candidatos en SMILES, el modelo predice el `gap` de cada uno en una sola pasada de inferencia, lo que permite priorizar moleculas con la propiedad deseada antes de sintetizarlas o simularlas con metodos cuanticos.
- Filtrado en pipelines de descubrimiento de materiales: integrado como etapa de scoring dentro de un flujo que genera moleculas con modelos generativos y descarta las que no cumplen un umbral de `gap` predicho.
- Estimacion rapida de propiedades en entornos con recursos limitados: al tener 205,5M de parametros y una secuencia maxima de 24 tokens, la inferencia es barata y puede ejecutarse en CPU o en GPU de consumo para lotes grandes.
- Analisis de sensibilidad estructural: evaluando variantes de una molecula (derivados, sustituciones) se obtiene una aproximacion del efecto de cada cambio sobre el `gap`, util para guiar el diseno.
- Benchmarking de transfer learning: sirve como referencia reproducible para comparar el rendimiento de modelos de lenguaje quimico de distinto tamano en la misma tarea y split.
- Generacion de caracteristicas para modelos aguas abajo: el valor predicho puede usarse como feature adicional en modelos de propiedades o de toxicidad que combinen varias senales.
- Validacion de pipelines de quimioinformatica: permite comprobar que la canonicalizacion SMILES y el preprocesado coinciden con los del entrenamiento antes de desplegar modelos propios.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| MoleculeNet `gap` | MAE (menor es mejor) | 0,0040 | Una ejecucion con semilla 0 sobre el split oficial de MolScaleTransfer; el paper reporta la media de tres semillas |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB solo para pesos (205,5M parametros x 4 bytes), mas activaciones; en bf16/fp16 se reduce a unos 0,4 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo sin problemas y tambien en CPU para lotes moderados, dado el tamano y la longitud maxima de 24 tokens.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI. El uso previsto es via `transformers` cargando el codigo de modelado del repositorio MolScaleTransfer (`BertForSequenceClassificationMolecule`), no mediante `AutoModel`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-gap | 205,5M | 24 tokens SMILES | Regresion `gap` (MoleculeNet) | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M | no disponible | Checkpoint preentrenado base | Apache-2.0 | Hugging Face |
| MoLFormer-XL-both-10pct | no disponible | no disponible | Modelo quimico preentrenado (tokenizer reutilizado) | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo solo predice la propiedad `gap`; no es un modelo de proposito general y no debe usarse para generacion de texto ni otras tareas.
- La salida esta en escala estandarizada: es imprescindible multiplicar por `scaling_factor` de `task_meta.json` para obtener unidades originales, y el offset de la media no se distribuye con el benchmark, lo que impide reconstruir la escala original completa.
- La canonicalizacion SMILES debe coincidir exactamente con la usada en entrenamiento (`isomericSmiles=False`); cualquier discrepancia degrada las predicciones.
- La longitud maxima de 24 tokens limita el tamano de las moleculas procesables; moleculas mas grandes se truncan.
- El resultado publicado (0,0040) corresponde a una unica ejecucion con semilla 0, no a la media de tres semillas del paper, por lo que puede no ser representativo.
- No se documentan sesgos especificos, pero el modelo hereda los sesgos del dataset de preentrenamiento y del split de MoleculeNet.
- Riesgo de alucinacion en el sentido de predicciones poco fiables fuera de la distribucion de moleculas del conjunto de entrenamiento; no hay estimacion de incertidumbre.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el tokenizer de terceros pueden tener condiciones adicionales que conviene verificar.
- Requiere codigo de modelado externo (repositorio MolScaleTransfer) y un tokenizer de otro repositorio con `trust_remote_code=True`, lo que anade dependencias y riesgo de ejecucion de codigo remoto.

## Enlaces

- Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-gap
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizer MoLFormer: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
