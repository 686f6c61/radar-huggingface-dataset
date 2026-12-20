# kojima-r/molscaletransfer-chemlm-203.65m-mu

## Resumen

`kojima-r/molscaletransfer-chemlm-203.65m-mu` es un modelo de lenguaje quimico basado en BERT, de 203,65 millones de parametros, ajustado para predecir la propiedad `mu` (momento dipolar) de moleculas representadas como cadenas SMILES. Lo publica el usuario `kojima-r` como adaptacion del checkpoint base `sagawa/molscaletransfer-chemlm-203.65m`, desarrollado por Tatsuya Sagawa y Ryosuke Kojima en el estudio sobre escalado de modelos quimicos *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026).

El modelo resuelve una tarea concreta de regresion de propiedades moleculares sobre el conjunto de datos MoleculeNet (tarea `mu`), con una longitud maxima de secuencia de 24 tokens y una metrica objetivo de MAE (menor es mejor). Su relevancia radica en que forma parte de un estudio sistematico sobre transfer learning en modelos quimicos a distintas escalas, y permite reproducir el ajuste fino con el codigo oficial de MolScaleTransfer. No es un modelo generativo de proposito general: es un encoder especializado en representaciones de moleculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con arquitectura personalizada `PretrainedBertConfig` / `BertForSequenceClassificationMolecule` |
| Parametros totales | 205.545.473 (metadatos del Hub; el nombre del checkpoint indica 203,65 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 24 tokens (longitud maxima de secuencia de la tarea `mu`) |
| Tipos de cuantizacion | No disponible (entrenamiento en bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible (el dominio de entrada son cadenas SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de escala 203,65 M de parametros preentrenado como modelo de lenguaje quimico (ChemLM) sobre cadenas SMILES, y posteriormente ajustado (fine-tuning) para regresion de la propiedad `mu` en MoleculeNet. La arquitectura no es la de un `AutoModel` estandar: requiere las clases `PretrainedBertConfig` y `BertForSequenceClassificationMolecule` del repositorio MolScaleTransfer, y el tokenizador se toma de `ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`.

El ajuste fino sigue la configuracion del Apendice B.4 del paper y de los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW, learning rate 3e-5, betas (0.9, 0.98), decaimiento polinomial, sin warmup, sin weight decay, gradient clipping de 1.0, hasta 500 epocas con early stopping (paciencia 10) sobre la metrica de validacion y autocast en bf16. El resultado publicado es de una unica ejecucion con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el paper reporta la media sobre tres semillas. Los SMILES deben canonicalizarse con `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)` para coincidir con el preprocesamiento de entrenamiento.

## Capacidades

- Regresion de propiedades moleculares: devuelve un unico valor escalar por molecula (logit de regresion) en la escala estandarizada del objetivo.
- Procesamiento de representaciones SMILES: codifica moleculas como secuencias de hasta 24 tokens.
- Transfer learning quimico: parte de un ChemLM preentrenado a gran escala y se especializa en una tarea downstream concreta.
- Prediccion de la propiedad `mu` (momento dipolar) sobre MoleculeNet.
- No soporta generacion de texto, razonamiento conversacional, codigo, matematicas, vision, audio, tool calling ni uso como agente. No dispone de modo de razonamiento ni de capacidades multilingues en lenguaje natural.

## Casos de uso

- Cribado virtual de compuestos: el modelo puntua moleculas candidatas en formato SMILES y devuelve una estimacion de `mu` en la escala original (multiplicando por `scaling_factor` de `task_meta.json`), lo que permite priorizar bibliotecas quimicas antes de sintesis o simulacion.
- Filtrado en pipelines de descubrimiento de farmacos: al ser un encoder de 203 M de parametros, puede ejecutarse en lote sobre miles de SMILES en una GPU consumer para descartar moleculas con valores de `mu` fuera de rango.
- Investigacion en transfer learning: sirve como punto de comparacion reproducible para estudiar como escala el rendimiento de ChemLM de distintos tamanos en tareas de MoleculeNet, usando el codigo oficial de MolScaleTransfer.
- Validacion de preprocesamiento quimico: al exigir canonicalizacion identica a la del entrenamiento, el modelo puede emplearse para comprobar la consistencia de pipelines de SMILES en un laboratorio o empresa quimica.
- Benchmark interno de modelos quimicos: integrado en un arnes de evaluacion junto con otros checkpoints de la misma familia (por ejemplo, el base sin ajustar) para medir la ganancia del fine-tuning en la tarea `mu`.
- Docencia y prototipado en quimioinformatica: ejemplo autocontenido de ajuste fino de un transformer quimico con metricas MAE y splits oficiales de MoleculeNet.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado | Notas |
|---|---|---|---|---|---|
| `mu` (MoleculeNet) | Regresion | `mu` | MAE (menor es mejor) | 0.3913 | Una ejecucion con semilla 0; el paper reporta la media de tres semillas |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni el resto de tareas de MoleculeNet para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en bf16/fp16 para los pesos (tamano del repo: 0,8 GB), mas overhead de activaciones y tokenizador; en la practica cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100, etc. No requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para inferencia en lote pequeno.
- Opciones de despliegue: `transformers` con el codigo de modelado de MolScaleTransfer (no es compatible con `AutoModel` estandar); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder de regresion de dominio quimico no son el formato natural de despliegue.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kojima-r/molscaletransfer-chemlm-203.65m-mu` | 205,5 M | 24 tokens | Regresion `mu` (MoleculeNet) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `sagawa/molscaletransfer-chemlm-203.65m` | 203,65 M | No disponible | ChemLM preentrenado (base) | Apache-2.0 | Hugging Face |
| `ibm-research/MoLFormer-XL-both-10pct` | No disponible | No disponible | ChemLM / embeddings moleculares | No disponible | Hugging Face (usado aqui solo como tokenizador) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de MAE.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre MoleculeNet, hereda los sesgos de composicion y cobertura de ese conjunto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir predicciones poco fiables para moleculas fuera de la distribucion de entrenamiento o con SMILES no canonicalizados.
- Limitaciones de contexto o idioma: ventana maxima de 24 tokens, suficiente solo para moleculas pequenas; moleculas mayores se truncan. No procesa lenguaje natural.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del tokenizador de MoLFormer y del codigo de MolScaleTransfer.
- Caveats para produccion: requiere el codigo de modelado del repositorio MolScaleTransfer (no funciona con `AutoModel`); la salida esta en escala estandarizada y el offset de la media no se distribuye con el benchmark, por lo que la conversion a unidades originales es solo parcial (multiplicar por `scaling_factor`); el resultado publicado proviene de una unica semilla; el modelo tiene 0 descargas y 0 likes, sin validacion comunitaria; el checkpoint es de diciembre de 2026 y el paper asociado es reciente, por lo que la reproducibilidad externa es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-mu
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Paper: https://arxiv.org/abs/2602.11618
- Repositorio de codigo: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
