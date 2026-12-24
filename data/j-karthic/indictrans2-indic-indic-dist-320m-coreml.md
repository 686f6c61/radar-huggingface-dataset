# j-karthic/indictrans2-indic-indic-dist-320M-CoreML

## Resumen

IndicTrans2 Indic-Indic Distilled 320M CoreML es una conversion no oficial a Core ML del modelo IndicTrans2 Indic-Indic Distilled 320M de AI4Bharat, publicada por el usuario j-karthic. El modelo original es un sistema de traduccion automatica neuronal encoder-decoder de unos 320 millones de parametros, destilado de la version completa de IndicTrans2, disenado para traducir entre las 22 lenguas programadas de la India (hindi, tamil, bengali, urdu, marathi, telugu, etc.). No traduce desde ni hacia el ingles.

Esta version empaqueta el encoder y el decoder como paquetes Core ML independientes en FP16 e INT8, pensados para inferencia en local en plataformas Apple (macOS 13 o superior, Apple silicon recomendado). El atractivo principal es que permite traduccion multilingue indic-indic en el dispositivo, sin conexion ni servidores externos, con modelos ligeros: el encoder INT8 ocupa unos 115 MB y el decoder INT8 unos 194 MB.

La relevancia actual radica en la combinacion de cobertura de 22 lenguas indias, licencia MIT y despliegue en hardware de consumo Apple. La contrapartida es que la conversion es experimental: usa decodificacion greedy sin cache KV, trabaja con lote de tamano 1 y longitud dinamica de hasta 256 tokens, y la inferencia INT8 presenta diferencias de tokens frente a PyTorch en algunas frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2, destilado) |
| Parametros totales | 320M (modelo base IndicTrans2 Indic-Indic Distilled) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Secuencia de 1 a 256 tokens (dinamica), batch 1 |
| Tipos de cuantizacion | FP16 y INT8 (pesos cuantizados en Core ML) |
| Idiomas soportados | 22 lenguas programadas de la India: as, bn, brx, doi, gom, gu, hi, kn, ks, mai, ml, mr, mni, ne, or, pa, sa, sat, snd, ta, te, ur |
| Licencia | MIT |
| Formato de pesos | Paquetes Core ML (`.mlpackage`), sin pesos PyTorch incluidos |
| Libreria de inferencia | coreml / coremltools |
| Plataforma objetivo | macOS 13+, Apple silicon recomendado |
| Tamano del repositorio | 1.0 GB |
| Tarea (pipeline) | Traduccion (translation) |
| Modelo base | ai4bharat/indictrans2-indic-indic-dist-320M |

## Arquitectura y entrenamiento

El modelo base es IndicTrans2 en su variante Indic-Indic Distilled 320M, un transformer encoder-decoder entrenado por AI4Bharat para la traduccion automatica entre lenguas indias. La version destilada reduce el tamano de la variante completa (normalmente en el orden de las centenas de millones a miles de millones de parametros) a unos 320 millones, conservando la arquitectura de dos torres con mecanismo de atencion encoder-decoder clasico. Los detalles exactos de composicion del dataset de entrenamiento, numero de tokens y regimen de ajuste no estan disponibles en la informacion proporcionada; la model card remite a la documentacion del modelo original.

La conversion a Core ML separa el modelo en dos paquetes: `encoder.mlpackage`, que recibe `input_ids` y `attention_mask` y produce los estados ocultos del encoder, y `decoder.mlpackage`, que recibe `decoder_input_ids`, `encoder_hidden_states` y `encoder_attention_mask` para producir los logits del siguiente token. El decoder es un modelo de paso sin cache KV: el script anfitrion alimenta cada vez el prefijo objetivo completo y toma el siguiente token con decodificacion greedy hasta EOS o hasta el limite `--max-length`. Esta ausencia de cache implicita una complejidad cuadratica por token generado, lo que limita el rendimiento en frases largas.

Se ofrecen dos variantes: FP16 (encoder ~229 MB, decoder ~385 MB) e INT8 (encoder ~115 MB, decoder ~194 MB), obtenida esta ultima mediante cuantizacion post-entrenamiento con `coremltools`. El script de inferencia usa INT8 por defecto y `cpu_only` como unidad de computo por defecto; la compilacion GPU de los paquetes INT8 falla actualmente en esta pila de Core ML, mientras que los paquetes FP16 pueden ejecutarse en GPU.

## Capacidades

- Traduccion automatica directa entre las 22 lenguas programadas de la India (indic-indic), sin pasar por el ingles.
- Etiquetas de idioma en estilo FLORES, por ejemplo `hin_Deva`, `tam_Taml`, `ben_Beng` o `urd_Arab`.
- Inferencia en el dispositivo (on-device) en macOS con Core ML, sin conexion a red.
- Procesamiento de varias frases en una misma invocacion mediante argumentos repetidos `--text`.
- Control de longitud maxima de generacion con `--max-length` (hasta 256 tokens).
- Comparacion opcional de tokens generados frente a PyTorch con `--compare-pytorch`, si se dispone del checkpoint original.
- No soporta traduccion a o desde ingles; el modelo base es especificamente indic-indic.
- No dispone de tool calling, modo de razonamiento, vision ni audio.
- No incluye decodificacion especulativa ni cache KV; la generacion es greedy token a token.

## Casos de uso

- Traduccion local de documentos en macOS: una aplicacion de escritorio puede usar los paquetes INT8 (unos 309 MB en total) para traducir entre hindi y tamil, por ejemplo, sin enviar datos a la nube, lo que resulta adecuado para textos sensibles.
- Subtitulado y localizacion de contenido interno: el modelo permite traducir guiones o descripciones cortas (hasta 256 tokens) entre lenguas indias dentro de un pipeline de postproduccion en Apple silicon.
- Aplicaciones educativas multilingues: herramientas de aprendizaje de lenguas indias pueden integrar la traduccion frase a frase en el dispositivo, con etiquetas FLORES explicitas por idioma.
- Atencion al ciudadano en regiones con varias lenguas oficiales: un asistente en kiosco o portatil macOS puede traducir consultas y respuestas entre lenguas locales sin depender de conectividad.
- Prototipado e investigacion sobre traduccion indic: los scripts `inference_coreml.py`, `convert_coreml.py` y `quantize_coreml.py` permiten reproducir la conversion, comparar INT8 frente a FP16 y evaluar el efecto de la cuantizacion frente a PyTorch.
- Archivado y busqueda multilingue: traduccion de campos descriptivos o titulos de un corpus en hindi, marathi, telugu o bengali a una lengua comun para indexacion offline en una estacion de trabajo Apple.
- Integracion en apps iOS/macOS mediante Core ML: los `.mlpackage` pueden cargarse directamente con el runtime de Core ML en una app Swift, empleando la variante INT8 para mantener el tamano de la aplicacion contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion original de AI4Bharat para las cifras de evaluacion del modelo base sobre FLORES-200, IN22-Gen e IN22-Conv. Si se conoce el offset de rendimiento por la conversion: la decodificacion greedy sin cache KV reduce el throughput frente a implementaciones con cache, y la cuantizacion INT8 puede alterar algunos tokens respecto a PyTorch.

## Requisitos de hardware

- VRAM / memoria: no se especifica una cifra de VRAM. En disco, el encoder FP16 ocupa unos 229 MB y el decoder FP16 unos 385 MB; las versiones INT8 ocupan unos 115 MB y 194 MB respectivamente (el repositorio completo ocupa 1.0 GB).
- GPU recomendadas: no aplica a GPU NVIDIA; el modelo esta disenado para Apple silicon (SoC M-series) mediante Core ML. Se recomienda Apple silicon, aunque no se enumeran modelos concretos.
- Ejecucion en consumidor: si, en Mac con Apple silicon. En la plataforma macOS 13 o superior.
- Unidades de computo: `cpu_only` por defecto; INT8 debe mantenerse en CPU porque la compilacion GPU de estos paquetes falla en la pila actual de Core ML. La variante FP16 puede ejecutarse en GPU.
- Opciones de despliegue: runtime Core ML (via Python `coremltools` o integracion nativa en apps Apple). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La ausencia de cache KV y el lote de tamano 1 hacen prever un coste de generacion creciente con la longitud de la secuencia.
- Requisitos de software: Python 3.10 o superior (3.11 recomendado), dependencias `coremltools`, `torch`, `transformers`, `sentencepiece`, `IndicTransToolkit` y `numpy`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| j-karthic/indictrans2-indic-indic-dist-320M-CoreML (este) | 320M | 256 tokens (batch 1) | Core ML, macOS/Apple silicon | MIT | Hugging Face, 95 descargas |
| ai4bharat/indictrans2-indic-indic-dist-320M | 320M | no disponible en la informacion dada | PyTorch | MIT | Hugging Face (modelo base) |
| ai4bharat IndicTrans2 variantes no destiladas | no disponible en la informacion dada | no disponible | PyTorch | MIT (segun repositorio original) | GitHub AI4Bharat/IndicTrans2 |
| Otros traductores indic-indic en Core ML | no disponible | no disponible | Core ML | no disponible | no disponible |

La comparativa de rendimiento frente a los modelos anteriores no esta disponible en la informacion proporcionada. La diferencia operativa principal frente al checkpoint PyTorch original es la plataforma de ejecucion (Core ML frente a PyTorch) y la cuantizacion INT8 opcional.

## Limitaciones y advertencias

- Conversion no oficial: el modelo, la evaluacion y las limitaciones de calidad subyacentes corresponden a los autores originales de IndicTrans2; la conversion a Core ML no ha sido validada por AI4Bharat.
- No traduce hacia o desde el ingles: solo cubre pares indic-indic.
- Decodificacion greedy sin cache KV y batch de tamano 1: mayor latencia y menor throughput que una implementacion con cache; la secuencia esta limitada a 256 tokens.
- La cuantizacion INT8 puede producir diferencias en los tokens generados respecto a PyTorch en algunas frases, segun indica la propia model card.
- La compilacion GPU de los paquetes INT8 falla en la pila actual de Core ML; debe ejecutarse en `cpu_only`. La variante FP16 es la adecuada para ejecucion en GPU.
- No se incluyen los pesos PyTorch originales; para reconvertir o comparar contra PyTorch hay que descargarlos del repositorio `ai4bharat/indictrans2-indic-indic-dist-320M`.
- Requiere mantener en el mismo directorio de trabajo los scripts, archivos de tokenizador y ambos directorios de paquetes Core ML para que `inference_coreml.py` funcione.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card sobre sesgos o tasas de error por lengua; la cobertura de las 22 lenguas no implica calidad homogenea entre pares.
- Licencia MIT heredada del modelo original; permite uso comercial, pero la ausencia de validacion oficial de la conversion desaconseja uso en produccion critica sin evaluacion propia.
- Dependencia de ecosistema Apple: no es ejecutable en Linux ni Windows con la pila documentada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/j-karthic/indictrans2-indic-indic-dist-320M-CoreML
- Modelo base en Hugging Face: https://huggingface.co/ai4bharat/indictrans2-indic-indic-dist-320M
- README original del modelo base: https://huggingface.co/ai4bharat/indictrans2-indic-indic-dist-320M/blob/main/README.md
- Repositorio GitHub de IndicTrans2: https://github.com/AI4Bharat/IndicTrans2
- Datasets referenciados por la model card: FLORES-200 e IN22-Gen / IN22-Conv (sin URL directa en la informacion proporcionada)
