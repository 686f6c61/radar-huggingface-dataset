# kojima-r/molscaletransfer-chemlm-203.65m-clintox

## Resumen

`molscaletransfer-chemlm-203.65m-clintox` es un modelo de lenguaje quimico basado en arquitectura BERT, con 205,5 millones de parametros, desarrollado por el autor de Hugging Face `kojima-r` a partir del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m`. Se trata de un ajuste fino (transfer learning) sobre la tarea `clintox` de MoleculeNet, un problema de clasificacion multitarea que predice dos propiedades de toxicidad de moleculas representadas como cadenas SMILES: aprobacion por la FDA (`FDA_APPROVED`) y toxicidad clinica (`CT_TOX`).

El modelo forma parte del estudio de escala de Sagawa y Kojima, *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026), que investiga hasta que punto los modelos de lenguaje quimico de gran escala transfieren bien a tareas quimicas aguas abajo. La relevancia practica radica en que permite filtrar compuestos candidatos por toxicidad antes de fases experimentales costosas, y en que el checkpoint reporta un ROC-AUC del 94,3267 % en el split oficial de MoleculeNet.

El encoder es una arquitectura personalizada, por lo que no funciona con `AutoModel` estandar: requiere el codigo de modelado del repositorio MolScaleTransfer y un tokenizador externo de tipo SMILES (`ibm-research/MoLFormer-XL-both-10pct`). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT personalizado (encoder transformer para SMILES), `PretrainedBertConfig` / `BertForSequenceClassificationMolecule` |
| Parametros totales | 205.546.498 (aprox. 203,65 M segun el nombre del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 244 tokens (longitud maxima de secuencia en la tarea) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | No aplica: entrada en SMILES, no texto natural |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tarea | Clasificacion multitarea (`clintox`): `FDA_APPROVED`, `CT_TOX` |
| Metrica | ROC-AUC (%) |
| Salida | 2 logits (aplicar sigmoid); orden en `target_columns` de `task_meta.json` |
| Tamano del repo | 0,8 GB |
| Modelo base | `sagawa/molscaletransfer-chemlm-203.65m` |
| Tokenizador | `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT adaptado a lenguaje quimico: recibe secuencias de tokens SMILES y produce una representacion por secuencia que se pasa por una cabeza de clasificacion multitarea con dos logits. La arquitectura no es la de `BertModel` estandar de Hugging Face, sino una implementacion propia del proyecto MolScaleTransfer (`molscaletransfer.pretraining.modeling`), lo que obliga a cargar el codigo del repositorio para instanciar el modelo.

El preentrenamiento se realizo con el esquema de modelado quimico enmascarado (chemical language modeling) del checkpoint base de 203,65 M de parametros. El ajuste fino sobre `clintox` uso AdamW con tasa de aprendizaje 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. Estos hiperparametros siguen el apendice B.4 del articulo y los scripts oficiales `scripts/transfer/finetune_*.sh`. No se documenta en la informacion disponible el numero de tokens de preentrenamiento ni la composicion del dataset, ni si hubo RLHF o DPO (no aplica en un encoder de clasificacion).

## Capacidades

- Prediccion de toxicidad molecular multitarea: dos salidas simultaneas (`FDA_APPROVED`, `CT_TOX`) a partir de una cadena SMILES.
- Procesamiento de moleculas como lenguaje: tokenizacion SMILES con el tokenizador de MoLFormer-XL.
- Clasificacion por secuencia con ventana de hasta 244 tokens, adecuada para farmacos de tamano pequeno y medio.
- Inferencia por lotes (`padding`, `truncation`) con `attention_mask`.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues: es un encoder discriminativo de dominio quimico.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Filtrado temprano de candidatos en descubrimiento de farmacos: antes de sintetizar o ensayar compuestos, se pasa cada SMILES por el modelo y se descartan los que superan un umbral de probabilidad en `CT_TOX`, reduciendo el coste experimental.
- Priorizacion de bibliotecas quimicas virtuales: sobre conjuntos de decenas de miles de moleculas generadas por modelos generativos, el encoder puntua toxicidad en lotes y ordena los candidatos para las siguientes fases.
- Control de calidad en pipelines de datos quimicos: deteccion de compuestos con perfil toxico en bases de datos internas antes de alimentar modelos aguas abajo.
- Analisis de analogos y series quimicas: evaluar como varia la prediccion de toxicidad al modificar grupos funcionales de un farmaco conocido, usando el modelo como oraculo rapido.
- Investigacion en transfer learning quimico: reproducir el experimento del articulo y comparar el efecto de la escala del checkpoint base (203,65 M) frente a modelos mayores o menores en la misma tarea.
- Screening regulatorio preliminar: estimar la probabilidad de aprobacion FDA (`FDA_APPROVED`) como senal indicativa en estudios de viabilidad, siempre con validacion experimental posterior.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| clintox (`FDA_APPROVED`, `CT_TOX`) | ROC-AUC (%) | 94,3267 | Una sola ejecucion con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el articulo reporta la media de tres semillas |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a un encoder quimico.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,8-1 GB para los pesos (205,5 M de parametros) mas el overhead de activaciones; en bf16/fp16 aproximadamente 0,4-0,5 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4070, RTX 4090, e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para evaluacion a gran escala: A100, H100 o L4 para procesar bibliotecas de cientos de miles de moleculas con throughput alto.
- Opciones de despliegue: no es compatible con `AutoModel` estandar; requiere el codigo de `MolScaleTransfer` y `transformers` con el tokenizador de MoLFormer-XL. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos generativos, no a este encoder personalizado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kojima-r/molscaletransfer-chemlm-203.65m-clintox` | 205,5 M | 244 tokens | clintox (ROC-AUC 94,3267 %) | Apache-2.0 | Hugging Face (repo propio) |
| `sagawa/molscaletransfer-chemlm-203.65m` | 203,65 M | No disponible | Preentrenamiento quimico (checkpoint base) | Apache-2.0 | Hugging Face |
| `ibm-research/MoLFormer-XL-both-10pct` | No disponible en la informacion | No disponible | Modelo quimico de referencia (tokenizador usado aqui) | No disponible en la informacion | Hugging Face |

No se dispone en la informacion proporcionada de resultados comparativos de estos modelos en la tarea `clintox`, por lo que no se puede establecer una comparativa numerica de rendimiento.

## Limitaciones y advertencias

- El resultado de 94,3267 % de ROC-AUC corresponde a una unica ejecucion con semilla 0; la varianza entre semillas no se documenta en esta ficha (el articulo reporta media de tres semillas).
- El modelo solo acepta SMILES canonicalizados exactamente como en entrenamiento: `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`. Un preprocesado distinto degrada la prediccion.
- Ventana maxima de 244 tokens: moleculas grandes o sales complejas pueden truncarse y perder informacion.
- Es un clasificador de toxicidad, no un generador: no debe usarse para tareas de generacion, razonamiento ni dialogo.
- Riesgo de falsos negativos y positivos en toxicidad; las predicciones no sustituyen ensayos experimentales ni evaluaciones regulatorias.
- No se documentan sesgos especificos del dataset `clintox`, pero la cobertura de espacio quimico de MoleculeNet es limitada y puede no generalizar a clases estructurales ausentes.
- Requiere codigo personalizado del repositorio MolScaleTransfer; no es portable a frameworks de inferencia genericos sin adaptacion.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion de avisos, sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-clintox
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Tokenizador: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
- Repositorio de codigo: https://github.com/sagawatatsuya/MolScaleTransfer
- Articulo: https://arxiv.org/abs/2602.11618
