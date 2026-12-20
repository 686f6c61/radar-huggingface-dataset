# kojima-r/molscaletransfer-chemlm-203.65m-E2-PBE0

## Resumen

MolScaleTransfer-ChemLM-203.65M-E2-PBE0 es un modelo de lenguaje quimico basado en arquitectura BERT, desarrollado por kojima-r como fine-tuning del checkpoint de 203,65 millones de parametros de `sagawa/molscaletransfer-chemlm-203.65m`. El modelo resuelve una tarea de regresion sobre moleculas representadas como cadenas SMILES: predecir la propiedad energetica E2-PBE0, un objetivo del benchmark MoleculeNet. Se enmarca en el estudio de Sagawa y Kojima sobre la transferibilidad de modelos de lenguaje quimico a gran escala a tareas downstream (arXiv:2602.11618, 2026).

El modelo es relevante porque forma parte de una linea de investigacion centrada en medir sistematicamente como escala el preentrenamiento quimico cuando se transfiere a tareas concretas de prediccion de propiedades moleculares. Con una longitud maxima de secuencia de solo 22 tokens, esta disenado para moleculas pequenas y ofrece una puntuacion MAE de 0,0050 en el split de test oficial de MoleculeNet (una unica ejecucion con semilla 0), lo que lo convierte en una referencia reproducible para tareas de regresion energetica en quimica computacional.

Su publicacion en el Hub de Hugging Face con licencia Apache-2.0 y formato safetensors facilita su reutilizacion, aunque requiere el codigo de modelado del repositorio MolScaleTransfer porque la arquitectura del encoder es personalizada y no funciona con `AutoModel` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de clasificacion/regresion personalizada (`BertForSequenceClassificationMolecule`) |
| Parametros totales | 205.545.473 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 22 tokens (longitud maxima de secuencia en la tarea) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre representaciones SMILES, no sobre lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m`, un encoder BERT de 203,65 millones de parametros entrenado sobre representaciones SMILES en el marco del estudio MolScaleTransfer. Sobre esa base se aplica un fine-tuning supervisado para la tarea E2-PBE0 de MoleculeNet, que es una tarea de regresion con un unico objetivo. La cabeza de salida es `BertForSequenceClassificationMolecule`, una clase personalizada definida en el repositorio MolScaleTransfer, y el tokenizador utilizado es el de `ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`.

El entrenamiento sigue la configuracion descrita en el Apendice B.4 del paper y en los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW con learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomial sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. El resultado reportado es de una unica ejecucion con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el paper reporta la media sobre tres semillas. La salida del modelo es un valor de regresion estandarizado que debe desescalarse multiplicando por `scaling_factor` y sumando `offset` de `task_meta.json` para recuperar hartree.

## Capacidades

- Prediccion de propiedades moleculares por regresion: estima la propiedad E2-PBE0 a partir de una cadena SMILES canonica.
- Procesamiento de moleculas pequenas: disenado para secuencias de hasta 22 tokens SMILES.
- Salida numerica estandarizada con parametros de desescalado incluidos en el repositorio (`task_meta.json`).
- Compatibilidad con el ecosistema `transformers` para carga de pesos, aunque requiere el codigo de modelado de MolScaleTransfer.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues: es un modelo especializado exclusivamente en regresion sobre SMILES.

## Casos de uso

- Cribado virtual de moleculas pequenas: el modelo puede evaluar rapidamente propiedades energeticas E2-PBE0 de candidatos representados en SMILES, integrándose en pipelines de filtrado previo antes de calculos DFT mas costosos.
- Prediccion de propiedades en quimica computacional: util como estimador rapido de propiedades energeticas en estudios de relacion estructura-propiedad, gracias a su bajo coste de inferencia (205M de parametros) y su contexto corto de 22 tokens.
- Benchmarking de transferibilidad: sirve como referencia reproducible para comparar estrategias de fine-tuning y escalado de modelos quimicos en la tarea E2-PBE0 de MoleculeNet.
- Generacion de datasets etiquetados: puede predecir la propiedad sobre grandes librerias de moleculas pequenas para construir conjuntos de entrenamiento o validacion en modelos posteriores.
- Integracion en flujos de diseno molecular: en pipelines que generan moleculas candidatas (por ejemplo, con modelos generativos) y necesitan una puntuacion rapida de la propiedad objetivo para ordenar o descartar candidatos.
- Investigacion academica en modelos de lenguaje quimico: permite reproducir los resultados del paper MolScaleTransfer con la semilla 0 y el split oficial, facilitando la comparacion con otros checkpoints de la misma familia.

## Benchmarks y rendimiento

| Tarea | Categoria | Metrica | Resultado | Notas |
|---|---|---|---|---|
| E2-PBE0 (MoleculeNet) | Regresion | MAE (menor es mejor) | 0,0050 | Ejecucion unica, semilla 0, split oficial de MolScaleTransfer; el paper reporta media de tres semillas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo esta especializado en una unica tarea de regresion molecular.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,82 GB solo para pesos (205,5M parametros), mas overhead de activaciones y tokenizador; en bf16/fp16 se reduce a unos 0,41 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida), dado su tamano reducido.
- Opciones de despliegue: al requerir codigo de modelado personalizado de MolScaleTransfer, no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin adaptaciones; el despliegue recomendado es mediante `transformers` con el repositorio MolScaleTransfer clonado, o exportando a ONNX/TorchScript.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y la longitud maxima de 22 tokens, se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-E2-PBE0 | 205,5M | 22 tokens | Regresion E2-PBE0 (MAE 0,0050) | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M | No disponible | Modelo base preentrenado (SMILES) | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | No disponible | No disponible | Representaciones moleculares (tokenizador y encoder) | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice la propiedad E2-PBE0; no es un modelo de proposito general ni soporta generacion de texto.
- Contexto muy limitado (22 tokens): no puede procesar moleculas grandes o cadenas SMILES mas largas sin truncado, lo que puede degradar la prediccion.
- Requiere canonicalizacion exacta de SMILES (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`) para obtener resultados validos; entradas no canonicas pueden producir predicciones erroneas.
- El resultado reportado (MAE 0,0050) proviene de una unica ejecucion con semilla 0; no hay estimacion de varianza en la model card, aunque el paper reporta media de tres semillas.
- La salida esta estandarizada; es imprescindible aplicar `scaling_factor` y `offset` de `task_meta.json` para interpretar el valor en hartree.
- No es compatible con `AutoModel` estandar: requiere clonar el repositorio MolScaleTransfer e importar clases personalizadas, lo que anade friccion al despliegue en produccion.
- No hay informacion sobre sesgos, riesgos de alucinacion en sentido estricto (es un regresor, no un generador) ni sobre el dominio de aplicabilidad fuera de las moleculas del dataset MoleculeNet.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del tokenizador de IBM Research utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-E2-PBE0
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador MoLFormer-XL: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
