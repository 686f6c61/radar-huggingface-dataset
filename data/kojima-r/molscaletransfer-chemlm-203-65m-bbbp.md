# kojima-r/molscaletransfer-chemlm-203.65m-bbbp

## Resumen

`molscaletransfer-chemlm-203.65m-bbbp` es un modelo de lenguaje químico basado en la arquitectura BERT, con 203,65 millones de parametros, desarrollado por Tatsuya Sagawa y Ryosuke Kojima (publicado en el Hub por el usuario `kojima-r`). Se trata de un checkpoint afinado para la tarea de clasificacion de propiedades moleculares `bbbp` de MoleculeNet, que predice si un compuesto atraviesa la barrera hematoencefalica.

El modelo parte del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m`, perteneciente a un estudio sobre la transferibilidad de modelos de lenguaje quimico a gran escala a tareas downstream, publicado en arXiv:2602.11618. La entrada son cadenas SMILES canonicalizadas y la salida son dos logits, de los cuales el segundo corresponde a la clase positiva tras aplicar una sigmoide.

Su relevancia radica en que proporciona un punto de partida reproducible y ligero (repo de 0,8 GB) para prediccion de propiedades moleculares con licencia Apache-2.0, util en pipelines de descubrimiento de farmacos donde el coste computacional y la trazabilidad metodologica son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con arquitectura personalizada de MolScaleTransfer |
| Parametros totales | 205.546.498 (metadatos del Hub); el nombre del checkpoint indica 203,65M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 236 tokens (max_seq_length de la tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada en SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT adaptado al dominio quimico, con una cabeza de clasificacion de secuencias (`BertForSequenceClassificationMolecule`). No utiliza `AutoModel` estandar: requiere el codigo de modelado del repositorio MolScaleTransfer (`molscaletransfer.pretraining.modeling` y `PretrainedBertConfig`). El tokenizador empleado es el de `ibm-research/MoLFormer-XL-both-10pct`, cargado con `trust_remote_code=True`.

El preentrenamiento del modelo base corresponde al estudio de Sagawa y Kojima sobre transferencia de modelos quimicos a escala, y el afinado para `bbbp` sigue los hiperparametros del Apendice B.4 del paper y de los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW, learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. El resultado reportado es de una unica ejecucion con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el paper reporta la media de tres semillas.

## Capacidades

- Clasificacion binaria de propiedades moleculares a partir de SMILES (tarea `bbbp`, objetivo `p_np`).
- Prediccion de permeabilidad de la barrera hematoencefalica: salida de dos logits, con sigmoide sobre el segundo para la probabilidad de clase positiva.
- Procesamiento de secuencias SMILES de hasta 236 tokens.
- Requiere canonicalizacion previa de los SMILES con `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)` para coincidir con el entrenamiento.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente, vision ni audio.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Filtrado temprano en descubrimiento de farmacos para el sistema nervioso central: el modelo puntua candidatos SMILES y permite descartar compuestos con baja probabilidad de atravesar la barrera hematoencefalica antes de sintesis o ensayos in vitro.
- Priorizacion de bibliotecas quimicas virtuales: dado un conjunto de moleculas generadas por modelos generativos, se aplica el clasificador para ordenar y seleccionar las mas prometedoras segun su score de `bbbp`.
- Enriquecimiento de pipelines ADMET: se integra como modulo de prediccion de permeabilidad junto a otros clasificadores MoleculeNet para construir perfiles farmacocineticos preliminares.
- Reproduccion de resultados academicos: sirve como checkpoint de referencia para validar implementaciones del estudio MolScaleTransfer y comparar estrategias de transfer learning en quimica.
- Analisis de sensibilidad estructural: al evaluar variantes de un mismo esqueleto molecular se pueden identificar fragmentos que incrementan o reducen la probabilidad de cruzar la barrera.
- Prototipado en entornos con recursos limitados: con 203,65M de parametros y repo de 0,8 GB, cabe en GPU de consumo para experimentos exploratorios y validacion de hipotesis.
- Integracion en servicios de cribado via API: el formato safetensors y la libreria transformers permiten desplegarlo detras de un endpoint que reciba SMILES y devuelva probabilidades.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| bbbp (MoleculeNet) | ROC-AUC (%) | 93,8173 | Ejecucion unica con semilla 0; el paper reporta media de tres semillas |

No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8-1,0 GB para los pesos (205,5M parametros x 4 bytes) mas activaciones; en bf16/fp16 se reduce a unos 0,4-0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en precision reducida; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas con suficiente memoria para lotes pequenos.
- Opciones de despliegue: transformers con el codigo de MolScaleTransfer (obligatorio por la arquitectura personalizada); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molscaletransfer-chemlm-203.65m-bbbp | 205,5M | 236 tokens | Clasificacion bbbp | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M | no disponible | Modelo base preentrenado | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Representaciones quimicas (tokenizador usado) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre el split oficial de MoleculeNet `bbbp`, hereda los sesgos de composicion y etiquetado de ese dataset.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el clasificador puede producir probabilidades sobreconfiadas en moleculas fuera de la distribucion de entrenamiento.
- Limitacion de contexto: secuencias SMILES superiores a 236 tokens se truncan, lo que puede degradar la prediccion en moleculas grandes.
- Restriccion de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; el modelo base tambien es Apache-2.0.
- Caveat de produccion: la arquitectura es personalizada y exige el codigo de MolScaleTransfer; no funciona con `AutoModel` estandar, lo que complica el despliegue en frameworks que asumen configuraciones de transformers convencionales.
- La canonicalizacion de SMILES debe coincidir exactamente con la del entrenamiento; cualquier discrepancia invalida las predicciones.
- El resultado de 93,8173 es de una unica ejecucion con semilla 0, no de la media de tres semillas del paper, por lo que puede no ser representativo del rendimiento esperado.
- No se documentan idiomas ni capacidades multilingues porque la entrada es exclusivamente SMILES.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-bbbp
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Paper: https://arxiv.org/abs/2602.11618
- Tokenizador: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
