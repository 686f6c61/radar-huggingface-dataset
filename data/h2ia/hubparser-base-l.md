# H2IA/HubParser-Base-L

## Resumen

HubParser-Base-L es un modelo de análisis sintáctico y morfológico completo para portugués brasileño, desarrollado por H2IA en el marco de la disertación de maestría HubParser (Guilherme Dallmann Lima, PPGC/UFPel, 2026). A partir de una frase ya tokenizada en palabras, predice de forma conjunta la categoría gramatical (UPOS), el lema, los rasgos morfológicos (FEATS), la cabeza sintáctica (HEAD) y la relación de dependencia (DEPREL), siguiendo el formalismo de Universal Dependencies. Resuelve el problema del etiquetado y parsing en un único paso, con un encoder compartido y cinco cabezas de clasificación.

Técnicamente es un BERTimbau Base (110 millones de parámetros, 12 capas, vocabulario cased) sobre el que se añaden cinco clasificadores lineales por subtoken: UPOS sobre 16 etiquetas, DEPREL sobre 44, HEAD sobre 200 posiciones absolutas, LEMMA sobre 252 reglas de edición y FEATS sobre 174 conjuntos de rasgos. La decodificación del árbol puede ser voraz, Eisner (proyectiva) o MST/Chu-Liu-Edmonds (no proyectiva), seleccionable en inferencia.

Es relevante porque ofrece un pipeline UD completo, entrenado sobre Porttinari-base y con resultados de estado del arte en portugués, en un paquete de 0,7 GB con licencia MIT y exportación ONNX para ejecución en navegador. La familia HubParser incluye cuatro variantes según tamaño de encoder (Base/Large) y cabeza (Lineal/Biafina), lo que permite elegir el equilibrio entre precisión y coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERTimbau Base, 12 capas) con cinco cabezas lineales de clasificación por subtoken |
| Parametros totales | 109.450.670 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 subtokens (L ≤ 512 en la entrada ONNX) |
| Tipos de cuantizacion | ONNX en fp16 (209 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Portugués (pt), variante brasileña |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX (model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo parte de neuralmind/bert-base-portuguese-cased (BERTimbau Base, 12 capas, 110 M de parámetros, vocabulario cased) y añade cinco cabezas lineales que operan sobre la representación del primer subtoken de cada palabra. La cabeza HEAD formula el parsing como una clasificación sobre la posición absoluta de la palabra padre (0 = raíz, 1..199 = índice de la palabra), lo que limita la longitud efectiva de frase a 200 palabras. LEMMA se modela como clasificación sobre 252 reglas de edición (caja, caracteres cortados del final y sufijo añadido), y FEATS sobre 174 conjuntos completos de rasgos morfológicos. La decodificación del árbol admite tres modos: voraz, Eisner (árbol proyectivo) y MST/Chu-Liu-Edmonds (árbol no proyectivo).

El entrenamiento se realizó sobre Porttinari-base (8.418 frases, split de la disertación), con LEMMA y FEATS procedentes de UD_Portuguese-Porttinari r2.18 alineado frase a frase. La búsqueda de hiperparámetros usa entrenamiento más validación, y el modelo final se entrena sobre el conjunto de entrenamiento. El objetivo es la suma de las entropías cruzadas de las cinco salidas. No se documentan en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF/DPO (no aplicable en un modelo de parsing).

## Capacidades

- Etiquetado morfosintáctico (UPOS) con 16 etiquetas sobre palabras ya tokenizadas.
- Lematización mediante clasificación de reglas de edición (252 reglas).
- Etiquetado de rasgos morfológicos completos (FEATS) sobre 174 conjuntos.
- Parsing de dependencias: predicción de cabeza (HEAD) y relación (DEPREL) con 44 etiquetas.
- Decodificación configurable: voraz, Eisner (proyectiva) o MST (no proyectiva).
- Salida en formato CoNLL-U mediante el método `to_conllu`.
- Inferencia en navegador mediante ONNX Runtime Web (WebGPU o WebAssembly).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un modelo de extracción de características y etiquetado de tokens.
- Capacidad multilingüe limitada al portugués brasileño.

## Casos de uso

- Anotación automática de corpus UD: el modelo genera directamente columnas CoNLL-U (FORM, LEMMA, UPOS, FEATS, HEAD, DEPREL) sobre texto previamente tokenizado, lo que acelera la creación de treebanks y corpus anotados en portugués.
- Preprocesamiento para pipelines de PLN: sirve como primer eslabón para análisis de sentimiento, extracción de relaciones o resolución de correferencia, aportando estructura sintáctica y lemas que mejoran las representaciones posteriores.
- Extracción de información y relaciones: la combinación de DEPREL y HEAD permite identificar sujetos, objetos y modificadores en frases portuguesas para construir tripletas o grafos de conocimiento.
- Análisis lingüístico y lexicografía: la lematización y el etiquetado FEATS facilitan estudios de frecuencia de lemas, variación morfológica y análisis de corpus académicos.
- Búsqueda y recuperación de información en portugués: la lematización permite normalizar consultas y documentos, mejorando la coincidencia entre formas flexionadas.
- Herramientas educativas de gramática: la salida CoNLL-U con dependencias y rasgos puede alimentar interfaces que expliquen la estructura gramatical de una frase al usuario.
- Despliegue en navegador sin servidor: la versión ONNX fp16 (209 MB) permite integrar el parser en aplicaciones web cliente mediante WebGPU o WebAssembly, sin enviar texto a un servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el test de Porttinari-base (1.683 frases, 33.580 palabras), con predicción en el primer subtoken de cada palabra:

| Decodificación | UPOS | LEMMA | FEATS | UAS | LAS |
|---|---|---|---|---|---|
| Voraz | 99,20 | 98,96 | 98,90 | 92,76 | 91,41 |
| Eisner | 99,20 | 98,96 | 98,90 | 94,18 | 92,77 |
| MST | 99,20 | 98,96 | 98,90 | 93,34 | 91,95 |

Evaluación oficial CoNLL 2018 (`conll18_ud_eval.py`) sobre la salida MST: UFeats 98,95 · AllTags 98,57 · Lemmas 98,96 · UAS 93,34 · LAS 92,11 · CLAS 89,47 · MLAS 86,55 · BLEX 87,94.

Comparativa dentro de la familia HubParser (test, decodificación Eisner; MLAS según evaluación oficial CoNLL 2018 sobre salida MST):

| Modelo | UPOS | LEMMA | FEATS | UAS | LAS | MLAS |
|---|---|---|---|---|---|---|
| HubParser-Base-L (este modelo) | 99,20 | 98,96 | 98,90 | 94,18 | 92,77 | 86,55 |
| HubParser-Base-B | 99,33 | 99,11 | 99,07 | 96,96 | 95,94 | 92,12 |
| HubParser-Large-L | 99,28 | 99,00 | 99,01 | 95,15 | 93,79 | 88,14 |
| HubParser-Large-B | 99,38 | 99,09 | 99,10 | 97,20 | 96,16 | 92,69 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB (109 M parámetros más activaciones); en fp16, en torno a 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo se justifican para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3050, RTX 4060, GTX 1660, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con `trust_remote_code=True` (PyTorch), ONNX Runtime Web (WebGPU/WebAssembly) para navegador, y ONNX Runtime en servidor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada. La versión ONNX fp16 difiere del modelo PyTorch en un máximo de 0,003 puntos porcentuales en el test completo, en cualquier métrica y decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | UAS / LAS (Porttinari test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HubParser-Base-L | 109,4 M | 512 subtokens (200 palabras) | 94,18 / 92,77 (Eisner) | MIT | Hugging Face + ONNX |
| HubParser-Base-B | No disponible | No disponible | 96,96 / 95,94 (Eisner) | MIT | Hugging Face |
| HubParser-Large-L | No disponible | No disponible | 95,15 / 93,79 (Eisner) | MIT | Hugging Face |
| HubParser-Large-B | No disponible | No disponible | 97,20 / 96,16 (Eisner) | MIT | Hugging Face |

No se dispone de datos de benchmarks de otros parsers UD para portugués en la información proporcionada, por lo que la comparación se limita a las variantes de la propia familia HubParser.

## Limitaciones y advertencias

- Requiere entrada ya tokenizada en palabras: no realiza segmentación de texto; el usuario debe proporcionar la lista de tokens.
- Límite de 200 palabras por frase por el diseño de la cabeza HEAD (clasificación sobre posición absoluta 0..199), y de 512 subtokens por la ventana del encoder.
- Solo portugués brasileño: no hay soporte multilingüe ni para otras variantes del portugués.
- No es un modelo generativo: no puede usarse para chat, generación de texto, código ni razonamiento; su uso está restringido a etiquetado y parsing.
- Riesgo de errores en frases con estructuras no proyectivas o muy largas; la decodificación Eisner impone proyectividad, y MST puede ser preferible en esos casos.
- Los resultados de benchmarks están declarados por el autor y marcados como `verified: false` en el model-index; no han sido verificados de forma independiente en la información disponible.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene revisar el código antes de desplegarlo en producción.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar el aviso de copyright y citar el trabajo original.
- No se documentan sesgos específicos ni tasas de alucinación (no aplica al no ser generativo), pero al ser un modelo entrenado sobre un corpus académico concreto puede reflejar las convenciones y limitaciones de Porttinari-base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/H2IA/HubParser-Base-L
- Modelo base: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Variante HubParser-Base-B: https://huggingface.co/H2IA/HubParser-Base-B
- Variante HubParser-Large-L: https://huggingface.co/H2IA/HubParser-Large-L
- Variante HubParser-Large-B: https://huggingface.co/H2IA/HubParser-Large-B
- Demo en navegador (Space): https://huggingface.co/spaces/H2IA/HubParser
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
