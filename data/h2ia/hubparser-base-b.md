# H2IA/HubParser-Base-B

## Resumen

HubParser-Base-B es un modelo de análisis sintáctico y morfológico completo de Universal Dependencies para portugués brasileño, desarrollado por H2IA. A partir de frases ya tokenizadas en palabras, predice de forma conjunta la categoría gramatical (UPOS), el lema (LEMMA), los rasgos morfológicos (FEATS), la cabeza sintáctica (HEAD) y la relación de dependencia (DEPREL), produciendo directamente una salida en formato CoNLL-U. Emplea como encoder BERTimbau Base (110 M de parámetros, 12 capas) y una cabeza biaffine inspirada en Dozat y Manning (2017).

El modelo forma parte de la familia HubParser, derivada de la disertación de maestría de Guilherme Dallmann Lima (PPGC/UFPel, 2026), y se entrenó sobre el corpus Porttinari-base. Su relevancia radica en que unifica en un solo pase tareas que tradicionalmente se resuelven con pipelines separados (etiquetado POS, lematización, rasgos morfológicos y parsing de dependencias), con resultados en el conjunto de test de Porttinari que superan a los de su variante con cabeza lineal (HubParser-Base-L) en todas las métricas reportadas.

La arquitectura sigue el patrón encoder transformer con cabeza biaffine, con un total de 110.296.986 parámetros según los pesos en safetensors. El modelo está publicado con licencia MIT, soporta únicamente portugués y se distribuye tanto en formato PyTorch (safetensors) como en ONNX en media precisión para ejecución en navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERTimbau Base) con cabeza biaffine |
| Parámetros totales | 110.296.986 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 subtokens (L ≤ 512 en la exportación ONNX) |
| Tipos de cuantización | FP16 (exportación ONNX `model_fp16.onnx`, 211 MB); no se documentan otras |
| Idiomas soportados | Portugués (pt, variante brasileña) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (FP16) |
| Modelo base | neuralmind/bert-base-portuguese-cased |
| Pipeline | token-classification |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo combina un encoder BERTimbau Base de 12 capas y 110 M de parámetros con una cabeza de parsing biaffine. UPOS, LEMMA y FEATS se resuelven mediante clasificadores lineales: LEMMA como clasificación sobre 252 reglas de edición (cambio de caja, caracteres recortados del final y sufijo añadido) y FEATS sobre 174 conjuntos completos de rasgos morfológicos. HEAD y DEPREL se calculan con puntuadores biaffines (Dozat y Manning, 2017) sobre MLPs de 500 dimensiones para el arco y 100 para la relación. La columna objetivo de HEAD es el primer subtoken de la palabra padre, y la raíz se representa con el token [CLS].

El entrenamiento se realizó sobre Porttinari-base (8.418 frases, con el split de la disertación), tomando LEMMA y FEATS de UD_Portuguese-Porttinari r2.18 alineado frase a frase. En inferencia se puede escoger entre decodificación voraz, Eisner (árbol proyectivo) o MST/Chu-Liu-Edmonds (árbol no proyectivo); UPOS, LEMMA y FEATS no dependen de la decodificación elegida. La predicción se realiza sobre el primer subtoken de cada palabra e incluye puntuación. El modelo requiere `trust_remote_code=True` por usar una clase propia.

## Capacidades

- Etiquetado UPOS (categoría gramatical universal) a nivel de palabra.
- Lematización mediante clasificación sobre 252 reglas de edición.
- Etiquetado de rasgos morfológicos FEATS sobre 174 conjuntos completos.
- Parsing de dependencias: predicción conjunta de HEAD y DEPREL.
- Tres modos de decodificación de árboles: voraz, Eisner y MST (no proyectivo).
- Salida directa en formato CoNLL-U mediante `model.to_conllu(parsed)`.
- Entrada de frases ya tokenizadas en palabras (columna FORM del CoNLL-U), con manejo de subtokens.
- Ejecución en navegador vía ONNX Runtime Web (WebGPU o WebAssembly), una frase por vez.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un modelo discriminativo de etiquetado.

## Casos de uso

- Anotación lingüística de corpus: el modelo genera árboles de dependencias y anotación morfológica completos en CoNLL-U sobre corpus en portugués brasileño, lo que permite acelerar la creación de treebanks y su revisión manual posterior.
- Enriquecimiento de pipelines de PLN: al predecir UPOS, LEMMA, FEATS, HEAD y DEPREL en un solo pase, sustituye la concatenación de un etiquetador POS, un lematizador y un parser separados, reduciendo latencia y errores de propagación entre etapas.
- Extracción de relaciones y análisis de sentimiento basado en sintaxis: las dependencias (sujeto, objeto, modificadores) permiten construir reglas o características sintácticas para extraer opiniones y entidades en reseñas y textos de opinión en portugués.
- Búsqueda y recuperación de información: la lematización y el análisis de dependencias facilitan la normalización de consultas y la expansión por lemas en motores de búsqueda sobre documentación en portugués.
- Procesamiento de lenguaje natural educativo: la salida CoNLL-U con etiquetas UD es directamente utilizable en herramientas de enseñanza de gramática y en anotadores didácticos.
- Aplicaciones web sin servidor: la exportación ONNX FP16 (211 MB) permite ejecutar el parser íntegramente en el navegador con WebGPU o WebAssembly, útil para demos, herramientas de anotación offline y entornos con restricciones de privacidad.
- Preprocesamiento para sistemas downstream: los árboles generados pueden alimentar modelos de resumen, traducción o generación aumentada con estructura sintáctica en portugués.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test de Porttinari-base (1.683 frases, 33.580 palabras), decodificación Eisner:

| Métrica | Valor |
|---|---|
| UPOS accuracy | 99,33 |
| LEMMA accuracy | 99,11 |
| FEATS accuracy | 99,07 |
| UAS (Eisner) | 96,96 |
| LAS (Eisner) | 95,94 |

Resultados por decodificación:

| Decodificación | UPOS | LEMMA | FEATS | UAS | LAS |
|---|---|---|---|---|---|
| Voraz | 99,33 | 99,11 | 99,07 | 96,87 | 95,87 |
| Eisner | 99,33 | 99,11 | 99,07 | 96,96 | 95,94 |
| MST | 99,33 | 99,11 | 99,07 | 96,89 | 95,88 |

Evaluación oficial CoNLL 2018 (`conll18_ud_eval.py`) sobre la salida MST: UFeats 99,11 · AllTags 98,79 · Lemmas 99,11 · UAS 96,89 · LAS 96,01 · CLAS 93,93 · MLAS 92,12 · BLEX 92,53.

Comparativa dentro de la familia HubParser en el test de Porttinari (decodificación Eisner; MLAS según evaluación oficial CoNLL 2018 sobre salida MST):

| Modelo | UPOS | LEMMA | FEATS | UAS | LAS | MLAS |
|---|---|---|---|---|---|---|
| HubParser-Base-L | 99,20 | 98,96 | 98,90 | 94,18 | 92,77 | 86,55 |
| HubParser-Base-B (este modelo) | 99,33 | 99,11 | 99,07 | 96,96 | 95,94 | 92,12 |
| HubParser-Large-L | 99,28 | 99,00 | 99,01 | 95,15 | 93,79 | 88,14 |
| HubParser-Large-B | 99,38 | 99,09 | 99,10 | 97,20 | 96,16 | 92,69 |

No se han publicado resultados de benchmarks frente a modelos externos a la familia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos, con un consumo total que depende de la longitud de la frase y del tamaño de lote; en la práctica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en ONNX FP16: unos 0,2 GB de pesos (211 MB), ejecutable en CPU vía WebAssembly o en GPU vía WebGPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y quedan sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en hardware integrado mediante ONNX Runtime.
- Opciones de despliegue: PyTorch con `transformers` y `trust_remote_code=True`, ONNX Runtime (Web, CPU o GPU) para la exportación FP16, y contenedores de inferencia estándar de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor indica que la versión FP16 difiere del modelo PyTorch en un máximo de 0,000 puntos porcentuales en cualquier métrica y decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | UAS / LAS (Porttinari) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HubParser-Base-B | 110 M | 512 subtokens | 96,96 / 95,94 (Eisner) | MIT | Hugging Face, ONNX |
| HubParser-Base-L | 110 M | 512 subtokens | 94,18 / 92,77 (Eisner) | MIT | Hugging Face |
| HubParser-Large-B | no disponible | 512 subtokens | 97,20 / 96,16 (Eisner) | MIT | Hugging Face |
| HubParser-Large-L | no disponible | 512 subtokens | 95,15 / 93,79 (Eisner) | MIT | Hugging Face |

No se dispone de comparación con parsers de dependencias externos (por ejemplo, modelos de UDPipe o Stanza para portugués) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta portugués brasileño; no está entrenado ni evaluado en otras lenguas ni en variantes europeas del portugués.
- Requiere frases ya tokenizadas en palabras; no realiza segmentación de texto ni tokenización de oraciones por sí mismo.
- La longitud de entrada está limitada a 512 subtokens, por lo que frases muy largas deben dividirse o truncarse.
- Requiere `trust_remote_code=True` y una clase propia del repositorio, lo que añade riesgo de seguridad y dependencia del código del autor.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); no se han contrastado de forma independiente.
- El entrenamiento se realizó sobre un único corpus (Porttinari-base, 8.418 frases), por lo que el rendimiento puede degradarse en dominios con convenciones de anotación distintas.
- Al ser un modelo discriminativo de etiquetado, no genera texto y no debe usarse para tareas generativas; no dispone de tool calling ni capacidades de agente.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base BERTimbau y del corpus Porttinari para usos derivados.
- El modelo puede heredar sesgos del corpus de entrenamiento en la anotación de construcciones ambiguas o poco representadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/H2IA/HubParser-Base-B
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- HubParser-Base-L: https://huggingface.co/H2IA/HubParser-Base-L
- HubParser-Large-L: https://huggingface.co/H2IA/HubParser-Large-L
- HubParser-Large-B: https://huggingface.co/H2IA/HubParser-Large-B
- Demo en el navegador (Space): https://huggingface.co/spaces/H2IA/HubParser
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
