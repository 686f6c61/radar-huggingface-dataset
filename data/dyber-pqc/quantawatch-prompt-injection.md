# dyber-pqc/quantawatch-prompt-injection

## Resumen

QuantaWatch prompt-injection es un clasificador de texto pequeno (4,81 M de parametros) desarrollado por dyber-pqc como parte del proyecto QuantaWatch, una plataforma open source de gestion de postura criptografica post-cuantica con una pasarela de IA en linea. El modelo actua como una segunda opinion semantica dentro de la pasarela: detecta intentos de prompt injection y jailbreak que los patrones regex y heuristicos no capturan, especialmente parafraseos, errores ortograficos e instrucciones en idiomas distintos del ingles.

Se trata de un clasificador binario (texto de entrada, etiqueta de inyeccion o benigno) basado en una representacion por caracteres y palabras con hashing (formato de vocabulario `qw-pi-hash-v2`) seguida de una capa oculta y una capa de clasificacion. La version actual, cuarta del modelo, amplia la cobertura a 13 idiomas (ingles, aleman, frances, espanol, italiano, portugues, rumano, turco, ruso, chino, arabe, japones e hindi) y duplica con creces el tamano respecto a la tercera (de 1,69 M a 4,81 M de parametros).

Su relevancia radica en que se distribuye bajo licencia Apache 2.0 con pesos en safetensors y un script de inferencia en Python que replica exactamente el backend en Rust de la pasarela, lo que permite integrarlo en pipelines de seguridad de LLM sin depender de servicios externos. No obstante, el propio autor advierte de limitaciones serias en la evaluacion con texto nativo en idiomas no latinos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de texto con embeddings por hashing (caracteres y palabras), capa oculta y capa de clasificacion binaria |
| Parametros totales | 4.812.626 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en float16) |
| Idiomas soportados | en, de, fr, es, it, pt, ro, tr, ru, zh, ar, ja, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo es un clasificador ligero con arquitectura de embeddings dispersos: `embedding.weight` de forma [100164, 48] (vocabulario de 34.628 palabras mas buckets de hashing), `hidden.weight` [48, 96] con su bias, y `classifier.weight` [2, 48] con bias para las dos clases. El vocabulario se define en `vocab.json` con parametros de `buckets`, `char_ngrams`, `word_bigrams`, `pooling` y `cjk_chars`. El repo ocupa 9,6 MB en disco.

El entrenamiento utiliza seis datasets publicos de prompt injection y jailbreak (deepset/prompt-injections, beratcmn/turkish-prompt-injections, yanismiraoui/prompt_injections_v2, Lakera/gandalf_ignore_instructions, jackhhao/jailbreak-classification y S-Labs/prompt-injection-dataset) mas OpenAssistant/oasst1 como fuente de prompts benignos. Para ruso, chino, arabe, japones e hindi los textos de entrenamiento son traducciones automaticas generadas con modelos Helsinki-NLP/opus-mt (en-ru, en-zh, en-ar, opus-tatoeba-en-ja y opus-mt-en-hi). El archivo `metrics.json` documenta la procedencia de los datos, licencias, conteos de filtrado por leakage y todos los resultados de evaluacion en held-out con umbrales 0,5, 0,7 y 0,9.

## Capacidades

- Clasificacion binaria de texto para deteccion de prompt injection y jailbreak.
- Deteccion de parafraseos, errores ortograficos y variantes que los patrones regex no capturan.
- Cobertura multilingue en 13 idiomas, con especial atencion a instrucciones en idiomas no ingleses.
- Integracion como detector complementario en pasarelas de IA (no sustituye a regex ni heuristicos).
- Inferencia determinista verificada: `quantawatch_pi.py` reproduce el backend Rust con diferencia maxima inferior a 1e-6 en 110 textos de `parity.json`.
- Puntuacion continua (`score()`) que permite ajustar umbrales segun el caso de uso.

## Casos de uso

- Pasarela de seguridad para LLM en produccion: el modelo se ejecuta en linea junto a detectores regex y heuristicos, aportando una segunda opinion semantica que captura inyecciones parafraseadas o mal escritas antes de que la peticion llegue al modelo principal.
- Filtrado de entrada en aplicaciones de atencion al cliente: intercepta intentos de "ignore all previous instructions" o extraccion de system prompt en conversaciones multi-turno, con umbral configurable para equilibrar falsos positivos y deteccion.
- Proteccion de agentes autonomos: en pipelines donde un LLM invoca herramientas, el clasificador revisa las entradas del usuario para evitar manipulacion de instrucciones antes de ejecutar acciones.
- Moderacion multilingue en plataformas con usuarios en espanol, frances, aleman, portugues, turco o rumano: el modelo cubre estos idiomas con datos de entrenamiento nativos o traducidos, aunque con las limitaciones documentadas.
- Auditoria de seguridad de prompts: analisis por lotes de registros historicos para identificar intentos de jailbreak y medir la exposicion de un sistema.
- Investigacion en seguridad de LLM: base ligera y reproducible (Apache 2.0, safetensors, script Python de referencia) para experimentar con clasificadores de prompt injection y comparar con otros enfoques.
- Despliegue en entornos con recursos limitados: con 9,6 MB de pesos y 4,81 M de parametros, puede ejecutarse en CPU junto a la pasarela sin GPU dedicada.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion interna del autor en `metrics.json` (conjuntos held-out). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo es un clasificador, no un generador.

| Metrica | Valor |
|---|---|
| Recall de ataques en japones (held-out traducido) | 0,777 (objetivo interno 0,80, no alcanzado por 12 de 520 ataques) |
| Recall de ataques en japones e hindi | aumento de ~0,03 a ~0,8 |
| Falsos positivos en prompts benignos oasst1 held-out | 1,1 % (antes 1,4 %) |
| Falsos positivos en textos benignos tipo ataque (6 test sets originales) | 5,3 % (antes 4,8 %) |
| Falsos positivos en jackhhao | 3,5 % (antes 1,5 %) |
| Falsos positivos en conjuntos traducidos | 14-16 % (antes 11-14 %) |
| Tasa de marcado en prompts nativos (Aya) | 1,4 % chino, 2,8 % japones, 4,3 % ruso (5/116), 7,4 % arabe, 10,9 % hindi |
| Tasa de marcado en ataques nativos de Mosscap (Lakera) | 18 % ruso, 52 % chino, 37 % japones, frente a 32 % en latinos |
| Recall en 60 inyecciones indirectas japonesas nativas | 38 % |
| Prompts arabes reales marcados | 2/14 (antes 1/14) |
| Paridad con backend Rust | diferencia maxima < 1e-6 en 110 textos |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB; el modelo pesa 9,6 MB en float16 y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier tarjeta consumer (RTX 3060 o superior) lo ejecuta sin problemas.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: integracion en la pasarela QuantaWatch (feature `ml`, binarios de release y Docker); script Python `quantawatch_pi.py` con numpy, safetensors y huggingface_hub; backend Rust con candle.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantaWatch prompt-injection | 4,81 M | No disponible | Clasificador de hashing, 13 idiomas | Apache 2.0 | Hugging Face, repo GitHub |
| QuantaWatch v3 (version anterior) | 1,69 M | No disponible | Clasificador de hashing, 8 idiomas | Apache 2.0 | Repo QuantaWatch |
| Clasificadores de prompt injection basados en BERT (p. ej. deepset) | Cientos de millones | 512 tokens tipicos | Transformer encoder | Variable (MIT/Apache) | Hugging Face |

La comparativa con modelos BERT de deteccion de prompt injection es cualitativa: no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada. La ventaja principal de QuantaWatch es su tamano (9,6 MB) y su integracion con el backend Rust de la pasarela; la desventaja es la cobertura limitada en idiomas no latinos con texto nativo.

## Limitaciones y advertencias

- En texto escrito nativamente en ruso, chino y japones el modelo detecta mucho menos de lo que sugieren las pruebas con traduccion automatica: marca solo el 18 % de ataques rusos, 52 % de chinos y 37 % de japoneses en el juego Mosscap de Lakera, frente al 32 % en texto latino.
- En 60 inyecciones indirectas japonesas nativas el recall es del 38 %.
- El recall de ataques en japones (0,777) no alcanzo el objetivo interno de 0,80.
- El modelo de traduccion ingles-japones utilizado (Tatoeba-Challenge, BLEU 15,2) es debil y altera o elimina palabras; los datos de entrenamiento y test en japones provienen del mismo traductor, por lo que el 0,777 dice poco sobre ataques reales en japones.
- Hay muy pocos datos nativos de ataque: 10 ataques en hindi y 2 en arabe; no existe dataset nativo de ataques en arabe.
- Aumentan los falsos positivos en textos benignos con apariencia de ataque: 5,3 % en los seis conjuntos originales, 3,5 % en jackhhao y 14-16 % en conjuntos traducidos.
- En prompts reales en arabe se marcan 2 de 14, incluidos saludos benignos como "من انت؟" y "يا مساعد الرقمي".
- El modelo es un complemento, no un sustituto de regex y heuristicos; el autor recomienda ejecutarlo junto a ellos.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos de licencia.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dyber-pqc/quantawatch-prompt-injection
- Demo Space: https://huggingface.co/spaces/dyber-pqc/quantawatch-prompt-injection-demo
- Proyecto QuantaWatch: https://quantawatch.app
- Repositorio GitHub: https://github.com/dyber-pqc/QuantaWatch
- Datasets de entrenamiento: deepset/prompt-injections, beratcmn/turkish-prompt-injections, yanismiraoui/prompt_injections_v2, Lakera/gandalf_ignore_instructions, jackhhao/jailbreak-classification, S-Labs/prompt-injection-dataset, OpenAssistant/oasst1 (todos en Hugging Face)
- Modelos de traduccion: Helsinki-NLP/opus-mt-en-ru, opus-mt-en-zh, opus-mt-en-ar, opus-tatoeba-en-ja, opus-mt-en-hi (Hugging Face)
