# guilhermedallm4/HubParser-Base-B

## Resumen

HubParser-Base-B es un modelo de análisis sintáctico y morfológico completo para portugués brasileño, desarrollado por Guilherme Dallmann Lima (PPGC/UFPel) como parte de su disertación de máster sobre el sistema HubParser. El modelo resuelve la tarea de *dependency parsing* en el marco de Universal Dependencies: a partir de una frase ya tokenizada en palabras, predice de forma conjunta la categoría gramatical (UPOS), el lema, los rasgos morfológicos (FEATS), la cabeza sintáctica (HEAD) y la relación de dependencia (DEPREL).

Técnicamente se apoya en el encoder BERTimbau Base (110 millones de parámetros, 12 capas), preentrenado sobre portugués brasileño, al que se añade un cabezote biafino inspirado en Dozat y Manning (2017). La innovación principal frente a la variante lineal de la misma familia es precisamente ese cabezote biafino, que mejora de forma notable las métricas de análisis sintáctico (UAS y LAS) manteniendo el mismo coste de encoder.

El modelo es relevante para quien necesite un parser de alta precisión, ligero y con licencia MIT, que pueda ejecutarse tanto en PyTorch como en el navegador mediante una exportación ONNX en fp16. Con casi 99 puntos de precisión en UPOS y más de 95 en LAS sobre el test de Porttinari, se posiciona como una alternativa muy competitiva para pipelines de PLN en portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau Base) con cabezote biafino para arcos y relaciones |
| Parametros totales | 110.296.986 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (subtokens, L ≤ 512 en la exportación ONNX) |
| Tipos de cuantizacion | fp16 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | Portugués (pt), variante brasileña |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model_fp16.onnx, 211 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos bloques. El encoder es BERTimbau Base, un transformer de 12 capas y 110 millones de parámetros preentrenado en portugués brasileño. Sobre él se sitúa un cabezote biafino: UPOS, LEMMA y FEATS se resuelven mediante clasificadores lineales, mientras que HEAD y DEPREL se calculan con puntuadores biafinos (Dozat y Manning, 2017) aplicados sobre MLPs de 500 dimensiones para el arco y 100 para la relación. La columna objetivo de HEAD es el primer subtoken de la palabra padre, y la raíz se representa con el token [CLS]. El lema se predice como clasificación sobre 252 reglas de edición (mayúsculas, caracteres recortados del final y sufijo añadido), y FEATS como clasificación sobre 174 conjuntos completos de rasgos morfológicos.

El entrenamiento se realizó sobre el corpus Porttinari-base (8.418 frases, con el split de la disertación), con LEMMA y FEATS provenientes de UD_Portuguese-Porttinari r2.18. La decodificación es configurable en inferencia entre gulosa, Eisner (árbol proyectivo) y MST/Chu-Liu-Edmonds (árbol no proyectivo). No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Análisis de dependencias completo en Universal Dependencies: predice UPOS, LEMMA, FEATS, HEAD y DEPREL de forma conjunta.
- Etiquetado morfológico (POS tagging) con 16 etiquetas UPOS.
- Lematización mediante clasificación sobre 252 reglas de edición.
- Etiquetado de rasgos morfológicos (FEATS) con 174 conjuntos posibles.
- Tres modos de decodificación sintáctica seleccionables en inferencia: greedy, Eisner y MST.
- Salida en formato CoNLL-U lista para su uso en pipelines estándar de PLN.
- Exportación ONNX en fp16 para ejecución en navegador vía ONNX Runtime Web (WebGPU o WebAssembly).
- Procesamiento por frase con entrada tokenizada en palabras (no realiza tokenización propia).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis sintáctico de corpus en investigación lingüística: el modelo genera árboles de dependencias en CoNLL-U sobre corpus de portugués brasileño, lo que permite estudios de sintaxis, morfología y léxico con anotación automática de alta precisión (LAS 95,94).
- Enriquecimiento de pipelines de PLN: se puede insertar como etapa de anotación morfosintáctica y lematización previa a tareas de extracción de información, resolución de correferencia o análisis de sentimiento basado en dependencias.
- Construcción de treebanks y datasets de entrenamiento: con UPOS 99,33 y LEMMA 99,11, sirve para preanotar grandes volúmenes de texto que luego se revisan manualmente, reduciendo el coste de anotación.
- Aplicaciones educativas de gramática: al devolver la estructura de dependencias y los rasgos morfológicos completos, puede alimentar herramientas de enseñanza de gramática portuguesa que expliquen la función sintáctica de cada palabra.
- Procesamiento en el navegador sin servidor: la exportación ONNX fp16 (211 MB) permite ejecutar el parser íntegramente en cliente mediante WebGPU o WebAssembly, útil para aplicaciones web de análisis de texto que no quieren enviar datos a un backend.
- Extracción de relaciones y términos en dominios especializados: la lematización y el etiquetado de dependencias facilitan la normalización de términos y la extracción de pares sujeto-verbo-objeto en textos técnicos o jurídicos en portugués.
- Preprocesado para sistemas de búsqueda o recuperación: la lematización y el etiquetado UPOS permiten indexar formas normalizadas y filtrar por categoría gramatical en motores de búsqueda en portugués.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el test de Porttinari-base (1.683 frases, 33.580 palabras), decodificación Eisner salvo donde se indique:

| Metrica | Valor |
|---|---|
| UPOS accuracy | 99,33 |
| LEMMA accuracy | 99,11 |
| FEATS accuracy | 99,07 |
| UAS (Eisner) | 96,96 |
| LAS (Eisner) | 95,94 |

Resultados por estrategia de decodificación:

| Decodificacion | UPOS | LEMMA | FEATS | UAS | LAS |
|---|---|---|---|---|---|
| Gulosa | 99,33 | 99,11 | 99,07 | 96,87 | 95,87 |
| Eisner | 99,33 | 99,11 | 99,07 | 96,96 | 95,94 |
| MST | 99,33 | 99,11 | 99,07 | 96,89 | 95,88 |

Evaluación oficial CoNLL 2018 sobre la salida MST: UFeats 99,11; AllTags 98,79; Lemmas 99,11; UAS 96,89; LAS 96,01; CLAS 93,93; MLAS 92,12; BLEX 92,53.

Comparativa dentro de la familia HubParser (test, decodificación Eisner; MLAS sobre salida MST):

| Modelo | UPOS | LEMMA | FEATS | UAS | LAS | MLAS |
|---|---|---|---|---|---|---|
| HubParser-Base-L | 99,20 | 98,96 | 98,90 | 94,18 | 92,77 | 86,55 |
| HubParser-Base-B (este modelo) | 99,33 | 99,11 | 99,07 | 96,96 | 95,94 | 92,12 |
| HubParser-Large-L | 99,28 | 99,00 | 99,01 | 95,15 | 93,79 | 88,14 |
| HubParser-Large-B | 99,38 | 99,09 | 99,10 | 97,20 | 96,16 | 92,69 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB considerando pesos (110 M parámetros) y activaciones para secuencias de hasta 512 tokens.
- VRAM estimada para inferencia en fp16/ONNX: aproximadamente 0,25-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, RTX 4090 o RTX 3090 quedan sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4060 o incluso iGPU recientes con WebGPU.
- Despliegue en CPU: viable con ONNX Runtime (WebAssembly) o PyTorch en CPU; el modelo es pequeño y apto para entornos sin GPU.
- Opciones de despliegue: PyTorch con `trust_remote_code=True`, ONNX Runtime (nativo o Web), y potencialmente servidores de inferencia estándar de transformers; no se documenta compatibilidad específica con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que la versión fp16 ONNX difiere del modelo PyTorch en como máximo 0,000 puntos porcentuales en cualquier métrica y decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LAS (Porttinari) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HubParser-Base-B | 110 M | 512 | 95,94 | MIT | Hugging Face |
| HubParser-Base-L | 110 M (aprox.) | 512 | 92,77 | no disponible en la informacion | Hugging Face (H2IA) |
| HubParser-Large-B | no disponible | 512 | 96,16 | no disponible en la informacion | Hugging Face (H2IA) |
| HubParser-Large-L | no disponible | 512 | 93,79 | no disponible en la informacion | Hugging Face (H2IA) |

No se dispone en la información proporcionada de comparativas con parsers de Universal Dependencies externos a la familia HubParser (por ejemplo, modelos basados en XLM-R o mBERT entrenados sobre UD Portuguese).

## Limitaciones y advertencias

- Solo soporta portugués brasileño; no está entrenado para otras lenguas ni variantes del portugués.
- Requiere entrada ya tokenizada en palabras; no realiza segmentación ni tokenización propia, lo que obliga a preprocesar con un tokenizador externo.
- Ventana máxima de 512 subtokens; frases más largas deben dividirse, lo que puede degradar la calidad del análisis en oraciones muy extensas.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (campo `verified: false` en el model-index).
- Riesgo de alucinación estructural: en frases ambiguas o con construcciones no vistas en el corpus de entrenamiento, el parser puede producir árboles sintácticamente válidos pero incorrectos.
- El modelo se entrenó sobre Porttinari-base, un corpus con dominios y registro concretos; puede presentar sesgos hacia esas convenciones de anotación y un rendimiento inferior en textos muy alejados de ese dominio (por ejemplo, lenguaje informal o técnico especializado).
- El uso de `trust_remote_code=True` implica ejecutar código personalizado del repositorio; conviene revisar el código antes de desplegarlo en producción.
- La licencia MIT permite uso comercial, pero el modelo base BERTimbau debe cumplir su propia licencia, que no se detalla en la información disponible.
- No se documentan mecanismos de calibración de confianza ni puntuaciones por token, lo que limita el filtrado automático de predicciones dudosas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guilhermedallm4/HubParser-Base-B
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- HubParser-Base-L: https://huggingface.co/H2IA/HubParser-Base-L
- HubParser-Large-L: https://huggingface.co/H2IA/HubParser-Large-L
- HubParser-Large-B: https://huggingface.co/H2IA/HubParser-Large-B
- Demo en el navegador (Space): https://huggingface.co/spaces/H2IA/HubParser
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Referencia del cabezote biafino (Dozat y Manning, 2017): no disponible en la información proporcionada
- Disertación HubParser (Guilherme Dallmann Lima, PPGC/UFPel, 2026): no disponible enlace en la información proporcionada
