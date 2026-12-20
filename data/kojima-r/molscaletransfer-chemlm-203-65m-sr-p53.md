# kojima-r/molscaletransfer-chemlm-203.65m-SR-p53

## Resumen

`molscaletransfer-chemlm-203.65m-SR-p53` es un modelo de lenguaje químico (chemical language model) basado en arquitectura BERT, desarrollado por Ryosuke Kojima y afinado a partir del checkpoint de 203,65 millones de parámetros de `sagawa/molscaletransfer-chemlm-203.65m`. Está especializado en la predicción de la propiedad molecular SR-p53 (clasificación binaria de mutagenicidad en el ensayo de p53) sobre representaciones SMILES de moléculas.

El modelo forma parte del estudio de escala *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (Sagawa y Kojima, arXiv:2602.11618, 2026), que evalúa cómo transfieren los modelos de lenguaje químico preentrenados a tareas downstream de MoleculeNet. La ficha corresponde a un fine-tuning concreto sobre la tarea SR-p53, con una puntuación de test de ROC-AUC del 87,11 % en una única ejecución con semilla 0.

Es relevante porque demuestra que un encoder químico de ~205 M de parámetros, preentrenado a gran escala sobre SMILES, puede alcanzar rendimiento competitivo en predicción de toxicidad sin necesidad de modelos propietarios ni de infraestructura masiva de inferencia, y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con arquitectura personalizada de MolScaleTransfer (`BertForSequenceClassificationMolecule`) |
| Parametros totales | 205.546.498 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 242 tokens (longitud máxima de secuencia de la tarea SR-p53) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre cadenas SMILES, no sobre lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`; requiere código de modelado del repositorio MolScaleTransfer) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 203,65 M de parámetros preentrenado como modelo de lenguaje químico sobre SMILES y posteriormente afinado para clasificación de secuencias moleculares. La implementación no usa `AutoModel` estándar, sino clases propias del repositorio MolScaleTransfer (`PretrainedBertConfig`, `BertForSequenceClassificationMolecule`), y el tokenizador empleado es el de `ibm-research/MoLFormer-XL-both-10pct`. La salida son dos logits, aplicando sigmoide sobre el segundo para obtener la probabilidad de la clase positiva.

El preentrenamiento corresponde al estudio de escala de Sagawa y Kojima (arXiv:2602.11618), que analiza la transferencia de modelos de lenguaje químico de distintos tamaños a tareas downstream. El fine-tuning sobre SR-p53 sigue el Apéndice B.4 del artículo y los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW con learning rate 3e-5, betas (0,9, 0,98), decaimiento polinómico, sin warmup ni weight decay, gradient clipping de 1,0, hasta 500 épocas con early stopping (paciencia 10) sobre la métrica de validación y autocast en bf16. El resultado reportado es una única ejecución con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el artículo reporta la media de tres semillas.

## Capacidades

- Clasificación binaria de moléculas SMILES para la propiedad SR-p53 (mutagenicidad en el ensayo p53).
- Codificación de representaciones moleculares en formato SMILES canónico (con `isomericSmiles=False`).
- Predicción de propiedades moleculares mediante fine-tuning sobre MoleculeNet.
- Inferencia con tokenizador MoLFormer (`ibm-research/MoLFormer-XL-both-10pct`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües de lenguaje natural: no disponibles (dominio químico).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Cribado temprano de mutagenicidad en descubrimiento de fármacos: el modelo puntúa moléculas candidatas en formato SMILES y permite descartar compuestos con señal de mutagenicidad p53 antes de pasar a ensayos experimentales, reduciendo costes en fases preclínicas.
- Filtrado de librerías químicas comerciales: dada una librería de compuestos en SMILES, se puede ejecutar inferencia por lotes (secuencias de hasta 242 tokens) para priorizar subconjuntos con menor riesgo toxicológico.
- Priorización en pipelines de química computacional: integrado como etapa de scoring dentro de flujos que combinan docking, QSAR y modelos de ADMET, aportando una señal adicional de mutagenicidad basada en un encoder preentrenado a escala.
- Validación de modelos QSAR clásicos: sirve como baseline moderno basado en transformers para comparar contra descriptores moleculares tradicionales y modelos de huella (fingerprints) en tareas de toxicidad.
- Investigación en transferencia de modelos químicos: permite reproducir y extender los experimentos del artículo de Sagawa y Kojima sobre cómo el tamaño del modelo preentrenado afecta al rendimiento downstream en SR-p53.
- Generación de características para modelos aguas abajo: los embeddings del encoder pueden extraerse para alimentar clasificadores o modelos multi-tarea de propiedades moleculares.
- Análisis de sensibilidad estructural: al evaluar variantes de una molécula (modificaciones de sustituyentes) se puede observar cómo cambia la probabilidad predicha de mutagenicidad, útil en optimización de leads.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| SR-p53 (MoleculeNet) | ROC-AUC (%) | 87,1096 | Ejecución única, semilla 0, split oficial de MolScaleTransfer |

El artículo reporta la media de tres semillas, pero en la información disponible no se incluyen los valores individuales ni la comparación con otros modelos en la tabla de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8-1,0 GB para los pesos (205,5 M de parámetros), más overhead de activaciones; en bf16/fp16 se reduce a unos 0,4-0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; para fine-tuning se recomienda una RTX 3090/4090 o superior (A100/H100 para entrenamiento a mayor escala).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070, RTX 4090 y similares, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: inferencia con PyTorch y `transformers` usando el código de MolScaleTransfer; no se documentan exportaciones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-SR-p53 | 205,5 M | 242 tokens | SR-p53 (clasificación) | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m (modelo base) | 203,65 M | no disponible | Preentrenamiento químico (SMILES) | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct (tokenizador y referencia) | no disponible en la información | no disponible | Modelo químico preentrenado | no disponible en la información | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El resultado de ROC-AUC (87,1096 %) corresponde a una única ejecución con semilla 0; el artículo reporta la media de tres semillas, por lo que la cifra puede no ser representativa de la variabilidad entre semillas.
- La longitud máxima de secuencia es de 242 tokens, lo que limita el tamaño de las moléculas procesables; moléculas más grandes se truncan.
- El modelo requiere código de modelado personalizado del repositorio MolScaleTransfer y no funciona con `AutoModel` estándar, lo que añade complejidad de integración.
- Es imprescindible canonicalizar los SMILES exactamente como en entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`); no hacerlo degrada las predicciones.
- El modelo está especializado únicamente en SR-p53; no es un modelo general de predicción de propiedades moleculares.
- Riesgo de alucinación y sesgos: no hay información publicada en la model card sobre sesgos del dataset MoleculeNet SR-p53 ni sobre dominios químicos fuera de distribución.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del tokenizador MoLFormer empleado.
- No se documentan cuantizaciones ni formatos alternativos de despliegue (GGUF, ONNX), lo que limita opciones de inferencia en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-SR-p53
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Artículo: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador MoLFormer: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
