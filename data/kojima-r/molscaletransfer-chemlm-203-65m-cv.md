# kojima-r/molscaletransfer-chemlm-203.65m-cv

## Resumen

`molscaletransfer-chemlm-203.65m-cv` es un modelo de lenguaje quimico (chemical language model) basado en arquitectura BERT, desarrollado por kojima-r como fine-tuning del checkpoint de 203,65 M de parametros `sagawa/molscaletransfer-chemlm-203.65m`, perteneciente al estudio de escalado de Sagawa y Kojima sobre transferencia de modelos quimicos a gran escala (arXiv:2602.11618). El modelo resuelve una tarea concreta de regresion de propiedades moleculares: predecir el objetivo `cv` del benchmark MoleculeNet a partir de cadenas SMILES.

Su relevancia radica en que sirve como evidencia empirica de hasta que punto un modelo quimico preentrenado a escala media (203 M de parametros) transfiere de forma util a tareas downstream de quimica computacional, con una puntuacion de test MAE de 0,1320 en una unica ejecucion con semilla 0. No es un modelo generativo de proposito general, sino un encoder especializado que produce un unico valor de regresion sobre la escala estandarizada del objetivo.

El modelo se distribuye en formato safetensors y requiere codigo de modelado personalizado del repositorio MolScaleTransfer, ya que no funciona con `AutoModel` estandar. La longitud maxima de secuencia es de 24 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT personalizado (`PretrainedBertConfig` / `BertForSequenceClassificationMolecule`) |
| Parametros totales | 205.545.473 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (entrada en SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,8 GB |
| Tarea | Regresion de propiedad molecular (`cv`) |
| Metrica | MAE (menor es mejor) |
| Puntuacion de test | 0,1320 (semilla 0, split oficial de MoleculeNet) |
| Tokenizador | `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de un encoder BERT quimico de 203,65 M de parametros preentrenado sobre cadenas SMILES en el marco del estudio MolScaleTransfer. Sobre ese checkpoint se realiza un fine-tuning supervisado para regresion de la propiedad `cv` de MoleculeNet, anadiendo una cabeza de clasificacion/regresion (`BertForSequenceClassificationMolecule`) que emite un unico valor escalar.

El procedimiento de entrenamiento sigue el Apendice B.4 del articulo y los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW con tasa de aprendizaje 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, recorte de gradiente de 1,0, hasta 500 epocas con parada temprana (paciencia 10) sobre la metrica de validacion y autocast en bf16. La puntuacion reportada corresponde a una unica ejecucion con semilla 0; el articulo reporta la media sobre tres semillas. No se dispone de informacion sobre el numero de tokens de preentrenamiento ni sobre la composicion detallada del dataset en la informacion proporcionada.

## Capacidades

- Regresion de propiedades moleculares a partir de SMILES: emite un valor escalar en la escala estandarizada del objetivo `cv`.
- Procesamiento de cadenas SMILES canonicas con longitud maxima de 24 tokens.
- Encoder BERT especializado en quimica, adecuado para extraccion de representaciones y fine-tuning posterior en tareas relacionadas.
- No soporta generacion de texto, razonamiento conversacional, codigo, matematicas ni vision.
- No dispone de tool calling ni de soporte para agentes o razonamiento multi-paso.
- No tiene capacidades multilingues en lenguaje natural: la unica "lengua" de entrada es la notacion SMILES.

## Casos de uso

- Cribado virtual de compuestos: el modelo predice la propiedad `cv` para lotes de moleculas representadas en SMILES, permitiendo priorizar candidatos antes de simulaciones o ensayos costosos. Su encaje en 24 tokens lo hace apto para moleculas pequenas y medianas.
- Filtrado en pipelines de quimica computacional: integrar el encoder como etapa de puntuacion dentro de un flujo que genera moleculas (por ejemplo, con modelos generativos) y descarta aquellas cuyo valor predicho no cumple un umbral.
- Analisis de series de compuestos: evaluar de forma rapida y reproducible el efecto de modificaciones estructurales sobre la propiedad `cv` en familias de analogos, siempre que las moleculas respeten la longitud maxima.
- Linea base para investigacion en transfer learning quimico: reproducir el experimento de Sagawa y Kojima con la semilla 0 y comparar frente a la media de tres semillas reportada en el articulo.
- Extraccion de embeddings para modelos aguas abajo: usar el encoder como extractor de caracteristicas congeladas o inicializacion para tareas de clasificacion o regresion adicionales en quimica.
- Evaluacion de robustez de modelos quimicos: medir la sensibilidad de la prediccion a la canonicalizacion de SMILES, dado que el modelo exige una canonicalizacion identica a la de entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`).

## Benchmarks y rendimiento

| Modelo | Tarea | Metrica | Resultado |
|---|---|---|---|
| molscaletransfer-chemlm-203.65m-cv | cv (MoleculeNet) | MAE | 0,1320 (semilla 0) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. La puntuacion corresponde a una unica ejecucion con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el articulo reporta la media sobre tres semillas, pero ese valor no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 0,5 GB para pesos (205,5 M de parametros) mas overhead de activaciones y tokenizador; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna con soporte bf16 (A100, H100, L4, RTX 3090, RTX 4090). El modelo es lo bastante pequeno para ejecutarse en CPU con latencia aceptable en lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 4 GB de VRAM.
- Opciones de despliegue: no es compatible con `AutoModel` estandar; requiere el codigo de modelado del repositorio MolScaleTransfer (`PretrainedBertConfig`, `BertForSequenceClassificationMolecule`). No hay variantes GGUF publicadas, por lo que llama.cpp u Ollama no son aplicables sin conversion manual. El despliegue con vLLM o TGI no esta documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molscaletransfer-chemlm-203.65m-cv | 205,5 M | 24 tokens | Regresion `cv` (MoleculeNet) | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65 M | no disponible | Preentrenamiento quimico (base) | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Encoder quimico (tokenizador reutilizado) | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo produce un valor de regresion para la propiedad `cv`; no es un modelo generativo ni un asistente conversacional.
- La longitud maxima de secuencia es de 24 tokens, lo que excluye moleculas grandes o SMILES extensos.
- La salida esta en la escala estandarizada del objetivo: es obligatorio multiplicar por `scaling_factor` de `task_meta.json` para volver a unidades originales. El offset de la media no se distribuye con el benchmark, por lo que la conversion a escala original es incompleta.
- La canonicalizacion de SMILES debe coincidir exactamente con la de entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`); de lo contrario las predicciones pueden degradarse.
- La puntuacion reportada es de una unica semilla (0), no de la media de tres semillas del articulo, por lo que la varianza entre ejecuciones no esta caracterizada en esta ficha.
- No funciona con `AutoModel` estandar: requiere clonar el repositorio MolScaleTransfer e importar clases personalizadas, lo que anade dependencia de codigo externo.
- El tokenizador se toma de `ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`, lo que implica ejecutar codigo remoto.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- No hay informacion sobre sesgos, tasas de alucinacion (no aplica a un regresor) ni comportamiento fuera de la distribucion de MoleculeNet.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-cv
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Articulo: https://arxiv.org/abs/2602.11618
- Tokenizador (MoLFormer-XL): https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
