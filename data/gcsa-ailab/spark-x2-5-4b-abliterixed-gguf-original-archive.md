# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive es un archivo comunitario de cuantizaciones GGUF derivadas de XHToken/Spark-X2.5-4B, un modelo de lenguaje denso de tipo 4B (4.112.079.360 parámetros en BF16) publicado por el usuario GCSA-AiLab. El modelo subyacente está diseñado para uso local en más de 200 idiomas y se entrenó con aproximadamente 20 billones de tokens, con etapas posteriores de refuerzo y destilación multi-profesor orientadas a razonamiento, programación, seguimiento de instrucciones y uso de herramientas.

La variante "Abliterixed" procede de la familia de experimentos Abliterix v24 trial 3 y aplica cambios experimentales sobre el comportamiento de rechazo del modelo original. Esto reduce sus salvaguardas, por lo que el autor la etiqueta como derivada no oficial y recomienda uso experimental y no producción directa. El repositorio contiene tres niveles de cuantización GGUF (Q4_K_M, Q6_K y Q8_0) y suma 10,4 GB en total, concebido como archivo público para evitar descargar toda la colección.

Su relevancia actual radica en que permite ejecutar un modelo de 4B con ventana de contexto nativa de hasta 1.048.576 tokens en hardware de consumo mediante llama.cpp. La arquitectura híbrida de atención (27 capas de ventana deslizante y 9 capas de atención completa) reduce el coste computacional en documentos largos sin renunciar a atención global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 36 capas: 27 de ventana deslizante y 9 de atención completa |
| Parametros totales | 4.112.079.360 (aproximadamente 4,11B en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (nativa, según el modelo original; el contexto utilizable depende de archivo, runtime y memoria) |
| Tipos de cuantizacion | Q4_K_M (2,422 GiB), Q6_K (3,147 GiB) y Q8_0 (4,075 GiB) |
| Idiomas soportados | Más de 200 idiomas (según el modelo original); no disponible la lista detallada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo base XHToken/Spark-X2.5-4B es un transformer denso de 36 capas que intercala tres capas de atención de ventana deslizante por cada capa de atención global (27 sliding-window + 9 full attention). Esta disposición reduce el coste de entrenamiento e inferencia sobre documentos extensos manteniendo una ventana nativa de hasta 1.048.576 tokens.

El preentrenamiento usó aproximadamente 20 billones de tokens y se complementó con refuerzo (RL) y destilación desde varios modelos maestros para mejorar razonamiento, cifra de programación, seguimiento de instrucciones y uso de herramientas. La variante publicada por GCSA-AiLab añade modificaciones experimentales de "abliteración" (eliminación parcial de comportamientos de rechazo) procedentes de la familia Abliterix v24 trial 3; los detalles técnicos exactos de esa intervención no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en más de 200 idiomas según el modelo original.
- Razonamiento, programación, matemáticas y seguimiento de instrucciones potenciados mediante RL y destilación multi-profesor.
- Uso de herramientas (tool calling) y uso en flujo conversacional (pipeline text-generation, etiqueta conversational).
- Capacidad de procesar documentos largos gracias a la ventana nativa de hasta 1.048.576 tokens.
- Comportamiento de rechazo alterado de forma experimental (variante abliterada), orientado a reducir negativas.
- No dispone de visión, audio ni modalidades distintas de texto: la entrada y salida son únicamente texto.

## Casos de uso

- Resumen de documentación extensa: el modelo puede resumir informes, actas o corpus largos aprovechando la ventana nativa de hasta 1.048.576 tokens, ejecutándose en GPU de consumo con las cuantizaciones Q4_K_M o Q6_K.
- Asistente local de programación: integrado en editores o CLI mediante llama.cpp, sirve para autocompletado, explicación de código y generación de pruebas en entornos sin conexión.
- Análisis de registros o contratos: admite documentos muy extensos con atención global intercalada, útil para extraer cláusulas o incidencias de ficheros largos.
- Chat multilingüe en local para aplicaciones internas: con soporte declarado de más de 200 idiomas, puede atender conversaciones multi-turno de bajo coste en hardware de escritorio.
- Prototipado de agentes con uso de herramientas: la combinación de tool calling y contexto amplio permite experimentar con bucles multi-paso en entornos de investigación.
- Evaluación comparativa de cuantizaciones: al ofrecerse Q4_K_M, Q6_K y Q8_0, es útil para medir pérdida de calidad frente a tamaño en pipelines de benchmark.
- Investigación sobre comportamiento de rechazo: la variante abliterada permite estudiar efectos de la ablación de negativas y de seguridad en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM aproximada para inferencia: entre 3 y 4,5 GB con Q4_K_M y contexto moderado; entre 4 y 6 GB con Q6_K; en torno a 5 a 8 GB con Q8_0 (el contexto largo aumenta la memoria por la caché KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 o GPUs de servidor como A10, L40 o H100 para ventanas realmente largas.
- Cabe en GPUs de consumo: sí, desde una RTX 3060 12 GB o una tarjeta con 6-8 GB para cuantizaciones bajas y contexto contenido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; etiqueta endpoints_compatible en el Hub.
- Latencia y throughput: no disponibles; dependerán de la cuantización, la GPU y la longitud del contexto (la atención sobre ventanas de más de un millón de tokens exige memoria y cálculo significativos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF (este) | 4,11B denso | hasta 1M tokens (nativa) | no disponible | Apache-2.0 | GGUF en Hub, tres cuantizaciones |
| XHToken/Spark-X2.5-4B (original) | 4,11B denso | hasta 1M tokens (nativa) | no disponible | Apache-2.0 | pesos originales en Hub |
| Otros GGUF abliterados de 4B (p. ej., Llama-3.2-3B-Instruct abliterated) | aproximadamente 3B denso | 8K-128K típicos | no disponible en esta ficha | licencia Llama u otras | amplia disponibilidad en Hub |

No se dispone de datos de rendimiento comparados en la información proporcionada; los modelos comparables citados lo son por categoría y tamaño, no por cifras verificadas en este contexto.

## Limitaciones y advertencias

- La variante abliterada reduce el filtrado de seguridad; puede generar contenido sensible o controvertido según el propio aviso del autor.
- El autor desaconseja el uso directo en producción o en aplicaciones comerciales orientadas al público y recomienda entornos de investigación o controlados.
- No se ofrecen garantías de seguridad por defecto ni se ha realizado optimización de seguridad rigurosa.
- El contexto realmente utilizable depende del archivo GGUF, del runtime y de la memoria disponible; la cifra de 1M tokens es una especificación del modelo original.
- Riesgo de alucinación inherente a modelos de 4B, agravado por la ventana larga si no se supervisa la calidad de la evidencia.
- No se listan sesgos conocidos explícitos ni lista detallada de idiomas en la información disponible.
- La licencia Apache-2.0 del modelo original debe respetarse; la responsabilidad legal y ética del uso recae en el usuario.

## Enlaces

- Repositorio del modelo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive
- Modelo original: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración original: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia original: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Q4_K_M: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M
- Q6_K: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K
- Q8_0: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0
- Colección anterior: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive
- Documentación técnica: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/main/docs/technical-en.md
- Guía de uso (inglés): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/main/docs/en.md
