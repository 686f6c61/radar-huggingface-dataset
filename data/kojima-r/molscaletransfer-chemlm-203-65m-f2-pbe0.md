# kojima-r/molscaletransfer-chemlm-203.65m-f2-PBE0

## Resumen

`molscaletransfer-chemlm-203.65m-f2-PBE0` es un modelo de lenguaje químico (chemical language model) de tipo BERT, con 205,5 millones de parametros, afinado para la tarea de regresion `f2-PBE0` del conjunto de datos MoleculeNet. Lo publica el usuario `kojima-r` como derivado del checkpoint de 203,65M del estudio de escala de Sagawa y Kojima, *How Well Do Large-Scale Chemical Language Models Transfer to Downstream Tasks?* (arXiv:2602.11618, 2026), cuyo codigo y particiones oficiales se distribuyen en el repositorio MolScaleTransfer.

El modelo recibe moleculas codificadas como cadenas SMILES y devuelve un unico valor escalar de regresion (prediccion estandarizada que se desestandariza con los campos `scaling_factor` y `offset` de `task_meta.json`). Su relevancia practica es acotada pero concreta: sirve como referencia reproducible de transferencia de un encoder quimico preentrenado a una tarea de prediccion de propiedades, y como componente de pipelines de cribado molecular donde el coste de inferencia debe ser minimo.

La arquitectura es un transformer encoder BERT de implementacion propia (no es un `AutoModel` estandar de Hugging Face), con una longitud maxima de secuencia de 22 tokens para esta tarea. La licencia es Apache-2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (implementacion propia de MolScaleTransfer, `BertForSequenceClassificationMolecule`) |
| Parametros totales | 205.545.473 (205,5M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 22 tokens (longitud maxima de secuencia de la tarea `f2-PBE0`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el modelo opera sobre cadenas SMILES, no sobre lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`, repo de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `sagawa/molscaletransfer-chemlm-203.65m`, un encoder BERT de 203,65M de parametros preentrenado como modelo de lenguaje quimico sobre representaciones SMILES. Sobre ese tronco se aplica un ajuste fino supervisado para regresion de una unica propiedad: la tarea `f2-PBE0` de MoleculeNet, con una unica variable objetivo y metrica MAE (menor es mejor). El tokenizador utilizado en el ejemplo de uso es el de `ibm-research/MoLFormer-XL-both-10pct` con `trust_remote_code=True`, lo que indica que la tokenizacion sigue el esquema de MoLFormer.

El entrenamiento usa AdamW con tasa de aprendizaje 3e-5, betas (0,9, 0,98), decaimiento polinomial, sin warmup, sin weight decay, recorte de gradiente 1.0, hasta 500 epocas con parada temprana (paciencia 10) sobre la metrica de validacion y autocast en bf16. Estos hiperparametros replican el apendice B.4 del articulo y los scripts `scripts/transfer/finetune_*.sh` del repositorio oficial. El resultado publicado en la model card corresponde a una unica ejecucion con semilla 0 sobre la particion oficial de MoleculeNet distribuida con MolScaleTransfer; el articulo reporta la media de tres semillas.

Un detalle operativo importante: la arquitectura es personalizada, por lo que es necesario clonar el repositorio MolScaleTransfer e importar `PretrainedBertConfig` y `BertForSequenceClassificationMolecule` en lugar de usar `AutoModel`. Ademas, los SMILES deben canonizarse exactamente como en el entrenamiento (`Chem.MolToSmiles(Chem.MolFromSmiles(s), canonical=True, isomericSmiles=False)`).

## Capacidades

- Regresion de propiedades moleculares a partir de SMILES: devuelve un valor escalar continuo para la propiedad `f2-PBE0`.
- Codificacion de moleculas como secuencias de tokens quimicos mediante el tokenizador de MoLFormer-XL.
- Inferencia por lotes con `padding="max_length"` y `max_length` igual a 22, con truncado.
- Salida estandarizada: requiere aplicar `scaling_factor` y `offset` de `task_meta.json` para recuperar unidades adimensionales.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No hay soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay capacidades multilingues en el sentido habitual: el dominio de entrada son cadenas SMILES.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Cribado virtual de bibliotecas quimicas: el modelo evalua cada molecula en una sola pasada con secuencias de hasta 22 tokens, lo que permite puntuar decenas de miles de compuestos por hora en una GPU consumer y priorizar candidatos antes de simulaciones costosas.
- Filtrado previo en pipelines de descubrimiento de farmacos: se usa como primera etapa de descarte para la propiedad `f2-PBE0`, reduciendo el numero de moleculas que pasan a calculos DFT o a ensayos experimentales.
- Referencia reproducible de transfer learning: al publicar la semilla, los hiperparametros y la particion oficial, sirve para comparar estrategias de ajuste fino de encoders quimicos en tareas de regresion de MoleculeNet.
- Generacion de caracteristicas (embeddings) para modelos aguas abajo: el encoder puede extraerse y usarse como representacion fija de moleculas en clasificadores o modelos de regresion adicionales.
- Validacion de canonizacion y preprocesado en pipelines quimicos: el requisito estricto de canonizacion con `isomericSmiles=False` lo convierte en una prueba util para verificar que el preprocesado de SMILES de un sistema es consistente.
- Servicio de inferencia ligero en endpoints compatibles: al estar etiquetado como `endpoints_compatible` y ocupar 0,8 GB en safetensors, puede desplegarse en infraestructura modesta para consultas puntuales de propiedad.
- Analisis de sensibilidad al escalado de modelos: al ser el checkpoint de 203,65M de un estudio de escala, permite comparar su rendimiento frente a variantes de menor y mayor tamano del mismo linaje.

## Benchmarks y rendimiento

| Tarea | Categoria | Objetivo | Metrica | Resultado | Notas |
|---|---|---|---|---|---|
| f2-PBE0 | Regresion | f2-PBE0 | MAE (menor es mejor) | 0,0201 | Semilla 0, particion oficial de MoleculeNet en MolScaleTransfer; el articulo reporta media de tres semillas |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales, que por otra parte no aplican a un modelo de regresion de propiedades moleculares. Tampoco se proporcionan resultados comparativos frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB solo para pesos (205,5M parametros x 4 bytes), mas activaciones y overhead del runtime; en la practica, menos de 2 GB para lotes pequenos.
- VRAM estimada en bf16/fp16: aproximadamente 0,4 GB de pesos, con huella total por debajo de 1 GB para lotes moderados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. No requiere GPU de datacenter.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante `transformers` junto con el codigo de modelado de MolScaleTransfer clonado del repositorio. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados, aunque no se detalla el procedimiento.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano (205,5M) y la longitud maxima de 22 tokens, se espera una latencia muy baja por molecula en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kojima-r/molscaletransfer-chemlm-203.65m-f2-PBE0` | 205,5M | 22 tokens | Regresion f2-PBE0 (MAE 0,0201) | Apache-2.0 | Hugging Face, requiere codigo de MolScaleTransfer |
| `sagawa/molscaletransfer-chemlm-203.65m` | 203,65M | no disponible | Modelo base preentrenado (chemlm) | Apache-2.0 (segun la model card del derivado) | Hugging Face |
| `ibm-research/MoLFormer-XL-both-10pct` | no disponible en la informacion | no disponible | Modelo quimico preentrenado; aqui usado solo como tokenizador | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion proporcionada. No hay datos de rendimiento de los modelos alternativos en la documentacion disponible, por lo que no se puede establecer una comparacion cuantitativa de MAE entre ellos.

## Limitaciones y advertencias

- El modelo predice una unica propiedad (`f2-PBE0`) y no es un modelo de proposito general: no genera texto ni resuelve tareas fuera de la regresion molecular.
- La salida esta estandarizada; omitir la desestandarizacion con `scaling_factor` y `offset` produce valores sin sentido fisico.
- Requiere canonizacion exacta de los SMILES (`canonical=True, isomericSmiles=False`); moleculas no canonizadas o con estereoquimica explicita pueden degradar la prediccion.
- La longitud maxima de secuencia es de 22 tokens, por lo que moleculas grandes o con cadenas largas se truncan y pierden informacion.
- El resultado publicado corresponde a una unica semilla (0); la variabilidad entre semillas no se detalla en la model card, aunque el articulo reporta medias de tres semillas.
- La arquitectura es personalizada y no funciona con `AutoModel` estandar: hay que clonar MolScaleTransfer e importar clases concretas, lo que anade friccion de mantenimiento y riesgo de incompatibilidades con versiones futuras de `transformers`.
- El tokenizador se carga desde un repositorio de terceros (`ibm-research/MoLFormer-XL-both-10pct`) con `trust_remote_code=True`, lo que implica ejecutar codigo remoto y conviene revisarlo antes de usarlo en produccion.
- No se documentan sesgos, riesgos de alucinacion en el sentido habitual (no genera texto) ni evaluaciones de robustez fuera de la particion oficial de MoleculeNet.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del repositorio original de MolScaleTransfer y del tokenizador de terceros.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojima-r/molscaletransfer-chemlm-203.65m-f2-PBE0
- Modelo base: https://huggingface.co/sagawa/molscaletransfer-chemlm-203.65m
- Articulo: https://arxiv.org/abs/2602.11618
- Repositorio MolScaleTransfer: https://github.com/sagawatatsuya/MolScaleTransfer
- Tokenizador MoLFormer-XL: https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct
