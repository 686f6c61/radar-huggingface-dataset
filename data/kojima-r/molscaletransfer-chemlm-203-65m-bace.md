# kojima-r/molscaletransfer-chemlm-203.65m-bace

## Resumen

`molscaletransfer-chemlm-203.65m-bace` es un modelo de lenguaje quimico basado en BERT, con 205,5 millones de parametros, afinado para clasificacion binaria de moleculas en la tarea BACE de MoleculeNet (prediccion de inhibicion de la enzima beta-secretasa a partir de cadenas SMILES). Lo publica el usuario `kojima-r` como derivado del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m`, perteneciente al estudio de escala de modelos quimicos de Sagawa y Kojima (arXiv:2602.11618).

El modelo recibe SMILES canonicalizados, con una longitud maxima de secuencia de 176 tokens, y devuelve dos logits de clasificacion; aplicando sigmoide al segundo se obtiene la probabilidad de la clase positiva. Su relevancia practica es acotada pero clara: es un ejemplo reproducible de transferencia desde un cheMLM preentrenado a una tarea concreta de prediccion de propiedades moleculares, con una puntuacion de test reportada de 88,3896 % ROC-AUC en una unica ejecucion con semilla 0.

No es un modelo generativo ni conversacional: es un encoder de clasificacion especializado en quimica, con arquitectura custom que requiere el codigo de modelado del repositorio MolScaleTransfer en lugar de `AutoModel` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con arquitectura custom de MolScaleTransfer (`PretrainedBertConfig`, `BertForSequenceClassificationMolecule`) |
| Parametros totales | 205.546.498 (metadatos del Hub; el checkpoint base se denomina 203.65M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 176 tokens (longitud maxima de secuencia en la tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dominio de entrada son cadenas SMILES, no texto natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tarea | Clasificacion binaria, objetivo `Class`, metrica ROC-AUC (%) |
| Tamano del repositorio | 0,8 GB |
| Tokenizador | `ibm-research/MoLFormer-XL-both-10pct` (con `trust_remote_code=True`) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte del checkpoint preentrenado `sagawa/molscaletransfer-chemlm-203.65m`, un chemical language model de la familia BERT entrenado sobre representaciones SMILES dentro del estudio de escala de Sagawa y Kojima. Sobre esa base se realiza un ajuste fino supervisado para la tarea `bace` de MoleculeNet, que consiste en clasificar moleculas segun su actividad frente a la beta-secretasa. La entrada son SMILES canonicalizados con `Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`, truncados o rellenados a 176 tokens.

El procedimiento de entrenamiento sigue el Apendice B.4 del articulo y los scripts oficiales `scripts/transfer/finetune_*.sh`: optimizador AdamW con tasa de aprendizaje 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, recorte de gradiente de 1,0, hasta 500 epocas con parada temprana (paciencia 10) sobre la metrica de validacion y autocast en bf16. La puntuacion de test de 88,3896 % ROC-AUC corresponde a una unica ejecucion con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el articulo reporta la media de tres semillas. No se detallan en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni el uso de RLHF o DPO (no aplicables a un encoder de clasificacion).

## Capacidades

- Clasificacion binaria de moleculas a partir de SMILES para la tarea BACE (inhibicion de beta-secretasa).
- Prediccion de propiedades moleculares mediante transferencia desde un cheMLM preentrenado.
- Procesamiento de secuencias SMILES de hasta 176 tokens.
- Salida de dos logits; la probabilidad de clase positiva se obtiene con sigmoide sobre el segundo logit.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de tool calling, function calling ni capacidades de agente o razonamiento multi-paso.
- No es multilingue en el sentido habitual: su unico dominio de entrada son cadenas SMILES.

## Casos de uso

- Cribado virtual de compuestos: el modelo puntua moleculas candidatas como inhibidoras de beta-secretasa, permitiendo priorizar bibliotecas quimicas antes de ensayos experimentales. Es adecuado porque la tarea BACE es exactamente un problema de clasificacion de actividad y el modelo esta afinado sobre el split oficial de MoleculeNet.
- Filtrado previo en pipelines de descubrimiento de farmacos: integrado como etapa de scoring en un flujo que canonicaliza SMILES y descarta compuestos con baja probabilidad de actividad, reduciendo el coste de simulaciones o ensayos posteriores.
- Reproduccion de resultados de investigacion: sirve para verificar el rendimiento de transferencia reportado en arXiv:2602.11618 sobre la tarea BACE con semilla 0, dado que el repositorio MolScaleTransfer publica los scripts y splits.
- Punto de partida para ajuste fino en tareas relacionadas: al ser un checkpoint intermedio de clasificacion sobre MoleculeNet, puede reutilizarse como inicializacion para otras tareas de prediccion de propiedades con datasets propios.
- Evaluacion comparativa de cheMLMs: permite medir el efecto de la escala del modelo base (203,65M) frente a variantes mayores o menores del mismo estudio sobre la misma tarea y metrica.
- Docencia y prototipado en quimioinformatica: ejemplo completo de uso de un encoder BERT quimico con tokenizador de MoLFormer, canonicalizacion de SMILES y carga de pesos safetensors mediante codigo custom.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado | Notas |
|---|---|---|---|---|---|
| bace (MoleculeNet) | Clasificacion | `Class` | ROC-AUC (%) | 88,3896 | Ejecucion unica, semilla 0, split oficial de MolScaleTransfer |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos similares. El articulo reporta la media de tres semillas, pero ese valor no se incluye en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 205,5M de parametros en precision completa (fp32) el peso ronda 0,8 GB, y en bf16 aproximadamente 0,4 GB, mas el overhead de activaciones para lotes pequenos.
- GPU recomendadas: no se especifican; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y en aceleradores de datacenter como A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, dado el tamano del checkpoint (0,8 GB de repositorio) y la longitud de contexto de 176 tokens.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el uso previsto es via `transformers` con el codigo de modelado de MolScaleTransfer (`BertForSequenceClassificationMolecule`), cargando pesos con `from_pretrained` y tokenizador de `ibm-research/MoLFormer-XL-both-10pct`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kojima-r/molscaletransfer-chemlm-203.65m-bace` | 205,5M | 176 tokens | Clasificacion BACE (MoleculeNet) | Apache-2.0 | Hugging Face (0 descargas) |
| `sagawa/molscaletransfer-chemlm-203.65m` | 203,65M | no disponible | CheMLM preentrenado (base) | Apache-2.0 | Hugging Face |
| Modelos MoLFormer (familia `ibm-research/MoLFormer-*`) | no disponible | no disponible | Representaciones moleculares / prediccion de propiedades | no disponible | Hugging Face (tokenizador usado por este modelo) |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea (BACE) y un unico objetivo (`Class`); no debe usarse fuera de ese dominio sin reentrenamiento.
- La puntuacion de 88,3896 % ROC-AUC proviene de una sola ejecucion con semilla 0; no hay intervalo de confianza ni media de semillas en la model card, por lo que la varianza entre ejecuciones es desconocida.
- Requiere canonicalizacion exacta de SMILES (`isomericSmiles=False`) para reproducir el rendimiento; entradas no canonicalizadas o con estereoquimica explicita pueden degradar las predicciones.
- Requiere codigo custom del repositorio MolScaleTransfer; no funciona con `AutoModel` estandar, lo que anade dependencia externa y riesgo de mantenimiento.
- El tokenizador se carga con `trust_remote_code=True` desde un repositorio de terceros, lo que implica ejecutar codigo remoto.
- Longitud maxima de 176 tokens: moleculas grandes o SMILES largos se truncan, con perdida de informacion estructural.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion, relevante en decisiones de cribado.
- Sesgos conocidos: no se documentan; cabe esperar sesgos derivados de la distribucion de MoleculeNet BACE y del preentrenamiento del cheMLM base.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el tokenizador de terceros deben verificarse por separado.
- Modelo con 0 descargas y 0 likes en el Hub: sin validacion comunitaria ni soporte documentado.
- No disponible informacion sobre cuantizaciones, latencia, throughput ni requisitos de hardware oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-bace
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Articulo: https://arxiv.org/abs/2602.11618
- Repositorio de codigo: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
