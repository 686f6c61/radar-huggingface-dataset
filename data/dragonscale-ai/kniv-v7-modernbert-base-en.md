# dragonscale-ai/kniv-v7-modernbert-base-en

## Resumen

kniv-v7-large-en es un encoder transformer multi-tarea en inglés desarrollado por Dragonscale (dragonscale-ai), construido sobre answerdotai/ModernBERT-base y publicado con licencia Apache-2.0. Resuelve dos problemas en un solo modelo: por un lado, ofrece un análisis lingüístico completo (part-of-speech, morfología, lemas, entidades nombradas, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y correferencia); por otro, extrae conocimiento contra un esquema que se define en tiempo de inferencia, sin necesidad de fine-tuning: entidades de los tipos que se indiquen y hechos para las relaciones que se nombren, con polaridad, modalidad, portador y tiempo.

Se trata de un estudiante destilado de los dos modelos kniv v7 de mayor tamaño, kniv-v7-xlarge-u-en (485M parámetros, base UltraBERT-380M) y kniv-v7-xlarge-d-en (538M parámetros, base deberta-v3-large). Con 221M parámetros ofrece las mismas salidas, grafos y runtime que sus profesores con menos de la mitad del tamaño y aproximadamente el doble de velocidad en CPU. La versión documentada es kniv v7.1.2 (`modernbert-base-nerkd`), publicada el 13 de noviembre de 2026.

Es relevante ahora porque cubre un hueco habitual en pipelines de agentes y grafos de conocimiento: la extracción estructurada de hechos conversacionales (cada hablante es una entidad, de modo que "I live in Berlin" produce `(user, lives in, Berlin)`) sin entrenamiento adicional y con un coste de inferencia propio de un encoder base. El autor advierte de que existe una versión posterior, kniv v8, que añade verificador de hechos, veredictos de negación y hedging, y hechos sin esquema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (ModernBERT-base) |
| Parámetros totales | 221M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 512 palabras por ventana (1.024 subwords) |
| Tipos de cuantización | fp16, int8 (etiquetas del repo); pesos ONNX cuantizados |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (librería onnx); repo de 7,0 GB |
| Versión | kniv v7.1.2 (`modernbert-base-nerkd`), 2026-11-13 |
| Modelo base | answerdotai/ModernBERT-base |
| Pipeline | token-classification |
| Desarrollador | Dragonscale (dragonscale-ai) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multi-tarea derivado de ModernBERT-base, con 221M parámetros. Sobre una única torre de encoder se montan cabeceras para un conjunto amplio de tareas lingüísticas y de extracción: etiquetado POS y morfología, lematización, reconocimiento de entidades nombradas, parsing de dependencias, etiquetado de roles semánticos, clasificación de acto de diálogo y sentimiento a nivel de oración, resolución de correferencia, extracción de relaciones a nivel de documento y clasificación de relaciones zero-shot. La capa de conocimiento permite definir en inferencia los tipos de entidad y las relaciones (nombre más descripción opcional) y devuelve, para cada hecho, polaridad, modalidad, portador y tiempo.

El entrenamiento es de destilación: el modelo es estudiante de kniv-v7-xlarge-u-en y kniv-v7-xlarge-d-en, y según el autor queda a menos de un punto de sus profesores en etiquetado, parsing, NER y roles semánticos, y a menos de dos puntos en relaciones a nivel de documento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; al ser un encoder discriminativo, esas técnicas no resultan de aplicación habitual. La innovación destacable es la unificación de más de una decena de tareas en un solo pase de encoder y la extracción contra esquema en tiempo de inferencia sin fine-tuning, con una ventana de hasta 512 palabras (1.024 subwords).

## Capacidades

- Análisis lingüístico completo: part-of-speech, morfología, lemas, entidades nombradas, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y correferencia.
- Extracción de entidades de los tipos definidos por el usuario en tiempo de inferencia (zero-shot a nivel de esquema).
- Extracción de hechos para las relaciones indicadas, con polaridad, modalidad, portador y tiempo asociados a cada hecho.
- Extracción de relaciones a nivel de documento y clasificación de relaciones zero-shot.
- Modelado de memoria conversacional y de agente: cada hablante se trata como entidad, lo que permite construir grafos de conocimiento a partir de diálogos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: salidas en formato ONNX con variantes fp16 e int8; no se mencionan visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa cada turno y emite hechos como `(user, lives in, Berlin)` con portador, polaridad y tiempo, que se almacenan en una base de datos o grafo y se recuperan en turnos posteriores; es adecuado porque trata a cada hablante como entidad y funciona sin fine-tuning.
- Construcción de grafos de conocimiento a partir de documentación: se define un esquema de entidades y relaciones propio del dominio y el modelo extrae tripletas a nivel de documento (F1 de 0,725 con entidades oro en Re-DocRED), que se cargan en Neo4j u otro almacén.
- Enriquecimiento de pipelines de búsqueda y analytics documental: el análisis lingüístico (POS, lemas, dependencias, NER) alimenta índices con campos estructurados y permite filtros por entidad, relación o rol semántico.
- Análisis de conversaciones de atención al cliente: la clasificación de acto de diálogo y sentimiento por oración, junto con la correferencia, permite segmentar y etiquetar transcripts para control de calidad y detección de fricción.
- Extracción de información en dominios con esquema cambiante: al aceptar tipos de entidad y relaciones en inferencia, sirve para prototipar esquemas nuevos sin reentrenar; útil en investigación y en dominios con taxonomías que evolucionan.
- Preprocesado para pipelines de NLP downstream: lematización, parsing y roles semánticos como etapa previa a sistemas de resumen, QA extractivo o motores de reglas, con coste de encoder base y velocidad aproximadamente el doble que sus profesores en CPU.
- Procesamiento en entornos con recursos limitados: las variantes ONNX fp16 e int8 permiten desplegar en CPU o en GPUs de gama media para tareas de etiquetado y extracción en lote.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Part-of-speech tagging | UD English EWT (test) | UPOS accuracy | 0,981 |
| Dependency parsing | UD English EWT (test) | LAS | 0,926 |
| Named entity recognition | OntoNotes 5.0 (test) | span F1 | 0,863 |
| Semantic role labeling | PropBank EWT (test) | end-to-end argument F1 | 0,807 |
| Coreference resolution | LitBank (test) | CoNLL F1 | 0,671 |
| Document-level relation extraction | Re-DocRED (test) | F1 (entidades oro) | 0,725 |
| Document-level relation extraction | Re-DocRED (test) | F1 (end to end) | 0,608 |
| Zero-shot relation classification | FewRel (15 no vistas, train+validation) | macro F1, m=5 | 0,798 |
| Zero-shot named entity recognition | CrossNER (test) | span F1, media de 4 dominios | 0,503 |

El autor indica que el modelo queda a menos de un punto de sus profesores en etiquetado, parsing, NER y roles semánticos, y a menos de dos puntos en relaciones a nivel de documento. No se publican en la información disponible comparaciones numéricas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: con 221M parámetros, en fp16 el peso ronda los 0,45 GB y en int8 unos 0,22 GB; sumando activaciones y buffers para ventanas de 1.024 subwords, el consumo se mantiene por debajo de 1-2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque para este tamaño las GPUs de gama media son más que suficientes.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo modernas, e incluso en CPU con las variantes ONNX int8.
- Opciones de despliegue: el repo se distribuye en ONNX (librería onnx), por lo que encaja con ONNX Runtime y con servidores compatibles con ONNX; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: el autor afirma aproximadamente el doble de velocidad en CPU que sus profesores (485M y 538M parámetros); no se publican cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Base | Contexto | Rol | Licencia |
|---|---|---|---|---|---|
| kniv-v7-large-en (este) | 221M | ModernBERT-base | 512 palabras (1.024 subwords) | estudiante destilado | Apache-2.0 |
| kniv-v7-xlarge-u-en | 485M | UltraBERT-380M | no disponible | profesor | no disponible en la información |
| kniv-v7-xlarge-d-en | 538M | deberta-v3-large | no disponible | profesor | no disponible en la información |
| kniv-v7-medium-en | 122M | ettin-encoder-68m | no disponible | estudiante destilado | no disponible en la información |

Frente a sus profesores, este modelo ofrece las mismas salidas y grafos con menos de la mitad del tamaño y aproximadamente el doble de velocidad en CPU, a costa de ser más débil en tipos de entidad con nombres no vistos y en correferencia (CoNLL F1 de 0,671). Frente a kniv-v7-medium-en y los estudiantes menores (tiny y small), es la opción de mayor calidad dentro de la familia de estudiantes. No se dispone de comparaciones con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; cualquier otro idioma queda fuera del alcance declarado.
- Es más débil que sus profesores en tipos de entidad con nombres no vistos y en correferencia; para esos casos el autor recomienda elegir un profesor.
- El rendimiento zero-shot en NER sobre dominios no vistos es limitado (span F1 medio de 0,503 en CrossNER), por lo que conviene validar el esquema antes de usarlo en producción.
- Riesgo de alucinación y de extracción incorrecta de hechos: el autor excluye explícitamente actuar sobre los hechos extraídos sin revisión en contextos donde los errores importan (médico, legal, financiero).
- Los benchmarks del model-index están declarados por el autor y marcados como no verificados; no deben tomarse como evaluación independiente.
- Ventana de contexto limitada a 512 palabras (1.024 subwords) por ventana, lo que obliga a trocear documentos largos.
- Existe una versión posterior (kniv v8) con verificador de hechos y veredictos de negación y hedging; para proyectos nuevos conviene evaluar esa versión, y usar v7.1 cuando prime la velocidad.
- El autor publica una GUIDE.md con los modos de fallo conocidos de la familia v7 y sus soluciones; es recomendable consultarla antes de integrar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- Versión posterior kniv v8: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- Profesor kniv-v7-xlarge-u-en: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-u-en
- Profesor kniv-v7-xlarge-d-en: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-d-en
- Estudiante kniv-v7-medium-en: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- Estudiante kniv-v7-small-en: https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- Estudiante kniv-v7-tiny-en: https://huggingface.co/dragonscale-ai/kniv-v7-tiny-en
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Guía de modos de fallo (GUIDE.md): https://huggingface.co/dragonscale-ai/kniv-v7-large-en/blob/main/GUIDE.md
