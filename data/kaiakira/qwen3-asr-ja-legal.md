# kaiakira/qwen3-asr-ja-legal

## Resumen

qwen3-asr-ja-legal es un modelo de reconocimiento automático del habla (ASR) en japonés especializado en terminología del ámbito legal. Lo desarrolla el usuario kaiakira a partir de lilfugu-transformers, un modelo derivado de Qwen3-ASR-1.7B, mediante un ajuste fino orientado a vocabulario jurídico: términos legales, nombres de organismos (tribunales, fiscalías, comisarías), cifras, fechas y topónimos.

El objetivo es cubrir un hueco habitual en los ASR generalistas en japonés: la transcripción fiable de jerga jurídica y de las convenciones ortográficas del sector (por ejemplo, la forma de escribir okurigana según las normas de la Oficina Legislativa del Gabinete, con formas como «申立て» o «申立書»). Para ello se entrenó con unas 61.000 muestras de voz sintética de contenido legal generadas con TTS, mezcladas con corpus generales en japonés (ReazonSpeech y Common Voice).

El modelo pesa 2.038.052.480 parámetros (unos 2.000 millones), se distribuye en precisión BF16 en un repositorio de 4,1 GB, y se publica bajo licencia Apache-2.0. Su relevancia práctica reside en el nicho: es un ASR ajustado para transcripción jurídica en japonés con métricas de CER publicadas por el autor sobre dominios legales y generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_asr (modelo ASR transformer derivado de Qwen3-ASR-1.7B vía lilfugu-transformers; incluye componente «thinker» con configuración de generación) |
| Parámetros totales | 2.038.052.480 |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 4,1 GB en BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-ASR-1.7B a través de lilfugu-transformers, con un codificador de audio y un decodificador de tipo transformer autoregresivo (el author referencia el atributo `thinker`, habitual en los modelos Qwen3-ASR). Durante el ajuste se congeló el codificador de audio y se entrenaron el resto de parámetros.

El proceso de entrenamiento parte de cuatro ajustes finos independientes, todos con 2 épocas, tasa de aprendizaje 1e-5 y tamaño de lote 16, que combinan las 60.970 muestras de voz sintética legal con distintos subconjuntos de datos generales: variantes A y A2 con ReazonSpeech (13.000-14.000 muestras) más unas 20.000 de Common Voice; la variante B con unas 40.000 de Common Voice; y la variante C con todo ReazonSpeech. Después se promediaron las cuatro variantes y se mezclaron con el modelo original según `0,2 × lilfugu + 0,8 × media de las cuatro`, para recuperar rendimiento de transcripción general que se degradaba al entrenar solo con datos legales.

La voz sintética legal (60.970 muestras) se generó con Irodori-TTS v4.1-Small (MIT), sin voz de referencia y sin voces de personas reales, a partir de frases y palabras con terminología jurídica generadas por un modelo de lenguaje; las palabras con riesgo de lectura errónea se proporcionaron en kana. Los datos generales provienen de ReazonSpeech small (28.856 muestras, audio de televisión; CDLA-Sharing-1.0) y Common Voice japonés (41.352 muestras; CC0). El conjunto de entrenamiento no se ha publicado.

## Capacidades

- Reconocimiento automático del habla en japonés orientado a terminología legal: términos jurídicos, nombres de organismos, cifras, fechas y topónimos.
- Normalización ortográfica alineada con la convención legislativa japonesa en okurigana y formas compuestas (如 «申立て», «申立書», «申立時», «差押後»).
- Decodificación configurable: el autor recomienda beam 4, que mejora ligeramente sobre greedy en las métricas publicadas.
- API de inferencia vía el paquete `qwen_asr` (`Qwen3ASRModel.from_pretrained`, `model.transcribe(audio=..., language="Japanese")`).
- Transcripción de vocabulario general en japonés conservada mediante la mezcla con el modelo base (ReazonSpeech y Common Voice).
- No consta soporte de tool calling, agentes, visión ni audio más allá de ASR; tampoco se documentan capacidades multilingües fuera del japonés.

## Casos de uso

- Transcripción de vistas y audiencias judiciales: el modelo reconoce nombres de órganos (juzgados, fiscalías), fechas y terminología procesal, lo que reduce correcciones manuales en actas de largas sesiones grabadas.
- Digitalización de interrogatorios y declaraciones policiales: la cobertura de cifras, fechas y topónimos permite generar borradores de transcripción más utilizables en expedientes.
- Atención y gestión en despachos legales: gestión de llamadas grabadas o buzones de voz de clientes, con terminología administrativa y de procedimiento reconocida de forma coherente con la ortografía jurídica.
- Subtitulado y archivo de documentos normativos en audio: grabaciones de sesiones parlamentarias, cursos de formación jurídica o podcast legales, donde la consistencia en okurigana y términos del arts reduce la post-edición.
- Generación de actas y minutados a partir de audio de procedimientos administrativos (notificaciones, trámites, expedientes), aprovechando el vocabulario de organismos y formularios.
- Búsqueda y recuperación sobre archivos de audio jurídicos: indexar transcripciones de llamadas o testimonios en un repositorio interno para búsqueda por texto, gracias a la fidelidad en nombres propios y cifras.

## Benchmarks y rendimiento

Métricas publicadas por el autor: tasa de error de caracteres (CER, %), calculada excluyendo puntuación y espacios, con la okurigana de referencia normalizada a la convención indicada y sin pasar palabras de contexto (hint). El propio autor advierte que los dos conjuntos de evaluación legal son de voz sintética (Gemini e Irodori) y que no se han medido con voces humanas reales.

| Conjunto de evaluación | Muestras | Greedy | Beam 4 |
|---|---|---|---|
| Texto y palabras legales (voz Gemini) | 2.437 | 1,39 | 1,33 |
| Texto y palabras legales (voz Irodori) | 2.385 | 0,89 | 0,86 |
| Common Voice japonés | 1.000 | 8,80 | 8,20 |
| FLEURS japonés | 650 | 5,70 | 5,33 |

Datos adicionales sobre palabras aisladas (solo nombres de organismos, greedy): siglas 5,69 % y nombre completo 2,43 % con voz Gemini; siglas 2,73 % y nombre completo 1,29 % con voz Irodori.

No se publican comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16 los 2.038.052.480 parámetros ocupan unos 4,1 GB solo en pesos; con estado de activaciones y codificador de audio se sitúa previsiblemente por encima de 6-8 GB, aunque el autor no publica cifras.
- GPU recomendadas: no hay recomendaciones explícitas del autor; por tamaño, GPU con 16 GB o más (RTX 4080/4090, A100, H100) permiten inferencia en BF16 sin cuantizar.
- Compatibilidad con GPU de consumo: por tamaño de pesos (4,1 GB en BF16) es esperable que quepa en GPU consumer de 8-12 GB y, con cuantización, en equipos de 6-8 GB; no hay datos experimentales publicados.
- Despliegue: la única vía documentada es el paquete `qwen_asr` con `dtype=torch.bfloat16` y `device_map="cuda:0"`, usando el atributo `thinker.generation_config.num_beams`. No consta soporte verificado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que beam 4 ofrece calidad igual o ligeramente superior a greedy, sin medir tiempos.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados por el autor. La comparación cualitativa disponible se limita a la cadena de modelos base y a otros ASR japoneses de referencia, sin cifras de benchmark compartidas en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3-asr-ja-legal | 2.038.052.480 | no disponible | Apache-2.0 | Hugging Face (kaiakira) | Ajustado para japonés legal; CER publicado en dominios legales y generales |
| Qwen3-ASR-1.7B | no disponible (aprox. 1,7 B por el nombre) | no disponible | Apache-2.0 | Hugging Face (Qwen) | Modelo base generalista de ASR |
| lilfugu-transformers | no disponible | no disponible | Apache-2.0 | Hugging Face (holotherapper) | Base directa de este ajuste; derivado de Qwen3-ASR-1.7B |

## Limitaciones y advertencias

- Las evaluaciones legales se hicieron únicamente con voz sintética (Gemini e Irodori), no con voz humana real; el rendimiento en grabaciones reales de ámbito jurídico no está medido.
- El modelo se entrenó con voz sintética generada con Irodori-TTS, el mismo motor usado en uno de los conjuntos de evaluación, lo que puede inflar los resultados en ese conjunto.
- En palabras aisladas puede escribir «申立て書» en lugar de «申立書».
- Con beam 4 puede transcribir unidades en katakana (por ejemplo, km → キロメートル).
- Solo soporta japonés; no se documentan otros idiomas.
- El entrenamiento se apoya en datos generales con condiciones particulares (ReazonSpeech bajo CDLA-Sharing-1.0, con uso justificado por el autor en el artículo 30-4 de la ley de derechos de autor japonesa); esto puede afectar a la distribución comercial de productos derivados.
- No se han publicado los datos de entrenamiento, lo que dificulta la reproducibilidad y la auditoría de sesgos.
- Alucinaciones y sesgos: no hay caracterización publicada; tratándose de ASR especializado en terminología legal, conviene revisión humana en transcripciones con consecuencias legales.
- Licencia Apache-2.0 del modelo y de los modelos base; los datos de entrenamiento tienen sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaiakira/qwen3-asr-ja-legal
- Modelo base: https://huggingface.co/holotherapper/lilfugu-transformers
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio qwen_asr: https://github.com/QwenLM/Qwen3-ASR
- Irodori-TTS v4.1-Small: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Dataset ReazonSpeech: https://huggingface.co/datasets/reazon-research/reazonspeech
- Common Voice japonés: https://commonvoice.mozilla.org/ja
