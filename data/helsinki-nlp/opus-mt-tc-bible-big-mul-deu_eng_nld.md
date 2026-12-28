# Helsinki-NLP/opus-mt-tc-bible-big-mul-deu_eng_nld

## Resumen

`opus-mt-tc-bible-big-mul-deu_eng_nld` es un modelo de traducción automática neuronal desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki), perteneciente a la familia OPUS-MT y entrenado dentro del proyecto OPUS. Concretamente, es un modelo multilingüe "big" de la variante `tc-bible`, entrenado con datos paralelos de la Biblia, que traduce desde más de 600 idiomas de origen hacia tres idiomas de destino: alemán, inglés y neerlandés.

El modelo emplea una arquitectura transformer encoder-decoder de tipo Marian, con 236 millones de parámetros en total, y se distribuye bajo licencia Apache 2.0 en formato safetensors para la librería `transformers`. Resuelve el problema de la traducción de muy bajos recursos hacia lenguas de alto recursos: al compartir un único modelo para cientos de pares de idiomas, evita entrenar un checkpoint por par y aprovecha el dominio bíblico común como señal de transferencia.

Su relevancia radica en la cobertura lingüística extrema (más de 600 códigos ISO 639 de origen) con un único checkpoint de tamaño moderado, lo que lo hace útil para investigación en lenguas minoritarias, documentación lingüística y pipelines de traducción de bajo coste computacional. En el conjunto de evaluación Tatoeba (v2020-07-28 a v2023-09-26) declara un BLEU de 41,7 y un chr-F de 0,611.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 236.252.226 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Más de 600 idiomas de origen (códigos ISO 639: aa, af, ar, bg, bn, ca, cs, da, de, el, en, es, et, eu, fa, fi, fr, gl, he, hi, hr, hu, id, is, it, ja, ko, lt, lv, mk, mt, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, ta, te, th, tr, uk, vi, zh, zu, entre otros muchos) hacia tres destinos: alemán (deu), inglés (eng) y neerlandés (nld) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también compatibles con PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar orientado a traducción automática, con atención multi-cabeza y sin mecanismos de mezcla de expertos ni capas recurrentes. Cuenta con 236,25 millones de parámetros, un tamaño propio de la variante "big" de OPUS-MT, que amplía la capacidad respecto a los modelos "base" de la familia.

El entrenamiento se realizó sobre el corpus paralelo de la Biblia (`tc-bible`), lo que define el dominio y la naturaleza de los datos: textos religiosos alineados en cientos de lenguas, lo que permite cubrir idiomas con muy pocos recursos digitales. El nombre del checkpoint indica una dirección multilingüe (`mul`) hacia tres idiomas de destino (`deu_eng_nld`). No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición interna del dataset, ni sobre el uso de técnicas de alineación posterior como RLHF o DPO; estos datos figuran como no disponibles. La innovación principal es la cobertura lingüística masiva con un único modelo compartido, en lugar de checkpoints específicos por par.

## Capacidades

- Traducción automática de más de 600 idiomas de origen hacia alemán, inglés y neerlandés.
- Generación de texto condicionada (text2text) para tareas de traducción secuencia a secuencia.
- Cobertura de lenguas de muy bajos recursos y lenguas minoritarias (ámbito africano, oceánico, amerindio, asiático, europeo histórico).
- Soporte de inferencia mediante la librería `transformers` (pipeline `translation`) y pesos en safetensors.
- No dispone de soporte de tool calling, function calling, agentes, modo de razonamiento extendido, visión ni audio.
- Capacidad multilingüe de entrada amplia, pero de salida restringida a tres idiomas.

## Casos de uso

- Traducción de textos de bajos recursos hacia inglés como puente: el modelo traduce directamente de lenguas minoritarias a inglés, lo que resulta útil para que investigadores accedan a corpora en idiomas poco representados sin depender de modelos de propósito general.
- Documentación y preservación lingüística: traducción de materiales etnográficos, glosarios y textos religiosos hacia inglés, alemán o neerlandés para su catalogación en repositorios académicos.
- Traducción de contenido digital en plataformas multilingües: envío de comentarios, títulos o descripciones escritas en lenguas no cubiertas por modelos comerciales hacia inglés o alemán para moderación o búsqueda.
- Pipelines de traducción por lotes en entornos de bajos recursos: al contar con solo 236 M de parámetros, puede ejecutarse en CPU o en GPU de gama media para traducir grandes volúmenes de texto sin infraestructura dedicada.
- Servicio de traducción especializado en dominio bíblico o religioso: útil para organizaciones que digitalizan y traducen textos de este ámbito a inglés, alemán o neerlandés manteniendo coherencia terminológica.
- Investigación en transferencia entre idiomas: base para experimentos de evaluación de cobertura lingüística o comparativas de modelos en lenguas no comerciales.
- Enriquecimiento de datasets: generación de traducciones automáticas hacia inglés que luego se emplean como señales débiles en entrenamiento o evaluación de sistemas multilingües.

## Benchmarks y rendimiento

| Tarea | Conjunto de evaluación | Métrica | Valor |
|---|---|---|---|
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 41,7 |
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0,61102 |

Los valores declarados por el autor no están verificados (campo `verified: false` en el model-index). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,95 GB (236 M de parámetros); en fp16/bf16 alrededor de 0,5 GB; con cuantización a 8 bits se reduce a unos 0,25 GB.
- GPU recomendadas: cualquier GPU comercial con más de 2 GB de VRAM es suficiente (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100); el modelo no requiere GPUs de gama alta.
- Cabe en GPUs de consumo y también en CPU para cargas moderadas, dado su tamaño reducido.
- Opciones de despliegue: `transformers` (pipeline `translation`), TorchServe, ONNX Runtime; no se confirma soporte nativo de vLLM, llama.cpp, Ollama ni TGI en la información disponible, ya que el formato GGUF no aparece en los tags del repositorio.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Cobertura lingüística | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-bible-big-mul-deu_eng_nld | 236,25 M | Más de 600 lenguas a deu/eng/nld | Apache 2.0 | Hugging Face |
| Otros OPUS-MT de la familia `tc-bible` | No disponible en la información | Similar, distinto conjunto de destinos | Apache 2.0 | Hugging Face |
| Modelos generalistas tipo NLLB-200 | No disponible en la información | Cobertura amplia con dirección bidireccional | No disponible | No disponible |
| Modelos comerciales tipo DeepL / Google Translate | No aplicable | Cobertura limitada a lenguas principales | Propietaria | API de pago |

No se dispone en la información proporcionada de datos suficientes para cuantificar una comparativa numérica con alternativas concretas por parámetros, contexto o BLEU; los modelos de la misma familia OPUS-MT son los únicos comparables directamente por licencia y arquitectura.

## Limitaciones y advertencias

- Dominio de entrenamiento restringido a la Biblia: el modelo puede degradarse fuera de textos religiosos o de registro formal.
- Frecuencia de alucinación no cuantificada en la información disponible; como todo modelo de traducción automática, puede generar traducciones fluidas pero incorrectas en sentido.
- No se ha documentado la longitud máxima de contexto; conviene aplicar truncado explícito en producción.
- La salida está restringida a tres idiomas (alemán, inglés, neerlandés); no es un modelo bidireccional.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos ni advertencias específicas en la model card.
- El resultado BLEU de 41,7 y chr-F de 0,611 no está verificado por el propio autor del benchmark (`verified: false`), por lo que deben tomarse como referencia orientativa.
- La cobertura de cientos de idiomas no implica calidad homogénea: las lenguas con menos datos paralelos presentan rendimiento inferior.
- El repo tiene un tamaño de 1,9 GB, superior al peso de los parámetros, por lo que hay que prever espacio en disco al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-mul-deu_eng_nld
- Organización Helsinki-NLP en Hugging Face: https://huggingface.co/Helsinki-NLP
- Proyecto OPUS (Open Parallel Corpus): http://opus.nlpl.eu/
- Repositorio OPUS-MT de la Universidad de Helsinki: https://github.com/Helsinki-NLP/OPUS-MT
- Repositorio de código Marian NMT: https://github.com/marian-nmt/marian
- Dataset Tatoeba utilizado para evaluación: https://tatoeba.org/
