# jwieting/beyond-bleu

## Resumen

Beyond BLEU es la publicacion completa (modelos, datos y tokenizador) del articulo "Beyond BLEU: Training Neural Machine Translation with Semantic Similarity" (Wieting, Berg-Kirkpatrick, Gimpel y Neubig, ACL 2019). El trabajo sustituye BLEU por SIMILE, una recompensa basada en un modelo de similitud semantica, para el entrenamiento de traduccion automatica neuronal mediante minimum-risk training. El repositorio de Hugging Face aloja las dos mitades de la propuesta: el modelo de similitud que calcula la recompensa (`sim/sim.pt`, 80 MB) y cuatro sistemas de traduccion entrenados con el.

Los sistemas de traduccion son cuatro checkpoints de fairseq con arquitectura `fconv_iwslt_de_en` (redes convolucionales, no transformer) para los pares checo-ingles, aleman-ingles, ruso-ingles y turco-ingles. El modelo SIM es un modelo de similitud a nivel de palabra de 300 dimensiones con un vocabulario de 65.733 entradas, entrenado 5 epocas sobre ParaNMT con margen 0,4, y acompanado de un tokenizador SentencePiece de 30.000 piezas.

Su relevancia actual es fundamentalmente metodologica y de reproducibilidad: documenta un enfoque de entrenamiento alternativo a la maximizacion de verosimilitud y a la optimizacion directa de BLEU, con los artefactos necesarios para replicar los experimentos. No es un modelo para produccion: la arquitectura, el entorno (PyTorch 0.3.1 y fairseq de la misma epoca) y los datos lo sitúan como material de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales (fairseq `fconv_iwslt_de_en`) para traduccion; modelo de similitud a nivel de palabra de 300 dimensiones |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de traduccion oracion a oracion) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en precision original) |
| Idiomas soportados | Ingles, checo, aleman, ruso y turco (pares cs-en, de-en, ru-en, tr-en) |
| Licencia | BSD-3-Clause para modelos y checkpoints; datos binarizados de terceros sin licencia abierta declarada |
| Formato de pesos | Checkpoints de fairseq (`.pt` de PyTorch); datos binarizados `.bin`/`.idx` |

## Arquitectura y entrenamiento

Los cuatro sistemas de traduccion emplean la arquitectura convolucional `fconv_iwslt_de_en` de fairseq, es decir, encoder y decoder convolucionales con atención, y no un transformer. Se entrenaron con minimum-risk training usando SIMILE como recompensa en lugar de BLEU. El modelo de similitud que genera esa recompensa es un SIM a nivel de palabra (`model=word`, 300 dimensiones, vocabulario de 65.733 entradas) entrenado 5 epocas sobre ParaNMT con margen 0,4; su tokenizador es un modelo SentencePiece de 30.000 piezas.

Los datos de entrenamiento son bitextos binarizados de fairseq extraidos de News Commentary v13 (WMT 2018) para cs-en, de-en y ru-en, y de SETIMES2 (OPUS) para tr-en. Los tamanos de entrenamiento son 218.384 pares (cs), 284.286 (de), 235.159 (ru) y 207.678 (tr). La validacion uso los conjuntos WMT 2016 y 2017, y el test son los conjuntos oficiales de WMT 2018.

## Capacidades

- Traduccion automatica entre ingles y checo, aleman, ruso y turco, en los cuatro pares con checkpoint publicado.
- Evaluacion de similitud semantica entre oraciones mediante el modelo SIM, util como componente de recompensa o de filtrado.
- Aprendizaje por refuerzo / minimum-risk training: el checkpoint SIM se puede reutilizar para construir una funcion de recompensa en pipelines de entrenamiento de traduccion.
- Reproduccion de experimentos de investigacion sobre funciones de recompensa alternativas a BLEU.
- No dispone de tool calling, function calling, modo de razonamiento, vision ni audio.
- Capacidad multilingue limitada a los cinco idiomas y los cuatro pares indicados; no es un modelo generativo de proposito general.

## Casos de uso

- Reproduccion de resultados academicos: ejecutar el pipeline de evaluacion con los checkpoints y los datos binarizados para verificar las cifras del articulo ACL 2019 en los pares cs-en, de-en, ru-en y tr-en.
- Investigacion en funciones de recompensa para traduccion: reutilizar `sim/sim.pt` como recompensa de similitud semantica en nuevos experimentos de minimum-risk training o fine-tuning con RL.
- Experimentos comparativos BLEU frente a SIMILE: usar los cuatro checkpoints entrenados con SIMILE como linea base frente a modelos entrenados con MLE o con BLEU directo.
- Filtrado y seleccion de datos de traduccion: aplicar el modelo SIM para puntuar pares de oraciones y descartar traducciones semanticamente divergentes en la construccion de corpus.
- Analisis linguistico comparativo: evaluar el comportamiento de redes convolucionales frente a transformers en pares de baja y media recursos, como tr-en o cs-en.
- Docencia y formacion: material didactico para ilustrar minimum-risk training, recompensas semanticas y el flujo de trabajo de fairseq con datos binarizados.
- Linea base para modelos de traduccion pequenos en entornos de investigacion con presupuesto de computo reducido: los checkpoints ocupan entre 159 y 182 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de BLEU, METEOR ni de otras metricas para los checkpoints; las cifras del articulo se referirian al articulo ACL 2019, no a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de checkpoint (159-182 MB en precision original) la inferencia en GPU consume del orden de 1-2 GB incluyendo activaciones y buffers de fairseq.
- El modelo SIM (80 MB) es aun mas ligero y cabe sin problema en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, T4, A100 o H100 funcionan sin limitacion por memora.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna y tambien en CPU para inferencia de baja latencia.
- Opciones de despliegue: fairseq (requiere version antigua compatible con PyTorch 0.3.1 para el bucle de entrenamiento original; los checkpoints deserializan en PyTorch moderno). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beyond BLEU (este repo) | No disponible (checkpoints de 159-182 MB) | No disponible | Red convolucional + minimum-risk con recompensa semantica | BSD-3-Clause (modelos) | Hugging Face, 1,0 GB |
| Modelos NMT de fairseq estandar (fconv_iwslt_de_en) | No disponible | No disponible | Red convolucional entrenada con MLE | Licencia de fairseq (MIT) | Repositorio de fairseq |
| Transformers de traduccion tipo OPUS-MT | Decenas a cientos de millones | Hasta 512 tokens | Transformer encoder-decoder | Varias (CC-BY, Apache 2.0) | Hugging Face (Helsinki-NLP) |
| Modelos NLLB-200 | 600M a 54B | Hasta 512 tokens | Transformer denso | CC-BY-NC 4.0 | Hugging Face (Meta) |

La comparacion directa con modelos actuales no es significativa en calidad: Beyond BLEU es un lanzamiento de 2019 con redes convolucionales, sin evaluacion publicada en este repositorio y con un entorno de ejecucion obsoleto. Su interes es metodologico (recompensa SIMILE) mas que de rendimiento.

## Limitaciones y advertencias

- Los checkpoints son de 2019 y estan pensados para fairseq y PyTorch 0.3.1; el README advierte de que el bucle de entrenamiento original probablemente necesite el entorno fijado.
- No hay cifras de rendimiento publicadas en el repositorio; no se puede asumir calidad de traduccion sin evaluar.
- Los datos binarizados en `data/` son de terceros (News Commentary v13 y SETIMES2) sin licencia abierta declarada ni permiso de redistribucion verificado; deben tratarse como datos de uso en investigacion y no como datos abiertos.
- La licencia BSD-3-Clause cubre los modelos y checkpoints, no los datos; la licencia de fairseq en GitHub cubre el codigo de fairseq, no los checkpoints.
- Cobertura linguistica limitada a cs-en, de-en, ru-en y tr-en; no hay soporte para otros pares ni para generacion general.
- No dispone de mecanismos de seguridad, moderacion ni tool calling; no es apto como modelo de proposito general.
- Riesgo de alucinacion y sesgos de los corpus de noticias de WMT: no documentados en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; actividad de mantenimiento nula.
- El tamano de contexto no esta documentado; no se debe asumir capacidad para documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jwieting/beyond-bleu
- Articulo ACL 2019: https://aclanthology.org/P19-1427/
- Codigo de entrenamiento y evaluacion: https://github.com/jwieting/beyond-bleu
- Archivo original: http://www.cs.cmu.edu/~jwieting/beyond_bleu.zip
