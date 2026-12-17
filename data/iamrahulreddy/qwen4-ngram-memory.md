# iamrahulreddy/qwen4-ngram-memory

## Resumen

`iamrahulreddy/qwen4-ngram-memory` no es un modelo generativo al uso, sino un repositorio de investigación de interpretabilidad mecanicista sobre la memoria de n-gramas de Qwen4-35B-A3B. El autor, Muskula Rahul, publica aquí el código, los registros de ejecución, los datos de trabajo y las figuras de un estudio que analiza qué hace la tabla de memoria n-grama hasheada del modelo cuando este recupera un hecho. El repositorio ocupa 0,2 GB y no incluye pesos del modelo.

La memoria en cuestión es una tabla de unos 160 millones de vectores aprendidos (20.500 millones de parámetros en total) situada junto a los embeddings de tokens ordinarios. En cada posición, el modelo hashea los dos y tres últimos tokens, consulta 16 vectores de la tabla y suma lo leído al flujo residual en la segunda capa (capa 1 con numeración base 0) mediante una puerta que también depende del contexto. El estudio mide el efecto de eliminar o sustituir esa salida en posiciones concretas, principalmente el sujeto de una pregunta factual.

El interés actual del trabajo es metodológico: en lugar de eliminar la memoria entera y observar cuánto caen los benchmarks, el autor aísla contribuciones por posición y por entidad, con reglas de decisión fijadas antes de ejecutar cada prueba y con replicación en LongCat-Flash-Lite, cuya memoria n-grama está integrada en el embedding de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio de estudio de interpretabilidad sobre Qwen4-35B-A3B (transformer con mezcla de expertos y memoria n-grama hasheada) |
| Parametros totales | No disponible para el repositorio; la memoria n-grama del modelo estudiado suma 20.500 millones de parametros (unos 160 millones de vectores) |
| Parametros activos | No disponible (el modelo base es 35B-A3B, pero el repositorio no publica pesos ni configuracion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT y CC-BY-4.0 (`mit-and-cc-by-4.0`, etiquetada como `other` en Hugging Face) |
| Formato de pesos | No disponible; el repositorio contiene codigo, resultados, datos de trabajo y figuras, sin pesos |

## Arquitectura y entrenamiento

El objeto de estudio es Qwen4-35B-A3B, un transformer con mezcla de expertos que incorpora, junto a los embeddings de tokens, una memoria n-grama hasheada. En cada posición se hashean los dos y tres últimos tokens, se recuperan 16 vectores de una tabla de aproximadamente 160 millones de vectores (20.500 millones de parámetros) y se añade el resultado al flujo residual en la capa 1 (numeración base 0) a través de una puerta condicionada por el contexto. El repositorio no documenta el entrenamiento del modelo base: no hay número de tokens, composición del dataset ni detalles de RLHF o DPO.

La innovación técnica del trabajo es el protocolo experimental. Se emplean tres fuentes de datos: pares de intercambio de CounterFact (dos prompts que solo difieren en el sujeto), preguntas de PopQA con vistas de página de Wikipedia, y texto web de FineWeb-Edu con entidades nombradas etiquetadas. Cada prueba confirmatoria tiene su regla de decisión escrita en el código antes de ejecutarse, calibrada en un conjunto piloto o en un 10 % de exploración y evaluada en datos retenidos, con publicación de los resultados también cuando van en contra de la hipótesis. Los tests principales se replican en LongCat-Flash-Lite, cuya memoria n-grama está integrada en el embedding de entrada en lugar de en una tabla separada.

## Capacidades

- El repositorio no expone un modelo ejecutable: no hay pesos, pipeline ni inferencia disponible.
- Análisis de interpretabilidad mecanicista de la memoria n-grama: ablación de la salida de memoria por posición, intercambio de vectores recuperados entre sujetos y medición del cambio en la respuesta.
- Cuantificación del efecto en nats sobre la probabilidad de la respuesta correcta, con controles emparejados por frecuencia de las claves n-grama.
- Localización de componentes por capa: congelación de expertos enrutados en capas 12-16 y 2-24, congelación de atención y knockout de las capas softmax.
- Análisis de la redistribución de dependencia: identificación de la capa 14 como la que gana necesidad cuando falta la memoria.
- Replicación entre arquitecturas: comparación con LongCat-Flash-Lite para separar efectos específicos de Qwen4 de efectos generales de la memoria n-grama.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes, porque el repositorio no incluye el modelo.

## Casos de uso

- Auditoría de mecanismos de recuperación factual: usar los scripts y resultados para reproducir el protocolo de ablación por posición sobre la memoria n-grama de Qwen4-35B-A3B y verificar cuánto aporta el sujeto de una pregunta a la respuesta correcta (6,5 nats de media frente a 0,3 nats en los controles).
- Investigación en interpretabilidad mecanicista: partir de los ficheros `channel_swap.json`, `subject_freeze_large.json` y `substitution_large.json` para diseñar experimentos de sustitución de canales en otras arquitecturas con memoria externa.
- Diseño de arquitecturas con memoria: emplear el hallazgo de que la capa 14 (expertos enrutados) asume parte de la carga cuando falta la memoria para justificar mecanismos de respaldo entre memoria y expertos en modelos propios.
- Evaluación de robustez de recuperación de entidades: reutilizar el protocolo de PopQA con 3.980 hechos conocidos y controles emparejados por frecuencia n-grama para medir la dependencia de entidades raras y multi-token.
- Estudio comparado entre arquitecturas: aplicar las mismas pruebas a modelos con memoria n-grama integrada en el embedding (como LongCat-Flash-Lite) para comprobar si la dependencia específica de entidades se repite (6,2 nats en el sujeto frente a 0,7 nats justo antes).
- Análisis de texto natural a escala: reproducir el experimento sobre 1.804 documentos de FineWeb-Edu con entidades etiquetadas para medir la dependencia por token y comprobar que el 73 % del efecto total recae sobre palabras ordinarias.
- Base para pruebas de lectura directa de hechos: el resultado negativo sobre el readout de la memoria (falla la lectura directa; el steering funciona sobre todo a través de los expertos) sirve como referencia para evitar enfoques de extracción de hechos directamente de la tabla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no reporta MMLU, HumanEval, GSM8K ni métricas equivalentes; los resultados que publica son medidas de efecto en nats y logits sobre los experimentos de ablación descritos en la model card.

## Requisitos de hardware

- No aplica para inferencia del modelo: el repositorio no incluye pesos y no se puede ejecutar Qwen4-35B-A3B desde él.
- Espacio en disco: 0,2 GB para el repositorio completo (código, resultados, datos de trabajo y figuras).
- Para reproducir los experimentos hace falta acceso al modelo base Qwen4-35B-A3B y a LongCat-Flash-Lite, cuyos requisitos de VRAM no están documentados en la información disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles, al no haber artefactos de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | qwen4-ngram-memory | LongCat-Flash-Lite | Qwen4-35B-A3B (modelo base) |
|---|---|---|---|
| Tipo | Repositorio de estudio de interpretabilidad | Modelo con memoria n-grama integrada en el embedding de entrada | Modelo con mezcla de expertos y memoria n-grama hasheada |
| Parametros | No disponible (sin pesos) | No disponible | No disponible en el repositorio; la memoria suma 20.500 millones |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | Medidas de efecto en nats y logits, no benchmarks | Usado como replicación (6,2 nats en el sujeto frente a 0,7 en el control) | Objeto del estudio (6,5 nats en el sujeto frente a 0,3 en el control) |
| Licencia | MIT y CC-BY-4.0 | No disponible | No disponible |
| Disponibilidad | Publico en Hugging Face, sin pesos | Referenciado en Hugging Face | No incluido en el repositorio |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no sirve para desplegar ni evaluar el modelo en producción, solo para reproducir o auditar el estudio.
- El estudio está en fase de prepublicación: el paper aún se está escribiendo y no hay enlace disponible.
- Varias pruebas confirmatorias quedaron en resultado parcial o ambiguo (regla sobre capas 2-24 ambigua; +0,51 logits frente a un umbral de 0,15 en la prueba 3; atención en capa 14 con +0,06 frente a un listón de 0,25), por lo que las conclusiones deben leerse con esa cautela.
- El readout directo de hechos desde la memoria falló: la memoria no se comporta como una tabla de hechos legible directamente.
- El alcance lingüístico es únicamente inglés y los datos son CounterFact, PopQA y FineWeb-Edu, con posible sesgo hacia entidades con presencia en Wikipedia.
- La licencia combina MIT y CC-BY-4.0 y aparece etiquetada como `other` en Hugging Face; conviene revisar `LICENSE.md` antes de reutilizar código o datos en un contexto comercial.
- Los números de capa son base 0: la memoria está en la capa 1 y la capa 14 es la que gana necesidad sin memoria; no confundir con numeración base 1.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamrahulreddy/qwen4-ngram-memory
- Modelo de replicación, LongCat-Flash-Lite: https://huggingface.co/meituan-longcat/LongCat-Flash-Lite
- Paper: no disponible (en preparación según la model card)
