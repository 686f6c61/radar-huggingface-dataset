# hsilvosa/hsc-wuxia-marianmt-zh-en

## Resumen

El modelo `hsilvosa/hsc-wuxia-marianmt-zh-en` es un modelo de traduccion automatica chino-ingles basado en la arquitectura MarianMT (seq2seq transformer) y obtenido mediante ajuste fino completo de `Helsinki-NLP/opus-mt-zh-en`. Lo desarrolla el autor hsilvosa en el marco de su Trabajo de Fin de Grado "Enfoques de traduccion automatica con modelos de lenguaje en obras wuxia" (Grado en Ciencia e Ingenieria de Datos, Universidade da Coruna). Su proposito es traducir literatura wuxia y xianxia del chino al ingles, un dominio con vocabulario muy especifico (terminos marciales, cultivacion, toponimia y nombres propios) que los modelos genericos traducen con frecuencia de forma deficiente.

El modelo tiene 77.484.009 parametros (aproximadamente 77,5 M) y un tamano de repositorio de 0,3 GB en formato safetensors, con licencia CC-BY-4.0. La relevancia practica esta en la mejora medida sobre el modelo base en el conjunto de test del trabajo: SacreBLEU pasa de 5,12 a 28,39 y COMET de 59,06 a 77,57, lo que indica que el ajuste fino corrige de forma sustancial la deriva de dominio en un corpus literario especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder seq2seq) |
| Parametros totales | 77.484.009 (aprox. 77,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso una longitud maxima de secuencia de 128 tokens |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en safetensors; no se documentan variantes GGUF, ONNX ni cuantizaciones) |
| Idiomas soportados | chino (zh) a ingles (en); el campo de idiomas del Hub no esta disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se trata de un transformer encoder-decoder de tipo MarianMT, la arquitectura de traduccion neuronal de Helsinki-NLP, con 77,5 M de parametros en total. El modelo parte de los pesos de `Helsinki-NLP/opus-mt-zh-en` y se somete a un ajuste fino arquitectonico completo (todos los pesos se actualizan), no a tecnicas de adaptacion como LoRA. El entrenamiento se realizo sobre un corpus paralelo chino-ingles privado de novelas wuxia y xianxia, construido especificamente para el TFG y no distribuido publicamente por restricciones de derechos de autor literarios.

Los hiperparametros documentados son: optimizador AdamW, tasa de aprendizaje 2e-5, weight decay 0,01, hasta 10 epocas con parada temprana basada en la perdida de validacion, tamano de lote de 16 por dispositivo/GPU, longitud maxima de secuencia de 128 tokens y semilla 42. No se documenta el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO, que no son habituales en este tipo de modelos de traduccion. La innovacion tecnica del trabajo no reside en la arquitectura, sino en la adaptacion de dominio mediante ajuste fino supervisado sobre un corpus literario especializado.

## Capacidades

- Traduccion de texto chino a ingles en el dominio wuxia y xianxia, incluyendo vocabulario marcial, terminologia de cultivacion y nombres propios.
- Generacion de texto secuencia a secuencia (pipeline `translation`, tarea `text2text-generation`).
- Procesamiento por lotes mediante `MarianTokenizer` y `MarianMTModel` de la libreria transformers.
- No dispone de soporte documentado de tool calling, function calling ni uso como agente.
- No dispone de razonamiento multi-paso, modo de pensamiento ni capacidad multimodal (vision o audio).
- Capacidad multilingue limitada al par chino-ingles; no se documentan otros pares de idiomas.
- Compatible con el endpoint de inferencia del Hub (`endpoints_compatible`).

## Casos de uso

- Traduccion de novelas web wuxia y xianxia al ingles: el modelo puede traducir parrafos y capitulos completos de literatura de genero, un escenario donde el ajuste fino reduce de forma marcada la perdida de terminos culturales frente al modelo base (SacreBLEU 28,39 frente a 5,12).
- Plataformas de publicacion de novelas traducidas: integracion en pipelines de preprocesado y traduccion por lotes de capitulos, con revision humana posterior, para acelerar la localizacion de contenido chino.
- Investigacion en traduccion automatica de dominio literario: el modelo sirve como punto de partida reproducible para experimentos de adaptacion de dominio con MarianMT y para comparar metricas de calidad de traduccion.
- Sistemas de subtitulado o doblaje de series y peliculas de artes marciales: traduccion de dialogos y descripciones con terminologia especifica del genero.
- Herramientas de lectura asistida para lectores de novelas chinas: traduccion bajo demanda de fragmentos de texto seleccionados por el usuario, con baja latencia gracias al reducido tamano del modelo.
- Creacion de glosarios y corpus paralelos: generacion de traducciones preliminares que despues se revisan y anotan para construir recursos terminologicos del dominio wuxia.
- Traduccion de documentacion de videojuegos y material promocional ambientado en el genero wuxia, donde el vocabulario coincide con el del corpus de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test paralelo wuxia del TFG, comparando el modelo base con la version ajustada:

| Metrica | Modelo base (`opus-mt-zh-en`) | Modelo ajustado (`hsc-wuxia-marianmt-zh-en`) | Delta |
|---|---|---|---|
| SacreBLEU | 5,12 | 28,39 | +23,27 |
| chrF | 23,56 | 50,02 | +26,46 |
| ROUGE-L | 27,80 | 57,40 | +29,60 |
| METEOR | 23,71 | 56,55 | +32,84 |
| COMET | 59,06 | 77,57 | +18,51 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas generales (por ejemplo, MMLU o HumanEval), ya que el modelo es especifico de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (float32) para 77,5 M de parametros; aproximadamente 0,3-0,5 GB en float16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, incluidas GTX 1050, RTX 3050, RTX 4060 y superiores, e incluso en CPU.
- Opciones de despliegue: transformers (MarianMTModel y MarianTokenizer), endpoints de inferencia del Hub; no se documentan conversiones a GGUF, ONNX ni soporte en Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hsilvosa/hsc-wuxia-marianmt-zh-en | 77,5 M | no disponible (entrenado con 128 tokens) | MarianMT ajustado a dominio wuxia | CC-BY-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zh-en | no disponible | no disponible | MarianMT generico zh-en | no disponible | Hugging Face |
| Modelos NMT neuronales genericos zh-en (p. ej. variantes Marian o M2M) | no disponible | no disponible | Traduccion generica | variable | Hugging Face |

El modelo ajustado supera al modelo base en todas las metricas evaluadas sobre el test de dominio (SacreBLEU +23,27, COMET +18,51). No se dispone de comparativas con otros modelos de traduccion especializados en wuxia en la informacion proporcionada.

## Limitaciones y advertencias

- El corpus de entrenamiento es privado y no se distribuye por restricciones de derechos de autor, lo que impide reproducir exactamente el ajuste fino.
- La evaluacion se realizo unicamente sobre el conjunto de test del TFG; no hay validacion en dominios generales ni en otros generos literarios.
- El modelo esta especializado en chino-ingles wuxia/xianxia: su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Longitud maxima de secuencia de 128 tokens durante el entrenamiento: los textos largos deben dividirse en segmentos, lo que puede afectar la coherencia entre oraciones.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo base `Helsinki-NLP/opus-mt-zh-en` tiene su propia licencia no detallada en la informacion disponible y conviene verificarla antes de un uso comercial.
- Riesgo de alucinacion y de traduccion literal de terminos culturales; se recomienda revision humana en publicacion editorial.
- No se documentan sesgos especificos, pero al entrenarse sobre literatura de genero puede heredar estereotipos presentes en el corpus.
- El modelo no soporta tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/hsc-wuxia-marianmt-zh-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- Repositorio del proyecto: https://github.com/hsilvosa/hsc-mtl-wuxia
