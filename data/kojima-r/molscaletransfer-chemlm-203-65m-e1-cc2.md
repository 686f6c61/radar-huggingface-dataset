# kojima-r/molscaletransfer-chemlm-203.65m-E1-CC2

## Resumen

`molscaletransfer-chemlm-203.65m-E1-CC2` es un modelo de lenguaje químico (chemical language model) de tipo encoder BERT, con 205,5 millones de parámetros, desarrollado por kojima-r como ajuste fino del checkpoint de 203,65M de la familia MolScaleTransfer de Sagawa y Kojima (arXiv:2602.11618). El modelo resuelve una tarea concreta de predicción de propiedades moleculares: la regresión sobre el objetivo `E1-CC2` del conjunto de datos MoleculeNet, tomando como entrada cadenas SMILES y devolviendo un valor escalar estandarizado.

Su relevancia radica en que forma parte de un estudio sistemático sobre la transferencia de modelos de lenguaje químico a gran escala hacia tareas downstream. El checkpoint sirve como referencia reproducible de cómo un modelo preentrenado con enmascaramiento de tokens sobre SMILES se adapta mediante fine-tuning supervisado a una tarea de regresión concreta, con una puntuación de MAE de 0,0050 en el split oficial de test.

El modelo está publicado en Hugging Face bajo licencia Apache-2.0, con pesos en formato safetensors y un tamaño de repositorio de 0,8 GB. No obstante, requiere código de modelado personalizado del repositorio MolScaleTransfer, ya que su arquitectura no es compatible con `AutoModel` estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder personalizado (chemical language model) |
| Parametros totales | 205.545.473 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 22 tokens (max_seq_length de la tarea E1-CC2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada en SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers (con codigo de modelado personalizado) |
| Modelo base | sagawa/molscaletransfer-chemlm-203.65m |
| Tarea | E1-CC2 (regresion, MoleculeNet) |
| Metrica | MAE (menor es mejor) |
| Puntuacion test | 0,0050 |
| Tokenizer | ibm-research/MoLFormer-XL-both-10pct (trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura BERT encoder adaptada al dominio químico, con 205,5 millones de parámetros, diseñada para procesar secuencias de SMILES tokenizadas mediante el tokenizer de MoLFormer-XL. La longitud máxima de secuencia para esta tarea es de 22 tokens. El ajuste fino parte del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m`, que a su vez forma parte del estudio de escalado de modelos de lenguaje químico de Sagawa y Kojima.

El entrenamiento de transferencia se realizó con AdamW, learning rate de 3e-5, betas (0,9, 0,98), decaimiento polinómico, sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 épocas con early stopping (paciencia 10) sobre la métrica de validación y autocast en bf16. Estos hiperparámetros siguen el Apéndice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`. La puntuación reportada de 0,0050 corresponde a una única ejecución con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el paper reporta la media sobre tres semillas. El modelo predice un objetivo estandarizado que debe desescalarse multiplicando por `scaling_factor` y sumando `offset` de `task_meta.json` para recuperar hartree.

## Capacidades

- Predicción de propiedades moleculares por regresión: devuelve un único valor escalar estandarizado a partir de una cadena SMILES.
- Procesamiento de SMILES canónicos: requiere canonicalización idéntica a la de entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`).
- Clasificación/regresión de secuencia molecular mediante `BertForSequenceClassificationMolecule`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidades multilingües no aplicables: la entrada es notación química, no lenguaje natural.

## Casos de uso

- Predicción de propiedades energéticas moleculares en pipelines de química computacional: el modelo estima el objetivo E1-CC2 a partir de SMILES canónicos, útil como filtro rápido previo a cálculos DFT de mayor coste.
- Cribado virtual de bibliotecas moleculares: con secuencias de hasta 22 tokens, permite evaluar rápidamente conjuntos de moléculas pequeñas y priorizar candidatos.
- Integración en flujos de descubrimiento de fármacos: como componente de regresión dentro de un pipeline que combina varios modelos MoleculeNet para caracterizar compuestos.
- Reproducción de experimentos de transfer learning: el checkpoint sirve como referencia para validar implementaciones de fine-tuning de modelos de lenguaje químico.
- Benchmarking de modelos químicos: permite comparar el rendimiento de arquitecturas BERT químicas frente a alternativas en la tarea E1-CC2 con métrica MAE.
- Generación de características para modelos downstream: los logits de regresión pueden usarse como señal auxiliar en modelos de ranking o clasificación de moléculas.
- Validación de canonicalización de SMILES: al ser sensible a la canonicalización, puede emplearse para detectar inconsistencias en pipelines de preprocesamiento químico.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| E1-CC2 (MoleculeNet) | MAE | 0,0050 | Semilla 0, split oficial de MolScaleTransfer; el paper reporta media de 3 semillas |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en fp32 (205,5M parámetros), alrededor de 0,4 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe en GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante `transformers` con el código de modelado de MolScaleTransfer.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molscaletransfer-chemlm-203.65m-E1-CC2 | 205,5M | 22 tokens | Regresion E1-CC2 (MAE 0,0050) | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M | no disponible | Preentrenamiento quimico (base) | Apache-2.0 | Hugging Face |
| MoLFormer-XL-both-10pct (tokenizer) | no disponible | no disponible | Quimica general | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros modelos en la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea E1-CC2; no es un modelo de propósito general ni genera texto.
- Requiere código de modelado personalizado del repositorio MolScaleTransfer; no funciona con `AutoModel` estándar.
- La entrada debe canonicalizarse exactamente como en entrenamiento o los resultados serán incorrectos.
- La longitud máxima de secuencia es de 22 tokens, lo que limita el tamaño de las moléculas procesables.
- La salida está estandarizada; es imprescindible aplicar `scaling_factor` y `offset` de `task_meta.json` para obtener hartree.
- La puntuación reportada de 0,0050 corresponde a una sola semilla (0), no a la media de tres semillas del paper, por lo que puede no ser representativa.
- No se han documentado sesgos específicos ni riesgos de alucinación en la información disponible, aunque al ser un modelo de regresión el riesgo de alucinación no aplica en el sentido habitual.
- Licencia Apache-2.0 permite uso comercial con atribución y cumplimiento de sus términos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-E1-CC2
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizer: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
