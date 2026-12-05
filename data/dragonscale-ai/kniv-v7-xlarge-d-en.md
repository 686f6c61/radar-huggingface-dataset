# dragonscale-ai/kniv-v7-xlarge-d-en

## Resumen

kniv-v7-xlarge-d-en es un codificador transformer multitarea desarrollado por Dragonscale (dragonscale-ai) que, a partir de un único modelo, produce un análisis lingüístico completo del inglés y extrae conocimiento estructurado contra un esquema definido en tiempo de inferencia. Se construye sobre microsoft/deberta-v3-large (538M parámetros) y se distribuye en formato ONNX con variantes fp16 e int8, empaquetado junto al tokenizador, la configuración y el paquete Python `kniv_v7` necesario para ejecutarlo.

El modelo resuelve dos capas de análisis en una sola pasada: una capa lingüística (etiquetado gramatical, morfología, lemas, entidades nombradas, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y correferencia) y una capa de conocimiento (entidades de los tipos indicados, hechos para las relaciones indicadas, con polaridad, modalidad, portador y tiempo asociados). En conversaciones, cada hablante se trata como una entidad, de modo que una frase como "I live in Berlin" produce la tupla `(user, lives in, Berlin)`, lo que lo hace directamente utilizable como memoria de agentes.

Su relevancia actual radica en que elimina la necesidad de reentrenar por cada esquema de extracción: el usuario declara entidades y relaciones en inferencia y el modelo las resuelve en modo zero-shot. La ventana de entrada es de 512 subwords por ventana y el modelo trabaja exclusivamente en inglés. Existe una versión posterior, kniv-v8-xlarge-d-en, que añade verificación de hechos, veredictos de negación y matización, y hechos sin esquema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multitarea (base: microsoft/deberta-v3-large) |
| Parametros totales | 538M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 512 palabras por ventana (512 subwords) |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos), tokenizador y paquete Python `kniv_v7` incluidos en el repo |
| Version | kniv v7.1.2 (`deberta-v3-large-v7b8ev`), 2026-11-13 |
| Tamano del repositorio | 17,1 GB |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo es un codificador transformer multitarea derivado de DeBERTa-v3-large, con 538M parámetros. Sobre una única torre de codificación se montan cabeceras para tareas de etiquetado a nivel de token y de clasificación: part-of-speech, morfología, lematización, NER, parsing de dependencias, semantic role labeling, correferencia, clasificación de acto de diálogo y sentimiento por oración, además de extracción de relaciones a nivel de documento y clasificación de relaciones zero-shot. La distribución es un grafo ONNX con variantes fp16 e int8, lo que permite ejecución con onnxruntime sin dependencias de frameworks de deep learning pesados.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO (poco probable en un encoder de extracción). Sí se indica que el modelo actúa como teacher en una familia destilada: los miembros tiny (55M, base ettin-encoder-17m), small (76M, base ettin-encoder-32m), medium (122M, base ettin-encoder-68m) y large (221M, base ModernBERT-base) son estudiantes destilados de este xlarge-d y de su hermano xlarge-u (485M, base UltraBERT-380M). La innovación principal es la extracción contra esquema declarado en inferencia, sin fine-tuning por esquema, junto con la representación de hechos con polaridad, modalidad, portador y tiempo.

## Capacidades

- Análisis lingüístico completo: part-of-speech, morfología, lemas, entidades nombradas, árboles de dependencias, roles semánticos, correferencia, acto de diálogo y sentimiento por oración.
- Extracción de entidades y relaciones contra un esquema definido en tiempo de inferencia, sin reentrenamiento.
- Extracción de relaciones a nivel de documento.
- Clasificación de relaciones zero-shot (evaluada en FewRel con 15 relaciones no vistas).
- NER zero-shot en dominios no vistos (evaluado en CrossNER).
- Representación de hechos con polaridad, modalidad, portador y tiempo.
- Memoria conversacional y de agentes: cada hablante se modela como entidad, permitiendo extraer hechos del tipo `(user, lives in, Berlin)`.
- Construcción de grafos de conocimiento a partir de prosa y conversaciones.
- No dispone de generación de texto, razonamiento generativo, código, matemáticas, visión ni audio: es un encoder de extracción, no un modelo generativo.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en el sentido de los LLM; su función es analítica.

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa cada turno y extrae hechos con hablante, relación, polaridad y tiempo, de modo que un agente puede persistir `(user, lives in, Berlin)` o `(user, works at, Acme)` en su almacén de memoria sin definir un esquema fijo de antemano.
- Construcción de grafos de conocimiento: a partir de documentación o artículos en inglés, se declaran los tipos de entidad y relaciones de interés y el modelo devuelve tripletas listas para cargar en una base de datos de grafos, con la ventaja de que el esquema se puede cambiar en cada llamada.
- Búsqueda y analítica documental: el análisis de dependencias, roles semánticos y correferencia permite enriquecer índices con estructura sintáctica y resolución de menciones, mejorando la recuperación sobre corpus en inglés.
- Extracción de información en pipelines de compliance o auditoría documental: la detección de polaridad y modalidad de los hechos permite distinguir afirmaciones de negaciones o matizaciones, útil para revisar contratos o informes (siempre con revisión humana, dado el alcance declarado por el autor).
- Anonimización y perfilado de entidades: el NER y la correferencia a nivel de documento permiten localizar y agrupar menciones de personas u organizaciones en un texto antes de aplicar reglas de redacción.
- Análisis de conversaciones de soporte: la clasificación de acto de diálogo y sentimiento por oración, junto con la extracción de hechos, permite resumir la interacción, detectar el estado de ánimo del cliente y registrar compromisos adquiridos por cada parte.
- Preetiquetado para anotación lingüística: POS, dependencias, SRL y correferencia con calidad cercana al estado del arte en inglés sirven como preanotación para revisores humanos en proyectos de corpus.
- Destilación y ajuste de modelos pequeños: al ser el teacher de la familia kniv v7, se puede usar para generar etiquetas sobre datos propios y entrenar variantes tiny, small, medium o large según las restricciones de latencia del despliegue.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Part-of-speech tagging | UD English EWT (test) | UPOS accuracy | 0,982 |
| Dependency parsing | UD English EWT (test) | LAS | 0,929 |
| Named entity recognition | OntoNotes 5.0 (test) | span F1 | 0,870 |
| Semantic role labeling | PropBank EWT (test) | end-to-end argument F1 | 0,810 |
| Coreference resolution | LitBank (test) | CoNLL F1 | 0,697 |
| Document-level relation extraction | Re-DocRED (test) | F1 (entidades gold) | 0,733 |
| Document-level relation extraction | Re-DocRED (test) | F1 (end-to-end) | 0,627 |
| Zero-shot relation classification | FewRel (15 no vistas, train+validation) | macro F1, m=5 | 0,731 |
| Zero-shot NER | CrossNER (test) | span F1, media de 4 dominios | 0,533 |

## Requisitos de hardware

- VRAM estimada: con 538M parámetros, en fp16 el modelo ocupa aproximadamente 1,1 GB de pesos; en int8, alrededor de 0,55 GB. A ello hay que sumar el consumo de activaciones y del runtime ONNX, por lo que un presupuesto práctico de 2-4 GB de VRAM es razonable para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en int8; A100, H100 o L4 para despliegues de alto throughput con lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, especialmente con la variante int8.
- Opciones de despliegue: onnxruntime (CPU o GPU) es la vía prevista por el autor, ya que el repositorio incluye los grafos ONNX, el tokenizador y el paquete `kniv_v7`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un encoder de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder de 538M con ventanas de 512 subwords, se espera latencia de decenas de milisegundos por ventana en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Formato |
|---|---|---|---|---|---|
| kniv-v7-xlarge-d-en | 538M | 512 subwords | Multitarea lingüística + extracción con esquema | Apache-2.0 | ONNX (fp16, int8) |
| kniv-v7-xlarge-u-en | 485M | 512 subwords | Multitarea lingüística + extracción con esquema | Apache-2.0 | ONNX |
| kniv-v7-large-en | 221M | no disponible | Multitarea (estudiante destilado) | Apache-2.0 | ONNX |
| microsoft/deberta-v3-large | 435M | 512 tokens | Codificador base, requiere cabeceras por tarea | MIT | safetensors |

El autor indica que xlarge-d ofrece mejor parsing, NER, roles semánticos y relaciones enciclopédicas que xlarge-u, mientras que este último se orienta a otros tipos de relación; la guía GUIDE.md del repositorio detalla la comparación y los modos de fallo conocidos de ambos. Frente a DeBERTa-v3-large sin ajustar, kniv añade las cabeceras multitarea y la extracción con esquema en inferencia, a cambio de un repositorio mucho mayor (17,1 GB) por incluir múltiples grafos ONNX.

## Limitaciones y advertencias

- Solo inglés: no procesa otros idiomas.
- Ventana de 512 subwords por ventana: los documentos largos requieren segmentación y agregación posterior, lo que puede degradar la correferencia y la extracción de relaciones a nivel de documento si los fragmentos se procesan de forma aislada.
- El autor desaconseja actuar sobre los hechos extraídos sin revisión en contextos médicos, legales, financieros o de decisiones laborales sobre personas.
- Prohíbe el perfilado de individuos sin su consentimiento según el alcance declarado.
- Riesgo de alucinación y de extracción espuria: al ser un modelo de extracción, puede producir entidades o relaciones incorrectas, especialmente en dominios alejados del entrenamiento; el rendimiento zero-shot en CrossNER (0,533 de span F1) y en FewRel (0,731 de macro F1) refleja esa caída fuera de distribución.
- La correferencia es el punto más débil de los benchmarks declarados (CoNLL F1 de 0,697 en LitBank), lo que afecta a la calidad de la extracción en textos con muchas menciones.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes (DeBERTa-v3-large y los corpus de evaluación) si se redistribuye el modelo.
- La versión v8 corrige carencias de la v7 en verificación de hechos y tratamiento de negación y matización; para producción con esos requisitos, el autor recomienda v8, y v7.1 cuando prima la velocidad.
- El despliegue requiere el paquete Python `kniv_v7` incluido en el repositorio; no es un modelo cargable directamente con transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-d-en
- Modelo hermano: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-u-en
- Versión posterior: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Variante tiny: https://huggingface.co/dragonscale-ai/kniv-v7-tiny-en
- Variante small: https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- Variante medium: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- Variante large: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Organización: https://huggingface.co/dragonscale-ai
- Guía del repositorio: GUIDE.md (incluida en el repositorio del modelo)
