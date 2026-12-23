# Helsinki-NLP/faroese-mt-marian-da-fo

## Resumen

faroese-mt-marian-da-fo es un modelo de traduccion automatica danes-faroes desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki), especializado en lenguas de bajos recursos. Se trata de un transformer seq2seq de arquitectura Marian (6 capas en el codificador y 6 en el decodificador, dimension d=512) entrenado desde cero con un vocabulario conjunto de 4.000 unidades SentencePiece y 46,7 millones de parametros en total.

El modelo resuelve la traduccion de danes a faroes, un par de lenguas escandinavas con escasa cobertura en los sistemas de traduccion comerciales. Su principal ventaja es el tamano reducido (el repositorio ocupa 0,4 GB), lo que permite desplegarlo en entornos con recursos limitados, a diferencia de la alternativa basada en NLLB-1.3B del mismo grupo.

Publicado bajo licencia CC BY 4.0, el modelo se evalua en FLORES+ devtest con un BLEU de 23,66 y un chrF++ de 49,46, resultados cercanos al modelo NLLB fine-tuneado y superiores al NLLB-200-distilled-1.3B sin ajustar. Es relevante ahora porque demuestra que un modelo pequeno entrenado especificamente para un par de lenguas de bajos recursos puede competir con modelos multilingues mas grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (6 capas encoder, 6 capas decoder, d=512) |
| Parametros totales | 46.715.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (traduccion oracion por oracion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | danes (da), faroes (fo) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (conversion a transformers) y modelo Marian original en `marian/` |

## Arquitectura y entrenamiento

El modelo es un transformer-base de tipo Marian con normalizacion posterior, embeddings atados (tied embeddings), dropout de 0,1 y label smoothing de 0,1. El vocabulario conjunto de 4.000 unidades SentencePiece cubre tanto el danes como el faroes. Se entreno con Adam, tasa de aprendizaje 3e-4 y early stopping sobre la entropia cruzada de validacion, seleccionando el checkpoint con mejor chrF++ en FLORES+ dev. El codigo y las configuraciones estan disponibles en el repositorio Helsinki-NLP/FaroeseMT.

Los datos de entrenamiento son mayoritariamente sinteticos en el lado no faroes: Sprotin_parallel (traducciones humanas) y fo_en_synthetic (lado ingles traducido al danes con EuroLLM-9B-Instruct-2512), pequenos conjuntos ingles-faroes de OPUS traducidos al danes del mismo modo, ITU Faroese-Danish (unas 4.000 parejas humanas) y 2,1 millones de frases de MMG-2026 (faroes original con danes sintetico, traducido faroes-ingles con barbaroo/nllb_200_600M_fo_en e ingles-danes con EuroLLM). Al usar traduccion automatica en gran parte de los pares, los errores de los traductores intermedios pueden propagarse al modelo final.

## Capacidades

- Traduccion de texto danes a faroes, oracion por oracion.
- Generacion de texto seq2seq mediante la clase AutoModelForSeq2SeqLM de transformers.
- Ejecucion con el decodificador original de Marian (marian-decoder) ademas de transformers.
- Tokenizacion con SentencePiece integrada en el modelo Marian.
- No soporta tool calling, agentes, modo thinking, vision ni audio.
- Capacidad multilingue limitada exclusivamente al par danes-faroes.
- No esta disenado para textos largos: es necesario dividir el texto en oraciones antes de traducir.

## Casos de uso

- Traduccion de documentacion oficial danesa al faroes: el modelo puede procesar frases administrativas o legales oracion por oracion, y su tamano reducido permite desplegarlo en servidores modestos dentro de instituciones publicas faroesas.
- Localizacion de interfaces y contenidos web: integrado en un pipeline que segmenta el texto en oraciones, traduce cada una y las recompone, aprovechando su bajo coste de inferencia para volumenes altos de texto.
- Subtitulado y transcripcion de contenido audiovisual danes: al trabajar a nivel de oracion, encaja de forma natural con los segmentos de subtitulos, y el modelo cabe en CPU para procesado por lotes.
- Traduccion de noticias y boletines para medios en faroes: el modelo ofrece una calidad cercana a NLLB-1.3B con una huella de memoria mucho menor, adecuado para redacciones con infraestructura limitada.
- Investigacion en traduccion automatica de lenguas de bajos recursos: sirve como linea base ligera para experimentos de aumentacion de datos o comparacion de arquitecturas en el par danes-faroes.
- Procesamiento de corpus para linguistica computacional: traduccion masiva de textos daneses a faroes para construir corpus paralelos o analizar terminologia, ejecutable en el decodificador Marian con entrada y salida en ficheros de texto plano.
- Sistemas de atencion ciudadana bilingues: traduccion de consultas o respuestas entre danes y faroes en entornos administrativos, con la advertencia de que la calidad es automatica y requiere revision humana en contextos sensibles.

## Benchmarks y rendimiento

Evaluacion en FLORES+ devtest (1.012 frases), sacreBLEU con beam size 6. Los resultados son automaticos, sin evaluacion humana:

| Modelo | BLEU | chrF++ |
|---|---|---|
| faroese-mt-marian-da-fo | 23,66 | 49,46 |
| faroese-mt-nllb-1.3b-da-fo | 24,69 | 50,03 |
| facebook/nllb-200-distilled-1.3B (sin fine-tuning) | 20,97 | 45,02 |

El modelo Marian queda a menos de un punto de BLEU del NLLB-1.3B fine-tuneado, con una diferencia de tamano de mas de un orden de magnitud en parametros. Los datos de FLORES+ dev se usaron para seleccionar el checkpoint y se eliminaron del entrenamiento las parejas que solapaban con FLORES+.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (46,7 millones de parametros, repositorio de 0,4 GB); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia aceptable para procesado por lotes. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) ofrece throughput muy alto.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta, e incluso en CPU.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), marian-decoder con soporte SentencePiece, y despliegue mediante endpoints compatibles (el modelo esta marcado como endpoints_compatible en el Hub). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (FLORES+ devtest) | chrF++ | Licencia |
|---|---|---|---|---|---|
| faroese-mt-marian-da-fo | 46,7 M | no disponible | 23,66 | 49,46 | CC BY 4.0 |
| faroese-mt-nllb-1.3b-da-fo | 1.300 M (aprox.) | no disponible | 24,69 | 50,03 | no disponible |
| facebook/nllb-200-distilled-1.3B | 1.300 M | no disponible | 20,97 | 45,02 | no disponible |

El modelo Marian ofrece una relacion calidad-tamano muy favorable: con aproximadamente un 3,6 % de los parametros del NLLB-1.3B fine-tuneado, pierde poco mas de un punto de BLEU, y supera al NLLB-200-distilled sin ajustar en mas de 2,5 puntos de BLEU.

## Limitaciones y advertencias

- Gran parte de los datos de entrenamiento del lado no faroes es traduccion automatica (EuroLLM, NLLB), por lo que los errores de esos traductores pueden propagarse al modelo.
- El split de test de Sprotin forma parte de los datos de entrenamiento: no debe usarse para evaluar este modelo.
- Traduce oracion por oracion; no maneja contexto entre oraciones ni documentos largos, lo que puede degradar la coherencia en textos extensos.
- No se ha realizado evaluacion humana; las puntuaciones son solo automaticas.
- El modelo esta limitado al par danes-faroes; no cubre otras direcciones ni otros idiomas.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero parte de los datos de entrenamiento se tradujeron con modelos NLLB y MMG-2026 tiene su propia licencia por corpus, lo que conviene revisar antes de un uso comercial.
- Riesgo de alucinacion o de traducciones erroneas en frases ambiguas o terminologia especializada no cubierta por los datos.
- No se documentan sesgos especificos, pero al entrenarse con datos de dominio mayoritariamente institucional y sintetico puede presentar sesgos de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/faroese-mt-marian-da-fo
- Modelo alternativo NLLB fine-tuneado: https://huggingface.co/Helsinki-NLP/faroese-mt-nllb-1.3b-da-fo
- Repositorio de codigo y configuraciones: https://github.com/Helsinki-NLP/FaroeseMT
- Marian NMT: https://marian-nmt.github.io
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Dataset Sprotin_parallel: https://huggingface.co/datasets/barbaroo/Sprotin_parallel
- Dataset fo_en_synthetic: https://huggingface.co/datasets/barbaroo/fo_en_synthetic
- Dataset ITU Faroese-Danish: https://huggingface.co/datasets/strombergnlp/itu_faroese_danish
- Dataset MMG-2026: https://huggingface.co/datasets/Setur/MMG-2026
- Modelo EuroLLM-9B-Instruct-2512: https://huggingface.co/utter-project/EuroLLM-9B-Instruct-2512
- OPUS: https://opus.nlpl.eu
