# Driw0x/my_awesome_wnut_model

## Resumen

`Driw0x/my_awesome_wnut_model` es un modelo de reconocimiento de entidades nombradas (NER) en ingles obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased` sobre el dataset WNUT 17 de entidades emergentes y poco frecuentes. Lo desarrolla el usuario Driw0x como ejercicio practico del curso de LLM de Hugging Face, y esta publicado con licencia Apache 2.0. Su tarea es la clasificacion de tokens con 13 etiquetas en formato BIO que cubren seis categorias: corporation, creative-work, group, location, person y product.

Arquitectonicamente es un transformer encoder de tipo DistilBERT, la version destilada de BERT-base, con 66,4 millones de parametros totales y tokenizador WordPiece sin distincion de mayusculas. El contexto maximo es el estandar de BERT (512 tokens), aunque la model card no lo explicita. El modelo esta entrenado exclusivamente en ingles y su utilidad practica esta acotada: se trata de una pieza didactica, no de un modelo de produccion.

La relevancia de esta ficha es sobre todo como referencia de lo que un fine-tuning minimo (2 epocas, learning rate 2e-5, sin usar el split de validacion) produce en una tarea NER dificil como WNUT 17: un F1 de entidad de 0,39 con una precision de 0,545 y un recall de 0,303. Es un ejemplo claro de por que la exactitud a nivel de token (0,942) engana en NER y de por que conviene evaluar con seqeval a nivel de entidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT-base) |
| Parametros totales | 66.372.877 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (estandar de BERT; no indicado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion dinamica posible via PyTorch, no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT-base-uncased, un encoder transformer de 6 capas y 66 millones de parametros obtenido por destilacion de BERT-base, con vocabulario WordPiece de aproximadamente 30.500 tokens y mascara de atencion bidireccional. Sobre esa base se anade una cabeza de clasificacion de tokens con 13 salidas (una por etiqueta BIO). El fine-tuning se realizo con la API `Trainer` de Hugging Face, optimizador AdamW (variante `ADAMW_TORCH_FUSED`) con betas (0,9; 0,999) y epsilon 1e-8, learning rate 2e-5, weight decay 0,01, batch de 16 en entrenamiento y evaluacion, planificador lineal, semilla 42 y 2 epocas, lo que supone 426 pasos de entrenamiento y una perdida de entrenamiento final de 0,208966.

El dataset es `flaitenberger/wnut_17`, una adaptacion del WNUT 17 Emerging and Rare Entity Recognition, con etiquetas a nivel de palabra que se alinean a subtokens mediante la funcion `tokenize_and_align_labels`: solo el primer subtoken de cada palabra conserva la etiqueta original, el resto recibe -100 y se ignora en la perdida. El padding dinamico se gestiona con `DataCollatorForTokenClassification`. No se documento el numero de tokens de entrenamiento ni si hubo aumentacion de datos. Un detalle metodologico relevante: se entreno con el split `train` y se evaluo con el split `test`, sin usar validacion, de modo que las metricas reportadas no provienen de un conjunto de test completamente intacto.

## Capacidades

- Reconocimiento de entidades nombradas en ingles con seis categorias: corporation, creative-work, group, location, person y product.
- Clasificacion de tokens en formato BIO con 13 etiquetas (O mas B-/I- por categoria).
- Etiquetado a nivel de subtoken con alineacion palabra-subtoken correcta para inferencia por pipeline.
- Integracion directa con `transformers` (`pipeline("ner")` y `AutoModelForTokenClassification`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles; el tokenizador uncased no distingue mayusculas, lo que puede degradar la deteccion de entidades sensibles a capitalizacion.

## Casos de uso

- Extraccion de entidades en textos de noticias y redes sociales: el modelo esta entrenado sobre WNUT 17, un corpus de texto ruidoso con entidades emergentes, por lo que es adecuado para preprocesar menciones de empresas, personas y productos en contenido generado por usuarios antes de indexarlo.
- Prototipado academico de pipelines NER: sirve como linea base rapida para comparar tecnicas de alineacion de etiquetas, collators y metricas seqeval en un curso o taller, dado su bajo coste de inferencia.
- Etiquetado asistido en anotacion de corpus: se puede usar para preanotar entidades y reducir el trabajo manual de revisores, aceptando que el recall bajo (0,303) obliga a revision humana intensiva.
- Desambiguacion de menciones de producto y organizacion en catalogos: con las etiquetas product y corporation se puede clasificar menciones en descripciones de articulos o resenas, siempre que el dominio se parezca al de WNUT 17.
- Extraccion de localizaciones en textos breves: la etiqueta location permite poblar campos de geolocalizacion en formularios o registros a partir de parrafos cortos (menos de 512 tokens).
- Demo educativa de inferencia con Transformers: por su tamano (66 M de parametros) se puede desplegar en una CPU modesta o incluso en un navegador via transformers.js, lo que lo hace util para ensenar el flujo completo tokenizador-modelo-postproceso.
- Filtrado previo en pipelines de moderacion: deteccion de menciones a grupos y personas para enrutar contenido a revisiones especificas, con la salvedad de que la cobertura es limitada.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split `test` de `flaitenberger/wnut_17` (evaluacion con seqeval):

| Epoca | Perdida de validacion | Precision | Recall | F1 | Exactitud (token) |
|---:|---:|---:|---:|---:|---:|
| 1 | 0,280841 | 0,490000 | 0,227062 | 0,310323 | 0,937839 |
| 2 | 0,271229 | 0,545000 | 0,303058 | 0,389518 | 0,942114 |

Perdida de entrenamiento final: 0,208966. Pasos: 426. Epocas: 2. No se han publicado resultados comparativos con otros modelos en la informacion disponible. La model card advierte de que seqeval emitio un aviso indicando que algunas etiquetas no tuvieron muestras predichas, lo que sugiere clases practicamente no cubiertas por el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (66,4 M de parametros x 4 bytes), mas activaciones y overhead del runtime; en la practica cabe en cualquier GPU con 1 GB o mas.
- En fp16 el peso baja a unos 133 MB; la cuantizacion dinamica a int8 lo reduce a unos 66 MB, aunque no esta documentada por el autor.
- GPU recomendadas: no requiere GPU dedicada. Funciona en CPU para inferencia por lotes pequenos. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en GPU consumer y en entornos sin GPU (portatiles, contenedores con CPU, Raspberry Pi para inferencia puntual).
- Opciones de despliegue: `transformers` (pipeline o `AutoModelForTokenClassification`), ONNX Runtime, TorchScript, `optimum`, y exportacion a transformers.js. No se documenta soporte especifico para vLLM, TGI o llama.cpp, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por secuencia corta en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | F1 reportado | Licencia |
|---|---:|---|---|---|---|
| Driw0x/my_awesome_wnut_model | 66,4 M | 512 | NER WNUT 17 | 0,3895 | apache-2.0 |
| dslim/bert-base-NER | 110 M | 512 | NER CoNLL-2003 (person, org, loc, misc) | no disponible en esta ficha | MIT |
| Jean-Baptiste/roberta-large-ner-english | 355 M | 512 | NER OntoNotes/CoNLL | no disponible en esta ficha | MIT |

La comparacion directa es dificil porque los modelos alternativos se evaluan sobre otros datasets (CoNLL-2003, OntoNotes) con esquemas de etiquetas distintos. WNUT 17 es un benchmark mas dificil por el dominio ruidoso y las entidades emergentes, de modo que un F1 bajo no es directamente comparable con el de un NER sobre CoNLL. No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada; los datos de la tabla para esos modelos son orientativos y no verificados en esta ficha.

## Limitaciones y advertencias

- Rendimiento bajo a nivel de entidad: F1 de 0,3895 y recall de 0,3031, con aviso de seqeval sobre etiquetas sin predicciones. No es apto para produccion sin un fine-tuning adicional y una evaluacion rigurosa.
- El split `test` se uso durante el desarrollo (evaluacion por epoca), por lo que las metricas no son de un test completamente intacto y pueden estar optimistamente sesgadas.
- Solo ingles. El tokenizador uncased ignora mayusculas, lo que puede confundir entidades que dependen de capitalizacion.
- Sesgos de dominio: WNUT 17 esta compuesto por texto de redes sociales y noticias, con distribucion de entidades sesgada hacia ese registro. El rendimiento en dominios como biomedicina, legal o financiero sera probablemente peor.
- Riesgo de alucinacion de entidades: el modelo puede etiquetar como entidad fragmentos que no lo son, especialmente con la etiqueta location en ejemplos como el de la model card, donde se marcan partes de "Golden State" y "San Francisco".
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; es un ejercicio de curso sin mantenimiento declarado.
- Tamano de contexto de 512 tokens: textos mas largos requieren troceado y postproceso de entidades que cruzan fronteras de fragmento.
- No hay informacion sobre el numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplico algun filtro de calidad, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Driw0x/my_awesome_wnut_model
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/flaitenberger/wnut_17
- Curso de LLM de Hugging Face (contexto de creacion): https://huggingface.co/learn/llm-course
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de WNUT 17: https://aclanthology.org/W17-4418/
- Documentacion de seqeval: https://github.com/chakki-works/seqeval
