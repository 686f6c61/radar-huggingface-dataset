# kojima-r/molscaletransfer-chemlm-203.65m-hiv

## Resumen

`kojima-r/molscaletransfer-chemlm-203.65m-hiv` es un modelo de lenguaje quimico (chemical language model, ChemLM) basado en arquitectura BERT y afinado para la tarea de prediccion de actividad contra el VIH del benchmark MoleculeNet. Lo desarrolla el usuario kojima-r como fine-tuning del checkpoint de 203,65 millones de parametros de `sagawa/molscaletransfer-chemlm-203.65m`, publicado en el estudio de Sagawa y Kojima sobre transferencia a gran escala de modelos quimicos (arXiv:2602.11618, 2026).

El modelo recibe cadenas SMILES y devuelve una clasificacion binaria (`HIV_active`) mediante dos logits, donde el segundo, tras aplicar sigmoide, da la probabilidad de la clase positiva. Su relevancia radica en que demuestra que un ChemLM preentrenado a escala de 200 millones de parametros transfiere de forma competitiva a tareas de prediccion de propiedades moleculares, alcanzando un ROC-AUC del 84,56 % en el split oficial de MoleculeNet.

Se distribuye en formato safetensors con licencia Apache-2.0, requiere codigo de modelado personalizado del repositorio MolScaleTransfer (no funciona con `AutoModel` estandar) y emplea el tokenizador de `ibm-research/MoLFormer-XL-both-10pct` con longitud maxima de secuencia de 406 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, clase `BertForSequenceClassificationMolecule`) |
| Parametros totales | 205.546.498 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 406 tokens (longitud maxima de secuencia SMILES) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico: cadenas SMILES) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers con codigo de modelado custom) |

## Arquitectura y entrenamiento

El modelo es un transformer tipo BERT con 203,65 millones de parametros, adaptado al dominio quimico mediante un tokenizador de SMILES (el de MoLFormer-XL) y una cabeza de clasificacion de secuencia (`BertForSequenceClassificationMolecule`) que produce dos logits. La arquitectura exacta (numero de capas, dimensiones de atencion, cabezas) no esta detallada en la informacion proporcionada, pero se define en el modulo `molscaletransfer.pretraining.modeling` del repositorio oficial.

El preentrenamiento se realiza con el marco MolScaleTransfer, y el fine-tuning para la tarea `hiv` sigue la configuracion del Apendice B.4 del paper: optimizador AdamW con tasa de aprendizaje 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, recorte de gradiente de 1,0, hasta 500 epocas con parada temprana (paciencia 10) sobre la metrica de validacion y autocast en bf16. El resultado reportado corresponde a una unica ejecucion con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el paper reporta la media sobre tres semillas.

## Capacidades

- Prediccion de actividad contra el VIH a partir de SMILES (clasificacion binaria, etiqueta `HIV_active`).
- Clasificacion de secuencias moleculares mediante dos logits; el segundo, tras sigmoide, proporciona la puntuacion de la clase positiva.
- Procesamiento de SMILES con longitud maxima de 406 tokens.
- Fine-tuning adicional sobre otros conjuntos de MoleculeNet (el marco MolScaleTransfer soporta tareas de clasificacion y regresion).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente; es un encoder de clasificacion.
- Capacidades multilingues: no disponibles; el dominio de entrada son cadenas SMILES canonicas.

## Casos de uso

- Cribado virtual de compuestos anti-VIH: el modelo puntua bibliotecas de SMILES y prioriza moleculas con alta probabilidad de actividad, reduciendo el numero de compuestos que pasan a ensayos experimentales.
- Filtrado previo en pipelines de descubrimiento de farmacos: se integra como etapa de clasificacion rapida sobre miles de moleculas antes de simulaciones de docking o sintesis.
- Analisis de series quimicas: al soportar hasta 406 tokens, puede evaluar moleculas grandes o peptidos cortos que otros modelos quimicos de contexto menor no cubren.
- Generacion de caracteristicas para modelos aguas abajo: los embeddings del encoder sirven como representacion molecular para tareas de regresion o clasificacion adicionales.
- Reproduccion de resultados de MoleculeNet: con el split oficial y la configuracion de fine-tuning documentada, permite replicar el ROC-AUC de 84,56 % para comparaciones metodologicas.
- Estudio de transferencia a escala: al ser un checkpoint del estudio de Sagawa y Kojima, sirve como referencia para evaluar como escala el rendimiento de ChemLM en tareas de propiedad molecular.
- Deteccion de falsos positivos en conjuntos de datos publicos: el modelo puede usarse para auditar etiquetas de actividad en datasets de VIH y priorizar revision manual.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| MoleculeNet hiv | ROC-AUC (%) | 84,5583 | Semilla 0, split oficial de MolScaleTransfer |
| MoleculeNet hiv | ROC-AUC (%) | no disponible | Media sobre tres semillas reportada en el paper, no en la ficha |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en fp32 (205,5 M de parametros), unos 0,4 GB en fp16/bf16 y menos de 0,3 GB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: inferencia directa con PyTorch y el codigo de MolScaleTransfer; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el uso de `AutoModel` estandar no es posible por la arquitectura personalizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 205 M de parametros y secuencias de hasta 406 tokens, la inferencia por lotes en GPU consumer es del orden de milisegundos por molecula.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-hiv | 205,5 M | 406 tokens | Clasificacion hiv (ROC-AUC 84,56 %) | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65 M | no disponible | Modelo base ChemLM (preentrenado) | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Modelo quimico base (tokenizador reutilizado) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion numerica de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre MoleculeNet hiv, el modelo hereda los sesgos y la distribucion quimica de ese conjunto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir falsos positivos o negativos en la prediccion de actividad; el ROC-AUC de 84,56 % implica una tasa de error no despreciable.
- Limitaciones de contexto: secuencias SMILES superiores a 406 tokens se truncan; moleculas muy grandes pueden perder informacion relevante.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; no obstante, el tokenizador de MoLFormer-XL se distribuye bajo su propia licencia, que debe verificarse antes de un despliegue comercial.
- Caveat de produccion: el modelo requiere el codigo de modelado de MolScaleTransfer y no funciona con `AutoModel`; ademas, los SMILES deben canonicalizarse exactamente como en entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`), o los resultados pueden degradarse.
- El resultado reportado corresponde a una unica ejecucion con semilla 0; la variabilidad entre semillas no se documenta en la ficha.
- No se documentan tipos de cuantizacion soportados ni idiomas; el modelo esta restringido al dominio de cadenas SMILES.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-hiv
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Paper: https://arxiv.org/abs/2602.11618
- Tokenizador MoLFormer-XL: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
