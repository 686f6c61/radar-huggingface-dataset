# kojima-r/molscaletransfer-chemlm-203.65m-sider

## Resumen

`kojima-r/molscaletransfer-chemlm-203.65m-sider` es un modelo de lenguaje quimico (Chemical Language Model, ChemLM) basado en arquitectura BERT y afinado para la tarea multitarea `sider` de MoleculeNet, que predice 27 categorias de efectos adversos de farmacos a partir de su representacion SMILES. Lo desarrolla el usuario de Hugging Face `kojima-r` como fine-tuning del checkpoint de 203,65 M de parametros de `sagawa/molscaletransfer-chemlm-203.65m`, perteneciente al estudio de escalado de Sagawa y Kojima (arXiv:2602.11618, 2026) sobre la transferencia de modelos quimicos a gran escala a tareas downstream.

El modelo no es un generador de texto: es un encoder de moleculas que produce 27 logits (uno por sub-tarea), a los que se aplica una sigmoide para obtener la probabilidad de cada categoria de reaccion adversa. Su relevancia radica en que demuestra que un ChemLM preentrenado a escala media (203,65 M) transfiere de forma utilizable a una tarea real de toxicologia computacional, con un ROC-AUC de test del 66,03 % en un unico run con semilla 0, y en que se distribuye con licencia Apache-2.0.

El modelo tiene una longitud maxima de secuencia de 512 tokens, usa tokenizacion SMILES heredada de `ibm-research/MoLFormer-XL-both-10pct` y su arquitectura es personalizada, por lo que requiere el codigo de modelado del repositorio MolScaleTransfer en lugar de `AutoModel` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con arquitectura personalizada `PretrainedBertConfig` / `BertForSequenceClassificationMolecule` |
| Parametros totales | 205.572.123 (metadatos del Hub; el checkpoint base se denomina 203.65m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_seq_length) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada en SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT adaptado a moleculas. El modelo base `sagawa/molscaletransfer-chemlm-203.65m` fue preentrenado con objetivos de modelado de lenguaje quimico sobre representaciones SMILES, y el checkpoint afinado anade una cabeza de clasificacion multitarea (`BertForSequenceClassificationMolecule`) que emite 27 logits, uno por cada categoria de efectos adversos del dataset `sider` de MoleculeNet (por ejemplo, trastornos hepatobiliares, cardiacos, gastrointestinales o neoplasias). La tokenizacion se realiza con el tokenizador de `ibm-research/MoLFormer-XL-both-10pct`, y los SMILES deben canonicalizarse exactamente como en entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`).

El fine-tuning sigue el Apendice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW con learning rate 3e-5, betas (0.9, 0.98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1.0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. Se trata de un unico run con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el paper reporta la media sobre tres semillas.

## Capacidades

- Prediccion multitarea de 27 categorias de efectos adversos (reacciones adversas a farmacos) a partir de SMILES, con 27 logits independientes y sigmoide por sub-tarea.
- Clasificacion binaria por etiqueta en regimen multitarea (cada categoria se evalua por separado con ROC-AUC).
- Representacion de moleculas como secuencias SMILES con ventana de 512 tokens.
- No es un modelo generativo: no produce texto, codigo ni razonamiento en lenguaje natural.
- No dispone de tool calling, function calling, soporte de agentes ni modo thinking.
- No tiene capacidades de vision, audio ni multilingues en sentido de lenguaje natural.
- Salida determinista por encoder: `logits` de forma (batch, 27) tras aplicar sigmoide.

## Casos de uso

- Cribado temprano de toxicidad en descubrimiento de farmacos: dado un conjunto de candidatos en SMILES, el modelo devuelve la probabilidad de 27 categorias de efectos adversos y permite priorizar moleculas con perfil de seguridad desfavorable antes de sintesis o ensayos in vitro.
- Filtrado de librerias quimicas virtuales: procesar lotes de compuestos con `max_length=512` y `truncation=True` para descartar aquellos con alta probabilidad en categorias criticas (cardiacas, hepaticas, neoplasias) en pipelines de generacion de moleculas.
- Analisis de farmacovigilancia asistida: agregar predicciones sobre compuestos de interes para contrastar hipotesis de senales de seguridad observadas en notificaciones post-comercializacion.
- Priorizacion en estudios QSAR: usar los 27 logits como descriptores aprendidos o como features adicionales en modelos downstream de propiedad molecular, aprovechando el preentrenamiento quimico del checkpoint base.
- Evaluacion de modelos quimicos en investigacion: servir como baseline reproducible para comparar arquitecturas ChemLM o estrategias de transfer learning sobre la tarea `sider` con el split oficial de MolScaleTransfer.
- Deteccion de riesgos en compuestos de origen natural o sintetico en contextos academicos: clasificar moleculas de bases publicas y revisar manualmente las categorias con mayor probabilidad.
- Integracion en un servicio de inferencia interno: el modelo es pequeno (205,57 M de parametros, repo de 0,8 GB) y puede desplegarse en una unica GPU consumer para predicciones por lotes.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| sider (multitask_classification, 27 tareas) | ROC-AUC (%) | 66,0285 | Unico run, semilla 0, split oficial de MoleculeNet en MolScaleTransfer |

El paper de referencia reporta la media sobre tres semillas, pero no se incluyen en la informacion disponible los valores medios ni las comparativas numericas con otros modelos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,8 GB en el repositorio; en fp32 (205,57 M de parametros) el modelo ocupa aproximadamente 0,8 GB de pesos, mas activaciones y batch. Con batch pequeno (16-64 secuencias de 512 tokens) cabe holgadamente en 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. Para inferencia por lotes a gran escala, A100/H100 reducen el tiempo total.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1660 en adelante, RTX 20/30/40, incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: al ser un encoder BERT personalizado, no funciona con `AutoModel`; requiere clonar `https://github.com/sagawatatsuya/MolScaleTransfer.git` e importar `PretrainedBertConfig` y `BertForSequenceClassificationMolecule`. El tokenizador se carga con `AutoTokenizer.from_pretrained("ibm-research/MoLFormer-XL-both-10pct", trust_remote_code=True)`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el despliegue natural es un script de PyTorch o un servidor FastAPI propio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo (205,57 M) y la longitud de secuencia (512), se espera inferencia de milisegundos por lote en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | ROC-AUC sider | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-sider | 205,57 M | 512 tokens | Clasificacion multitarea sider | 66,03 % (1 run) | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65 M | no disponible | ChemLM preentrenado (base) | no disponible | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible en la informacion | no disponible | ChemLM (tokenizador usado aqui) | no disponible | no disponible | Hugging Face |
| Otros checkpoints de MolScaleTransfer (distintos tamanos) | no disponible | no disponible | sider u otras tareas MoleculeNet | no disponible | Apache-2.0 (segun base) | Hugging Face |

La comparativa numerica con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el paper arXiv:2602.11618 contiene la comparacion de escalas y estrategias de transferencia.

## Limitaciones y advertencias

- Modelo especializado: solo predice las 27 categorias de `sider`; no responde a preguntas, no genera texto y no debe usarse fuera de su tarea.
- Resultado de un unico run con semilla 0: el ROC-AUC de 66,0285 % puede variar respecto a la media de tres semillas del paper; no hay intervalos de confianza publicados.
- ROC-AUC moderado: 66 % indica capacidad predictiva limitada; las probabilidades no deben interpretarse como diagnostico ni como sustituto de ensayos experimentales.
- Dependencia de canonicalizacion: si los SMILES no se canonicalizan exactamente como en entrenamiento (`isomericSmiles=False`), las predicciones pueden degradarse.
- Dependencia de codigo externo: requiere el repositorio MolScaleTransfer y el tokenizador de MoLFormer con `trust_remote_code=True`; no es plug-and-play con `AutoModel`.
- Longitud maxima de 512 tokens: moleculas grandes pueden truncarse, perdiendo informacion estructural.
- Sesgos del dataset: `sider` proviene de etiquetas de efectos adversos de farmacos comercializados; el modelo hereda los sesgos de cobertura, sesgo de notificacion y desbalance de clases del dataset.
- Riesgo de falsos positivos y negativos en categorias poco representadas; no se han publicado analisis por sub-tarea en la informacion disponible.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantias; el autor no ofrece soporte ni mantenimiento (0 descargas, 0 likes en el Hub en el momento de la consulta).
- Idiomas: no aplica en lenguaje natural; la entrada es SMILES, no texto multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-sider
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Paper de referencia: https://arxiv.org/abs/2602.11618
- Tokenizador MoLFormer: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
