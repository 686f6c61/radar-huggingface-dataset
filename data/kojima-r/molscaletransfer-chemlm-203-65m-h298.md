# kojima-r/molscaletransfer-chemlm-203.65m-h298

## Resumen

`kojima-r/molscaletransfer-chemlm-203.65m-h298` es un modelo de lenguaje químico basado en arquitectura BERT, con 205,5 millones de parámetros, obtenido mediante ajuste fino supervisado del checkpoint de 203,65 M de parámetros del estudio de escalado MolScaleTransfer (`sagawa/molscaletransfer-chemlm-203.65m`). El modelo resuelve una tarea concreta de regresión sobre moléculas representadas como SMILES: predecir la propiedad `h298` (entalpía a 298 K) del conjunto de datos MoleculeNet. Su relevancia radica en que sirve como evidencia empírica del estudio *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (Sagawa y Kojima, arXiv:2602.11618, 2026), que evalúa hasta qué punto los modelos de lenguaje químico preentrenados a gran escala transfieren bien a tareas downstream de predicción de propiedades moleculares.

El modelo se publica bajo licencia Apache-2.0, en formato `safetensors`, con un tamaño de repositorio de 0,8 GB. No es un modelo generativo de propósito general: es un encoder especializado que devuelve un único valor escalar de regresión por molécula. La longitud máxima de secuencia empleada en esta tarea es de 24 tokens SMILES, muy por debajo de las ventanas de contexto de los LLM convencionales, lo que refleja su naturaleza de modelo de dominio cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de clasificación/regresión molecular personalizada (`BertForSequenceClassificationMolecule`) |
| Parametros totales | 205.545.473 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24 tokens SMILES (longitud máxima de secuencia en la tarea `h298`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio: SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`, requiere código de modelado propio del repositorio MolScaleTransfer) |

## Arquitectura y entrenamiento

La arquitectura es un transformer tipo BERT con encoder de 203,65 M de parámetros, según el estudio de escalado MolScaleTransfer. El modelo base se preentrenó como modelo de lenguaje químico enmascarado (ChemLM) sobre SMILES; este checkpoint concreto añade una cabeza de regresión por secuencia (`BertForSequenceClassificationMolecule`) y se ha ajustado de forma supervisada sobre la tarea `h298` de MoleculeNet. La tokenización se realiza con el tokenizador de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`), y los SMILES deben canonicalizarse exactamente como en el entrenamiento mediante `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`.

El ajuste fino siguió el Apéndice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW con tasa de aprendizaje 3e-5, betas (0,9, 0,98), decaimiento polinómico, sin warmup, sin weight decay, recorte de gradiente 1,0, hasta 500 épocas con parada temprana (paciencia 10) sobre la métrica de validación y autocast en bf16. El resultado publicado corresponde a una única ejecución con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el paper reporta la media sobre tres semillas.

## Capacidades

- Predicción de una propiedad molecular escalar (`h298`) a partir de un SMILES canónico, en modo regresión.
- Procesamiento de moléculas como cadenas SMILES con longitud máxima de 24 tokens.
- Inferencia por lotes mediante `AutoTokenizer` y el modelo de clasificación personalizado.
- Salida en escala estandarizada; la conversión a unidades originales requiere multiplicar por `scaling_factor` de `task_meta.json` (el offset de la media no se distribuye con este benchmark).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de lenguaje natural.
- No dispone de modo de razonamiento ni de capacidades de visión o audio.

## Casos de uso

- Cribado virtual de entalpías: dado un conjunto de moléculas candidatas en SMILES, el modelo predice `h298` en una sola pasada para priorizar compuestos en pipelines de química computacional, aprovechando su bajo coste de inferencia (205 M de parámetros).
- Filtrado previo en diseño de materiales: usar la predicción de `h298` como señal rápida para descartar estructuras antes de cálculos DFT o simulaciones termoquímicas más costosas.
- Benchmark de transferencia de modelos químicos: reproducir el resultado del paper (MAE 0,4541 en el split oficial) para comparar el efecto del escalado de parámetros en modelos ChemLM.
- Integración en flujos de anotación de bases de datos: enriquecer registros de moléculas con una estimación automática de entalpía a 298 K cuando no existe un valor experimental.
- Detección de anomalías en conjuntos de datos químicos: comparar la predicción del modelo con valores reportados para localizar entradas sospechosas o mal etiquetadas.
- Investigación en modelos de dominio: servir como punto de partida para experimentos de ajuste fino en otras tareas de MoleculeNet (p. ej., solubilidad, toxicidad) reemplazando la cabeza de regresión.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| h298 (MoleculeNet) | MAE (menor es mejor) | 0,4541 | Ejecución única, semilla 0, split oficial de MolScaleTransfer |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en esta ficha; el paper reporta la media sobre tres semillas, pero ese valor no se incluye en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,2 GB en fp32 (205,5 M de parámetros), y del orden de 0,4-0,6 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: inferencia directa con `transformers` y el código de modelado de MolScaleTransfer; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es personalizada y requiere el repositorio del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-h298 | 205,5 M | 24 tokens SMILES | Regresión h298 | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65 M | no disponible | Modelo base ChemLM (preentrenamiento) | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Modelo químico preentrenado (tokenizador reutilizado) | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de MAE.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea `h298`; no debe esperarse generalización a otras propiedades sin un nuevo ajuste fino.
- La salida está en escala estandarizada y el offset de la media no se distribuye con el benchmark, lo que impide recuperar la unidad original completa a partir de `task_meta.json`.
- Requiere canonicalización exacta de los SMILES (`isomericSmiles=False`); cualquier desviación puede degradar la predicción.
- Requiere código de modelado personalizado del repositorio MolScaleTransfer; no funciona con `AutoModel` estándar.
- El resultado reportado (0,4541) proviene de una única semilla, por lo que puede no ser representativo de la media del paper.
- Longitud máxima de 24 tokens: moléculas más grandes se truncan y pueden perder información estructural.
- Riesgo de alucinación en el sentido de predicciones poco fiables fuera de la distribución de entrenamiento de MoleculeNet.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el modelo base y el tokenizador de terceros pueden tener condiciones propias que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-h298
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Paper: https://arxiv.org/abs/2602.11618
- Tokenizador MoLFormer-XL: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
