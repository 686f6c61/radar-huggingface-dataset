# ibrahima2222/mmbert-ade-extractor-base

## Resumen
`mmbert-ade-extractor-base` es un modelo de extraccion de entidades nombradas (NER) para el dominio biomedico, especializado en reconocer menciones de farmacos (`DRUG`) y efectos adversos (`ADVERSE_EFFECT`) en texto clinico en ingles. Lo publica el usuario `ibrahima2222` sobre el backbone `jhu-clsp/mmBERT-base` de 307,5 millones de parametros, con una ventana de contexto de 8.192 tokens (muy superior a los 512 tokens habituales en modelos tipo PubMedBERT).

Su proposito es servir de base para pipelines de farmacovigilancia: detectar relaciones farmaco-efecto adverso en informes, resumenes de historiales y literatura cientifica sin requerir datos clinicos restringidos. Se entrena exclusivamente con el corpus publico ADE-Corpus-v2 augmentado con frases biomedicas verificadas sin eventos adversos, con el objetivo explicito de reducir falsos positivos sobre texto clinico limpio.

Es relevante porque combina licencia Apache-2.0, salida en ONNX y compatibilidad con `transformers.js`, lo que permite despliegue tanto en servidor con GPU como en navegador o entornos ligeros en CPU. El modelo acaba de publicarse (26 de diciembre de 2026) y cuenta con 55 descargas, por lo que se trata de un lanzamiento muy reciente y con validacion externa limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (`mmBERT-base`) para token-classification |
| Parametros totales | 307.534.085 (307,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32 (ONNX) y QUInt8 (ONNX cuantizado, 309,3 MB) |
| Idiomas soportados | Ingles y multilingue (segun metadatos y tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (FP32 y QUInt8) |
| Pipeline | token-classification (NER) |
| Etiquetas de entidad | `DRUG`, `ADVERSE_EFFECT` |
| Tamano del repositorio | 2,2 GB |

## Arquitectura y entrenamiento
El modelo se construye sobre `jhu-clsp/mmBERT-base`, un encoder tipo ModernBERT con atencion aventuremente optimizada (segun la card, soporta contexto largo), afinado como clasificador de tokens con dos etiquetas de entidad: farmaco y efecto adverso. Con 307,5 M de parametros, ofrece una capacidad expresiva intermedia entre modelos BERT-base pedagogicos y modelos grandes de 7B o mas para tareas de extraccion de spans exactos.

El entrenamiento se realiza exclusivamente sobre el dataset publico `ade-benchmark-corpus/ade_corpus_v2` (concretamente `Ade_corpus_v2_drug_ade_relation`), complementado con frases biomedicas verificadas sin evento adverso y anotadas como "hard negatives". El autor declara explícitamente que no se usan datos clinicos restringidos. No se documenta en la informacion disponible si hubo RLHF, DPO, destilacion o datos sinteticos, ni el numero total de tokens de entrenamiento o la composicion detallada del dataset.

## Capacidades
- Extraccion de spans exactos de `DRUG` y `ADVERSE_EFFECT` en texto clinico en ingles.
- Clasificacion de tokens con `aggregation_strategy="simple"` y salida compatible con `pipeline("token-classification")`.
- Manejo de contexto largo: hasta 8.192 tokens, adecuado para informes o parrafos extensos.
- Inferencia en CPU y en navegador: exportacion ONNX (FP32 y QUInt8) y compatibilidad con `transformers.js`.
- Deteccion de multiples farmacos y efectos adversos en una misma sentencia (ejemplo de la card: carbamazepina con sindrome de Stevens-Johnson y hepatotoxicidad).
- Reduccion de falsos positivos sobre texto clinico sin eventos adversos gracias al entrenamiento con negativos duros.
- Capacidad multilingue declarada en etiquetas y metadatos, no detallada por idioma.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso
- Farmacovigilancia automatizada: extraer notificaciones de reacciones adversas a partir de informes de casos, textos de PubMed o informes de seguimiento farmacologico, usando la ventana de 8.192 tokens para procesar secciones enteras sin truncar.
- Deteccion de senales en literatura cientifica: procesar abstracts y resumenes de ensayos clinicos para construir graficos farmaco-efecto adverso de forma masiva, con bajo coste computacional al ser un encoder de 307 M.
- Sistema de alertas en historiales electronicos: integrar el modelo en un backend que consuma notas clinicas y marque combinaciones farmaco-efecto adverso candidatas para revision humana.
- Analisis de redes sociales y foros de pacientes: detectar menciones espontaneas de farmacos y sintomas adversos en multiples idiomas (segun la etiqueta multilingue) como senal temprana de seguridad.
- Procesamiento en cliente con `transformers.js`: ejecutar un extractor en una interfaz web de revision de textos biomedicos sin enviar datos a servidores, gracias a la exportacion ONNX cuantizada (309,3 MB).
- Enriquecimiento de bases de datos farmacologicas: poblar automaticamente campos de "reacciones adversas conocidas" a partir de corpus publicos y verificar contra ADE-Corpus-v2 antes de incorporar nuevas entradas.
- Pipelines de anotacion asistida: usar el modelo como preanotador en tareas de etiquetado manual, reduciendo el coste de un equipo de revisores en proyectos de farmacovigilancia.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre un split de test retenido de 1.140 frases (500 negativos duros sin evento adverso), medidos con `seqeval` en coincidencia exacta:

| Modelo | Entity F1 | DRUG F1 | ADVERSE_EFFECT F1 | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| `mmbert-ade-extractor-small` (141 M, 8k ctx, multilingue) | 0,7972 | 0,8550 | 0,7453 | 0,7776 | 0,8178 |
| `mmbert-ade-extractor-base` (307 M, 8k ctx, multilingue) | 0,7685 | 0,8456 | 0,6994 | 0,7362 | 0,8037 |
| BiomedBERT / PubMedBERT (110 M, 512 ctx, solo ingles) | 0,7992 | 0,8758 | 0,7316 | 0,7457 | 0,8609 |

Latencia y exportacion ONNX publicados por el autor (128 tokens, 4 hilos, CPU):

| Artefacto | Tamano | Paridad de tokens vs PyTorch | Latencia CPU |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 1230,7 MB | 100,00 % | 130,86 ms |
| `onnx/model_quantized.onnx` (QUInt8) | 309,3 MB | 99,32 % | 113,1 ms |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras tareas fuera de NER biomedical.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: entorno a 1,2-1,5 GB para los 307 M de parametros teniendo en cuenta activaciones de la ventana de 8k (estimacion; no publicada por el autor).
- VRAM para ONNX FP32: aproximadamente 1,2 GB de memoria de modelo mas activaciones (el archivo ocupa 1230,7 MB).
- VRAM/CPU para ONNX QUInt8: archivo de 309,3 MB, apto para CPUs sin GPU con latencias de 113 ms en 128 tokens a 4 hilos.
- GPU recomendadas: cualquier GPU consumer con al menos 3 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) puede ejecutar inferencia en FP16/INT8; en servidor, A100, H100 o L4 son opciones validas pero sobredimensionadas para 307 M.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o mas en cuantizacion INT8/FP16; en CPU mediante ONNX QUInt8.
- Opciones de despliegue: `transformers` (PyTorch/safetensors), `optimum`/ONNX Runtime, `transformers.js` en navegador. No se documenta integracion especifica con vLLM, llama.cpp, Ollama ni TGI (modelos encoder de clasificacion no son el caso habitual de estas herramientas).
- Latencia: 130,86 ms (FP32) y 113,1 ms (QUInt8) por 128 tokens en CPU a 4 hilos, segun la card. No se publica throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entity F1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `mmbert-ade-extractor-base` | 307 M | 8.192 | 0,7685 | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| `mmbert-ade-extractor-small` | 141 M | 8.192 | 0,7972 | no disponible (mismo autor) | Hugging Face |
| BiomedBERT / PubMedBERT (`microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext`) | 110 M | 512 | 0,7992 | no disponible en la info proporcionada | Hugging Face |

Nota: el modelo `small` (141 M) obtiene un Entity F1 ligeramente superior al `base` (0,7972 frente a 0,7685) en el split retenido, segun los propios datos del autor. PubMedBERT, pese a su menor tamano, obtiene un F1 comparable en este setup concreto, pero con un limite de contexto cuatro ordenes de magnitud menor (512 tokens) y solo en ingles.

## Limitaciones y advertencias
- Rendimiento relativo: el modelo `base` queda por debajo de su hermano `small` y de PubMedBERT en Entity F1 segun los datos del autor; conviene validar con el propio conjunto de datos antes de elegir el tamano.
- Riesgo de alucinacion: como todo NER, puede etiquetar como `DRUG` o `ADVERSE_EFFECT` terminos ambiguos o falsos positivos en texto clinico no representativo; se recomienda umbral de confianza y revision humana en entornos de seguridad.
- Sesgos: entrenado solo con ADE-Corpus-v2 (dominio biomedico en ingles y publico); puede presentar sesgos de dominio, geografia o tipo de farmacos subrepresentados.
- Idioma y contexto: aunque se declara multilingue, los ejemplos y el entrenamiento principal son en ingles; no hay evaluacion separada por idioma.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad regulatoria de cualquier aplicacion clinica.
- Datos sensibles: no se ha entrenado con datos clinicos restringidos, lo que reduce riesgo de fuga de informacion privada, pero tambien implica que el rendimiento en datos reales de hospital puede diferir del benchmark publico.
- Validacion externa limitada: el modelo se publico el 26 de diciembre de 2026 con 55 descargas y 0 likes; no hay evaluaciones independientes ni papers asociados en la informacion disponible.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento; solo devuelve spans etiquetados.

## Enlaces
- Hugging Face: https://huggingface.co/ibrahima2222/mmbert-ade-extractor-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano `small`: https://huggingface.co/ibrahima2222/mmbert-ade-extractor-small
- Clasificador de frases: https://huggingface.co/ibrahima2222/mmbert-adverse-drug-event-base
- Codigo reproducible: https://github.com/ibusnowden/cookbook
- Dataset: `ade-benchmark-corpus/ade_corpus_v2` (referenciado en la card)
