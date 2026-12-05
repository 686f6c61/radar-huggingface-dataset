# dragonscale-ai/kniv-v7-deberta-v3-large-en

## Resumen

kniv-v7-xlarge-d-en es un encoder transformer multitarea en inglés desarrollado por Dragonscale (dragonscale-ai) que, a partir de un único modelo, produce un análisis lingüístico completo y extrae conocimiento estructurado contra un esquema definido en tiempo de inferencia. Está construido sobre microsoft/deberta-v3-large, con 538M de parámetros, y se distribuye como grafos ONNX junto con el tokenizador, la configuración y el paquete Python `kniv_v7` que convierte texto en resultados.

El modelo resuelve dos capas de forma conjunta. La capa lingüística cubre etiquetado gramatical (POS), morfología, lematización, reconocimiento de entidades nombradas, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y correferencia. La capa de conocimiento extrae entidades de los tipos que el usuario nombre y hechos para las relaciones que el usuario nombre, incluyendo para cada hecho polaridad, modalidad, portador y tiempo. En una conversación cada hablante es una entidad, de modo que "I live in Berlin" produce la tupla `(user, lives in, Berlin)`, lo que lo hace directamente aplicable a memoria de agentes y grafos de conocimiento.

Es relevante ahora porque evita el ajuste fino por esquema: el mismo modelo sirve para dominios distintos con solo cambiar la especificación de tipos y relaciones en inferencia. La versión documentada es v7.1.2 (2026-11-13), con licencia Apache-2.0 y ventana de 512 subwords por ventana de entrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder multitarea (base: microsoft/deberta-v3-large) |
| Parámetros totales | 538M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 512 palabras por ventana (512 subwords) |
| Tipos de cuantización | fp16, int8 (el repositorio incluye pesos cuantizados) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos), tokenizador y configuración en el repositorio |
| Librería | onnx (onnxruntime) |
| Tamaño del repositorio | 17,1 GB |
| Pipeline declarado | token-classification |
| Versión | kniv v7.1.2 (`deberta-v3-large-v7b8ev`), 2026-11-13 |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer multitarea derivado de DeBERTa-v3-large, con 538M de parámetros y una ventana de 512 subwords. Sobre la representación del encoder se montan cabeceras para tareas lingüísticas (POS, morfología, lemas, NER, parsing de dependencias, roles semánticos, acto de diálogo, sentimiento y correferencia) y para la capa de extracción de conocimiento (entidades por tipo, relaciones por nombre con descripción opcional, y atributos de polaridad, modalidad, portador y tiempo por hecho). El modelo se distribuye exclusivamente como grafos ONNX con cuantización fp16 e int8, lo que condiciona el despliegue a onnxruntime.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card indica que este modelo actúa como teacher dentro de la familia kniv v7, de la que existen estudiantes destilados (tiny, small, medium y large) sobre encoders ettin y ModernBERT. Un modelo hermano, kniv-v7-xlarge-u-en, comparte el diseño sobre UltraBERT-380M y se recomienda cuando se prioriza velocidad; este xlarge-d se orienta a mejor parsing, NER, roles semánticos y relaciones enciclopédicas.

## Capacidades

- Etiquetado gramatical (POS) y morfología a nivel de token.
- Lematización.
- Reconocimiento de entidades nombradas (NER) con spans.
- Parsing de dependencias (árboles sintácticos).
- Etiquetado de roles semánticos (SRL).
- Resolución de correferencia.
- Clasificación de acto de diálogo y análisis de sentimiento por oración.
- Extracción de entidades de tipos definidos por el usuario en inferencia (zero-shot respecto al esquema).
- Extracción de relaciones definidas por el usuario, con descripción opcional de la relación.
- Atributos por hecho: polaridad, modalidad, portador y tiempo.
- Tratamiento de hablantes como entidades en conversaciones, habilitando memoria de agente y de conversación.
- Clasificación de relaciones zero-shot y NER zero-shot sobre dominios no vistos.
- Salida apta para construcción de grafos de conocimiento y analítica documental.
- No soporta otros idiomas distintos del inglés; no se documentan capacidades de visión, audio ni tool calling.

## Casos de uso

- Memoria de agentes conversacionales: el modelo convierte cada turno en hechos con portador y tiempo (`(user, lives in, Berlin)`), de modo que un agente puede persistir y recuperar estado del usuario sin definir un esquema rígido de antemano.
- Construcción de grafos de conocimiento desde documentación: se declaran los tipos de entidad y las relaciones de interés en inferencia y el modelo devuelve entidades y hechos listos para cargar en un grafo, sin reentrenamiento por dominio.
- Analítica de documentos y búsqueda semántica: la combinación de NER, dependencias y SRL permite indexar pasajes por entidades, relaciones y roles de argumento, mejorando la recuperación sobre corpus en inglés.
- Enriquecimiento de registros en pipelines de datos: la capa lingüística (POS, lemas, morfología) sirve para normalizar y anotar texto antes de tareas downstream de extracción o deduplicación.
- Análisis de conversaciones de soporte: acto de diálogo y sentimiento por oración permiten segmentar y clasificar interacciones, mientras la capa de conocimiento extrae los hechos relevantes del caso.
- Verificación y auditoría de extracciones: al exponer polaridad, modalidad y portador por hecho, el modelo facilita distinguir afirmaciones negadas o hipotéticas de hechos firmes en revisiones humanas.
- Extracción zero-shot en dominios nuevos: con FewRel y CrossNER como referencia, el modelo puede clasificar relaciones y entidades de tipos no vistos, útil para prototipado rápido antes de anotar datos propios.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset (split) | Métrica | Valor |
|---|---|---|---|
| Part-of-speech tagging | UD English EWT (test) | UPOS accuracy | 0,982 |
| Dependency parsing | UD English EWT (test) | LAS | 0,929 |
| Named entity recognition | OntoNotes 5.0 (test) | span F1 | 0,870 |
| Semantic role labeling | PropBank EWT (test) | end-to-end argument F1 | 0,810 |
| Coreference resolution | LitBank (test) | CoNLL F1 | 0,697 |
| Document-level relation extraction | Re-DocRED (test) | F1 (gold entities) | 0,733 |
| Document-level relation extraction | Re-DocRED (test) | F1 (end to end) | 0,627 |
| Zero-shot relation classification | FewRel (15 unseen, train+validation) | macro F1, m=5 | 0,731 |
| Zero-shot NER | CrossNER (test) | span F1, media de 4 dominios | 0,533 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada: con 538M de parámetros, en fp16 el peso ocupa aproximadamente 1,1 GB y en int8 alrededor de 0,55 GB; el consumo real depende de los grafos ONNX y de los buffers de activación para ventanas de 512 subwords.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para fp16 en lotes moderados; A100, H100 o L40S para throughput alto en producción; RTX 4090 y RTX 3090 sobradas para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 e int8; en int8 es viable en GPUs de gama media con 4-6 GB.
- Opciones de despliegue: onnxruntime (CPU o GPU) es la vía documentada, junto con el paquete `kniv_v7` incluido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que es un encoder y no un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| kniv-v7-xlarge-d-en | deberta-v3-large | 538M | 512 subwords | Apache-2.0 | Teacher; mejor parsing, NER, SRL y relaciones enciclopédicas |
| kniv-v7-xlarge-u-en | UltraBERT-380M | 485M | no disponible | no disponible | Hermano del mismo diseño; recomendado cuando prima la velocidad |
| kniv-v7-large-en | ModernBERT-base | 221M | no disponible | no disponible | Estudiante destilado de la familia |
| microsoft/deberta-v3-large | DeBERTa-v3 | 435M (encoder) | 512 tokens | MIT | Modelo base, sin las cabeceras multitarea de kniv |

La model card no ofrece comparativas de rendimiento frente a alternativas externas a la familia kniv; los datos de la tabla proceden de las especificaciones declaradas por el autor.

## Limitaciones y advertencias

- Solo inglés: no debe usarse con otros idiomas.
- Ventana limitada a 512 subwords por ventana de entrada; los documentos largos requieren segmentación.
- Los benchmarks están declarados por el autor y marcados como no verificados; no hay validación independiente en la información disponible.
- El modelo puede producir extracciones erróneas; la model card desaconseja actuar sobre hechos extraídos sin revisión en contextos médicos, legales, financieros o de decisiones laborales sobre personas.
- No debe emplearse para perfilar individuos sin su consentimiento.
- La extracción zero-shot tiene rendimiento notablemente inferior al supervisado (CrossNER span F1 medio de 0,533), por lo que en dominios nuevos conviene validar antes de producción.
- El despliegue está atado a ONNX y onnxruntime; no hay pesos safetensors ni soporte documentado para frameworks de servido de modelos generativos.
- La model card remite a GUIDE.md para conocer y mitigar los modos de fallo conocidos; conviene revisarlo antes de integrar el modelo.
- Existe una versión posterior (kniv v8) que añade verificador de hechos, veredictos de negación y matización, y hechos sin esquema; para velocidad se sugiere v7.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v7-deberta-v3-large-en
- Modelo hermano: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-u-en
- Versión posterior: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Modelo tiny: https://huggingface.co/dragonscale-ai/kniv-v7-tiny-en
- Modelo small: https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- Modelo medium: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- Modelo large: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Organización: https://huggingface.co/dragonscale-ai
- Guía de la familia (GUIDE.md): incluida en el repositorio del modelo
