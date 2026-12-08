# H2IA/HubParser-Large-L

## Resumen

HubParser-Large-L es un modelo de análisis sintáctico y morfológico completo para portugués brasileño, desarrollado por H2IA como parte de la disertación de máster HubParser (Guilherme Dallmann Lima, PPGC/UFPel, 2026). A partir de una frase ya tokenizada en palabras, predice de forma conjunta la categoría gramatical (UPOS), el lema, los rasgos morfológicos (FEATS), la cabeza sintáctica (HEAD) y la relación de dependencia (DEPREL), produciendo directamente árboles en formato CoNLL-U compatibles con Universal Dependencies.

El modelo se construye sobre el encoder BERTimbau Large (`neuralmind/bert-large-portuguese-cased`), con 335 millones de parámetros y 24 capas, al que se añade un cabezote de cinco clasificadores lineales, uno por subtoken y por tarea. Frente a la variante con cabezote biafín (HubParser-Large-B), esta versión lineal es más ligera en la cabeza de análisis y algo inferior en precisión sintáctica, pero mantiene una exactitud morfológica muy alta y ofrece decodificación seleccionable en inferencia: voraz, Eisner (árbol proyectivo) o MST/Chu-Liu-Edmonds (árbol no proyectivo).

Su relevancia práctica radica en que cubre en un solo pase todo el pipeline de anotación UD (etiquetado POS, lematización, rasgos y dependencias) con licencia MIT, pesos en safetensors y una exportación ONNX en fp16 de 639 MB que permite ejecutarlo íntegramente en el navegador mediante ONNX Runtime Web. Está entrenado sobre Porttinari-base y declarado únicamente para portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau Large) con cabezote de cinco clasificadores lineales |
| Parametros totales | 335.099.566 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (subtokens, una frase por vez sin padding en la exportación ONNX) |
| Tipos de cuantizacion | fp16 (ONNX `model_fp16.onnx`, 639 MB); pesos PyTorch en safetensors sin cuantizar |
| Idiomas soportados | Portugués (pt), variante brasileña |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp16), PyTorch (pt) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT Large de 24 capas y 335 millones de parámetros, inicializado desde BERTimbau Large, sobre el que se montan cinco cabezas lineales que operan por subtoken: UPOS (16 clases), HEAD (200 clases, donde 0 es la raíz y k la palabra k), DEPREL (44 clases), LEMMA (252 reglas de edición) y FEATS (174 conjuntos completos de rasgos morfológicos). El lema no se genera carácter a carácter sino como clasificación sobre reglas de edición compuestas por caja, caracteres recortados del final y sufijo añadido, lo que reduce el espacio de salida y acelera la decodificación. La predicción se toma en la posición del primer subtoken de cada palabra.

El entrenamiento usa Porttinari-base (8.418 frases; split de la disertación), con LEMMA y FEATS alineados frase a frase desde UD_Portuguese-Porttinari r2.18. El objetivo es la suma de las entropías cruzadas de las cinco tareas, y la búsqueda de hiperparámetros emplea entrenamiento más validación, reentrenando el modelo final solo sobre el split de entrenamiento. La decodificación sintáctica se selecciona en inferencia entre voraz, Eisner (proyectiva) y MST/Chu-Liu-Edmonds (no proyectiva), lo que permite adaptar el coste y la garantía estructural al caso de uso.

## Capacidades

- Etiquetado morfosintáctico conjunto: UPOS, LEMMA, FEATS, HEAD y DEPREL en una sola pasada.
- Análisis de dependencias con tres modos de decodificación: voraz, Eisner (árbol proyectivo garantizado) y MST/Chu-Liu-Edmonds (árbol no proyectivo).
- Salida directa en formato CoNLL-U mediante `model.to_conllu(parsed)`, lista para herramientas del ecosistema UD.
- Lematización basada en reglas de edición (252 clases), no en generación libre de texto.
- Etiquetado de rasgos morfológicos completos (174 conjuntos), incluyendo caso, género, número, tiempo, modo, voz y persona según corresponda.
- Inferencia en navegador mediante la exportación ONNX fp16 con ONNX Runtime Web (WebGPU o WebAssembly).
- Acceso programático a las listas de etiquetas en `model.config.upos_labels`, `deprel_labels`, `lemma_rules` y `feats_labels`.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Anotación de corpus lingüísticos: procesar grandes volúmenes de texto portugués ya tokenizado para producir árboles UD en CoNLL-U, aprovechando que un solo pase cubre POS, lema, rasgos y dependencias y evita encadenar herramientas separadas.
- Construcción de treebanks y evaluación de anotadores: usar la salida como preanotación para revisión humana en proyectos de lingüística computacional, con la decodificación Eisner para garantizar proyectividad o MST para capturar dependencias no proyectivas del portugués oral.
- Extracción de relaciones gramaticales en pipelines de NLP: identificar sujetos, objetos y modificadores a partir de HEAD y DEPREL para tareas posteriores de extracción de información, resolución de correferencia o análisis de sentimiento a nivel de cláusula.
- Enriquecimiento de motores de búsqueda y recuperación: indexar lemas y rasgos morfológicos para mejorar la coincidencia entre consultas flexionadas y documentos, usando la columna LEMMA y FEATS como campos adicionales del índice.
- Herramientas educativas de gramática: desplegar el Space de HubParser o integrar el ONNX fp16 en una aplicación web que muestre el análisis sintáctico de una frase en el navegador, sin enviar texto a un servidor y con latencia de una sola inferencia por frase.
- Normalización y preprocesado para TTS o traducción: derivar lemas y categorías gramaticales para desambiguar pronunciación, seleccionar formas verbales o preparar entradas morfológicamente etiquetadas para sistemas posteriores.
- Validación de pipelines UD en producción: comparar la salida del modelo con anotaciones de referencia mediante `conll18_ud_eval.py` para detectar regresiones en el preprocesado de tokenización antes de desplegar cambios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test de Porttinari-base (1.683 frases, 33.580 palabras), con predicción en el primer subtoken de cada palabra y puntuación incluida. No verificados de forma independiente.

| Decodificacion | UPOS | LEMMA | FEATS | UAS | LAS |
|---|---|---|---|---|---|
| Voraz | 99,28 | 99,00 | 99,01 | 93,88 | 92,59 |
| Eisner | 99,28 | 99,00 | 99,01 | 95,15 | 93,79 |
| MST | 99,28 | 99,00 | 99,01 | 94,42 | 93,10 |

Evaluación oficial CoNLL 2018 (`conll18_ud_eval.py`) sobre la salida MST: UFeats 99,05 · AllTags 98,71 · Lemmas 99,00 · UAS 94,42 · LAS 93,23 · CLAS 90,71 · MLAS 88,14 · BLEX 89,20.

Comparación dentro de la familia HubParser (test de Porttinari, decodificación Eisner; MLAS sobre salida MST):

| Modelo | UPOS | LEMMA | FEATS | UAS | LAS | MLAS |
|---|---|---|---|---|---|---|
| HubParser-Base-L | 99,20 | 98,96 | 98,90 | 94,18 | 92,77 | 86,55 |
| HubParser-Base-B | 99,33 | 99,11 | 99,07 | 96,96 | 95,94 | 92,12 |
| HubParser-Large-L (este modelo) | 99,28 | 99,00 | 99,01 | 95,15 | 93,79 | 88,14 |
| HubParser-Large-B | 99,38 | 99,09 | 99,10 | 97,20 | 96,16 | 92,69 |

La exportación ONNX fp16 difiere del modelo PyTorch en un máximo de 0,009 puntos porcentuales en el test completo, en cualquier métrica y decodificación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,3-1,5 GB para pesos (335 M de parámetros) más activaciones de una frase de hasta 512 subtokens; cómodo en GPU de 4 GB o más.
- VRAM estimada en fp16: aproximadamente 0,7-0,9 GB de pesos, por lo que cabe en GPUs consumer de gama baja y en iGPU con memoria compartida.
- GPU recomendadas: cualquier GPU con al menos 4 GB para fp32 (RTX 3050, RTX 4060, T4); A100 o H100 no son necesarias salvo para procesamiento por lotes de alto volumen.
- Cabe en GPU consumer: sí, en todas las RTX y GTX modernas con 4 GB o más; también en CPU para una frase por vez.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por la clase propia), ONNX Runtime (incluido ONNX Runtime Web con WebGPU o WebAssembly para navegador), y contenedores propios sobre PyTorch. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponible en la información proporcionada; el autor solo indica que la versión ONNX fp16 se ejecuta en el navegador y que una frase se procesa por inferencia sin padding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LAS (Porttinari) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HubParser-Large-L | 335 M | 512 subtokens | 93,79 (Eisner) | MIT | Hugging Face, ONNX fp16, Space |
| HubParser-Large-B | 335 M | 512 subtokens | 96,16 (Eisner) | MIT | Hugging Face |
| HubParser-Base-B | ~110 M (BERTimbau Base) | 512 subtokens | 95,94 (Eisner) | MIT | Hugging Face |
| HubParser-Base-L | ~110 M (BERTimbau Base) | 512 subtokens | 92,77 (Eisner) | MIT | Hugging Face |

Dentro de la familia, el cabezote biafín supera al lineal en UAS y LAS con el mismo encoder, mientras que el encoder Large mejora al Base en la variante lineal pero no alcanza a las variantes biafines. Para comparación con parsers UD de terceros en portugués no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias

- Solo portugués brasileño: no se declara soporte para otras lenguas ni para variantes europeas del portugués.
- Requiere entrada ya tokenizada en palabras (columna FORM del CoNLL-U); no realiza segmentación de texto ni manejo de puntuación más allá de lo que reciba como token.
- Límite de 512 subtokens por frase en la exportación ONNX; frases más largas deben dividirse o procesarse con el modelo PyTorch fuera de ese límite.
- El modelo usa una clase propia y exige `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisarlo antes de desplegar en entornos sensibles.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- Es un modelo discriminativo de etiquetado: no genera texto, no soporta tool calling ni agentes, y no debe usarse como sustituto de un LLM en tareas generativas.
- La decodificación voraz y MST pueden producir árboles no proyectivos o inconsistentes según el caso; para garantizar proyectividad debe elegirse Eisner.
- El rendimiento en dominios alejados de Porttinari (texto oral espontáneo, redes sociales, dominios técnicos muy específicos) puede degradarse; no se documentan evaluaciones de sesgo ni de robustez fuera de dominio.
- La licencia MIT permite uso comercial, pero no se ofrece garantía alguna sobre la calidad de la anotación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/H2IA/HubParser-Large-L
- Modelo base: https://huggingface.co/neuralmind/bert-large-portuguese-cased
- HubParser-Base-L: https://huggingface.co/H2IA/HubParser-Base-L
- HubParser-Base-B: https://huggingface.co/H2IA/HubParser-Base-B
- HubParser-Large-B: https://huggingface.co/H2IA/HubParser-Large-B
- Demo en el navegador (Space): https://huggingface.co/spaces/H2IA/HubParser
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
