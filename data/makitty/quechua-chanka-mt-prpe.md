# makitty/quechua-chanka-mt-prpe

## Resumen

quechua-chanka-mt-prpe es un modelo de traduccion automatica espanol→quechua (variante chanka) entrenado desde cero por el autor makitty. Se trata de un transformer seq2seq de tipo Marian, con 17,1 millones de parametros totales (la model card indica aproximadamente 11,5 millones en la descripcion, discrepancia que se detalla mas abajo), 4 capas de encoder y 4 de decoder, y dimension de modelo d_model=256. Su particularidad no es el tamano, sino el tokenizador: utiliza PRPE (Prefix-Root-Postfix Encoding), un segmentador morfologico disenado especificamente para el lado quechua, en lugar del BPE estandar.

El modelo se presenta como la evaluacion extrinseca del trabajo QuechuaTok (Contreras, 2026), que sostiene que la precision en fronteras morfologicas (MorphAcc) de un tokenizador es una metrica necesaria para lenguas aglutinantes de bajos recursos, y que esa metrica se traduce en ganancias reales de calidad de traduccion. Para aislar el efecto del tokenizador, el autor entrena un modelo gemelo identico con BPE (quechua-chanka-mt-bpe) y compara ambos en un conjunto de test de 12.206 frases.

El resultado es una mejora de +68,7% en BLEU (de 4,18 a 7,05) y +17,0% en chrF (de 35,13 a 41,10) a favor de PRPE, pese a producir secuencias objetivo mas largas (18,6 frente a 11,4 tokens por frase). Es relevante ahora porque demuestra, con una ablacion controlada, que decisiones de tokenizacion morfologica pueden superar en impacto a aumentos de tamano o datos en escenarios de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq tipo Marian (4 capas encoder, 4 capas decoder, d_model=256) |
| Parametros totales | 17.122.800 (segun safetensors); la model card cita aproximadamente 11,5M, discrepancia no aclarada |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de uso trunca la entrada a 62 tokens y genera con max_length=64 |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | es (espanol), qu (quechua chanka) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; tokenizador fuente en SentencePiece (source.spm) y tokenizador objetivo en modulo Python propio (tokenizer_prpe.py) con vocabulario JSON (prpe_vocab.json) |
| Vocabulario | 22.000 piezas en el lado objetivo (98,3% de cobertura de tokens en entrenamiento) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MarianMT, un transformer encoder-decoder estandar para traduccion automatica, con 4 capas en cada torre y d_model=256. Se entrena desde cero, sin inicializacion a partir de un modelo preentrenado multilingue, sobre el split `broad_train` del dataset makitty/quechua-chanka-unified-v2, que contiene 91.000 pares de frases paralelas espanol-quechua. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en traduccion seq2seq de este tamano).

La innovacion tecnica central es PRPE (Prefix-Root-Postfix Encoding) en el lado objetivo. En lugar de segmentar el quechua con SentencePiece/BPE, PRPE descompone cada palabra en prefijo, raiz y sufijo segun fronteras morfologicas, de modo que el modelo aprende unidades composicionales en vez de memorizar formas superficiales. El precio es un alargamiento de la secuencia objetivo (18,6 frente a 11,4 tokens por frase), pero el beneficio medido es sustancial. El lado fuente (espanol) usa un tokenizador SentencePiece convencional. El modelo gemelo con BPE permite atribuir la mejora exclusivamente al tokenizador, al mantener constantes arquitectura, datos e hiperparametros.

## Capacidades

- Traduccion de texto espanol→quechua chanka, unica tarea para la que fue entrenado.
- Segmentacion morfologica del quechua en la salida mediante PRPE, con detokenizacion posterior.
- Manejo de frases cortas y medias; el ejemplo oficial trunca la entrada a 62 tokens.
- Generacion con busqueda por haces (num_beams=4 en el ejemplo de uso).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Multilinguee limitado a es y qu; no cubre otras variedades del quechua distintas de la chanka.
- No es compatible con AutoTokenizer ni con el widget de inferencia de Hugging Face; requiere el codigo manual de tokenizacion.

## Casos de uso

- Traduccion de documentacion administrativa al quechua chanka: el modelo puede traducir comunicados, formularios o avisos oficiales del espanol al quechua, con la ventaja de que PRPE preserva la estructura morfologica de la lengua destino, lo que reduce errores en palabras aglutinadas.
- Preservacion y difusion linguistica: traduccion de materiales educativos y cuentos al quechua chanka para escuelas bilingues, aprovechando que el modelo fue entrenado especificamente con datos de esa variedad y no con quechua generico.
- Generacion de subtitulos y transcripciones bilingues: integrado en un pipeline que reciba texto en espanol (por ejemplo, de un ASR) y produzca subtitulos en quechua, con la salvedad de que las frases deben ser cortas por el limite practico de 62 tokens de entrada.
- Investigacion en tokenizacion morfologica: el modelo sirve como referencia reproducible para estudiar el impacto de PRPE frente a BPE, ya que su gemelo BPE esta publicado y ambos comparten arquitectura y datos.
- Prototipado de traduccion en entornos con recursos limitados: con 17,1M de parametros y un repo de 0,1 GB, cabe en cualquier GPU consumer e incluso en CPU para volumenes moderados, lo que facilita pilotos sin infraestructura dedicada.
- Construccion de corpus paralelos aumentados: usar el modelo para pre-traducir grandes volumenes de texto espanol y luego revisar manualmente, generando nuevos pares espanol-quechua para futuros entrenamientos.
- Evaluacion comparativa de tokenizadores en lenguas de bajos recursos: emplear el par de modelos (PRPE y BPE) como banco de pruebas para medir MorphAcc, BLEU y chrF en condiciones controladas.

## Benchmarks y rendimiento

Resultados en el conjunto de test (n=12.206) segun la model card:

| Tokenizador | MorphAcc (%) | BLEU | chrF |
|---|---|---|---|
| BPE (modelo gemelo) | 6,67 | 4,18 | 35,13 |
| PRPE (este modelo) | 83,33 | 7,05 | 41,10 |

La mejora relativa es de +68,7% en BLEU y +17,0% en chrF sobre la linea base BPE. No se han publicado en la informacion disponible resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que ademas no aplican a un modelo de traduccion de este tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17,1M de parametros ocupan aproximadamente 68 MB de pesos); con overhead de runtime, cabe holgadamente en 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU para uso por lotes.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con el codigo manual de tokenizacion (unica via documentada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; llama.cpp y Ollama requeririan conversion a GGUF, no disponible oficialmente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano, se espera baja latencia en GPU y throughput alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (test) | chrF (test) | Licencia | Tokenizador |
|---|---|---|---|---|---|---|
| quechua-chanka-mt-prpe | 17,1M | no disponible | 7,05 | 41,10 | apache-2.0 | PRPE (morfologico) |
| quechua-chanka-mt-bpe | mismo orden (gemelo) | no disponible | 4,18 | 35,13 | apache-2.0 | BPE estandar |
| Modelos MarianMT multilingues genericos | decenas de millones | no disponible | no disponible para qu | no disponible para qu | variable | SentencePiece |

No se dispone en la informacion proporcionada de resultados de otros sistemas de traduccion espanol-quechua comparables (por ejemplo, NLLB o modelos multilingues grandes) evaluados sobre el mismo test, por lo que la comparativa cuantitativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Calidad absoluta baja: un BLEU de 7,05 y un chrF de 41,10 indican traducciones utiles como punto de partida pero lejos de calidad profesional; requieren revision humana en produccion.
- Discrepancia en el numero de parametros: la model card cita aproximadamente 11,5M y safetensors reporta 17,1M; conviene verificar antes de dimensionar infraestructura.
- Tokenizador no estandar: PRPE no es compatible con AutoTokenizer ni con el widget de Hugging Face, lo que complica el despliegue y la integracion con herramientas estandar.
- Cobertura limitada a la variante chanka: no se garantiza su funcionamiento con otras variedades del quechua (cusqueno, boliviano, etc.).
- Longitud de entrada restringida en la practica: el ejemplo oficial trunca a 62 tokens, por lo que frases largas pueden perder informacion.
- Riesgo de alucinacion y omision en frases largas o con vocabulario fuera del dominio del corpus de entrenamiento (91.000 pares).
- Sesgos: no se documentan analisis de sesgo; al entrenarse con un corpus limitado, puede reflejar sesgos de la fuente y tener peor cobertura en terminologia tecnica o neologismos.
- Licencia apache-2.0 permite uso comercial, pero la calidad y la falta de garantias hacen recomendable una evaluacion previa en el dominio de aplicacion.
- Sin soporte documentado para cuantizacion ni para motores de inferencia de alto rendimiento (vLLM, TGI), lo que limita el escalado a grandes volumenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makitty/quechua-chanka-mt-prpe
- Modelo gemelo con BPE: https://huggingface.co/makitty/quechua-chanka-mt-bpe
- Dataset de entrenamiento: https://huggingface.co/datasets/makitty/quechua-chanka-unified-v2
- Paper QuechuaTok (arXiv): https://arxiv.org/abs/2606.23943
