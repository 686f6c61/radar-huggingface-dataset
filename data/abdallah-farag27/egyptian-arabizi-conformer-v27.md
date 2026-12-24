# Abdallah-farag27/egyptian-arabizi-conformer-v27

## Resumen
El egyptian-arabizi-conformer-v27 es un sistema seq2seq, entrenado desde cero, que translitera texto en arabizi egipcio (franco-arabe, escritura latina con numerales foneticos como 2, 3, 5, 7, 8, 9) a escritura arabe egipcia. Lo desarrolla Abdallah-farag27 junto con el equipo "Super Awesome Team 13" de la Facultad de Ingenieria de la Universidad de Cairo, como proyecto de PLN del curso Fall 2026.

El sistema combina un encoder Conformer de 8 capas con un decoder Pre-LN de 4 capas (74,57M de parametros) y un modelo de lenguaje causal de 8 capas y 25M de parametros que se usa para el reranking de hipotesis de beam search. Se entreno estrictamente con el corpus de la competicion (542.947 pares), sin datos externos ni pesos preentrenados, e incorpora una condicionacion de estilo documental (`CaseDoc214`) para manejar prosa coloquial egipcia, citas en arabe estandar moderno y siglas latinas.

Su relevancia radica en atacar un hueco poco cubierto por los modelos multilingues genericos: la transliteracion fiel de arabizi egipcio, una convencion extendida en redes sociales que los tokenizadores habituales apenas modelan. El repositorio ocupa 0,5 GB e incluye pesos ONNX y checkpoints `.pt` autocontenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq Conformer (encoder 8 capas + decoder Pre-LN SDPA 4 capas) con condicionacion `CaseDoc214`, mas LM causal Pre-LN de 8 capas para reranking |
| Parametros totales | 74,57M (transliterador `v27_full100_p7.pt`) + 25,0M (LM `best_egyptian_causal_lm_phase2.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | `max_len=1024` en el LM causal; el reranking usa hasta 360 tokens de parrafo previo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arz (arabe egipcio), ar (arabe estandar) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch autocontenido con tokenizer SentencePiece BPE-6k embebido), ONNX |

## Arquitectura y entrenamiento
El transliterador emplea un encoder Conformer de 8 capas y un decoder Pre-LN con atencion SDPA de 4 capas, con tokenizador SentencePiece BPE de 6.000 vocabulario. Sobre el modelo base se anade `CaseDoc214`: embeddings residuales de capitalizacion con inicializacion a cero (4 etiquetas) mas una MLP de estilo documental de 214 dimensiones, que condiciona la salida al registro del documento completo y permite alternar entre prosa coloquial egipcia, citas en MSA y acronimos latinos (`AI`, `NLP`, `API`) en un mismo texto.

El entrenamiento se realizo integramente desde cero sobre 542.947 pares del corpus de la competicion, sin datos externos ni pesos preentrenados. El LM causal auxiliar (8 capas, `max_len=1024`, PPL 49,39 en la auditoria) se usa para rerankear las top-k hipotesis de beam search con hasta 360 tokens de contexto de parrafo arabe precedente. El sistema preserva los numerales foneticos del arabizi (`2, 3, 5, 7, 8, 9`) mientras convierte cantidades numericas independientes a digitos arabes orientales (`٠-٩`) y signos de porcentaje arabes (`٪`). No se indica en la informacion disponible si hubo RLHF o DPO.

## Capacidades
- Transliteracion/translation de arabizi egipcio (franco-arabe) a escritura arabe egipcia.
- Tratamiento diferenciado de numerales foneticos frente a cantidades numericas (conversion a digitos arabes orientales y `٪`).
- Condicionacion por estilo documental (`CaseDoc214`) para mezclar coloquial egipcio, MSA y acronimos latinos.
- Reranking neuronal con contexto de parrafo (hasta 360 tokens) mediante LM causal.
- Generacion de texto multi-frase en arabe egipcio mediante el LM de fase 2.
- Decodificacion por beam search configurable (`beam_width`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso
- Normalizacion de redes sociales: convertir comentarios y publicaciones escritas en arabizi a escritura arabe para indexacion, busqueda y moderacion de contenido automatizada, aprovechando el condicionamiento de estilo para mezclar registro coloquial con citas formales.
- Subtitulado y transcripcion de contenido egipcio: transliterar transcripciones de audio o subtitulos escritos en franco-arabe a arabe estandarizado para archivo o accesibilidad.
- Construccion de corpus paralelos: generar pares arabizi-arabe a escala para entrenar modelos de traduccion o de normalizacion ortografica en arabe egipcio.
- Sistemas de atencion al cliente en dialecto egipcio: normalizar las entradas del usuario escritas en arabizi antes de pasarlas a un pipeline de NLU o a un modelo de respuesta, para no perder a los usuarios que escriben en esta convencion.
- Extraccion de informacion de documentos mixtos: procesar textos que mezclan arabizi, MSA entre comillas y acronimos latinos, usando `CaseDoc214` para mantener coherencia de estilo en la salida.
- Preservacion linguistica: digitalizar material escrito en franco-arabe y convertirlo a escritura arabe para su conservacion y estudio.
- Generacion de texto en arabe egipcio multi-frase: con el LM causal de fase 2 (PPL 49,39), producir parrafos coherentes de varias frases para prototipos o aumentacion de datos.

## Benchmarks y rendimiento
Si hay datos de la auditoria interna del autor:

| Modelo / tarea | Metrica | Valor |
|---|---|---|
| `v27_full100_p7.pt` (transliterador) | CER (480 documentos) | 2,1765 % |
| `v27_full100_p7.pt` (transliterador) | WER (480 documentos) | 6,8126 % |
| `best_egyptian_causal_lm_phase2.pt` (LM) | Perplejidad (PPL) | 49,39 |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K, BLEU, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el transliterador (74,57M) en FP32 ocupa unos 300 MB de pesos; el LM (25M) unos 100 MB. Con ambos cargados en FP32, el total ronda 0,4 GB de pesos antes de considerar activaciones y el reranking.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en RTX 3090, RTX 4090, RTX 3060 (12 GB) y GPUs de gama media, y probablemente incluso en inferencia CPU dado el tamano (no disponible dato medido).
- Opciones de despliegue: PyTorch con el script `inference.py` (`ArabiziTransliterator`), exportacion ONNX (el repo incluye tags `onnx`), y `huggingface_hub` para la descarga. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| egyptian-arabizi-conformer-v27 | 74,57M (+25M LM) | 1024 (LM); 360 tokens de contexto en reranking | Arabizi -> arabe egipcio | MIT | Hugging Face (autoalojado) |
| Modelos NLLB-200 (Meta) | 300M–54B | 512–1024 | Traduccion multilingue (no arabizi) | CC-BY-NC | Hugging Face |
| Modelos GAZELLE (traduccion dialectal arabe) | no disponible | no disponible | Arabe estandar/dialecto | no disponible | Investigacion |
| Otros sistemas de transliteracion arabizi del repo | no disponible | no disponible | Arabizi -> arabe | MIT | Hugging Face |

No se han publicado comparaciones oficiales en la informacion disponible. Cualquier comparativa con modelos genericos de traduccion (NLLB, mT5, Aya, etc.) debe validarse experimentalmente contra este corpus, ya que ninguno modela de forma especifica la convencion arabizi.

## Limitaciones y advertencias
- Sin datos externos ni pesos preentrenados: el sistema depende del dominio del corpus de 542.947 pares; su generalizacion fuera de ese dominio no esta documentada.
- Riesgo de alucinacion o de transliteracion erratica en arabizi ambiguo (por ejemplo, numerales que pueden leerse como foneticos o como cantidades), aunque el sistema aplica heuristica para diferenciarlos.
- Solo cubre arabe egipcio (`arz`) y arabe estandar (`ar`); no hay evidencia de otras variedades arabes ni de otros idiomas.
- El condicionamiento `CaseDoc214` presupone un documento de contexto; en entradas muy cortas o aisladas el beneficio del estilo documental puede no materializarse.
- Licencia MIT: permite uso comercial, pero conviene verificar la procedencia del corpus de la competicion para uso de produccion.
- Proyecto academico con 0 descargas y 0 likes en el momento de la ficha: no hay validacion independiente de la comunidad.
- No se documentan tecnicas de mitigacion de sesgos; considera la evaluacion en aplicaciones sensibles.

## Enlaces
- Hugging Face: https://huggingface.co/Abdallah-farag27/egyptian-arabizi-conformer-v27
- Repositorio del autor / scripts: no disponible (no se encontran enlaces fuera del repo)
- Paper: no disponible
- Demo: no disponible
