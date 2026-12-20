# kojima-r/molscaletransfer-chemlm-203.65m-u0

## Resumen

`molscaletransfer-chemlm-203.65m-u0` es un modelo de lenguaje químico basado en arquitectura BERT (encoder) con 205,5 millones de parámetros, publicado por el usuario `kojima-r` en Hugging Face. Se trata de un ajuste fino (fine-tuning) del checkpoint de 203,65M de parámetros del estudio de escala de modelos `sagawa/molscaletransfer-chemlm-203.65m`, desarrollado por Tatsuya Sagawa y Ryosuke Kojima en el marco del proyecto MolScaleTransfer (arXiv:2602.11618).

El modelo está especializado en predicción de propiedades moleculares sobre la tarea `u0` del benchmark MoleculeNet, formulada como regresión con métrica MAE (error absoluto medio). Procesa cadenas SMILES canónicas con una longitud máxima de secuencia de 24 tokens y devuelve un valor escalar estandarizado que debe reescalarse con el factor incluido en `task_meta.json`.

Su relevancia radica en que forma parte de un estudio sistemático sobre cómo transfieren los modelos de lenguaje químico preentrenados a gran escala hacia tareas downstream concretas, y en que demuestra que un encoder BERT de ~200M parámetros sigue siendo competitivo en predicción de propiedades moleculares cuando se ajusta con protocolos reproducibles. El modelo se distribuye con licencia Apache-2.0 y requiere código de modelado personalizado del repositorio MolScaleTransfer, no siendo compatible con `AutoModel` estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de regresión; arquitectura personalizada `BertForSequenceClassificationMolecule` |
| Parametros totales | 205.545.473 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 24 tokens (longitud máxima de secuencia SMILES) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (entrada basada en SMILES, no en lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, con código de modelado externo) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT de 203,65M de parámetros con una cabeza de clasificación/regresión para secuencias moleculares (`BertForSequenceClassificationMolecule`). El tokenizador utilizado es el de `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`), lo que indica que el vocabulario y la tokenización de SMILES provienen de la familia MoLFormer. La entrada se trunca y rellena a una longitud máxima de 24 tokens, coherente con el tamaño de las moléculas de la tarea `u0`.

El ajuste fino se realizó sobre el checkpoint base `sagawa/molscaletransfer-chemlm-203.65m` siguiendo el Apéndice B.4 del paper y los scripts oficiales `scripts/transfer/finetune_*.sh` del repositorio MolScaleTransfer. La configuración de entrenamiento es: optimizador AdamW con learning rate 3e-5, betas (0.9, 0.98), decaimiento polinómico, sin warmup, sin weight decay, gradient clipping de 1.0, hasta 500 épocas con early stopping (paciencia 10) sobre la métrica de validación y autocast en bf16. Se trata de una única ejecución con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el paper reporta la media de tres semillas.

Los SMILES deben canonicalizarse exactamente como en el entrenamiento mediante `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`. La salida es un único valor de regresión en escala estandarizada; para recuperar la unidad original hay que multiplicar por `scaling_factor` de `task_meta.json` (el desplazamiento de la media no se distribuye con el benchmark).

## Capacidades

- Predicción de propiedades moleculares por regresión sobre una única propiedad objetivo (`u0`), con métrica MAE.
- Procesamiento de cadenas SMILES canónicas de hasta 24 tokens.
- Ajuste fino de transferencia (transfer learning) desde un modelo de lenguaje químico preentrenado a escala de 203,65M de parámetros.
- Inferencia por lotes con `padding="max_length"` y `truncation=True` mediante el tokenizador de MoLFormer-XL.
- Salida escalar estandarizada con factor de reescalado documentado en `task_meta.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües en lenguaje natural.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- **Cribado virtual de compuestos en descubrimiento de fármacos**: el modelo predice la propiedad `u0` directamente desde SMILES canónicos, lo que permite filtrar bibliotecas de millones de moléculas antes de pasar a simulaciones de docking o ensayos experimentales, reduciendo el coste computacional del pipeline.
- **Priorización de candidatos en química medicinal**: integrado en un pipeline de generación de moléculas (por ejemplo, con modelos generativos de SMILES), el modelo puntúa cada candidato con un valor de regresión reescalado a unidades originales, permitiendo ordenar y seleccionar los más prometedores.
- **Validación de modelos predictivos en investigación**: al ser un checkpoint reproducible con semilla 0 y configuración documentada, sirve como referencia para comparar arquitecturas o protocolos de ajuste fino en tareas MoleculeNet.
- **Aprendizaje por transferencia en entornos con pocos datos**: el preentrenamiento a escala de 203,65M parámetros permite ajustar el modelo a tareas químicas con conjuntos de entrenamiento pequeños, aprovechando representaciones ya aprendidas de SMILES.
- **Automatización de pipelines de quimioinformática**: el modelo puede invocarse desde scripts Python con `snapshot_download` y el código de MolScaleTransfer para puntuar lotes de moléculas en procesos batch programados.
- **Investigación sobre escalado de modelos químicos**: forma parte del estudio MolScaleTransfer, por lo que es útil para reproducir experimentos de escalado y analizar cómo varía el rendimiento con el tamaño del modelo base.
- **Detección de moléculas fuera de distribución**: al conocer la longitud máxima de 24 tokens y el protocolo de canonicalización, se puede usar el modelo para señalar moléculas cuyo SMILES excede el contexto o cuya canonicalización difiere, marcándolas para revisión manual.

## Benchmarks y rendimiento

| Tarea | Categoría | Objetivo | Métrica | Resultado (semilla 0) | Notas |
|---|---|---|---|---|---|
| `u0` (MoleculeNet) | Regresión | `u0` | MAE (menor es mejor) | 0,2713 | Ejecución única con semilla 0 sobre split oficial de MolScaleTransfer; el paper reporta la media de tres semillas |

No se han publicado en la información disponible resultados comparativos con otros modelos para esta tarea concreta, ni tablas de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo de dominio químico.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 205,5M de parámetros en precisión completa (fp32) se requieren aproximadamente 0,82 GB solo para pesos; en bf16/fp16 unos 0,41 GB. Con overhead de activaciones y tokenizador, el uso real se sitúa en torno a 1-2 GB de VRAM para lotes pequeños.
- **GPU recomendadas**: cualquier GPU con al menos 2-4 GB de VRAM es suficiente. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares; no requiere GPU de gama alta.
- **Cabe en GPU de consumo**: sí, en cualquier GPU consumer moderna (incluso GPUs integradas con suficiente memoria compartida para lotes pequeños). También es viable en CPU para inferencia puntual.
- **Opciones de despliegue**: al requerir código de modelado personalizado (`BertForSequenceClassificationMolecule` de MolScaleTransfer), no es compatible con `AutoModel` estándar ni con servidores que solo carguen arquitecturas de transformers. El despliegue se realiza mediante scripts Python propios que importen el repositorio MolScaleTransfer; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput estimados**: no disponible en la información proporcionada. Dado el tamaño (205M parámetros) y la longitud máxima de 24 tokens, se espera una latencia muy baja por lote en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kojima-r/molscaletransfer-chemlm-203.65m-u0` | 205,5M | 24 tokens | Regresión `u0` (MoleculeNet) | Apache-2.0 | Hugging Face (repo de 0,8 GB) |
| `sagawa/molscaletransfer-chemlm-203.65m` | 203,65M | no disponible | Modelo base preentrenado (checkpoint de escala) | Apache-2.0 | Hugging Face |
| `ibm-research/MoLFormer-XL-both-10pct` | no disponible | no disponible | Modelo de lenguaje químico (tokenizador reutilizado) | no disponible | Hugging Face |

El modelo comparado más directo es su base `sagawa/molscaletransfer-chemlm-203.65m`, del que hereda arquitectura y licencia, pero que no está ajustado a la tarea `u0`. MoLFormer-XL se menciona únicamente porque su tokenizador es el utilizado por este modelo; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponible. Al ser un modelo de dominio químico entrenado sobre MoleculeNet, puede heredar sesgos de composición del dataset (por ejemplo, sobrerrepresentación de ciertas familias de compuestos).
- **Riesgo de alucinación**: el modelo produce un valor numérico de regresión, no texto; el riesgo se manifiesta como predicciones fuera de rango para moléculas fuera de distribución o SMILES no canónicos.
- **Limitación de contexto**: la longitud máxima es de 24 tokens, por lo que moléculas grandes o SMILES largos se truncan y producen predicciones poco fiables.
- **Requisito de canonicalización estricta**: si los SMILES no se canonicalizan exactamente como en entrenamiento (`canonical=True, isomericSmiles=False`), las predicciones pueden degradarse sin aviso.
- **Escala de salida**: la salida está estandarizada; es obligatorio multiplicar por `scaling_factor` de `task_meta.json` para obtener unidades originales. El desplazamiento de la media no se distribuye, lo que impide recuperar la escala original completa sin información adicional.
- **Compatibilidad de despliegue**: no funciona con `AutoModel` ni con servidores estándar; requiere importar el código de MolScaleTransfer, lo que complica su integración en producción.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y el cumplimiento de la licencia del modelo base.
- **Reproducibilidad**: el resultado publicado (MAE 0,2713) corresponde a una única semilla (0); el paper reporta la media de tres semillas, por lo que puede haber variación entre ejecuciones.
- **Caveat de producción**: no se documentan pruebas de robustez, calibración ni rendimiento en dominios distintos de MoleculeNet `u0`; no se recomienda su uso fuera de la tarea para la que fue ajustado sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-u0
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Paper: https://arxiv.org/abs/2602.11618
- Tokenizador MoLFormer-XL: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
