# abishek-aiml/ada-translate-en-ta-200m

## Resumen

ADA-Translate Paalam es un modelo de traduccion automatica ingles-tamil de 200 millones de parametros, desarrollado por abishek-aiml y publicado bajo licencia MIT. Se trata de un ajuste fino de IndicTrans2-en-indic-dist-200M (de AI4Bharat) convertido a CTranslate2 en formato int8 para ejecucion en CPU, con un enfoque explicito en texto procedente de reconocimiento automatico del habla: sin puntuacion, numeros escritos en palabras y con posibles errores de transcripcion. El repositorio ocupa 0,2 GB y forma parte de un paquete de dos modelos (ingles-tamil y tamil-ingles) distribuido mediante la libreria `ada-translate`.

El modelo resulta relevante porque demuestra que un transformer de traduccion de 200M, cuantizado a int8 y ejecutado en CPU, supera en chrF++ a modelos mucho mayores como NLLB-200 (600M y 1,3B), MADLAD-400 3B y SeamlessM4T v2 (2,3B) en seis pruebas de traduccion ingles-tamil, con una latencia media de 0,128 segundos por frase en cuatro hilos de CPU. Su entrenamiento se realizo sobre 233.844 pares de frases tamil-ingles traducidos por humanos del corpus BPCC de AI4Bharat, con limpieza por ratio de longitud, comprobacion de escritura y deduplicacion.

La propuesta practica es un pipeline completo sin GPU ni conexion a internet tras la primera descarga: transcripcion con ADA-STT Tamil y traduccion con este modelo, pensado para escenarios de bajos recursos, despliegues en portatil o integracion en aplicaciones locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2, ajustado y convertido a CTranslate2) |
| Parametros totales | 200M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | ingles (en) y tamil (ta); direccion en este repositorio: ingles a tamil |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`, `source_vocabulary.json`, `target_vocabulary.json`, `model.SRC` de SentencePiece) |

## Arquitectura y entrenamiento

El modelo parte de IndicTrans2-en-indic-dist-200M, un transformer encoder-decoder de traduccion neuronal con tokenizacion SentencePiece, y se ha ajustado especificamente para la direccion ingles-tamil. El ajuste se realizo sobre 233.844 pares de frases traducidos por humanos extraidos de la porcion humana del corpus AI4Bharat BPCC (subconjuntos Daily, MASSIVE, seed sets e ILCI), tras un proceso de limpieza que incluye control de ratio de longitud, verificacion de escritura y deduplicacion. No se indica en la informacion disponible si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal no esta en la arquitectura sino en el enfoque de datos y despliegue: el modelo se evalua tanto sobre texto limpio como sobre copias de estilo habla (sin puntuacion, numeros en palabras, ingles en minusculas), que es lo que produce un sistema de speech-to-text. Ademas, la conversion a CTranslate2 int8 permite ejecucion en CPU con una perdida inferior a 0,5 chrF++ respecto a los resultados medidos en GPU. El paquete `ada-translate` detecta la escritura del texto de entrada (tamil o latina) y enruta cada frase al modelo de la direccion correspondiente.

## Capacidades

- Traduccion automatica de texto en direccion ingles a tamil (el modelo inverso se publica en un repositorio separado).
- Manejo robusto de texto sin puntuacion, numeros escritos en palabras y errores tipicos de transcripcion automatica del habla.
- Traduccion de texto escrito convencional con calidad equivalente o superior a su modelo base.
- Ejecucion en CPU sin GPU y sin conexion a internet tras la primera descarga.
- Integracion con ADA-STT Tamil para pipelines de voz a texto traducido.
- API de Python (`Translator`) y CLI (`ada-translate`) sin dependencias de PyTorch ni transformers.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla de la integracion con speech-to-text.

## Casos de uso

- Atencion al cliente en tamil: traduccion de respuestas o mensajes en ingles a tamil en tiempo real en entornos sin GPU, con latencia media de 0,128 s por frase en CPU de cuatro hilos.
- Subtitulado y transcripcion de audio en ingles: combinacion con ADA-STT Tamil para transcribir clips en ingles y traducirlos a tamil, aprovechando el ajuste del modelo a texto sin puntuacion y numeros en palabras.
- Aplicaciones de traduccion offline en portatil o dispositivos de bajos recursos: el modelo ocupa 221 MB en int8 y no necesita internet tras la descarga, adecuado para zonas con conectividad limitada.
- Traduccion de documentacion tecnica o contenidos web del ingles al tamil en pipelines por lotes, usando CTranslate2 para procesar cientos de frases por minuto en CPU.
- Sistemas de accesibilidad para hablantes de tamil: transcripcion y traduccion en local de avisos, mensajes de voz o instrucciones en ingles.
- Integracion en aplicaciones moviles o de escritorio mediante la libreria `ada-translate`, sin necesidad de infraestructura de GPU ni de frameworks pesados.
- Evaluacion comparativa de traduccion ingles-tamil: el repositorio de benchmark asociado (`ada-tamil-translate-bench`) permite reproducir las pruebas con chrF++ y COMET.

## Benchmarks y rendimiento

Resultados en chrF++ (mayor es mejor) con intervalos de confianza bootstrap pareados al 95% (1000 remuestreos). "Estilo habla" indica texto sin puntuacion, numeros en palabras e ingles en minusculas.

| Prueba | Entrada | ADA (200M) | IndicTrans2 200M | Diferencia |
|---|---|---|---|---|
| FLORES-200 devtest | limpio | 56,69 | 56,65 | +0,04 [-0,22, +0,32] igual |
| FLORES-200 devtest | estilo habla | 53,95 | 52,78 | +1,17 [+0,83, +1,47] |
| IN22-Gen | limpio | 49,93 | 48,88 | +1,05 [+0,75, +1,32] |
| IN22-Gen | estilo habla | 47,25 | 44,62 | +2,63 [+2,30, +2,93] |
| IN22-Conv | limpio | 39,56 | 38,59 | +0,97 [+0,75, +1,21] |
| IN22-Conv | estilo habla | 37,88 | 36,07 | +1,81 [+1,54, +2,11] |

Comparacion con modelos mayores (chrF++, mismas pruebas):

| Prueba | Entrada | ADA (200M) | NLLB-200 (1,3B) | NLLB-200 (600M) | MADLAD-400 (3B) | SeamlessM4T v2 (2,3B) |
|---|---|---|---|---|---|---|
| FLORES devtest | limpio | 56,69 | 53,13 | 51,35 | 46,83 | 52,54 |
| FLORES devtest | estilo habla | 53,95 | 48,94 | 46,13 | 41,23 | 49,50 |
| IN22-Gen | limpio | 49,93 | 46,77 | 44,97 | 42,74 | 45,65 |
| IN22-Gen | estilo habla | 47,25 | 42,45 | 39,24 | 37,86 | 41,73 |
| IN22-Conv | limpio | 39,56 | 37,01 | 36,20 | 34,44 | 36,85 |
| IN22-Conv | estilo habla | 37,88 | 34,13 | 32,41 | 29,93 | 35,12 |

En COMET (Unbabel/wmt22-comet-da) el modelo es mejor o igual que IndicTrans2 200M y que los cuatro modelos mayores en las seis pruebas. En habla real (647 clips de Google FLEURS en ingles transcritos por ADA-STT y traducidos), ADA obtiene 52,33 chrF++ frente a 51,47 de IndicTrans2 200M (+0,86 [+0,47, +1,24]). Con transcripcion perfecta ambos modelos empatan (56,97 frente a 56,65). En una comparacion ciega de 50 clips, ADA fue mejor en 23, igual en 18 y peor en 9.

Rendimiento en CPU (int8, 4 hilos, 200 frases una a una, Intel i7-13645HX): media de 0,128 s por frase, percentil 90 de 0,224 s y maximo de 0,318 s.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecucion en CPU en formato int8 (221 MB en disco).
- GPU: no requerida. Los resultados de referencia se midieron en GPU, pero el modelo int8 en CPU queda a menos de 0,5 chrF++ de esos numeros.
- Cabe en cualquier portatil o equipo de escritorio con CPU moderna; el autor reporta 0,128 s por frase en un Intel i7-13645HX con 4 hilos.
- Opciones de despliegue: CTranslate2 (formato nativo del repositorio), libreria `ada-translate` (Python y CLI) y el paquete `ada-speech` para el pipeline con ADA-STT. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de chat.
- Latencia y throughput: 0,128 s de media por frase, 0,224 s en el percentil 90 y 0,318 s en el peor caso, medidos en CPU con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Direccion | chrF++ FLORES limpio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA-Translate en-ta | 200M | en a ta | 56,69 | MIT | Hugging Face, CTranslate2 |
| IndicTrans2 en-indic-dist | 200M | en a indico | 56,65 | MIT (segun el modelo base) | Hugging Face |
| NLLB-200 distilled | 600M | multilingue | 51,35 | CC-BY-NC 4.0 | Hugging Face |
| NLLB-200 | 1,3B | multilingue | 53,13 | CC-BY-NC 4.0 | Hugging Face |
| MADLAD-400 | 3B | multilingue | 46,83 | Apache 2.0 (segun el modelo) | Hugging Face |
| SeamlessM4T v2 | 2,3B | multilingue | 52,54 | CC-BY-NC 4.0 | Hugging Face |

El modelo supera a todas las alternativas en las seis pruebas evaluadas segun el bootstrap pareado del autor, con un tamano entre 3 y 15 veces menor. Frente a su modelo base, la mejora se concentra en entradas de estilo habla (hasta +2,63 chrF++ en IN22-Gen).

## Limitaciones y advertencias

- Solo cubre la direccion ingles a tamil; la direccion inversa requiere el repositorio separado `ada-translate-ta-en-200m`.
- La evaluacion se limita a seis pruebas (FLORES-200, IN22-Gen, IN22-Conv en version limpia y estilo habla) y a un conjunto de 647 clips de FLEURS; no hay datos publicados sobre dominios especializados como medicina, legal o jerga tecnica.
- El ajuste se realizo sobre 233.844 pares del corpus BPCC; el rendimiento fuera de ese dominio (por ejemplo, tamil coloquial o dialectos) no esta documentado.
- Los benchmarks son autoinformados por el autor; no se ha verificado de forma independiente.
- Riesgo de alucinacion y de errores en cifras, nombres propios y terminologia tecnica, comun en modelos de traduccion de este tamano; el autor senala que MADLAD-400 altera hechos en tamil y que COMET lo detecta, pero no se aportan datos equivalentes sobre ADA.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base IndicTrans2 y de los datasets empleados (BPCC) antes de un despliegue en produccion.
- El modelo no es un modelo de chat ni de razonamiento: no admite instrucciones, tool calling ni conversaciones multi-turno.
- No se dispone de informacion sobre longitud maxima de contexto ni sobre sesgos linguisticos especificos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abishek-aiml/ada-translate-en-ta-200m
- Modelo inverso (tamil a ingles): https://huggingface.co/abishek-aiml/ada-translate-ta-en-200m
- Modelo de reconocimiento del habla asociado: https://huggingface.co/abishek-aiml/ada-stt-tamil-244m
- Dataset de benchmark: https://huggingface.co/datasets/abishek-aiml/ada-tamil-translate-bench
- Modelo base: https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
- Dataset BPCC: https://huggingface.co/datasets/ai4bharat/BPCC
