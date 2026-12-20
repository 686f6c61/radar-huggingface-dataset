# kojima-r/molscaletransfer-chemlm-203.65m-esol

## Resumen

molscaletransfer-chemlm-203.65m-esol es un modelo de lenguaje quimico basado en BERT, con 205,5 millones de parametros, afinado para la prediccion de solubilidad acuosa de moleculas a partir de su representacion SMILES. Lo publica el usuario kojima-r sobre el checkpoint preentrenado sagawa/molscaletransfer-chemlm-203.65m, perteneciente al estudio de escala de modelos quimicos de Sagawa y Kojima (arXiv:2602.11618, 2026).

El modelo resuelve una tarea de regresion concreta: estimar la solubilidad logaritmica medida en mols por litro (tarea esol de MoleculeNet). Sobre el split oficial, con semilla 0, obtiene un RMSE de 0,5853. Es relevante porque demuestra el rendimiento de un modelo quimico de escala media (203,65 M de parametros) mediante transfer learning desde un checkpoint preentrenado con enmascaramiento quimico, sin necesidad de arquitecturas mucho mayores.

La arquitectura es un encoder BERT propio del repositorio MolScaleTransfer, con una longitud maxima de secuencia de 99 tokens, licencia Apache-2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT personalizado (encoder transformer, MolScaleTransfer) |
| Parametros totales | 205.545.473 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 99 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, entrada SMILES) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT con 203,65 M de parametros, definido en la clase `BertForSequenceClassificationMolecule` del repositorio MolScaleTransfer. No usa `AutoModel` estandar: requiere el codigo de modelado y la configuracion `PretrainedBertConfig` del repositorio. La entrada son cadenas SMILES tokenizadas con el tokenizador de ibm-research/MoLFormer-XL-both-10pct (con `trust_remote_code=True`), con padding y truncado a la longitud maxima definida en `task_meta.json` (99).

El afinado parte del checkpoint preentrenado sagawa/molscaletransfer-chemlm-203.65m y se realiza sobre la tarea esol de MoleculeNet con el split oficial distribuido en MolScaleTransfer. Se usa AdamW con tasa de aprendizaje 3e-5, betas (0,9; 0,98), decaimiento polinomial, sin warmup ni weight decay, recorte de gradiente 1,0, hasta 500 epocas con parada temprana (paciencia 10) sobre la metrica de validacion y autocast en bf16, siguiendo el apendice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh`. El resultado publicado (RMSE 0,5853) corresponde a una ejecucion unica con semilla 0; el paper reporta la media de tres semillas.

## Capacidades

- Prediccion de solubilidad acuosa (log mol/L) a partir de SMILES: salida de un unico valor de regresion en escala estandarizada.
- Clasificacion/regresion sobre moleculas representadas como SMILES, gracias a la cabeza de secuencia de clasificacion.
- Transfer learning desde un modelo de lenguaje quimico preentrenado con enmascaramiento.
- No es un modelo generativo de texto: no produce conversacion, codigo ni razonamiento general.
- No dispone de tool calling, agentes, modo thinking, vision ni audio.
- Capacidad multilingue: no aplica; la entrada es SMILES canonico.

## Casos de uso

- Cribado temprano de solubilidad en descubrimiento de farmacos: el modelo estima la solubilidad acuosa de candidatos a partir de su SMILES para priorizar compuestos antes de sintesis o ensayos, con un RMSE de 0,5853 en escala estandarizada.
- Filtrado de librerias quimicas: procesar lotes de moleculas (secuencias de hasta 99 tokens) y descartar las de baja solubilidad prevista en pipelines de seleccion.
- Priorizacion en formulacion: estimar la solubilidad de compuestos activos para decidir vehiculos o formulaciones, dado que la salida se convierte a unidad original multiplicando por `scaling_factor`.
- Integracion en pipelines de quimioinformatica: el modelo se carga con PyTorch y transformers y puede ejecutarse en un script de inferencia por lotes sobre datasets de MoleculeNet.
- Investigacion sobre transfer learning quimico: servir de punto de referencia (baseline) para comparar el efecto de la escala de parametros en tareas downstream, tal como plantea el paper.
- Analisis de sensibilidad a la canonizacion: evaluar el impacto de la representacion SMILES en la prediccion, dado que la entrada debe canonizarse con `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| esol (MoleculeNet) | RMSE | 0,5853 | Ejecucion unica, semilla 0, split oficial |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El paper reporta la media de tres semillas, pero ese valor no se incluye en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,8-1,5 GB en fp32 para 205,5 M de parametros; aproximadamente 0,4-0,8 GB en bf16/fp16. El tamano del repositorio es de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores. Para lotes grandes, A100 o H100 no son necesarias.
- Cabe en consumer GPU: si, practicamente en cualquier GPU moderna con 2 GB o mas.
- Opciones de despliegue: PyTorch con transformers y el codigo de MolScaleTransfer; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molscaletransfer-chemlm-203.65m-esol | 205,5 M | 99 tokens | Regresion esol (RMSE 0,5853) | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65 M | no disponible | Modelo base preentrenado | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Modelo quimico (tokenizador usado) | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Riesgo de alucinacion en el sentido de predicciones poco fiables fuera del dominio de entrenamiento (moleculas muy distintas a las de esol); no es un modelo generativo.
- La entrada debe canonizarse exactamente como en el entrenamiento; una canonizacion distinta degrada las predicciones.
- La salida esta en escala estandarizada; hay que multiplicar por `scaling_factor` de `task_meta.json`, y el desplazamiento de la media no se distribuye con este benchmark.
- Longitud maxima de secuencia de 99 tokens: moleculas mas grandes se truncan.
- El resultado publicado es de una sola ejecucion con semilla 0; puede no coincidir con la media de tres semillas del paper.
- Requiere codigo de modelado personalizado del repositorio MolScaleTransfer; no funciona con `AutoModel` estandar.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del tokenizador de MoLFormer.
- No se documentan sesgos ni idiomas soportados; la tarea es especifica de quimica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-esol
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Paper: https://arxiv.org/abs/2602.11618
- Tokenizador: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
