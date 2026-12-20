# kojima-r/molscaletransfer-chemlm-203.65m-lumo

## Resumen

molscaletransfer-chemlm-203.65m-lumo es un modelo de lenguaje quimico (chemical language model) basado en arquitectura BERT, afinado para la prediccion de la propiedad `lumo` del benchmark MoleculeNet. Lo publica el usuario kojima-r como fine-tune del checkpoint de 203,65 millones de parametros de sagawa/molscaletransfer-chemlm-203.65m, perteneciente al estudio de escala de Sagawa y Kojima titulado *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618).

El modelo resuelve una tarea de regresion supervisada sobre representaciones SMILES de moleculas: recibe una cadena SMILES canonica y devuelve un unico valor escalar estandarizado que, multiplicado por el factor de escalado, aproxima la propiedad objetivo. Su relevancia practica radica en que demuestra el rendimiento de la transferencia desde un modelo quimico preentrenado de escala moderada (203,65M parametros) hacia tareas de prediccion de propiedades con conjuntos de datos pequenos, un escenario habitual en quimioinformatica donde el etiquetado experimental es costoso.

El modelo tiene 205.545.473 parametros segun los metadatos del Hub, un tamano de repositorio de 0,8 GB, licencia Apache-2.0 y se distribuye en formato safetensors para la libreria transformers. No se han publicado datos sobre idiomas soportados, ya que la entrada es SMILES y no lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con codigo de modelado propio de MolScaleTransfer |
| Parametros totales | 205.545.473 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 24 tokens (longitud maxima de secuencia para la tarea `lumo`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada en notacion SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | Regresion sobre la propiedad `lumo` (MoleculeNet) |
| Metrica | MAE (menor es mejor) |
| Resultado en test | 0,0028 (una ejecucion, semilla 0) |
| Tokenizador | ibm-research/MoLFormer-XL-both-10pct (trust_remote_code=True) |
| Modelo base | sagawa/molscaletransfer-chemlm-203.65m |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de tipo BERT adaptado a quimica, implementado como una arquitectura personalizada que requiere el codigo de modelado del repositorio MolScaleTransfer (clases `PretrainedBertConfig` y `BertForSequenceClassificationMolecule`) en lugar de `AutoModel` estandar. El modelo parte del checkpoint preentrenado sagawa/molscaletransfer-chemlm-203.65m, de 203,65M parametros, y se ha afinado para clasificacion/regresion de secuencia sobre moleculas.

El fine-tuning sigue la configuracion del Apendice B.4 del articulo y del script oficial `scripts/transfer/finetune_*.sh`: optimizador AdamW con tasa de aprendizaje 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, recorte de gradiente de 1,0, hasta 500 epocas con parada temprana (paciencia 10) segun la metrica de validacion y autocast en bf16. El resultado reportado (MAE 0,0028) corresponde a una unica ejecucion con semilla 0 sobre el split oficial de MoleculeNet distribuido con MolScaleTransfer; el articulo reporta la media sobre tres semillas. No se detalla en la informacion disponible el numero de tokens de preentrenamiento ni la composicion del corpus quimico utilizado.

## Capacidades

- Prediccion de regresion de la propiedad `lumo` a partir de una cadena SMILES canonica.
- Codificacion de moleculas como secuencias de tokens mediante el tokenizador MoLFormer-XL.
- Salida de un unico valor escalar en escala estandarizada, convertible a unidades originales multiplicando por `scaling_factor` de `task_meta.json`.
- Procesamiento por lotes de SMILES con padding y truncado a la longitud maxima de la tarea (24 tokens).
- No dispone de generacion de texto, razonamiento, codigo ni capacidades conversacionales.
- No soporta tool calling, function calling ni uso como agente.
- No es un modelo multimodal: no procesa vision ni audio.
- No se documentan capacidades multilingues porque la entrada no es lenguaje natural.

## Casos de uso

- Cribado virtual de moleculas candidatas: dado un conjunto de SMILES generados por un modelo generativo o extraidos de una base de datos quimica, el modelo puntua cada molecula en la propiedad `lumo` en una sola pasada por lotes, permitiendo priorizar candidatos antes de sintesis o simulacion costosa.
- Filtrado en pipelines de descubrimiento de farmacos: integrar el modelo como etapa de scoring dentro de un flujo automatizado que descarta moleculas con valores fuera de rango, aprovechando la baja latencia de un encoder de 205M parametros sobre secuencias de 24 tokens.
- Validacion de modelos generativos de moleculas: comparar la distribucion de la propiedad predicha sobre moleculas generadas frente a la de moleculas reales de MoleculeNet para detectar sesgos del generador.
- Analisis de sensibilidad estructural: aplicar el modelo a variantes de una misma molecula (modificaciones de grupos funcionales) para estudiar como cambia la propiedad predicha, usando SMILES canonicos generados con RDKit.
- Etiquetado asistido en entornos con pocos datos experimentales: usar el modelo como estimador inicial en conjuntos pequenos donde el etiquetado de laboratorio es caro, siempre con validacion experimental posterior.
- Reproduccion de experimentos de transferencia: servir como punto de partida para comparar el efecto de la escala del modelo preentrenado (checkpoints de distinto tamano del estudio MolScaleTransfer) sobre la misma tarea `lumo`.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Notas |
|---|---|---|---|
| lumo (MoleculeNet) | MAE | 0,0028 | Una ejecucion, semilla 0, split oficial de MolScaleTransfer |

No se han publicado en la informacion disponible resultados comparativos con otros modelos para esta misma tarea, ni el resultado de la media sobre tres semillas que menciona el articulo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB de pesos mas activaciones; en bf16 o fp16, alrededor de 0,4 GB.
- Cabe holgadamente en cualquier GPU de consumo, incluidas RTX 3060, RTX 4060 y superiores, y tambien en CPU para inferencia por lotes pequenos.
- GPU recomendadas para produccion: A100, H100 o L4 para alto throughput; RTX 4090 para desarrollo y evaluacion.
- Opciones de despliegue: al requerir codigo de modelado propio, no es compatible directamente con vLLM, TGI ni llama.cpp sin adaptacion; el uso previsto es mediante transformers con el repositorio MolScaleTransfer clonado y el tokenizador MoLFormer con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kojima-r/molscaletransfer-chemlm-203.65m-lumo | 205,5M | 24 tokens | Regresion `lumo` | Apache-2.0 | Hugging Face |
| sagawa/molscaletransfer-chemlm-203.65m | 203,65M | no disponible | Preentrenamiento quimico (base) | Apache-2.0 | Hugging Face |
| ibm-research/MoLFormer-XL-both-10pct | no disponible | no disponible | Tokenizador y encoder quimico | no disponible | Hugging Face |

La comparativa se limita al modelo base y al tokenizador referenciados en la model card; no se dispone de datos de rendimiento de alternativas sobre la tarea `lumo` en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado de test (MAE 0,0028) proviene de una unica semilla; el articulo reporta la media de tres semillas, por lo que la cifra puede no ser representativa.
- La salida esta en escala estandarizada y el desplazamiento medio (mean offset) no se distribuye con el benchmark, lo que impide recuperar exactamente la escala original de la propiedad.
- Los SMILES deben canonicalizarse exactamente como en el entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`); cualquier otra canonicalizacion puede degradar las predicciones.
- La longitud maxima de secuencia es de 24 tokens, por lo que moleculas grandes se truncan y pueden producir predicciones poco fiables.
- Requiere codigo de modelado personalizado del repositorio MolScaleTransfer; no funciona con `AutoModel` estandar, lo que complica el despliegue en servidores de inferencia habituales.
- Es un modelo especializado en una unica propiedad; no debe usarse para otras tareas de MoleculeNet sin reentrenamiento.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si existe riesgo de predicciones extrapoladas fuera de la distribucion quimica de entrenamiento.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia; Apache-2.0 permite uso comercial con atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-lumo
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Articulo: https://arxiv.org/abs/2602.11618
- Tokenizador MoLFormer-XL: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
