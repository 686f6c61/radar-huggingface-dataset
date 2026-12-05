# dragonscale-ai/kniv-v7-small-en

## Resumen

kniv-v7-small-en es un encoder multi-tarea en inglés desarrollado por Dragonscale (dragonscale-ai) que combina una capa de análisis lingüístico completo con una capa de extracción de conocimiento guiada por un esquema definido en tiempo de inferencia. El modelo parte del encoder jhu-clsp/ettin-encoder-32m (32M de parámetros) y añade cabezas de tarea hasta alcanzar 76M de parámetros totales. Es un estudiante destilado de los dos modelos profesores de la familia, kniv-v7-xlarge-u-en (UltraBERT-380M) y kniv-v7-xlarge-d-en (deberta-v3-large), y reproduce las mismas salidas, grafos y runtime que estos, con menor calidad en las tareas más exigentes.

La propuesta central es unificar en un único encoder tareas que normalmente requieren pipelines separados: etiquetado gramatical (POS, morfología, lemas), reconocimiento de entidades, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y correferencia. Sobre esa base lingüística, la capa de conocimiento extrae entidades de los tipos que el usuario nombre y hechos para las relaciones que el usuario nombre, incluyendo polaridad, modalidad, portador y tiempo de cada hecho. En una conversación, cada hablante se trata como una entidad, de modo que "I live in Berlin" produce la tupla (user, lives in, Berlin).

Es relevante ahora porque ofrece extracción de información sin ajuste fino y con esquema libre en un modelo de 76M parámetros que cabe en CPU, lo que lo hace adecuado para memoria de agentes, grafos de conocimiento y analítica documental en producción con costes de inferencia muy bajos. El modelo se distribuye en ONNX, con variantes fp16 e int8, bajo licencia Apache-2.0, y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (base ModernBERT/Ettin), con cabezas de token-classification y text-classification |
| Parametros totales | 76M (32M del encoder base ettin-encoder-32m más cabezas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 512 palabras por ventana (1.024 subwords) |
| Tipos de cuantizacion | fp16, int8 (variantes ONNX cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (repo de 1,5 GB con variantes fp16 e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multi-tarea construido sobre jhu-clsp/ettin-encoder-32m, un encoder de la familia ModernBERT de 32M de parámetros. Sobre ese tronco se apilan cabezas específicas para cada tarea: etiquetado POS y morfológico, lematización, reconocimiento de entidades, parsing de dependencias, etiquetado de roles semánticos, clasificación de acto de diálogo y sentimiento a nivel de oración, resolución de correferencia, extracción de relaciones a nivel de documento y clasificación de relaciones zero-shot. El total asciende a 76M de parámetros con las cabezas incluidas.

El entrenamiento es de destilación: el modelo es un estudiante destilado de dos profesores de la misma familia, kniv-v7-xlarge-u-en (UltraBERT-380M, 485M parámetros) y kniv-v7-xlarge-d-en (deberta-v3-large, 538M parámetros). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles. La innovación técnica destacable es la interfaz de esquema en tiempo de inferencia: el usuario define en la llamada los tipos de entidad y las relaciones (un nombre más una descripción opcional) y el modelo extrae hechos contra ese esquema sin reentrenamiento, incluyendo polaridad, modalidad, portador y tiempo por hecho. La versión documentada es kniv v7.1.2 (ettin-32m-s30-coref), con iteraciones previas v7.1.1, v7.1 y v7.0.

## Capacidades

- Análisis lingüístico completo en una sola pasada: part of speech, morfología, lemas, entidades nombradas, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y correferencia.
- Extracción de conocimiento contra un esquema definido en inferencia: entidades de los tipos indicados y hechos para las relaciones indicadas, con polaridad, modalidad, portador y tiempo.
- Extracción de relaciones a nivel de documento y clasificación de relaciones zero-shot (FewRel con relaciones no vistas).
- Reconocimiento de entidades zero-shot sobre dominios no vistos (CrossNER).
- Tratamiento de hablantes como entidades en conversaciones, lo que permite construir memoria de agente y de conversación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad generativa; el modelo es extractivo, no genera texto.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: salida en formato de grafo (entidades, relaciones, hechos) apta para grafos de conocimiento; variantes ONNX fp16 e int8 para despliegue ligero.

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa cada turno y produce hechos del estilo (user, lives in, Berlin) tratando a cada hablante como entidad, de modo que un agente puede persistir y recuperar preferencias y datos del usuario sin definir un esquema rígido de antemano.
- Construcción de grafos de conocimiento: a partir de documentación técnica o corpus internos, se define el esquema de entidades y relaciones en la llamada y el modelo devuelve tuplas con polaridad y tiempo, listas para cargar en Neo4j u otro almacén de grafos.
- Analítica documental y búsqueda semántica: el análisis de dependencias, roles semánticos y correferencia permite enriquecer índices de búsqueda con estructura lingüística y resolver menciones a lo largo de un documento.
- Moderación y análisis de sentimiento por oración: la clasificación de sentimiento y acto de diálogo a nivel de oración sirve para monitorizar conversaciones de soporte y detectar tono o intención sin un modelo generativo.
- Extracción de información en pipelines de NLP clásicos: al ser un encoder de 76M en ONNX, se integra en procesos batch de etiquetado POS, lematización y NER donde el coste por token importa y no se dispone de GPU.
- Enriquecimiento de registros para CRM o soporte: extracción de entidades y relaciones de correos y transcripciones en inglés para poblar fichas de cliente con hechos verificables (ubicación, empleo, relaciones) y su evolución temporal.
- Preprocesado para sistemas RAG: la capa lingüística y de entidades puede alimentar la fase de chunking y metadatos de un pipeline de recuperación, añadiendo estructura a los fragmentos antes de indexarlos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset (split) | Metrica | Valor |
|---|---|---|---|
| Part-of-speech tagging | UD English EWT (test) | UPOS accuracy | 0,972 |
| Dependency parsing | UD English EWT (test) | LAS | 0,911 |
| Named entity recognition | OntoNotes 5.0 (test) | span F1 | 0,827 |
| Semantic role labeling | PropBank EWT (test) | end-to-end argument F1 | 0,773 |
| Coreference resolution | LitBank (test) | CoNLL F1 | 0,630 |
| Document-level relation extraction | Re-DocRED (test) | F1 (gold entities) | 0,672 |
| Document-level relation extraction | Re-DocRED (test) | F1 (end to end) | 0,567 |
| Zero-shot relation classification | FewRel (15 unseen, train+validation) | macro F1, m=5 | 0,787 |
| Zero-shot named entity recognition | CrossNER (test) | span F1, media de 4 dominios | 0,410 |

El propio autor señala que el modelo está cerca de los profesores en etiquetado y parsing (POS 0,972, LAS 0,911), pero claramente por debajo en NER, roles semánticos, correferencia, relaciones y tipos de entidad.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 76M de parámetros en ONNX, la variante int8 ocupa del orden de decenas de MB y la fp16 en torno a 150 MB de pesos; la inferencia cabe holgadamente en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera el procesado batch, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU y en dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); el modelo no se distribuye en GGUF, por lo que llama.cpp y Ollama no son vías directas salvo conversión manual; vLLM y TGI no están orientados a encoders de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kniv-v7-small-en (este) | 76M | 512 palabras / 1.024 subwords | POS 0,972, LAS 0,911, NER 0,827 | Apache-2.0 | ONNX en Hugging Face |
| kniv-v7-tiny-en | 55M | no disponible | estudiante destilado, menor que small | Apache-2.0 | Hugging Face |
| kniv-v7-medium-en | 122M | no disponible | estudiante destilado, superior a small | Apache-2.0 | Hugging Face |
| kniv-v7-large-en | 221M | no disponible | recomendado por el autor para mejor calidad a tamaño moderado | Apache-2.0 | Hugging Face |
| kniv-v7-xlarge-d-en (profesor) | 538M | no disponible | profesor, mayor calidad en NER, roles, correferencia y relaciones | Apache-2.0 | Hugging Face |
| kniv-v7-xlarge-u-en (profesor) | 485M | no disponible | profesor, mayor calidad en las mismas tareas | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo procesa inglés; cualquier otro idioma queda fuera de alcance.
- El autor advierte de que el modelo es claramente más débil que sus profesores en NER, roles semánticos, correferencia, relaciones y tipos de entidad; el rendimiento zero-shot en NER (CrossNER, 0,410 de span F1) es bajo y limita su uso en dominios no vistos.
- La correferencia (CoNLL F1 0,630) y la extracción de relaciones end-to-end (0,567) son los puntos más flojos y deben tratarse con cautela en producción.
- Riesgo de alucinación: el modelo es extractivo y no genera texto libre, pero puede producir entidades o hechos espurios o mal tipados; la model card remite a GUIDE.md, que documenta los modos de fallo conocidos de la familia v7 y cómo mitigarlos en código.
- El modelo no actúa sobre los hechos extraídos: la model card lo declara explícitamente fuera de alcance; es un extractor, no un razonador ni un agente.
- Ventana de 512 palabras por ventana (1.024 subwords): documentos largos requieren segmentación y gestión de la correferencia entre ventanas.
- Licencia Apache-2.0, que permite uso comercial; aun así, conviene revisar las condiciones de los datasets de evaluación y del modelo base ettin-encoder-32m antes de redistribuir derivados.
- Existe una versión posterior, kniv-v8-small-en, con verificador de hechos, veredictos de negación y matices, y hechos sin esquema; para nuevas integraciones el autor sugiere v8 y reserva v7.1 para casos donde prima la velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- Versión posterior recomendada: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Profesor UltraBERT: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-u-en
- Profesor DeBERTa: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-d-en
- Hermano tiny: https://huggingface.co/dragonscale-ai/kniv-v7-tiny-en
- Hermano medium: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- Hermano large: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- Guía de modos de fallo: GUIDE.md (referenciada en la model card del repositorio)
- Organización: https://huggingface.co/dragonscale-ai
