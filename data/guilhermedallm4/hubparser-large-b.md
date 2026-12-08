# guilhermedallm4/HubParser-Large-B

## Resumen

HubParser-Large-B es un analizador sintáctico completo de Universal Dependencies para portugués brasileño, desarrollado por Guilherme Dallmann Lima (PPGC/UFPel) dentro de su disertación de máster sobre el sistema HubParser. El modelo recibe frases ya tokenizadas en palabras y predice de forma conjunta la categoría gramatical (UPOS), el lema, los rasgos morfológicos (FEATS), la cabeza sintáctica (HEAD) y la relación de dependencia (DEPREL), produciendo directamente árboles en formato CoNLL-U. Combina un encoder BERTimbau Large de 335 millones de parámetros con una cabeza biaffine inspirada en Dozat y Manning (2017).

La relevancia del modelo reside en su especialización: no es un modelo generativo, sino un componente de pipeline de PNL clásica que alcanza métricas de estado del arte en el corpus Porttinari-base (LAS de 96,16 con decodificación Eisner, MLAS de 92,69 en la evaluación oficial CoNLL 2018). Frente a las variantes con cabeza lineal de la misma familia, la versión biaffine mejora entre 2 y 3 puntos de LAS manteniendo el mismo protocolo de entrenamiento.

El modelo se distribuye con licencia MIT, incluye exportación ONNX en fp16 (643 MB) para ejecución íntegra en navegador mediante ONNX Runtime Web con WebGPU o WebAssembly, y requiere `trust_remote_code=True` por emplear una clase propia. Su ámbito es estrictamente el portugués y la extracción de estructuras lingüísticas, no la generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau Large) con cabeza biaffine para arcos y relaciones, y clasificadores lineales para UPOS, LEMMA y FEATS |
| Parametros totales | 335.731.610 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 subtokens (limite de entrada BERT; una frase por inferencia sin padding en la version ONNX) |
| Tipos de cuantizacion | Exportacion ONNX en fp16 (643 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Portugues (variante brasileña, corpus Porttinari) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp16 en carpeta `onnx/`), PyTorch via transformers |
| Capas del encoder | 24 |
| Etiquetas UPOS | 16 |
| Etiquetas DEPREL | 44 |
| Reglas de lematizacion | 252 reglas de edicion |
| Conjuntos FEATS | 174 |
| Dimensiones de MLP biaffine | 500 (arco), 100 (relacion) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encode-then-parse. El encoder es BERTimbau Large (`neuralmind/bert-large-portuguese-cased`), un BERT de 24 capas y 335 millones de parámetros preentrenado en portugués. Sobre la representación del primer subtoken de cada palabra se aplican tres clasificadores lineales para UPOS, LEMMA y FEATS, y dos puntuadores biaffines sobre MLPs de 500 y 100 dimensiones para HEAD y DEPREL respectivamente. La columna objetivo de HEAD apunta al primer subtoken de la palabra padre y la raíz se representa con el token [CLS], en una versión corregida del biaffine original de la disertación.

El lema se resuelve como clasificación sobre 252 reglas de edición codificadas como (caja, caracteres cortados del final, sufijo añadido), y los rasgos morfológicos como clasificación sobre 174 conjuntos completos de FEATS. La decodificación es seleccionable en inferencia entre voraz, Eisner (árbol proyectivo) y MST/Chu-Liu-Edmonds (árbol no proyectivo). El entrenamiento se realizó sobre Porttinari-base (8.418 frases), con LEMMA y FEATS provenientes de UD_Portuguese-Porttinari r2.18 alineado, y comparte protocolo con las otras tres variantes de la familia HubParser (Base-L, Base-B, Large-L). No se documentan fases de RLHF ni DPO, algo esperable en una tarea discriminativa de etiquetado.

## Capacidades

- Etiquetado UPOS (16 etiquetas) a nivel de palabra.
- Lematización mediante clasificación sobre 252 reglas de edición.
- Etiquetado morfológico FEATS sobre 174 conjuntos completos de rasgos.
- Análisis de dependencias: predicción conjunta de HEAD y DEPREL con 44 relaciones.
- Decodificación configurable: voraz, Eisner (proyectiva) o MST/Chu-Liu-Edmonds (no proyectiva).
- Salida directa en formato CoNLL-U mediante `model.to_conllu(parsed)`.
- Acceso programático a las listas de etiquetas vía `model.config.upos_labels`, `deprel_labels`, `lemma_rules` y `feats_labels`.
- Ejecución en navegador mediante el modelo ONNX fp16 con ONNX Runtime Web (WebGPU o WebAssembly).
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un modelo de extracción de características y etiquetado de tokens.

## Casos de uso

- Anotación automática de corpus lingüísticos: el modelo genera árboles CoNLL-U completos (UPOS, LEMMA, FEATS, HEAD, DEPREL) sobre frases previamente tokenizadas, lo que permite poblar treebanks o corpus anotados con revisión humana posterior, partiendo de las 8.418 frases de Porttinari como referencia de dominio.
- Preprocesamiento para pipelines de PNL downstream: la salida de dependencias y lemas sirve como entrada a sistemas de extracción de relaciones, resolución de correferencia o análisis de sentimiento basado en estructura, donde la información sintáctica mejora la precision frente a modelos puramente secuenciales.
- Enseñanza y análisis gramatical asistido: la interfaz web del Space HubParser ejecuta el modelo ONNX en el navegador del usuario sin enviar texto a un servidor, lo que lo hace adecuado para herramientas educativas de análisis sintáctico de portugués con requisitos de privacidad.
- Procesamiento de texto en el cliente: al caber en 643 MB en fp16 y ejecutarse con WebGPU o WebAssembly, permite análisis sintáctico en aplicaciones web sin backend, útil en entornos con conectividad limitada o con datos que no deben salir del dispositivo.
- Normalización y enriquecimiento de bases de datos textuales: la lematización por reglas de edición permite agrupar variantes flexivas de una misma palabra para índices de búsqueda, deduplicación o sistemas de recuperación de información en portugués.
- Construcción de treebanks específicos de dominio: el modelo puede aplicarse sobre corpus jurídicos, médicos o periodísticos en portugués brasileño y usarse como preanotador en flujos de anotación activa, reduciendo el esfuerzo manual en las capas morfosintácticas.
- Evaluación comparativa de encoders portugueses: al compartir protocolo con las variantes Base y Large y con cabezas lineal y biaffine, sirve como referencia controlada para medir el impacto del tamaño del encoder y del tipo de cabeza en tareas de parsing.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test de Porttinari-base (1.683 frases, 33.580 palabras; predicción en el primer subtoken de cada palabra, puntuación incluida). Métricas no verificadas de forma independiente.

| Decodificacion | UPOS | LEMMA | FEATS | UAS | LAS |
|---|---|---|---|---|---|
| Voraz (greedy) | 99,38 | 99,09 | 99,10 | 97,18 | 96,15 |
| Eisner | 99,38 | 99,09 | 99,10 | 97,20 | 96,16 |
| MST | 99,38 | 99,09 | 99,10 | 97,19 | 96,15 |

Evaluación oficial CoNLL 2018 (`conll18_ud_eval.py`) sobre la salida MST: UFeats 99,13; AllTags 98,84; Lemmas 99,09; UAS 97,19; LAS 96,29; CLAS 94,47; MLAS 92,69; BLEX 93,00.

Comparativa interna de la familia HubParser en el mismo test (decodificación Eisner; MLAS sobre salida MST):

| Modelo | UPOS | LEMMA | FEATS | UAS | LAS | MLAS |
|---|---|---|---|---|---|---|
| HubParser-Base-L | 99,20 | 98,96 | 98,90 | 94,18 | 92,77 | 86,55 |
| HubParser-Base-B | 99,33 | 99,11 | 99,07 | 96,96 | 95,94 | 92,12 |
| HubParser-Large-L | 99,28 | 99,00 | 99,01 | 95,15 | 93,79 | 88,14 |
| HubParser-Large-B (este modelo) | 99,38 | 99,09 | 99,10 | 97,20 | 96,16 | 92,69 |

La versión ONNX fp16 difiere del modelo en PyTorch en un máximo de 0,006 puntos porcentuales en cualquier métrica y decodificación según el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch fp32: aproximadamente 1,3-1,5 GB para los pesos (335,7 M de parámetros) más activaciones, que escalan con la longitud de la frase; con frases de hasta 512 subtokens conviene reservar 3-4 GB.
- VRAM estimada con el modelo ONNX fp16: unos 0,65 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para PyTorch fp32; A100, H100 o L4 para procesamiento por lotes de alto volumen; RTX 4090 o RTX 3090 sobradas para uso interactivo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650 Super, RTX 3050, RTX 4060 y superiores). En CPU es viable para frases sueltas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (PyTorch), ONNX Runtime Web en navegador (WebGPU o WebAssembly), ONNX Runtime en servidor. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. La restricción de una frase por inferencia sin padding en la ruta ONNX limita el batching en esa modalidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LAS (Porttinari) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HubParser-Large-B | 335,7 M | 512 subtokens | 96,16 | MIT | Hugging Face, ONNX |
| HubParser-Large-L | no disponible (BERTimbau Large + cabeza lineal) | 512 subtokens | 93,79 | no disponible en la informacion | Hugging Face (H2IA) |
| HubParser-Base-B | no disponible (BERTimbau Base + cabeza biaffine) | 512 subtokens | 95,94 | no disponible en la informacion | Hugging Face (H2IA) |
| HubParser-Base-L | no disponible (BERTimbau Base + cabeza lineal) | 512 subtokens | 92,77 | no disponible en la informacion | Hugging Face (H2IA) |

No se dispone en la información proporcionada de comparaciones con analizadores de dependencias alternativos para portugués (por ejemplo, modelos basados en UDPipe o en otros encoders), por lo que la comparativa se limita a la propia familia HubParser, entrenada con idéntico protocolo.

## Limitaciones y advertencias

- Ámbito lingüístico restringido: solo portugués brasileño; no se garantiza su comportamiento en portugués europeo ni en otras lenguas.
- Requiere entrada ya tokenizada en palabras (columna FORM de CoNLL-U); no realiza segmentación de texto ni tokenización.
- Límite de 512 subtokens por frase, herencia del encoder BERT; frases más largas deben dividirse.
- Modelo discriminativo: no genera texto, no razona y no soporta tool calling ni uso como agente.
- Riesgo de error en estructuras no proyectivas o poco representadas en Porttinari; la decodificación Eisner fuerza proyectividad, por lo que para texto con dependencias no proyectivas conviene MST.
- Métricas declaradas por el autor y marcadas como no verificadas en el model-index; no hay evaluación independiente publicada.
- Sesgos: al entrenarse sobre un corpus periodístico brasileño (Porttinari), puede tener menor cobertura en registros coloquiales, dialectos regionales o dominios muy especializados.
- Alucinación en sentido generativo no aplica, pero sí existe riesgo de etiquetados incorrectos en vocabulario fuera de dominio, que conviene validar en producción.
- La licencia MIT permite uso comercial, pero la clase propia exige `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisarlo antes de desplegar en entornos regulados.
- El modelo base BERTimbau tiene su propia licencia que debe comprobarse por separado para usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/guilhermedallm4/HubParser-Large-B
- Modelo base BERTimbau Large: https://huggingface.co/neuralmind/bert-large-portuguese-cased
- Space HubParser (demo en navegador): https://huggingface.co/spaces/H2IA/HubParser
- HubParser-Base-L: https://huggingface.co/H2IA/HubParser-Base-L
- HubParser-Base-B: https://huggingface.co/H2IA/HubParser-Base-B
- HubParser-Large-L: https://huggingface.co/H2IA/HubParser-Large-L
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Referencia del puntuador biaffine: Dozat y Manning (2017), Deep Biaffine Attention for Neural Dependency Parsing (no se proporciona URL en la información disponible)
- Disertación HubParser (Guilherme Dallmann Lima, PPGC/UFPel, 2026): no se proporciona URL en la información disponible
