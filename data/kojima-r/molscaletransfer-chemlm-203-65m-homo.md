# kojima-r/molscaletransfer-chemlm-203.65m-homo

## Resumen

`molscaletransfer-chemlm-203.65m-homo` es un modelo de lenguaje químico (chemical language model) de tipo encoder BERT, con 203,65 millones de parámetros, afinado para la tarea de regresión `homo` (energía del orbital molecular ocupado más alto, HOMO) del conjunto de datos MoleculeNet. Lo publica el usuario `kojima-r` como fine-tuning del checkpoint base `sagawa/molscaletransfer-chemlm-203.65m`, procedente del estudio de escalado de Sagawa y Kojima, *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026).

El modelo toma cadenas SMILES canónicas como entrada (longitud máxima de 24 tokens) y devuelve un único valor de regresión en la escala estandarizada del objetivo. Su relevancia radica en que evalúa empíricamente hasta qué punto los modelos de lenguaje químicos preentrenados a escala transfieren a tareas de predicción de propiedades moleculares, un problema central en el cribado virtual y el diseño de materiales.

Se distribuye bajo licencia Apache-2.0 en formato safetensors, con un tamaño de repositorio de 0,8 GB, y requiere código de modelado propio del repositorio MolScaleTransfer en lugar de `AutoModel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con arquitectura personalizada de MolScaleTransfer |
| Parametros totales | 205.545.473 (metadatos del Hub); 203,65 M según el checkpoint base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24 tokens (longitud máxima de secuencia SMILES) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada en SMILES, no texto natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT con una cabeza de clasificación para regresión (`BertForSequenceClassificationMolecule`), definida en el paquete `molscaletransfer.pretraining.modeling`. La tokenización se realiza con el tokenizador de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`), sobre SMILES canónicos con `isomericSmiles=False` y truncado a 24 tokens.

El preentrenamiento corresponde al modelo base `sagawa/molscaletransfer-chemlm-203.65m`, un chemical language model de 203,65 M de parámetros del estudio de escalado de Sagawa y Kojima. El fine-tuning para la tarea `homo` usa AdamW con tasa de aprendizaje 3e-5, betas (0,9; 0,98), decaimiento polinómico, sin warmup ni weight decay, recorte de gradiente 1,0, hasta 500 épocas con parada temprana (paciencia 10) sobre la métrica de validación y autocast en bf16. Estos hiperparámetros siguen el Apéndice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`. No se detalla el número de tokens de preentrenamiento ni la composición del dataset en la información disponible.

## Capacidades

- Predicción de una propiedad molecular continua (regresión de un único objetivo `homo`) a partir de una cadena SMILES.
- Codificación de representaciones moleculares mediante un encoder BERT preentrenado sobre química.
- Transfer learning desde un checkpoint preentrenado a una tarea downstream de MoleculeNet.
- Salida en escala estandarizada; la escala original se recupera multiplicando por `scaling_factor` de `task_meta.json`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no procesa texto natural).
- Capacidades especiales: no disponibles más allá de la regresión de propiedades moleculares.

## Casos de uso

- Cribado virtual de candidatos moleculares: el modelo puntúa rápidamente la energía HOMO de grandes bibliotecas de SMILES, lo que permite filtrar compuestos con niveles energéticos adecuados antes de simulaciones DFT más costosas.
- Diseño de materiales orgánicos: estimar la energía HOMO es relevante para semiconductores orgánicos y OLED, donde el nivel HOMO condiciona la inyección de huecos; el modelo sirve como filtro previo en pipelines de generación de moléculas.
- Evaluación de transferencia de modelos químicos: el checkpoint permite reproducir el punto de la tarea `homo` del benchmark MolScaleTransfer y comparar el efecto de la escala del modelo base en el rendimiento downstream.
- Predicción de propiedades en entornos con recursos limitados: al ser un encoder de ~203 M de parámetros y 0,8 GB, cabe en GPU consumer y puede ejecutarse en CPU para inferencia por lotes de SMILES cortos.
- Integración en pipelines de quimioinformática: el modelo se puede envolver en un servicio que reciba SMILES canónicos, aplique la canonicalización con RDKit y devuelva la predicción escalada, encajando en flujos de datos tipo MoleculeNet.
- Validación de modelos generativos de moléculas: usar la predicción HOMO como métrica auxiliar para evaluar o filtrar moléculas generadas por modelos generativos antes de su síntesis o simulación.

## Benchmarks y rendimiento

| Tarea | Categoría | Objetivo | Métrica | Resultado (test) | Notas |
|---|---|---|---|---|---|
| homo | Regresión | homo | MAE (menor es mejor) | 0,0030 | Una sola ejecución con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el paper reporta la media de tres semillas |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en fp16/bf16 para pesos (203,65 M de parámetros); con activaciones y lotes pequeños, del orden de 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna; también es viable en CPU para inferencia por lotes.
- Opciones de despliegue: no es compatible con `AutoModel` estándar; requiere el código de modelado de MolScaleTransfer (`molscaletransfer.pretraining.configs` y `molscaletransfer.pretraining.modeling`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-homo | 203,65 M | 24 tokens | Regresión HOMO (MoleculeNet) | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65 M | no disponible | Checkpoint base preentrenado | Apache-2.0 (según el modelo derivado) | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Modelo químico preentrenado (tokenizador reutilizado) | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre MoleculeNet, puede heredar los sesgos de composición química de ese conjunto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir predicciones poco fiables fuera de la distribución de SMILES vista en entrenamiento.
- Limitaciones de contexto o idioma: la longitud máxima de secuencia es de 24 tokens, por lo que moléculas grandes se truncan; la entrada debe ser SMILES canónico con `isomericSmiles=False`, y no procesa texto natural.
- Restricciones de licencia para uso comercial: Apache-2.0 permite uso comercial con atribución y aviso de licencia; conviene verificar la licencia del modelo base y del tokenizador de MoLFormer.
- Caveats para producción: el resultado de test (0,0030) proviene de una única semilla y no de la media de tres semillas del paper; el modelo emite valores en escala estandarizada y el desplazamiento medio no se distribuye con el benchmark, por lo que la conversión a unidades originales solo es exacta hasta el factor de escala; requiere código de modelado personalizado y no funciona con `AutoModel` estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-homo
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador MoLFormer: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
