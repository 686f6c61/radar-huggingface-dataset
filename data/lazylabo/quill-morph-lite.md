# lazylabo/quill-morph-lite

## Resumen

Quill Morph Lite es un analizador morfológico multilingüe de un solo paso desarrollado por lazylabo para el proyecto Quill (magicalquill.net). Se construye sobre el backbone mMiniLMv2-L12-H384, un transformer destilado de XLM-R Large, y se distribuye en dos formatos: un paquete ONNX cuantizado en INT8 para ejecución en CPU sin PyTorch (237,2 MB) y pesos FP32 en safetensors (624,3 MB). El modelo cubre 74 idiomas y resuelve en una única pasada tokenización, segmentación de oraciones, expansión de tokens multi-palabra (MWT), etiquetado POS (UPOS y XPOS), rasgos morfológicos UFeats y lematización.

La relevancia del modelo radica en que sustituye decenas de pipelines NLP por idioma por un único modelo condicionado por lengua, con soporte zero-shot, y en su diseño "commercial-safe": entrenado solo con corpus permisivos (sin datos NC, GPL ni LGPL) sobre backbones con licencia MIT. Su orientación a despliegue en CPU lo hace adecuado para entornos con recursos limitados o donde no se quiere depender de PyTorch/transformers en producción, ofreciendo según el autor 4.876 tokens/s en una rebanada de test UD 2.18 con 4 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder mMiniLMv2-L12 (H=384, 12 capas), destilado de XLM-R Large, condicionado por idioma |
| Parametros totales | 156.063.831 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana maxima no publicada; el paquete `analyze_batch` empaqueta hasta 900 caracteres por ventana de encoder) |
| Tipos de cuantizacion | ONNX INT8 (principal, CPU) y FP32 (safetensors para PyTorch/GPU) |
| Idiomas soportados | 74 (af, as, be, ca, ckb, cs, cy, da, de, el, en, es, fa, fi, fo, fr, ga, gd, gv, he, hr, ht, hy, hyw, id, is, it, ja, ka, kk, kmr, ko, koi, kpv, ky, lij, lt, lv, mdf, mr, mt, myv, nb, nds, nl, nn, olo, pa, pcm, pl, pt, ro, ru, sd, sdh, sk, sl, sme, sms, sq, sr, sv, te, th, tr, ug, uk, uz, vi, wo, wuu, yi, zh, zza) |
| Licencia | Pesos: CC BY-SA 4.0; codigo: Apache 2.0 |
| Formato de pesos | ONNX (INT8 + FP16 para cabezas grandes) y safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo parte de `nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large`, una destilacion de XLM-R Large con 12 capas y dimension oculta 384, que aporta la representacion multilingue compartida. Sobre ese backbone, Quill Morph Lite implementa una cabeza de morfologia con decodificacion en una sola pasada que emite, por cada token: fronteras de oracion, expansion de MWT, UPOS, XPOS, UFeats y lema. Incluye un modulo `char_fusion_int8.onnx` para caracteres y cabezas grandes en FP16 en el paquete ONNX, de modo que la inferencia en CPU funciona con numpy, onnxruntime y sentencepiece, sin PyTorch ni transformers.

La lematizacion combina una estrategia hibrida: consulta en un lexicografico estatico por treebank (`lexicon.zip`, cargado de forma perezosa), fallback por compuestos con guion, prediccion de edit-script y un decodificador neural de caracteres como ultimo recurso, con protecciones para URLs, simbolos y seguridad entre alfabetos. Segun el autor, el entrenamiento se realizo exclusivamente con corpus permisivos (cero datos NC, GPL o LGPL) sobre backbones MIT. No se publican en la ficha datos de numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni detalles de regularizacion.

## Capacidades

- Tokenizacion y segmentacion de oraciones en 74 idiomas.
- Expansion de tokens multi-palabra (MWT), relevante en idiomas como el arabe, aleman o checo.
- Etiquetado POS en esquemas UPOS y XPOS segun Universal Dependencies.
- Prediccion de rasgos morfologicos UFeats (persona, numero, genero, caso, tiempo, etc.).
- Lematizacion hibrida con lexicografico, reglas de compounds y decodificador neural de caracteres.
- Salida en formato CoNLL-U (`to_conllu`) compatible con pipelines UD.
- Modo zero-shot para idiomas no vistos en el lexicografico por treebank.
- Procesamiento por lotes con empaquetado de textos cortos (`analyze_batch`, hasta 900 caracteres y 10 items por ventana, ~2,1x mas rapido que llamadas individuales).
- Ejecucion sin PyTorch en CPU mediante ONNX Runtime; opcion PyTorch/GPU para FP32.
- No dispone de generacion de texto, vision, audio ni tool calling: es un modelo discriminativo de analisis linguistico.

## Casos de uso

- Preprocesamiento linguistico para pipelines de NLP downstream: el analizador emite CoNLL-U con UPOS, UFeats y lemas, que se pueden alimentar directamente a parsers, NER o sistemas de extraccion de informacion sin construir anotadores por idioma.
- Indexacion y busqueda multilingue: al generar lemas de 74 idiomas en una sola pasada, permite construir indices lematizados para motores de busqueda que necesitan normalizar variantes morfologicas (plurales, conjugaciones) de forma uniforme.
- Analisis gramatical en herramientas educativas: la salida XPOS/UFeats sirve para resaltar categorias gramaticales y rasgos en ejercicios de idiomas, con la ventaja de que un mismo modelo cubre los 74 idiomas del catalogo.
- Enriquecimiento de corpus para investigacion linguistica: clasificacion, lematizacion y segmentacion de textos en corpus no etiquetados, con soporte para variantes de bajo recursos presentes en la lista (livoniano, komi, mansi, etc.).
- Servicio de analisis en entornos CPU-only: al no requerir PyTorch ni GPU, se puede desplegar en contenedores ligeros con numpy + onnxruntime + sentencepiece para APIs de analisis linguistico con latencia baja.
- Normalizacion de consultas en asistentes conversacionales: la lematizacion y el etiquetado POS se usan para reducir consultas de usuario a formas canonicas antes de pasarlas a un motor de reglas o a un retrieval.
- Analisis de documentos en produccion con requisitos de licencia: al estar entrenado solo con corpus permisivos, es adecuado para empresas que no pueden usar modelos con datos NC o GPL en su cadena de procesamiento.

## Benchmarks y rendimiento

La ficha del autor publica una comparativa interna entre los dos niveles de su familia de modelos, con metricas UPOS y lematizacion sobre el conjunto All-82 (no se detalla la definicion exacta del conjunto):

| Modelo | Backbone | Paquete ONNX / FP32 | Velocidad CPU 4 hilos (`pack`) | All-82 UPOS / Lem (INT8) |
|---|---|---|---|---|
| quill-morph-lite | mMiniLMv2-L12 (H=384) | 237,2 MB / 624,3 MB | 4.876 tok/s | 89,92 / 89,65 |
| quill-morph-standard | XLM-R-Large (H=1024) | 661,4 MB / 2.375,8 MB | 724 tok/s | 92,24 / 90,44 |

Las cifras de velocidad se midieron segun el autor con `analyze_batch`, `threads=4` y `enable_cpu_mem_arena=False`, sobre una rebanada de test UD 2.18 de 6 idiomas (en, de, fr, ko, ja, zh_gsdsimp). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo ONNX CPU (ejecucion en RAM; el paquete ONNX pesa 237,2 MB). En modo PyTorch FP32, el modelo de 156 M de parametros ocupa aproximadamente 0,6 GB en memoria de GPU mas overhead de activaciones; no se publica una estimacion oficial de VRAM.
- GPU recomendadas: no hay recomendaciones especificas publicadas; cualquier GPU con al menos 2 GB de VRAM es suficiente para el modo FP32. El autor orienta el modelo principal a CPU y reserva la GPU para batching.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual (por ejemplo RTX 3060 12 GB o superiores) en modo FP32; en modo ONNX INT8 esta pensado para CPU.
- Opciones de despliegue: ONNX Runtime (recomendado, sin PyTorch), PyTorch + transformers (backend `torch`), con `analyze_batch` para empaquetado. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder discriminativo de este tipo.
- Latencia y throughput estimados: 4.876 tok/s en CPU con 4 hilos en el modo `pack` (segun el autor, ~2,1x mas rapido que llamadas por oracion). No se publican cifras de latencia por peticion ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quill-morph-lite | 156 M (mMiniLMv2-L12) | No disponible | All-82 UPOS/Lem: 89,92/89,65 (INT8); 4.876 tok/s CPU 4 hilos | Pesos CC BY-SA 4.0, codigo Apache 2.0 | Hugging Face (lazylabo/quill-morph-lite) |
| quill-morph-standard | No disponible (XLM-R-Large) | No disponible | All-82 UPOS/Lem: 92,24/90,44 (INT8); 724 tok/s CPU 4 hilos | Pesos CC BY-SA 4.0, codigo Apache 2.0 | Hugging Face (lazylabo/quill-morph-standard) |
| nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large | No disponible | No disponible | No disponible (backbone generico, sin cabeza morfologica) | No disponible | Hugging Face |

No se dispone de datos de benchmarks de otros analizadores morfologicos multilingues comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa externa rigurosa.

## Limitaciones y advertencias

- Riesgo de alucinacion en sentido estricto bajo (es un modelo discriminativo), pero pueden producirse etiquetas UPOS/UFeats y lemas incorrectos en idiomas de bajos recursos, textos ruidosos o dominios alejados del corpus UD de entrenamiento.
- El lexicografico por treebank (`lexicon.zip`) puede no cubrir todos los idiomas o dominios; en esos casos se depende del decodificador neural y de reglas, con precision potencialmente menor.
- La metrica All-82 publicada (~89,9 UPOS en INT8) implica un margen de error no despreciable en tareas sensibles; en aplicaciones de alta exigencia conviene validar sobre el idioma y dominio concretos.
- La licencia de pesos CC BY-SA 4.0 impone atribucion y share-alike: si se distribuyen derivados o pesos modificados, deben mantenerse bajo la misma licencia. El codigo es Apache 2.0.
- El modelo no genera texto ni realiza razonamiento; no es adecuado para tareas generativas, QA abierto ni tool calling.
- La longitud de contexto no esta documentada; el paquete de lotes usa hasta 900 caracteres por ventana, y textos mas largos deben segmentarse.
- La cuantizacion INT8 reduce precision respecto a FP32; el autor no publica la diferencia exacta por tarea, solo las metricas INT8.
- Las cifras de rendimiento (All-82, throughput) proceden del propio autor y no han sido verificadas de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lazylabo/quill-morph-lite
- Modelo hermano (tier Standard): https://huggingface.co/lazylabo/quill-morph-standard
- Backbone base: https://huggingface.co/nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large
- Sitio del proyecto Quill: https://www.magicalquill.net
- Licencia de pesos (CC BY-SA 4.0): https://creativecommons.org/licenses/by-sa/4.0/
- Licencia de codigo (Apache 2.0): https://www.apache.org/licenses/LICENSE-2.0
