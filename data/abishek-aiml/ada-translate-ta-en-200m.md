# abishek-aiml/ada-translate-ta-en-200m

## Resumen

ADA-Translate Paalam (tamil a inglés, 200M) es un modelo de traducción automática neuronal especializado en el par tamil-inglés, desarrollado por el usuario abishek-aiml como parte del proyecto ADA-Translate. Se trata de un ajuste fino de IndicTrans2 200M (ai4bharat/indictrans2-indic-en-dist-200M) convertido a CTranslate2 en cuantización int8, pensado para ejecutarse en CPU de portátil sin GPU ni conexión a internet tras la primera descarga.

El modelo resuelve un problema concreto: la traducción de salidas de reconocimiento automático de voz (STT), que carecen de puntuación y presentan números escritos en palabras, además de texto escrito convencional. Con 200 millones de parámetros y un tamaño de repositorio de 0,2 GB, el modelo base es IndicTrans2 en su variante distilled. El contexto máximo no está especificado en la información disponible.

Su relevancia inmediata reside en la eficiencia: con 223 MB en disco y 0,064 segundos por frase en 4 hilos de CPU, supera en los benchmarks publicados a modelos considerablemente mayores como NLLB-200 (600M y 1,3B), MADLAD-400 3B y SeamlessM4T v2 (2,3B) en buena parte de las pruebas, y mejora a su propio modelo base en 5 de 6 tests. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2, variante distilled) |
| Parámetros totales | 200M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (CTranslate2) |
| Idiomas soportados | Tamil (ta) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`, vocabularios JSON, `model.SRC` de SentencePiece) |

## Arquitectura y entrenamiento

El modelo parte de IndicTrans2 200M, un transformer encoder-decoder diseñado para la traducción entre lenguas indicas y el inglés, y se distribuye convertido a CTranslate2 con cuantización int8. El autor lo entrena o ajusta con 233.844 pares de frases tamil-inglés traducidos por humanos, procedentes de la porción humana del dataset AI4Bharat BPCC (subconjuntos Daily, MASSIVE, seed sets e ILCI) y limpiados antes del entrenamiento. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

La innovación principal no está en la arquitectura sino en el tratamiento de los datos: el ajuste se orienta específicamente a texto producido por reconocimiento de voz (sin puntuación, números en palabras, palabras mal oídas). El modelo está cuantizado a int8 para CTranslate2 y se evalúa con métricas chrF++ y COMET sobre conjuntos como FLORES-200, IN22-Gen e IN22-Conv, tanto en texto limpio como en versiones de estilo hablado.

## Capacidades

- Traducción directa de tamil a inglés, el único sentido que cubre este repositorio (el sentido inverso tiene su propio modelo: abishek-aiml/ada-translate-en-ta-200m).
- Manejo de texto tipo salida de STT: sin puntuación, números escritos en palabras y errores de transcripción.
- Funcionamiento en CPU sin GPU y sin internet tras la primera descarga.
- Inferencia mediante CTranslate2, sin dependencia de PyTorch ni de transformers.
- Integración con ADA-STT Tamil (abishek-aiml/ada-stt-tamil-244m) para un pipeline completo de voz en tamil a texto en inglés.
- El paquete `ada-translate` expone un objeto `Translator` que detecta automáticamente la escritura de la entrada (tamil o latina) y dirige cada frase al modelo correspondiente.

## Casos de uso

- Subtitulado y transcripción de audio en tamil: transcribir clips de audio con ADA-STT y traducir cada frase al inglés con este modelo, apto por su baja latencia (0,064 s por frase) y su comportamiento entrenado para texto sin puntuación.
- Traducción en dispositivos sin GPU ni conectividad: al ejecutarse en CPU y ocupar 223 MB en disco, encaja en portátiles, sistemas embebidos o entornos aislados donde no es viable desplegar modelos de varios gigabytes.
- Localización de contenido en tamil: traducción de artículos, noticias o publicaciones a inglés en pipelines batch de traducción, con la ventaja de una licencia MIT sin restricciones comerciales.
- Atención ciudadana o soporte en tamil: traducir consultas o mensajes recibidos en tamil hacia inglés para que un operador o sistema posterior los procese en inglés.
- Transcripción de notas de voz y mensajes de voz en aplicaciones de mensajería: combinar STT en tamil con este modelo para obtener el texto traducido sin depender de servicios en la nube.
- Evaluación e investigación en traducción de lenguas de baja resources: punto de partida ligero para estudios de calidad de traducción tamil-inglés con bases reproducibles (dataset de benchmark publicado).
- Procesamiento offline de archivos de audio históricos o archivísticos en tamil: conversión masiva de grabaciones a texto en inglés sin requerir infraestructura de GPU.

## Benchmarks y rendimiento

Resultados de chrF++ (mayor es mejor) publicados en la model card, con intervalos de confianza del 95 % por bootstrap pareado (1000 remuestreos):

### Frente al modelo base (IndicTrans2 200M)

| Test | Entrada | ADA | IndicTrans2 200M | Diferencia |
|---|---|---|---|---|
| FLORES-200 devtest | limpio | 59,25 | 59,26 | -0,01 (equivalente) |
| FLORES-200 devtest | estilo hablado | 57,30 | 55,72 | +1,58 |
| IN22-Gen | limpio | 58,41 | 57,92 | +0,49 |
| IN22-Gen | estilo hablado | 56,15 | 53,50 | +2,65 |
| IN22-Conv | limpio | 46,20 | 45,77 | +0,43 |
| IN22-Conv | estilo hablado | 44,61 | 43,55 | +1,06 |

### Frente a modelos mayores

| Test | Entrada | ADA (200M) | NLLB-200 (1,3B) | NLLB-200 (600M) | MADLAD-400 (3B) | SeamlessM4T v2 (2,3B) |
|---|---|---|---|---|---|---|
| FLORES devtest | limpio | 59,25 | 59,05 (equivalente) | 55,83 | 56,14 | 57,88 |
| FLORES devtest | estilo hablado | 57,30 | 55,76 | 52,47 | 54,17 | 54,48 |
| IN22-Gen | limpio | 58,41 | 56,82 | 53,35 | 54,51 | 54,82 |
| IN22-Gen | estilo hablado | 56,15 | 51,86 | 48,21 | 51,85 | 50,59 |
| IN22-Conv | limpio | 46,20 | 45,67 (equivalente) | 43,79 | 44,01 | 45,45 |
| IN22-Conv | estilo hablado | 44,61 | 43,73 | 41,82 | 43,46 | 43,85 |

### Voz real (FLEURS, 591 clips en tamil transcritos con ADA-STT)

| | ADA | IndicTrans2 200M | Diferencia |
|---|---|---|---|
| Voz en tamil a inglés | 52,27 | 50,72 | +1,55 |

En COMET (Unbabel/wmt22-comet-da), el modelo iguala o supera a IndicTrans2 200M, NLLB-200 600M, MADLAD-400 y SeamlessM4T v2 en los 6 tests, con una única pérdida frente a NLLB-200 1,3B en FLORES limpio (0,8707 frente a 0,8736). En una comprobación ciega de 50 clips en ambos sentidos, ADA fue mejor en 23, equivalente en 18 y peor en 9.

## Requisitos de hardware

- Inferencia en CPU: requisito principal del modelo; funciona sin GPU.
- Tamaño en disco: 223 MB en CTranslate2 int8; repositorio de 0,2 GB.
- VRAM: no aplica para el despliegue previsto en CPU (no se proporcionan cifras de VRAM para ejecución en GPU).
- Velocidad medida en CPU: 0,064 s de media por frase con int8 y 4 hilos; percentil 90 de 0,109 s; máximo de 0,172 s (Intel i7-13645HX, sin otras cargas).
- Superficie de ejecución: CTranslate2 directamente o mediante el paquete `ada-translate`; no se mencionan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Requiere SentencePiece (`model.SRC`) y los ficheros de vocabulario de origen y destino.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | chrF++ IN22-Gen (limpio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA-Translate Paalam (ta-en, 200M) | 200M | No disponible | 58,41 | MIT | Hugging Face, CTranslate2 |
| IndicTrans2 200M (modelo base) | 200M | No disponible | 57,92 | No disponible en esta ficha | Hugging Face (AI4Bharat) |
| NLLB-200 600M | 600M | No disponible | 53,35 | No disponible en esta ficha | Hugging Face (Meta) |
| SeamlessM4T v2 | 2,3B | No disponible | 54,82 | No disponible en esta ficha | Hugging Face (Meta) |
| MADLAD-400 3B | 3B | No disponible | 54,51 | No disponible en esta ficha | Hugging Face (Google) |

En el mismo par tamil-inglés, ADA iguala o supera a los modelos mayores en las pruebas publicadas, con un tamaño de 200 millones de parámetros y licencia MIT.

## Limitaciones y advertencias

- Cubre únicamente el sentido tamil a inglés; para inglés a tamil hay que usar el modelo hermano abishek-aiml/ada-translate-en-ta-200m.
- El contexto máximo no está especificado, por lo que el procesamiento es por frases individuales.
- El rendimiento en dominios no representados en BPCC (técnico especializado, jerga, lenguaje informal) no está avalado por los benchmarks publicados.
- Riesgo de alucinación o de traducciones erróneas no cuantificado en la model card; las métricas chrF++ y COMET miden similitud frente a referencias.
- Los benchmarks se han generado excluyendo los datos de evaluación del entrenamiento, pero no hay pruebas independientes de terceros.
- Disponible en CTranslate2; no se ofrecen pesos en formatos convencionales como GGUF ni safetensors en este repositorio.
- El contador de descargas (31) y de likes (0) indica un modelo muy reciente, con poca validación comunitaria.
- La caché de latencia se midió en un Intel i7-13645HX específico; los tiempos pueden variar en otros procesadores.

## Enlaces

- Modelo principal: https://huggingface.co/abishek-aiml/ada-translate-ta-en-200m
- Modelo complementario (en-ta): https://huggingface.co/abishek-aiml/ada-translate-en-ta-200m
- ADA-STT Tamil: https://huggingface.co/abishek-aiml/ada-stt-tamil-244m
- Modelo base: ai4bharat/indictrans2-indic-en-dist-200M (Hugging Face)
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/BPCC
- Benchmark: https://huggingface.co/datasets/abishek-aiml/ada-tamil-translate-bench
