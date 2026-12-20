# kojima-r/molscaletransfer-chemlm-203.65m-bace_ic50

## Resumen

`molscaletransfer-chemlm-203.65m-bace_ic50` es un modelo de lenguaje químico (chemical language model) basado en arquitectura BERT, con 205,5 millones de parámetros, especializado en la predicción de la actividad inhibitoria frente a BACE-1 (IC50) a partir de representaciones SMILES de moléculas. Lo publica el usuario `kojima-r` como un fine-tuning del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m`, perteneciente al estudio de escalado de Sagawa y Kojima sobre transferencia de modelos químicos a gran escala (arXiv:2602.11618).

El modelo resuelve una tarea concreta de regresión de propiedades moleculares dentro del benchmark MoleculeNet: dado un SMILES canónico, devuelve un valor continuo de pIC50 estandarizado. Es relevante porque forma parte de una familia sistemática de checkpoints a distintas escalas (203,65M en este caso) que permite estudiar cómo escala el rendimiento de la transferencia en modelos de lenguaje químicos, y porque ofrece una alternativa reproducible (semilla 0, split oficial) para tareas de cribado virtual en descubrimiento de fármacos.

No es un modelo conversacional ni de propósito general: no genera texto libre, no soporta tool calling y no tiene capacidades multilingües en el sentido habitual. Su valor está en la inferencia especializada sobre moléculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabecera de clasificación/regresión molecular (`BertForSequenceClassificationMolecule`) |
| Parametros totales | 205.545.473 (205,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 176 tokens (longitud máxima de secuencia de la tarea) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica en sentido lingüístico; opera sobre cadenas SMILES |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, con código de modelado propio) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 203,65M de parámetros preentrenado como chemical language model (chemlm) sobre representaciones SMILES y posteriormente ajustado (fine-tuning) para regresión de una única propiedad. La arquitectura es personalizada: no es un `AutoModel` estándar de transformers, sino que requiere importar `PretrainedBertConfig` y `BertForSequenceClassificationMolecule` desde el repositorio MolScaleTransfer. El tokenizador, en cambio, se toma de `ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`.

El fine-tuning sigue el Apéndice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW con learning rate 3e-5, betas (0,9, 0,98), decaimiento polinómico sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 épocas con early stopping (paciencia 10) sobre la métrica de validación y autocast en bf16. El entrenamiento se realizó sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer, con una única ejecución y semilla 0. No se detallan en la información disponible el número de tokens de preentrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO (no aplicables en un encoder de regresión).

## Capacidades

- Predicción de una propiedad molecular continua (pIC50 frente a BACE-1) a partir de un SMILES canónico.
- Regresión sobre escala estandarizada: la salida debe multiplicarse por `scaling_factor` de `task_meta.json` para volver a unidades originales (el offset de la media no se distribuye).
- Procesamiento de secuencias SMILES de hasta 176 tokens.
- Inferencia por lotes mediante tokenización con padding y truncado a `max_seq_length`.
- No soporta generación de texto libre ni razonamiento conversacional.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Cribado virtual de inhibidores de BACE-1: el modelo puntúa moléculas candidatas en formato SMILES y devuelve un pIC50 estimado, permitiendo priorizar compuestos antes de síntesis o ensayos experimentales. Es adecuado porque está ajustado específicamente sobre el conjunto bace_ic50 de MoleculeNet.
- Filtrado en pipelines de descubrimiento de fármacos para Alzheimer: BACE-1 es una diana relevante en esta enfermedad; el modelo puede integrarse como etapa de ranking dentro de un flujo de generación de moléculas para descartar candidatos con baja actividad predicha.
- Evaluación comparativa de modelos químicos: al ser un checkpoint de una familia de escalas (203,65M), sirve para reproducir experimentos de escalado y comparar curvas de transferencia con otros tamaños del mismo estudio.
- Benchmarking reproducible: con semilla 0 y split oficial, se puede usar como referencia fija en pruebas internas de pipelines de predicción de propiedades, siempre documentando que el paper reporta la media de tres semillas.
- Análisis de sensibilidad a la canonicalización: el modelo exige SMILES canónicos con `Chem.MolToSmiles(..., canonical=True, isomericSmiles=False)`; puede emplearse para estudiar cómo afectan variantes de representación al error de predicción.
- Docencia e investigación en quimioinformática: ejemplo práctico de transfer learning desde un chemical language model preentrenado a una tarea de regresión con métrica RMSE, útil para ilustrar el flujo completo (tokenizador, código de modelado, escalado de la salida).
- Integración en servicios de inferencia por lotes: al ser un encoder de 205,5M parámetros, puede desplegarse en un endpoint que reciba listas de SMILES y devuelva valores de pIC50 estandarizados.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado |
|---|---|---|---|---|
| bace_ic50 | Regresion | pIC50 | RMSE (menor es mejor) | 0.7563 (semilla 0, split oficial) |

El resultado corresponde a una única ejecución con semilla 0; el paper reporta la media sobre tres semillas, pero ese valor no se incluye en la información disponible. No se han publicado en la información proporcionada resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), que además no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,8 GB en fp32 para los pesos (el repositorio ocupa 0,8 GB); en bf16 o fp16 se reduce aproximadamente a la mitad. El consumo real depende del tamaño de lote y de la longitud de secuencia (máximo 176 tokens).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (incluso GPUs integradas con suficiente memoria compartida para lotes pequeños).
- Opciones de despliegue: no es compatible con `AutoModel` estándar; requiere clonar el repositorio MolScaleTransfer e importar el código de modelado propio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kojima-r/molscaletransfer-chemlm-203.65m-bace_ic50` | 205,5M | 176 tokens | Regresion bace_ic50 (RMSE 0.7563) | Apache-2.0 | Hugging Face |
| `sagawa/molscaletransfer-chemlm-203.65m` | 205,5M (aprox.) | No disponible | Modelo base preentrenado (chemlm) | Apache-2.0 | Hugging Face |
| `ibm-research/MoLFormer-XL-both-10pct` | No disponible en la informacion | No disponible | Modelo quimico general; aqui usado solo como tokenizador | No disponible en la informacion | Hugging Face |

No se dispone en la información proporcionada de resultados comparativos con otros modelos ajustados específicamente sobre bace_ic50, por lo que no es posible establecer una comparación numérica de rendimiento.

## Limitaciones y advertencias

- El modelo solo predice pIC50 frente a BACE-1; no es un predictor general de propiedades moleculares ni un generador de moléculas.
- La salida está en escala estandarizada: es obligatorio aplicar `scaling_factor` de `task_meta.json` para interpretar el valor en unidades originales, y el offset de la media no se distribuye con el benchmark, lo que impide recuperar la escala original completa.
- Requiere canonicalización exacta del SMILES (`canonical=True, isomericSmiles=False`); cualquier desviación puede degradar la predicción sin aviso.
- El resultado reportado (0.7563 RMSE) proviene de una única semilla (0), no de la media de tres semillas del paper, por lo que puede no ser representativo del rendimiento esperado.
- La arquitectura es personalizada y depende del código de MolScaleTransfer; no funciona con `AutoModel` ni con herramientas estándar de despliegue sin adaptación.
- El tokenizador se carga desde un repositorio externo (`ibm-research/MoLFormer-XL-both-10pct`) con `trust_remote_code=True`, lo que implica ejecutar código de terceros.
- No se documentan sesgos, riesgos de alucinación en el sentido lingüístico ni limitaciones multilingües, ya que el modelo no procesa lenguaje natural.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la compatibilidad con las licencias del modelo base y del tokenizador externo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-bace_ic50
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
