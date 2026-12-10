# KETI-NLP/gemma4-31b-visual-critic

## Resumen

`gemma4-31b-visual-critic` es un modelo multimodal de tipo vision-language desarrollado por KETI-NLP como un ajuste fino (fine-tuning) de `google/gemma-4-31B-it`. Su funcion no es la generacion libre de descripciones, sino la auditoria y verificacion de registros visuales estructurados: recibe una imagen junto con un registro candidato (observaciones, interpretaciones y texto visible) y clasifica cada elemento como correcto, corregible quirurgicamente, reclasificable o alucinacion a eliminar. Esta especializado en deteccion de alucinaciones visuales y en verificacion de OCR verbatim en coreano e ingles.

El modelo se presenta como pieza central de un pipeline de verificacion en dos etapas (Dual-Auditor) junto con el captioner `KETI-NLP/qwen38-vision-captioner-lora`, cruzando el texto visible contra testigos OCR dedicados (PaddleOCR korean_PP-OCRv5 y EasyOCR). Con 31.273 millones de parametros en `bfloat16` y pesos fusionados (merged weights), esta pensado para despliegue en servidor mediante vLLM con una longitud maxima de contexto de 32.768 tokens y hasta 7 imagenes por prompt.

Su relevancia radica en que aborda un problema concreto de produccion: la contaminacion de datasets y pipelines de captioning por alucinaciones y errores de OCR. Segun las metricas reportadas por el autor, su incorporacion reduce la tasa de falso contenido (`cf`) entre un 21% y un 36% y eleva la precision de QA entre 4,5 y 14,6 puntos porcentuales en los conjuntos de evaluacion coreano e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), fine-tune de `google/gemma-4-31B-it` |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (`max_model_len` en la configuracion de vLLM) |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | gemma (Google Gemma Terms of Use) |
| Formato de pesos | safetensors (pesos fusionados, merged weights) |
| Imagenes por prompt | hasta 7 (`limit_mm_per_prompt={"image": 7}`) |
| Tamano del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un transformer multimodal instruction-tuned de 31B parametros que procesa entradas de imagen y texto. KETI-NLP ha realizado un fine-tuning sobre esa base y ha publicado los pesos fusionados en `bfloat16`, de modo que no requiere cargar adaptadores LoRA por separado. La tarea de entrenamiento es de verificacion estructurada: el modelo aprende a emitir etiquetas de decision (`keep`, `fix`, `move_to_interpretation`, `drop` para observaciones; `keep`, `fix`, `mark_unreadable`, `drop` para texto visible) y a marcar imagenes de alta disputa (`cascade_flagged`).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el ajuste. La innovacion tecnica destacable no esta en la arquitectura sino en el diseno del pipeline: verificacion contra multiples testigos OCR (PaddleOCR korean_PP-OCRv5 y EasyOCR), clasificacion de disputas para fallback opcional a modelos frontier y una metrica compuesta (`Net`) que combina fidelidad (`cf`) con precision de QA y OCR. El repositorio asociado `KETI-NLP/visual-caption-distill` contiene el codigo del pipeline de destilacion y verificacion.

## Capacidades

- Verificacion de observaciones visuales estructuradas: clasifica cada observacion candidata como `keep`, `fix`, `move_to_interpretation` o `drop`.
- Deteccion de alucinaciones visuales: identifica objetos, conteos y relaciones espaciales inexistentes o incorrectos en el registro candidato.
- Auditoria de OCR verbatim: valida cadenas de texto visible en coreano e ingles, con etiquetas `keep`, `fix`, `mark_unreadable` y `drop`.
- Correccion quirurgica: aplica correcciones puntuales sobre el registro en lugar de reescribirlo por completo.
- Cruce con testigos OCR dedicados: contrasta el texto visible contra PaddleOCR korean_PP-OCRv5 y EasyOCR.
- Marcado de casos de alta disputa (`cascade_flagged`) para fallback opcional a modelos frontier.
- Procesamiento multimodal multi-imagen: hasta 7 imagenes por prompt.
- Soporte bilingue coreano-ingles en la tarea de verificacion.
- Integracion con vLLM y con el ecosistema `transformers`.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Limpieza de datasets de captioning: el modelo audita registros visuales generados por captioners automaticos y elimina alucinaciones antes de incorporarlos a un corpus de entrenamiento, reduciendo la contaminacion en datasets multimodales a gran escala.
- Verificacion de pipelines OCR en produccion: para digitalizacion de documentos coreanos o ingleses, el modelo marca cadenas ilegibles o erroneas (`mark_unreadable`, `fix`) y permite corregir la salida OCR antes de indexarla.
- Control de calidad en accesibilidad: genera y valida descripciones alternativas de imagenes para plataformas web, descartando afirmaciones no sustentadas por la imagen antes de publicarlas.
- Auditoria de salidas de asistentes multimodales: actua como critico de segunda etapa sobre las respuestas de un VLM principal, marcando observaciones no verificables y derivando los casos disputados a revision humana o a un modelo frontier.
- Extraccion de texto de documentos escaneados con validacion: combinado con el captioner companion, produce registros estructurados de documentos (observaciones, interpretaciones y texto visible) con verificacion cruzada de OCR.
- Moderacion y verificacion de contenido visual en e-commerce: comprueba que las fichas de producto describen objetos y textos reales de la imagen (etiquetas, tallas, marcas) y detecta descripciones erroneas.
- Investigacion en evaluacion de alucinaciones: sirve como componente de referencia para medir y comparar tasas de fidelidad (`cf`) de distintos captioners en conjuntos como `kor120` y `en120`.

## Benchmarks y rendimiento

Resultados reportados por el autor del modelo (metrica `Net` compuesta; `cf` = tasa de falso contenido; QA y OCR P en porcentaje):

| Benchmark | Estudiante solo (1-pass) | + visual-critic (+ OCR dedicado en KOR) | Delta |
|---|---|---|---|
| `kor120` (`kor-v9-sft`, n=120) | Net 13,58 (cf=1,36; QA 85,5%; OCR P 88,4%) | Net 14,99 (74,0% frontier; cf=1,07; QA 92,8%; OCR P 92,8%) | +1,41 Net; -21% cf; +7,2 pp QA |
| `kor120 doc` (n=30) | Net 14,20 (cf=1,37; QA 91,1%) | Net 15,27 (95,6% frontier; cf=1,07; QA 95,6%) | +1,07 Net; +4,5 pp QA |
| `en120` (`en-v7-final`, n=115) | Net 12,87 (cf=2,03; QA 76,0%) | Net 15,87 (91,5% frontier; cf=1,29; QA 90,7%) | +3,00 Net; -36% cf; +14,6 pp QA |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 62,6 GB solo para pesos, mas overhead de KV cache y procesamiento de imagenes; en la practica se recomienda un nodo con 80 GB o mas de VRAM.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU (por ejemplo, 2x A100 40 GB con tensor parallelism). No cabe en GPU de consumo individual en `bfloat16`.
- GPU de consumo: no disponible en cuantizaciones publicadas; el autor solo distribuye pesos en `bfloat16`, por lo que no se documenta un camino viable en RTX 4090 (24 GB) u otras consumer GPU.
- Opciones de despliegue: vLLM es la via documentada (`LLM(..., dtype="bfloat16", max_model_len=32768, trust_remote_code=True, limit_mm_per_prompt={"image": 7})`); tambien es compatible con `transformers`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El pipeline completo requiere ademas ejecutar los testigos OCR (PaddleOCR korean_PP-OCRv5 y EasyOCR) y, opcionalmente, el captioner companion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `KETI-NLP/gemma4-31b-visual-critic` | 31,3B | 32.768 | Critico de alucinaciones visuales y OCR | gemma | Hugging Face (repo de 62,6 GB) |
| `google/gemma-4-31B-it` (base) | 31B | no disponible | VLM generalista instruction-tuned | gemma | Hugging Face |
| `KETI-NLP/qwen38-vision-captioner-lora` (companion) | no disponible | no disponible | Captioner visual (LoRA) | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros criticos de alucinaciones visuales en la informacion proporcionada; la comparacion con el modelo base se limita a la tarea especializada y a los deltas medidos en el pipeline.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (verificacion de registros visuales); no es un VLM generalista y su uso fuera de ese rol puede degradar la calidad de las respuestas.
- Idiomas cubiertos limitados a coreano e ingles; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion residual: el propio modelo se evalua con una tasa de falso contenido (`cf`) de 1,07 a 1,29 tras la verificacion, no cero; el autor recomienda fallback a modelos frontier en el 18-19% de imagenes dificiles marcadas como `cascade_flagged`.
- La dependencia de testigos OCR externos (PaddleOCR, EasyOCR) implica que los errores de esos sistemas pueden propagarse al veredicto del critico.
- Licencia Gemma: el uso comercial esta sujeto a los Google Gemma Terms of Use, que imponen obligaciones de atribucion y restricciones de uso aceptable; es necesario revisarlas antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros; las metricas reportadas proceden exclusivamente del autor.
- Requiere hardware de gama alta (80 GB de VRAM o multi-GPU) y no se publican cuantizaciones que permitan despliegue en consumer GPU.
- No se documentan evaluaciones de sesgo, robustez ante imagenes adversariales ni comportamiento en dominios distintos de documentos y captioning.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KETI-NLP/gemma4-31b-visual-critic
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Captioner companion (Dual-LoRA): https://huggingface.co/KETI-NLP/qwen38-vision-captioner-lora
- Codigo y pipeline de verificacion: https://github.com/KETI-NLP/visual-caption-distill
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
