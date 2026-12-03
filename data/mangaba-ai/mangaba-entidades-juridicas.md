# mangaba-ai/Mangaba-Entidades-Juridicas

## Resumen

Mangaba Entidades Jurídicas es un modelo de reconocimiento de entidades nombradas (NER) especializado en textos jurídicos brasileños, publicado por Mangaba AI. Extrae seis tipos de entidad —pessoa, organização, local, data, legislação y jurisprudência— de decisiones judiciales y legislación federal. Se trata de un ajuste fino del modelo DeBERTinha pt-BR xsmall (Campiotti et al., 2023), un encoder tipo DeBERTa-v2 de 41 millones de parámetros, por lo que su huella de memoria es mínima y puede ejecutarse íntegramente en CPU.

El modelo resuelve un problema concreto: la extracción estructurada de metadatos en corpus legales en portugués de Brasil, un dominio donde los modelos NER genéricos multilingües rinden mal por la densidad de terminología jurídica y las convenciones de citación normativa. Según la model card, alcanza un F1 de 89,7 % en el test oficial de LeNER-Br, frente al 40,7 % de GLiNER multilingüe sin ejemplos del dominio, con una diferencia de tamaño de casi siete veces a favor del modelo de Mangaba (41 M frente a 289 M).

Es relevante por su relación rendimiento/coste: un encoder pequeño con licencia MIT, entrenado específicamente sobre LeNER-Br, que permite procesar 1.389 frases en 107 segundos en una CPU de Mac. No es un modelo generativo ni un LLM: es un clasificador de tokens para pipelines de extracción de información, no para razonamiento o generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DeBERTa-v2 (DeBERTinha pt-BR xsmall) |
| Parametros totales | 40.948.237 (41 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización dinámica vía PyTorch/ONNX no documentada por el autor) |
| Idiomas soportados | portugués (pt), variante de Brasil |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `sagui-nlp/debertinha-ptbr-xsmall-lenerbr`, un encoder DeBERTa-v2 de 41 M de parámetros destilado y preentrenado para portugués de Brasil por Campiotti et al. (2023). La cabeza de clasificación de tokens produce etiquetas BIO para seis tipos de entidad jurídica: pessoa, organização, local, data, legislação y jurisprudência. La tarea es `token-classification` y el pipeline recomendado es el de Hugging Face Transformers con `aggregation_strategy="simple"`.

El ajuste se realizó sobre el dataset LeNER-Br, el corpus de referencia para NER en portugués jurídico, compuesto por decisiones judiciales y textos legales federales. La model card no detalla el número de tokens de entrenamiento, la composición exacta del split ni si hubo técnicas adicionales de regularización o aumentación de datos. No se documenta RLHF ni DPO, algo esperable en un encoder discriminativo. La innovación principal no es arquitectónica sino de especialización: el autor reporta que los pesos del modelo base se mantienen sin alteración y que el valor añadido es la evaluación y el ajuste sobre el dominio jurídico brasileño.

## Capacidades

- Reconocimiento de entidades nombradas en portugués jurídico: persona, organización, local, data, legislação y jurisprudência.
- Extracción de referencias normativas y jurisprudenciales (por ejemplo, artículos de la Constituição Federal y citas de jurisprudencia).
- Detección de fechas en formato textual dentro de resoluciones y sentencias.
- Identificación de órganos públicos y entidades institucionales (Ministério Público, tribunales, etc.).
- Inferencia en CPU sin GPU, con latencia de aproximadamente 77 ms por frase en el benchmark del autor (107 s para 1.389 frases en una CPU de Mac).
- Integración directa con el pipeline `token-classification` de Transformers y con `seqeval` para evaluación.
- No soporta tool calling, function calling, agentes, generación de texto, razonamiento multi-paso, visión ni audio: es un encoder discriminativo, no un modelo generativo.

## Casos de uso

- Indexación y búsqueda de jurisprudencia: extraer las entidades de cada decisión (tribunal, relator, fecha, legislación citada) para construir índices estructurados que permitan búsquedas filtradas por órgano, fecha o norma, en lugar de búsqueda textual plana.
- Automatización de metadatos en gestores documentales jurídicos: procesar lotes de sentencias y poblar campos estructurados (partes, fechas, normas aplicadas) sin intervención manual, aprovechando que el modelo corre en CPU y no requiere infraestructura GPU.
- Enriquecimiento de bases de datos de legislación: detectar automáticamente las referencias a leyes y artículos dentro de textos normativos para construir un grafo de citas entre normas.
- Anonimización previa a la publicación de resoluciones: localizar entidades de tipo pessoa y organización para sustituirlas por marcadores antes de difundir documentos, usando las posiciones `start`/`end` que devuelve el pipeline.
- Análisis de carga de trabajo judicial: agregar por tribunal, relator o tipo de entidad las entidades detectadas en un corpus de sentencias para generar estadísticas de actividad y temáticas recurrentes.
- Extracción de partes y fechas en pipelines de compliance: identificar demandantes, demandados y fechas relevantes en resoluciones para alimentar sistemas de seguimiento de litigios, con la cautela de que el modelo está entrenado sobre decisiones y leyes federales, no sobre contratos.
- Preprocesamiento para modelos generativos: usar el NER como paso previo que segmenta y etiqueta el texto jurídico antes de pasarlo a un LLM, reduciendo el contexto necesario y mejorando la precisión de la extracción final.

## Benchmarks y rendimiento

Resultados reportados por el autor en el test oficial de LeNER-Br (1.389 frases, 1.536 entidades, F1 con seqeval):

| Modelo | F1 global | Parámetros |
|---|---|---|
| GLiNER multilingüe, sin ejemplos del dominio | 40,7 % | 289 M |
| Mangaba Entidades Jurídicas | 89,7 % | 41 M |

Desglose por tipo de entidad del modelo Mangaba:

| Tipo de entidad | F1 |
|---|---|
| Legislação | 94,2 % |
| Data | 93,7 % |
| Pessoa | 91,9 % |
| Organização | 86,7 % |
| Jurisprudência | 86,2 % |
| Local | 75,7 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de clasificación de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (41 M de parámetros, repositorio de 0,2 GB); con cuantización dinámica a int8 se reduce a unos 40-50 MB.
- GPU recomendadas: ninguna imprescindible; cualquier GPU con más de 1 GB de memoria es suficiente. Funciona correctamente en CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; también en Raspberry Pi y entornos sin acelerador.
- Opciones de despliegue: pipeline `token-classification` de Transformers, exportación a ONNX Runtime, TorchScript o integración en servicios FastAPI. No requiere vLLM ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: aproximadamente 107 segundos para 1.389 frases en una CPU de Mac (unas 13 frases por segundo, ~77 ms por frase), según el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | F1 LeNER-Br | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mangaba Entidades Jurídicas | Encoder NER jurídico pt-BR | 41 M | no disponible | 89,7 % | MIT | Hugging Face |
| sagui-nlp/debertinha-ptbr-xsmall-lenerbr | Encoder NER jurídico pt-BR (base) | 41 M | no disponible | no disponible en la información | MIT | Hugging Face |
| GLiNER multilingüe (zero-shot) | Modelo NER zero-shot | 289 M | no disponible | 40,7 % (sin ejemplos del dominio) | no disponible en la información | Hugging Face |

La comparación con GLiNER no es estrictamente equivalente: GLiNER es zero-shot y no ha visto ejemplos del dominio, mientras que Mangaba está ajustado específicamente sobre LeNER-Br. La ventaja de Mangaba es el coste computacional y la precisión en el dominio; la de GLiNER, la flexibilidad para definir tipos de entidad arbitrarios sin reentrenamiento.

## Limitaciones y advertencias

- Entrenado sobre decisiones de tribunales y leyes federales brasileñas; contratos, peticiones y documentos digitalizados con OCR pueden degradar el rendimiento.
- El tipo de entidad "local" es el más débil (F1 75,7 %), por lo que conviene revisar manualmente las extracciones de localización.
- El tokenizador no reconoce el símbolo `§`, que aparece como `<unk>` en el texto de la entidad; es necesario usar las posiciones `start`/`end` para recortar el fragmento original del texto.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y negativos en la clasificación de tokens, especialmente en textos fuera del dominio de entrenamiento.
- Sesgos: no se documentan análisis de sesgo por género, origen o tipo de parte procesal; el corpus LeNER-Br puede sobrerrepresentar determinados tribunales y materias.
- Licencia MIT, que permite uso comercial y modificación, pero la model card atribuye la propiedad intelectual del ajuste y los pesos a Mangaba AI (registrada provisionalmente a nombre del fundador, Dheiver Santos, hasta la constitución de la empresa); conviene revisar los términos antes de un despliegue comercial.
- El modelo base pertenece a sus autores (sagui-nlp) y mantiene su licencia MIT.
- No es un modelo generativo: no puede redactar, resumir ni razonar sobre el texto; solo etiqueta tokens.
- La longitud máxima de contexto no está documentada en la información disponible; debe verificarse contra la configuración del tokenizador del modelo base antes de procesar documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Entidades-Juridicas
- Modelo base: https://huggingface.co/sagui-nlp/debertinha-ptbr-xsmall-lenerbr
- Informe del autor: https://www.mangaba.ia.br/artigos/entidades-juridicas-decisoes-judiciais
- Sitio de Mangaba AI: https://mangaba.ia.br
- Dataset LeNER-Br: no disponible como enlace directo en la información proporcionada
- Paper DeBERTinha (Campiotti et al., 2023): no disponible como enlace directo en la información proporcionada
