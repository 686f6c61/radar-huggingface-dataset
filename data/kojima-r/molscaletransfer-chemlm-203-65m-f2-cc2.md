# kojima-r/molscaletransfer-chemlm-203.65m-f2-CC2

## Resumen

molscaletransfer-chemlm-203.65m-f2-CC2 es un modelo de lenguaje químico (chemical language model) de tipo encoder BERT, con 205,5 millones de parámetros, obtenido por ajuste fino (fine-tuning) supervisado del checkpoint de 203,65M del estudio de escala de Sagawa y Kojima, *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026). El modelo resuelve una tarea concreta de regresión de propiedades moleculares: predecir el objetivo `f2-CC2` del conjunto de datos MoleculeNet a partir de la representación SMILES de una molécula.

Es relevante porque forma parte de una línea de trabajo que evalúa sistemáticamente cómo transfieren los modelos de lenguaje químicos preentrenados a tareas downstream de química, y porque publica el código de modelado y los scripts de ajuste fino de forma abierta. La entrada es una secuencia SMILES canónica de longitud máxima 22 tokens y la salida es un único valor escalar de regresión estandarizado. La arquitectura es un transformer encoder con código de modelado propio (no es un `AutoModel` estándar de `transformers`), por lo que requiere importar las clases desde el repositorio MolScaleTransfer.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en formato safetensors y un tamaño de repositorio de 0,8 GB. No incluye cabecera de generación de texto ni capacidades conversacionales: es un encoder de clasificación/regresión de secuencias moleculares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (clase `BertForSequenceClassificationMolecule`, arquitectura personalizada de MolScaleTransfer) |
| Parametros totales | 205.545.473 (205,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 22 tokens (longitud máxima de secuencia SMILES en la tarea) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la entrada es SMILES, no texto natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder estilo BERT con una cabeza de regresión para secuencia completa (`BertForSequenceClassificationMolecule`), definida en el paquete `molscaletransfer.pretraining.modeling`. El modelo parte del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m`, entrenado con objetivos de modelado de lenguaje enmascarado sobre SMILES, y se ajusta de forma supervisada en la tarea `f2-CC2` de MoleculeNet. La tokenización se realiza con el tokenizador de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`), y las moléculas deben canonicalizarse con `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)` para reproducir el preprocesado de entrenamiento.

El ajuste fino sigue la configuración del Apéndice B.4 del artículo y de los scripts `scripts/transfer/finetune_*.sh`: optimizador AdamW con learning rate 3e-5, betas (0,9, 0,98), decaimiento polinómico, sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 épocas con early stopping (paciencia 10) sobre la métrica de validación y autocast en bf16. La métrica de evaluación es MAE (menor es mejor) y el modelo predice el objetivo estandarizado; para recuperar el valor en unidades originales hay que multiplicar por `scaling_factor` y sumar `offset`, ambos en `task_meta.json`. El resultado publicado corresponde a una única ejecución con semilla 0 sobre el split oficial de MoleculeNet distribuido en MolScaleTransfer; el artículo informa de la media sobre tres semillas.

## Capacidades

- Regresión de propiedades moleculares a partir de SMILES: devuelve un único valor escalar continuo para el objetivo `f2-CC2`.
- Codificación de moléculas como secuencias SMILES canónicas de hasta 22 tokens.
- Aprendizaje por transferencia desde un modelo de lenguaje químico preentrenado de 203,65M de parámetros.
- Inferencia en modo evaluación con `torch.no_grad()` y salida en `logits` de forma `[batch, 1]`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling, function calling ni capacidades de agente o razonamiento multi-paso.
- No es multilingüe en sentido de idiomas naturales: su dominio de entrada es notación SMILES.

## Casos de uso

- Cribado virtual de propiedades moleculares: el modelo evalúa SMILES canónicos de hasta 22 tokens y devuelve una predicción escalar de `f2-CC2`, útil para priorizar compuestos en pipelines de descubrimiento temprano antes de simulaciones o síntesis.
- Filtrado previo en bases de datos químicas: permite puntuar lotes de moléculas con `padding="max_length"` y `max_length=22` y descartar candidatos fuera de rango sin coste de simulación.
- Integración en pipelines de quimioinformática: al cargarse con `PretrainedBertConfig` y `BertForSequenceClassificationMolecule`, puede envolverse en un script de inferencia por lotes que lea SMILES de un CSV o SDF y escriba predicciones estandarizadas.
- Reproducción de experimentos de transferencia: sirve como referencia para replicar los resultados del artículo arXiv:2602.11618 y comparar el efecto de la escala del modelo preentrenado en tareas de MoleculeNet.
- Generación de características para modelos posteriores: los `logits` o representaciones del encoder pueden usarse como embedding químico en un modelo de stacking o en un clasificador downstream.
- Validación de canonicalización en pipelines: el requisito estricto de SMILES canónico no isomérico lo convierte en una prueba útil para verificar que el preprocesado de un pipeline de química es consistente con el usado en entrenamiento.
- Evaluación comparativa de checkpoints: al existir checkpoints de distintos tamaños del mismo estudio (por ejemplo, el base de 203,65M), permite medir la ganancia de escala en la tarea `f2-CC2` manteniendo el mismo protocolo.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado |
|---|---|---|---|---|
| f2-CC2 (MoleculeNet) | Regresion | f2-CC2 | MAE (menor es mejor) | 0,0272 (semilla 0, split oficial de MolScaleTransfer) |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 205,5M de parámetros ocupan aproximadamente 0,82 GB de pesos; en bf16 o fp16, aproximadamente 0,41 GB. Con activaciones y batches pequeños, el consumo real se sitúa en torno a 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y GPUs de portátil con 4 GB o más.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no es compatible con `AutoModel` estándar; requiere clonar el repositorio MolScaleTransfer e importar `PretrainedBertConfig` y `BertForSequenceClassificationMolecule`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al ser un encoder de regresión con código personalizado.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (205,5M) y la longitud máxima de 22 tokens, la inferencia por lote en GPU es de milisegundos por muestra, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molscaletransfer-chemlm-203.65m-f2-CC2 | 205,5 M | 22 tokens | Regresion f2-CC2 (MoleculeNet) | Apache-2.0 | Hugging Face, requiere codigo de MolScaleTransfer |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65 M | No disponible | Modelo base preentrenado (MLM quimico) | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | No disponible | No disponible | Modelo quimico preentrenado; su tokenizador se usa aqui | No disponible | Hugging Face (requiere `trust_remote_code`) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación numérica de MAE.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre MoleculeNet, hereda los sesgos de composición y cobertura de ese conjunto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones poco fiables fuera de la distribución de SMILES vista en entrenamiento.
- Limitaciones de contexto o idioma: la longitud máxima es de 22 tokens SMILES, por lo que moléculas más grandes se truncan y pueden producir predicciones erróneas. No procesa texto natural ni otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las licencias del modelo base y del tokenizador de terceros (`ibm-research/MoLFormer-XL-both-10pct`) antes de un despliegue en producción.
- Caveat de producción: la arquitectura es personalizada y no funciona con `AutoModel`; hay que mantener el repositorio MolScaleTransfer en el entorno. El resultado publicado es de una sola semilla (0), no la media de tres semillas del artículo.
- La salida está estandarizada: es obligatorio aplicar `scaling_factor` y `offset` de `task_meta.json` para obtener valores en unidades originales.
- La canonicalización de SMILES debe ser exactamente la de entrenamiento (`isomericSmiles=False`); cualquier desviación invalida las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-f2-CC2
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Articulo: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador utilizado: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
