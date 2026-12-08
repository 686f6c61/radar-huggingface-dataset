# H2IA/HubParser-Large-B

## Resumen

HubParser-Large-B es un analizador sintáctico completo de dependencias universales (Universal Dependencies) para portugués brasileño, desarrollado por H2IA. Combina un encoder BERTimbau Large de 335 millones de parámetros con una cabeza biaffine que predice de forma conjunta la categoría gramatical (UPOS), el lema, los rasgos morfológicos (FEATS), la cabeza sintáctica (HEAD) y la relación de dependencia (DEPREL) a partir de frases ya tokenizadas.

El modelo resuelve el problema del análisis morfosintáctico completo en una sola pasada, sustituyendo pipelines tradicionales de POS tagging, lematización y parsing por un único modelo entrenado sobre el corpus Porttinari-base. Forma parte de la disertación de máster HubParser (Guilherme Dallmann Lima, PPGC/UFPel, 2026) y se publica bajo licencia MIT, lo que facilita su integración en herramientas de procesamiento del lenguaje natural para portugués.

Su relevancia actual radica en dos factores: por un lado, ofrece métricas de estado del arte en el test de Porttinari (UPOS 99,38, LAS 96,16 con decodificación Eisner) dentro de la familia HubParser; por otro, incluye una exportación ONNX en fp16 de 643 MB que permite ejecutarlo íntegramente en el navegador mediante WebGPU o WebAssembly, sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau Large) con cabeza biaffine (Dozat & Manning, 2017) |
| Parametros totales | 335.731.610 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 subtokens (limite de entrada del encoder; una frase por vez sin padding en ONNX) |
| Tipos de cuantizacion | Exportacion ONNX en fp16 (643 MB); el resto de cuantizaciones no disponible |
| Idiomas soportados | Portugues (variante brasileña) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model_fp16.onnx) |
| Capas del encoder | 24 |
| Dimension de la cabeza biaffine | MLP de 500 dimensiones (arco) y 100 dimensiones (relacion) |
| Etiquetas UPOS | 16 |
| Etiquetas DEPREL | 44 |
| Reglas de lematizacion | 252 reglas de edicion |
| Conjuntos de FEATS | 174 conjuntos completos de rasgos morfologicos |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-only: un BERTimbau Large (24 capas, 335 M de parametros, vocabulario cased) procesa la frase tokenizada y genera representaciones contextuales por subtoken. Sobre ellas se aplican dos tipos de cabezas: clasificadores lineales para UPOS, LEMMA y FEATS, y puntuadores biaffines para HEAD y DEPREL. La cabeza de arco opera sobre un MLP de 500 dimensiones y la de relación sobre uno de 100. La columna objetivo de HEAD es el primer subtoken de la palabra padre, y la raíz se representa mediante el token [CLS]. La lematización se formula como clasificación sobre 252 reglas de edición (caja, caracteres eliminados del final y sufijo añadido), y FEATS como clasificación sobre 174 conjuntos completos de rasgos morfológicos.

El entrenamiento se realizó sobre Porttinari-base (8.418 frases, split de la disertación), con LEMMA y FEATS provenientes de UD_Portuguese-Porttinari r2.18 debidamente alineados. El modelo admite tres estrategias de decodificación seleccionables en inferencia: voraz, Eisner (árbol proyectivo) y MST/Chu-Liu-Edmonds (árbol no proyectivo). No se documenta en la información disponible el uso de RLHF, DPO ni detalles sobre el número total de tokens de entrenamiento más allá del corpus citado.

## Capacidades

- Análisis morfosintáctico completo en una sola pasada: UPOS, lema, FEATS, cabeza y relación de dependencia.
- Etiquetado POS con 16 categorías UPOS.
- Lematización mediante clasificación sobre 252 reglas de edición.
- Etiquetado morfológico con 174 conjuntos de rasgos (FEATS).
- Parsing de dependencias con tres decodificadores: voraz, Eisner y MST/Chu-Liu-Edmonds.
- Salida en formato CoNLL-U mediante el método `to_conllu`.
- Ejecución en navegador mediante ONNX Runtime Web (WebGPU o WebAssembly) con el modelo fp16.
- Acceso programático a las listas de etiquetas a través de `model.config.upos_labels`, `deprel_labels`, `lemma_rules` y `feats_labels`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.
- No dispone de capacidades de visión, audio ni modo thinking.

## Casos de uso

- Análisis sintáctico de corpus lingüísticos: el modelo procesa frases tokenizadas y devuelve árboles de dependencias en formato CoNLL-U, lo que permite anotar corpus de portugués brasileño para investigación lingüística o entrenamiento de modelos posteriores con métricas de LAS superiores al 96 %.
- Construcción de treebanks y validación de anotaciones: al predecir conjuntamente UPOS, FEATS y DEPREL, puede usarse como preanotador en proyectos de anotación manual, reduciendo el esfuerzo de etiquetado y sirviendo como referencia para detectar discrepancias.
- Extracción de relaciones y estructuras gramaticales: la salida de cabeza y relación de dependencia permite identificar sujetos, objetos, modificadores y cláusulas subordinadas, útil en pipelines de extracción de información sobre textos en portugués.
- Lematización y normalización de texto: la clasificación sobre 252 reglas de edición permite obtener formas canónicas para indexación, búsqueda o análisis de frecuencia de términos en motores de búsqueda en portugués.
- Procesamiento en el navegador sin backend: la exportación ONNX fp16 de 643 MB ejecutable con WebGPU o WebAssembly permite ofrecer análisis gramatical interactivo en aplicaciones web educativas o de demostración sin coste de servidor, como demuestra el Space HubParser.
- Enseñanza de gramática y herramientas educativas: la representación CoNLL-U con etiquetas UPOS y FEATS facilita generar ejercicios de análisis morfosintáctico o resaltar estructuras gramaticales en textos para estudiantes de portugués.
- Preprocesamiento para sistemas de PLN downstream: las representaciones y etiquetas generadas pueden alimentar sistemas de traducción, resumen o generación en portugués que se beneficien de información sintáctica explícita.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test de Porttinari-base (1.683 frases, 33.580 palabras), con predicción en el primer subtoken de cada palabra.

| Decodificacion | UPOS | LEMMA | FEATS | UAS | LAS |
|---|---|---|---|---|---|
| Voraz | 99,38 | 99,09 | 99,10 | 97,18 | 96,15 |
| Eisner | 99,38 | 99,09 | 99,10 | 97,20 | 96,16 |
| MST | 99,38 | 99,09 | 99,10 | 97,19 | 96,15 |

Evaluación oficial CoNLL 2018 (`conll18_ud_eval.py`) sobre la salida MST: UFeats 99,13 · AllTags 98,84 · Lemmas 99,09 · UAS 97,19 · LAS 96,29 · CLAS 94,47 · MLAS 92,69 · BLEX 93,00.

Comparativa dentro de la familia HubParser (test, decodificación Eisner; MLAS según evaluación oficial CoNLL 2018 sobre salida MST):

| Modelo | UPOS | LEMMA | FEATS | UAS | LAS | MLAS |
|---|---|---|---|---|---|---|
| HubParser-Base-L | 99,20 | 98,96 | 98,90 | 94,18 | 92,77 | 86,55 |
| HubParser-Base-B | 99,33 | 99,11 | 99,07 | 96,96 | 95,94 | 92,12 |
| HubParser-Large-L | 99,28 | 99,00 | 99,01 | 95,15 | 93,79 | 88,14 |
| HubParser-Large-B (este modelo) | 99,38 | 99,09 | 99,10 | 97,20 | 96,16 | 92,69 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,3-1,5 GB para los 335 M de parámetros, más el consumo de activaciones durante el parsing (la matriz de arcos tiene forma [1, L, L], lo que incrementa la memoria con frases largas).
- VRAM estimada en fp16: aproximadamente 0,7-0,9 GB para los pesos, más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; A100, H100 o RTX 4090 sobredimensionadas para este modelo, útiles solo en procesamiento por lotes de alto volumen.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs integradas modestas si se usa la versión ONNX fp16.
- Despliegue: transformers con `trust_remote_code=True` (PyTorch), ONNX Runtime Web para navegador (WebGPU o WebAssembly). No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LAS (Porttinari) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HubParser-Large-B | 335 M | 512 subtokens | 96,16 | MIT | Hugging Face |
| HubParser-Base-B | no disponible (BERTimbau Base) | 512 subtokens | 95,94 | MIT | Hugging Face |
| HubParser-Large-L | 335 M | 512 subtokens | 93,79 | MIT | Hugging Face |
| HubParser-Base-L | no disponible (BERTimbau Base) | 512 subtokens | 92,77 | MIT | Hugging Face |

Las alternativas comparables dentro de la información disponible son los otros tres miembros de la familia HubParser, entrenados con el mismo protocolo y sobre el mismo corpus. No se dispone de datos de otros parsers de dependencias para portugués (por ejemplo, basados en UDPipe o Stanza) en la información proporcionada, por lo que la comparación con ellos queda como no disponible.

## Limitaciones y advertencias

- Solo soporta portugués brasileño; no está entrenado para otras lenguas ni variantes.
- Requiere entrada ya tokenizada en palabras (columna FORM del CoNLL-U); no realiza segmentación de frases ni tokenización.
- La longitud de entrada está limitada a 512 subtokens, lo que restringe el análisis a frases o fragmentos cortos.
- Al ser un modelo discriminativo, puede producir análisis gramaticales incorrectos en construcciones ambiguas o poco representadas en Porttinari-base; no genera texto ni razona, por lo que el riesgo de alucinación se manifiesta como etiquetas erróneas.
- Los resultados de benchmarks están declarados por el autor y marcados como `verified: false` en el model-index; no han sido verificados de forma independiente.
- El uso requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar dicho código antes de desplegarlo en producción.
- La licencia MIT permite uso comercial, pero no se documentan garantías ni soporte por parte del autor.
- La exportación ONNX fp16 difiere del modelo PyTorch en un máximo de 0,006 puntos porcentuales en el test completo de Porttinari, según el autor; es una diferencia menor pero debe tenerse en cuenta en evaluaciones estrictas.
- El modelo se creó en noviembre de 2026 según los metadatos del repositorio; verificar la vigencia de la información si se consulta con posterioridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/H2IA/HubParser-Large-B
- Modelo base: https://huggingface.co/neuralmind/bert-large-portuguese-cased
- HubParser-Base-L: https://huggingface.co/H2IA/HubParser-Base-L
- HubParser-Base-B: https://huggingface.co/H2IA/HubParser-Base-B
- HubParser-Large-L: https://huggingface.co/H2IA/HubParser-Large-L
- Demo en el navegador (Space): https://huggingface.co/spaces/H2IA/HubParser
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Referencia de la cabeza biaffine: Dozat & Manning, 2017 (Deep Biaffine Attention for Neural Dependency Parsing)
- Corpus UD_Portuguese-Porttinari r2.18: no disponible enlace directo en la información proporcionada
- Disertación HubParser (Guilherme Dallmann Lima, PPGC/UFPel, 2026): no disponible enlace directo en la información proporcionada
