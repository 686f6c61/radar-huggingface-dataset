# guilhermedallm4/HubParser-Large-L

## Resumen

HubParser-Large-L es un modelo de análisis sintáctico y morfológico completo para portugués brasileño, construido sobre el encoder BERTimbau Large (24 capas, 335 millones de parámetros) con cabezas lineales independientes para cinco tareas de Universal Dependencies. A partir de frases ya tokenizadas en palabras, predice de forma conjunta la categoría gramatical (UPOS), el lema, los rasgos morfológicos (FEATS), la cabeza sintáctica (HEAD) y la relación de dependencia (DEPREL). Lo desarrolla Guilherme Dallmann Lima en el marco de su disertación de máster en el PPGC de la UFPel (2026), y forma parte de la familia HubParser de cuatro variantes.

El modelo resuelve un problema clásico de la lingüística computacional con un enfoque unificado: en lugar de encadenar tagger, lematizador y parser por separado, entrena las cinco tareas simultáneamente sobre el corpus Porttinari-base. La variante "L" se refiere al cabezote Linear, frente al Biaffine de las variantes "B" de la misma familia. Con 335.099.566 parámetros y un repositorio de 2 GB, es un modelo de tamaño medio-alto que cabe con holgura en GPUs de consumo cuando se cuantiza o se usa la exportación ONNX fp16 de 639 MB.

Su relevancia actual radica en que ofrece un parser UD completo en portugués con licencia MIT, decodificación configurable (greedy, Eisner proyectivo o MST no proyectivo) y despliegue tanto en servidor con Transformers como íntegramente en navegador mediante ONNX Runtime Web y WebGPU, lo que facilita su integración en herramientas de anotación y pipelines lingüísticos sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau Large) con cinco cabezas lineales de clasificación por subtoken |
| Parametros totales | 335.099.566 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite de entrada, L ≤ 512 en la exportacion ONNX) |
| Tipos de cuantizacion | FP16 (exportacion ONNX oficial, 639 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | Portugues (variedad brasilena) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model_fp16.onnx), PyTorch (pt) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-only: un BERTimbau Large de 24 capas y 335 millones de parámetros que actúa como extractor de representaciones, sobre el que se montan cinco clasificadores lineales que operan sobre el primer subtoken de cada palabra. La cabeza HEAD es una clasificación sobre la posición absoluta de la palabra padre (0 para la raíz, 1 a 199 para el índice de palabra), la cabeza LEMMA clasifica sobre 252 reglas de edición (caja, caracteres recortados del final y sufijo añadido) y la cabeza FEATS clasifica sobre 174 conjuntos completos de rasgos morfológicos. La decodificación del árbol sintáctico se selecciona en inferencia entre greedy, Eisner (árbol proyectivo) y MST/Chu-Liu-Edmonds (árbol no proyectivo).

El entrenamiento se realizó sobre Porttinari-base (8.418 frases, split de la disertación), con LEMMA y FEATS procedentes de UD_Portuguese-Porttinari r2.18 alineados frase a frase. El objetivo es la suma de las entropías cruzadas de las cinco tareas, y la búsqueda de hiperparámetros emplea entrenamiento más validación, mientras que el modelo final se entrena únicamente sobre el conjunto de entrenamiento. Las cuatro variantes de la familia (Base-L, Base-B, Large-L, Large-B) comparten el mismo protocolo, lo que permite aislar el efecto del tamaño del encoder y del tipo de cabezote.

## Capacidades

- Etiquetado morfosintáctico completo: predicción conjunta de UPOS, lema, rasgos morfológicos (FEATS), cabeza y relación de dependencia en una sola pasada.
- Análisis de dependencias proyectivo y no proyectivo mediante decodificación Eisner o MST/Chu-Liu-Edmonds, seleccionable en inferencia.
- Lematización basada en 252 reglas de edición, lo que evita depender de un lexicón externo.
- Salida directa en formato CoNLL-U mediante el método `to_conllu`, lista para herramientas de anotación estándar.
- Acceso programático a las listas de etiquetas a través de `model.config.upos_labels`, `deprel_labels`, `lemma_rules` y `feats_labels`.
- Ejecución en navegador con ONNX Runtime Web sobre WebGPU o WebAssembly, con precisión fp16.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; es un modelo especializado de extracción de estructuras lingüísticas.

## Casos de uso

- Anotación lingüística de corpus: el modelo genera árboles UD completos en formato CoNLL-U sobre textos tokenizados, lo que permite construir corpus anotados sintácticamente de forma automática y revisar después solo las discrepancias. Es adecuado por su LAS de 93,79 en Eisner sobre el test de Porttinari.
- Enseñanza de gramática asistida por ordenador: dado que devuelve UPOS, lema, rasgos y relaciones de dependencia, se puede usar para resaltar funciones sintácticas (sujeto, objeto, modificadores) en ejercicios interactivos de lengua portuguesa.
- Preprocesamiento para sistemas de PLN downstream: los lemas y las relaciones de dependencia sirven como entrada a pipelines de extracción de información, resolución de correferencia o análisis de sentimiento basado en aspectos en portugués.
- Búsqueda y recuperación de información en portugués: la lematización y el etiquetado de rasgos permiten normalizar consultas y documentos antes de indexar, mejorando la coincidencia morfológica en motores de búsqueda especializados.
- Herramientas de escritura y corrección gramatical: la combinación de UPOS, FEATS y DEPREL permite detectar concordancias incorrectas o dependencias mal formadas en textos redactados por usuarios.
- Despliegue en aplicaciones web sin backend: la exportación ONNX fp16 de 639 MB y el Space HubParser demuestran que el modelo puede ejecutarse íntegramente en el navegador con WebGPU, lo que habilita herramientas de análisis sintáctico offline y con privacidad de datos.
- Análisis de discurso y estudios diacrónicos: al procesar grandes volúmenes de texto con un parser determinista y ligero, se pueden extraer patrones sintácticos agregados para investigación lingüística o sociolingüística.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test de Porttinari-base (1.683 frases, 33.580 palabras), con predicción en el primer subtoken de cada palabra y puntuación incluida. Los valores no están verificados de forma independiente.

| Decodificacion | UPOS | LEMMA | FEATS | UAS | LAS |
|---|---|---|---|---|---|
| Gulosa | 99,28 | 99,00 | 99,01 | 93,88 | 92,59 |
| Eisner | 99,28 | 99,00 | 99,01 | 95,15 | 93,79 |
| MST | 99,28 | 99,00 | 99,01 | 94,42 | 93,10 |

Evaluación oficial CoNLL 2018 (`conll18_ud_eval.py`) sobre la salida MST: UFeats 99,05 · AllTags 98,71 · Lemmas 99,00 · UAS 94,42 · LAS 93,23 · CLAS 90,71 · MLAS 88,14 · BLEX 89,20.

Comparación dentro de la familia HubParser en el test de Porttinari (decodificación Eisner; MLAS según evaluación oficial CoNLL 2018 sobre salida MST):

| Modelo | UPOS | LEMMA | FEATS | UAS | LAS | MLAS |
|---|---|---|---|---|---|---|
| HubParser-Base-L | 99,20 | 98,96 | 98,90 | 94,18 | 92,77 | 86,55 |
| HubParser-Base-B | 99,33 | 99,11 | 99,07 | 96,96 | 95,94 | 92,12 |
| HubParser-Large-L (este modelo) | 99,28 | 99,00 | 99,01 | 95,15 | 93,79 | 88,14 |
| HubParser-Large-B | 99,38 | 99,09 | 99,10 | 97,20 | 96,16 | 92,69 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB solo para pesos (335 millones de parámetros), más activaciones y memoria del tokenizador; en la práctica, entre 2 y 3 GB para frases de longitud moderada.
- VRAM estimada en FP16: alrededor de 0,7 GB para pesos, con un total práctico por debajo de 2 GB.
- La exportación ONNX fp16 ocupa 639 MB, lo que permite ejecución en CPU (WebAssembly) y en GPU integrada o dedicada vía WebGPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Cabe en GPUs de consumo de gama media y baja.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requerido por la clase personalizada), ONNX Runtime Web en navegador, y exportación a ONNX para servidores con ONNX Runtime. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para un encoder de clasificación de tokens.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo indica que la versión fp16 difiere del modelo en PyTorch en un máximo de 0,009 puntos porcentuales en cualquier métrica y decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LAS (test Porttinari) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HubParser-Large-L | 335 M | 512 | 93,79 (Eisner) | MIT | Hugging Face, ONNX, Space |
| HubParser-Large-B | no disponible (mismo encoder BERTimbau Large) | 512 | 96,16 (Eisner) | MIT | Hugging Face |
| HubParser-Base-L | no disponible (encoder BERTimbau Base) | 512 | 92,77 (Eisner) | MIT | Hugging Face |
| HubParser-Base-B | no disponible (encoder BERTimbau Base) | 512 | 95,94 (Eisner) | MIT | Hugging Face |

Dentro de la misma familia, el cabezote Biaffine (B) supera sistemáticamente al Linear (L) en UAS y LAS con independencia del tamaño del encoder: Large-B alcanza 97,20 UAS y 96,16 LAS frente a 95,15 y 93,79 de Large-L. El aumento de Base a Large aporta mejoras moderadas en el cabezote Linear (de 92,77 a 93,79 LAS) y más modestas en el Biaffine (de 95,94 a 96,16). No se dispone de datos de comparación con otros parsers UD para portugués en la información proporcionada.

## Limitaciones y advertencias

- Solo admite portugués brasileño; no se ha entrenado ni evaluado en portugués europeo ni en otros idiomas.
- La entrada debe estar ya tokenizada en palabras (columna FORM del CoNLL-U); no realiza segmentación de frases ni tokenización.
- La longitud máxima de entrada es de 512 subtokens, lo que limita el procesamiento de frases muy largas en una sola pasada.
- La cabeza HEAD clasifica sobre posiciones absolutas de hasta 200 palabras (clase 0 para la raíz, 1 a 199 para índices de palabra), lo que restringe la longitud efectiva de las oraciones analizables.
- Requiere `trust_remote_code=True` por el uso de una clase personalizada, lo que implica ejecutar código del repositorio y debe revisarse antes de usarlo en producción.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Riesgo de alucinación estructural: al ser un clasificador, puede producir árboles sintácticamente plausibles pero incorrectos en construcciones ambiguas, anidadas o con errores ortográficos; conviene validar la salida en dominios alejados del corpus de entrenamiento.
- Sesgos potenciales derivados del corpus Porttinari-base, de temática y registro acotados; el rendimiento puede degradarse en lenguaje informal, redes sociales o textos técnicos especializados.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar el aviso de copyright y citar el trabajo original en publicaciones.
- No dispone de soporte para tool calling, agentes, visión ni audio, por lo que no debe emplearse fuera de tareas de etiquetado y análisis lingüístico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guilhermedallm4/HubParser-Large-L
- Modelo base BERTimbau Large: https://huggingface.co/neuralmind/bert-large-portuguese-cased
- Space HubParser (ejecución en navegador): https://huggingface.co/spaces/H2IA/HubParser
- HubParser-Base-L: https://huggingface.co/H2IA/HubParser-Base-L
- HubParser-Base-B: https://huggingface.co/H2IA/HubParser-Base-B
- HubParser-Large-B: https://huggingface.co/H2IA/HubParser-Large-B
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
