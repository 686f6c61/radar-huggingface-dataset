# kojima-r/molscaletransfer-chemlm-203.65m-f1-CAM

## Resumen

molscaletransfer-chemlm-203.65m-f1-CAM es un modelo de lenguaje quimico (chemical language model) basado en arquitectura BERT, desarrollado por kojima-r como fine-tuning del checkpoint de 203,65 millones de parametros de sagawa/molscaletransfer-chemlm-203.65m. Forma parte del estudio de escala de modelos quimicos publicado por Tatsuya Sagawa y Ryosuke Kojima en el paper "How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?" (arXiv:2602.11618).

El modelo resuelve una tarea concreta de prediccion de propiedades moleculares: la regresion del objetivo f1-CAM dentro del benchmark MoleculeNet. Trabaja sobre cadenas SMILES (representaciones lineales de moleculas) y devuelve un unico valor numerico estandarizado que, tras aplicar el factor de escala y el offset de task_meta.json, corresponde a la propiedad objetivo. Por tanto, no es un modelo generativo conversacional sino un encoder especializado en clasificacion/regresion molecular.

Su relevancia radica en que evalua empiricamente hasta que punto un modelo quimico preentrenado a escala de ~200M de parametros transfiere bien a tareas downstream: el checkpoint reporta un MAE de 0,0086 en el split oficial de MoleculeNet (una unica ejecucion con semilla 0), lo que lo convierte en una referencia util para pipelines de cribado virtual y prediccion de propiedades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de regresion para moleculas |
| Parametros totales | 205.545.473 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 22 tokens (max_seq_length de la tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada SMILES, no lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 203,65M de parametros con una cabeza de clasificacion/regresion (`BertForSequenceClassificationMolecule`) que emite un unico logit. La arquitectura es personalizada: no funciona con `AutoModel` estandar, sino que requiere el codigo de modelado del repositorio MolScaleTransfer (`PretrainedBertConfig` y `BertForSequenceClassificationMolecule`). El tokenizador no viene incluido en el repo: se usa `ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`, aplicado sobre SMILES canonizados con `Chem.MolToSmiles(..., canonical=True, isomericSmiles=False)`.

El fine-tuning se realizo sobre el checkpoint base sagawa/molscaletransfer-chemlm-203.65m, preentrenado en el estudio de escala de Sagawa y Kojima. La configuracion de entrenamiento sigue el Apendice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`: AdamW con learning rate 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1,0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. No se menciona RLHF ni DPO, algo coherente con una tarea de regresion supervisada. La salida es un valor estandarizado que debe desescalarse multiplicando por `scaling_factor` y sumando `offset` de `task_meta.json`.

## Capacidades

- Prediccion de propiedades moleculares por regresion sobre SMILES (tarea f1-CAM de MoleculeNet).
- Codificacion de moleculas como secuencias de hasta 22 tokens con el tokenizador MoLFormer-XL.
- Salida numerica unica estandarizada, desescalable con los metadatos de la tarea.
- Transfer learning desde un modelo quimico preentrenado de escala 203,65M.
- No dispone de generacion de texto, razonamiento conversacional, codigo ni matematicas.
- No soporta tool calling, function calling ni uso como agente.
- No tiene capacidades multilingues en lenguaje natural (la entrada es SMILES).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Cribado virtual de moleculas: el modelo evalua un lote de SMILES canonizados y devuelve el valor f1-CAM predicho, permitiendo priorizar candidatos antes de sintesis o simulacion costosa; es adecuado porque la tarea de regresion esta entrenada especificamente sobre ese objetivo.
- Prediccion de propiedades en pipelines de quimioinformatica: integrado como etapa de un flujo que lee SMILES de una base de datos, canoniza con RDKit y aplica el modelo en lotes de hasta 22 tokens.
- Fine-tuning adicional a otras tareas MoleculeNet: al ser un checkpoint de transferencia, sirve como punto de partida para reentrenar la cabeza en propiedades relacionadas.
- Reproduccion de resultados del paper: permite verificar el MAE de 0,0086 reportado en el split oficial con semilla 0 y comparar con la media de tres semillas del articulo.
- Analisis de escalado de modelos quimicos: util para investigadores que comparan el rendimiento de checkpoints de distinto tamano (el estudio cubre varios tamanos, incluido este de 203,65M).
- Filtrado previo en generacion molecular: combinado con un modelo generativo de SMILES, se usa como evaluador para descartar moleculas generadas que no cumplen el criterio f1-CAM.
- Evaluacion de robustez de encoders quimicos: al requerir SMILES canonizados de forma concreta, sirve para estudiar sensibilidad a la canonizacion y a la truncacion a 22 tokens.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado | Notas |
|---|---|---|---|---|---|
| f1-CAM (MoleculeNet) | Regresion | f1-CAM | MAE (menor es mejor) | 0,0086 | Una ejecucion, semilla 0, split oficial de MolScaleTransfer |

El paper reporta la media sobre tres semillas; el valor de la model card corresponde a una unica ejecucion. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas, ya que el modelo no es conversacional ni de generacion de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,8-1,0 GB para los 205,5M de parametros, mas overhead de activaciones.
- En bf16/fp16: alrededor de 0,4-0,5 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequenos.
- GPU recomendadas: no se requieren GPU de datacenter; A100 o H100 solo tendrian sentido para entrenamiento o fine-tuning a gran escala.
- Opciones de despliegue: no se documentan vLLM, llama.cpp ni Ollama; el modelo requiere el codigo custom de MolScaleTransfer con `transformers` y PyTorch, y el tokenizador MoLFormer-XL con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con secuencias de 22 tokens y 205M de parametros se espera inferencia muy rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molscaletransfer-chemlm-203.65m-f1-CAM | 205,5M | 22 tokens | Regresion f1-CAM (MoleculeNet) | Apache-2.0 | Hugging Face (repo kojima-r) |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M | no disponible | Checkpoint base de preentrenamiento quimico | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible en la informacion | no disponible | Encoder quimico preentrenado (se usa su tokenizador) | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos citados en la informacion disponible; no hay datos de benchmarks de los alternativos para contrastar el MAE de 0,0086.

## Limitaciones y advertencias

- El modelo solo predice la propiedad f1-CAM; no es un modelo generalista ni responde a instrucciones en lenguaje natural.
- La longitud maxima de secuencia es de 22 tokens, por lo que moleculas mas grandes se truncan y pueden producir predicciones poco fiables.
- Los SMILES deben canonizarse exactamente como en entrenamiento (`canonical=True, isomericSmiles=False`); una canonizacion distinta degrada la prediccion.
- La salida esta estandarizada: es obligatorio aplicar `scaling_factor` y `offset` de `task_meta.json` para obtener unidades fisicas.
- El resultado reportado (0,0086) proviene de una unica ejecucion con semilla 0; no hay varianza publicada en la model card, aunque el paper reporta media de tres semillas.
- Requiere codigo de modelado externo (MolScaleTransfer) y un tokenizador de terceros con `trust_remote_code=True`, lo que anade dependencias y riesgo de ejecucion de codigo remoto.
- No se documentan sesgos, riesgos de alucinacion en lenguaje natural ni cobertura multilingue porque el modelo no genera texto.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias (tokenizador MoLFormer-XL y codigo MolScaleTransfer) deben revisarse por separado.
- No hay informacion sobre cuantizacion ni formatos GGUF/ONNX, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-f1-CAM
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador MoLFormer-XL: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
