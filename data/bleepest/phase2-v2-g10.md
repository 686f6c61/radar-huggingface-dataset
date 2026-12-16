# Bleepest/phase2-v2-g10

## Resumen

Bleepest/phase2-v2-g10 es un conjunto de adaptadores de interpretabilidad (no un modelo de lenguaje completo) publicado por el usuario Bleepest para el Looped Lens Challenge organizado por NDIF. Se trata de diez lectores de activaciones de posición única, entrenados sobre el modelo base thinkingmachines/Inkling-2-Mini, que permiten sondear el estado interno del modelo en visitas concretas de su bucle de capas (visitas 27, 29, 36, 39, 42, 43, 44, 45, 46 y 47).

El repositorio pesa 0,6 GB e incluye diez adaptadores en FP32 para CPU y dos tablas enteras de limpieza de vocabulario. Cada adaptador transforma el estado en ejecución y los bloques previos de las capas finales propias de Inkling-2-Mini. El entrenamiento utilizó 407.198 ejemplos con semilla 20261215 y una ponderación de pérdida de imagen de 2,0, con 2.656 ejemplos de validación para la selección.

Su relevancia es acotada pero específica: es una herramienta de investigación en interpretabilidad mecanicista, no un modelo desplegable para tareas generativas. La licencia MIT cubre la contribución de Bleep, mientras que las obras fuente y el modelo base conservan sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de lectura de activaciones sobre el modelo base thinkingmachines/Inkling-2-Mini (arquitectura del backbone: no disponible) |
| Parametros totales | No disponible (el repo de 0,6 GB excluye los parámetros del backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los adaptadores se distribuyen en FP32 para CPU |
| Idiomas soportados | No disponibles (el modelo base no declara idiomas en la información proporcionada) |
| Licencia | MIT (contribución de Bleep); las obras fuente y el modelo base mantienen sus propios términos |
| Formato de pesos | Adaptadores FP32 y tablas enteras de limpieza de vocabulario; no se especifica formato de serialización (safetensors, GGUF, etc.) |

## Arquitectura y entrenamiento

El artefacto no es un transformer completo, sino un conjunto de diez adaptadores de lectura de posición única que operan sobre el modelo base Inkling-2-Mini. Cada adaptador transforma el estado en ejecución y los bloques previos de las capas finales del modelo base en una visita determinada del bucle de capas (27, 29, 36, 39, 42, 43, 44, 45, 46 y 47). Los adaptadores compartidos de texto y visión tienen anchura 1024.

El entrenamiento empleó 407.198 ejemplos con semilla 20261215 y una ponderación de pérdida de imagen de 2,0; la selección usó 2.656 ejemplos de validación. Las máscaras de entrenamiento y selección excluyeron la extensión de Visual Genome. El conjunto de datos combina fuentes de visión (LVIS, COCO, COCO-Stuff, TextOCR, Open Images, CLEVR, DocVQA, ChartQA), texto y diálogo (UltraChat, Tulu 3, OASST, TyDi QA, FineWeb-Edu), razonamiento multihop (2WikiMultihopQA, MuSiQue, MQuAKE, PopQA, HotpotQA, DROP), grafos de conocimiento (Wikidata5M) y matemáticas/código (GSM8K, SVAMP, MathQA, CRUXEval), además de ejercicios de traducción basados en Open Multilingual Wordnet y fuentes léxicas inglesas (CMUdict, WordNet 3.0). La release excluye parámetros del backbone, estado del optimizador, registros de entrenamiento, casos de evaluación y credenciales.

## Capacidades

- Lectura de activaciones de posición única en diez visitas concretas del bucle de capas del modelo base.
- Transformación del estado en ejecución y de los bloques previos de las capas finales de Inkling-2-Mini.
- Soporte de adaptadores compartidos de texto y visión con anchura 1024.
- Dos tablas enteras de limpieza de vocabulario para el postprocesado de las lecturas.
- Integración con el código de la Fase 2 del lens del Looped Lens Challenge y con nnsight.
- No realiza generación de texto, razonamiento, código ni tool calling por sí mismo: es una sonda de interpretabilidad.
- Advertencia del autor: una lectura puede omitir un concepto o nombrar una respuesta posterior; debe tratarse como sonda de interpretabilidad, no como oráculo.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar los diez adaptadores para extraer representaciones internas de Inkling-2-Mini en las visitas 27 a 47 y analizar cómo evoluciona un concepto a lo largo del bucle de capas.
- Participación en el Looped Lens Challenge: el paquete está diseñado para ejecutarse con el código de la Fase 2 del lens y las tablas de limpieza de vocabulario, de modo que un equipo puede reproducir o comparar sus lecturas frente a otras propuestas.
- Auditoría de representaciones multimodales: los adaptadores compartidos de texto y visión permiten inspeccionar cómo codifica el modelo base estímulos visuales frente a textuales en las mismas visitas.
- Análisis de sesgos y conceptos latentes: sondear si un concepto (por ejemplo, una entidad o un atributo) está presente en el estado interno antes de que aparezca en la salida, útil para estudios de fidelidad y alucinación.
- Docencia y formación: servir como ejemplo práctico de uso de nnsight y de adaptadores de lectura sobre un modelo con bucle de capas, con un coste de cómputo bajo al ejecutarse en CPU en FP32.
- Validación de pipelines de evaluación: los 2.656 ejemplos de validación y las máscaras documentadas permiten reproducir el protocolo de selección y comprobar la consistencia de nuevas variantes de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los adaptadores se distribuyen en FP32 para CPU y el repositorio ocupa 0,6 GB, pero la inferencia requiere cargar el modelo base Inkling-2-Mini, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (depende del modelo base, no de los adaptadores).
- Opciones de despliegue: ejecución en CPU en FP32 para los adaptadores; integración con nnsight y con el código de la Fase 2 del Looped Lens Challenge. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bleepest/phase2-v2-g10 | Adaptadores de lectura de activaciones (10 adaptadores, anchura 1024) | No disponible (excluye backbone) | No disponible | MIT (contribución de Bleep) | Hugging Face, 0 descargas, 0 likes |
| thinkingmachines/Inkling-2-Mini | Modelo base sobre el que operan los adaptadores | No disponible | No disponible | No disponible | Hugging Face |
| Otras propuestas del Looped Lens Challenge | Adaptadores de lectura comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para texto, código, matemáticas ni diálogo; su función es exclusivamente de sonda de interpretabilidad.
- Una lectura puede omitir un concepto o nombrar una respuesta posterior; el propio autor advierte de que debe tratarse como sonda y no como respuesta fiable.
- El repositorio excluye los parámetros del backbone, el estado del optimizador, los registros de entrenamiento, los casos de evaluación y las credenciales; no es autocontenido y depende de Inkling-2-Mini y del código del lens.
- Las máscaras de entrenamiento y selección excluyeron la extensión de Visual Genome, por lo que el comportamiento fuera de esa distribución no está caracterizado.
- La licencia MIT cubre solo la contribución de Bleep; las obras fuente (algunas con GPL-3.0, CC BY-SA 4.0, CC BY-SA 3.0, CC BY 3.0) y el modelo base conservan sus propios términos, y el autor indica que los reconocimientos no resuelven cómo se aplican esos términos a los parámetros aprendidos.
- No se declaran idiomas soportados ni longitud de contexto.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bleepest/phase2-v2-g10
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- Open Images: https://storage.googleapis.com/openimages/web/factsfigures.html
- LVIS: https://www.lvisdataset.org/
- ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- DROP: https://huggingface.co/datasets/ucinlp/drop
- HotpotQA: https://hotpotqa.github.io/
- CMUdict: https://github.com/cmusphinx/cmudict/blob/master/LICENSE
- Open Dutch WordNet: https://github.com/omwn/omw-data/tree/main/wns/nld
- OpenWN-PT: https://github.com/omwn/omw-data/tree/main/wns/por
- MultiWordNet: https://github.com/omwn/omw-data/tree/main/wns/ita
- Wikidata5M (entidades en inglés): https://huggingface.co/datasets/Vijaysr4/en_wikidata_5M_entities
- Wikidata label maps: https://huggingface.co/datasets/hell0ks/wikidata-label-maps-2025-en-ko
- Wikidata descripciones en inglés: https://huggingface.co/datasets/derenrich/wikidata-en-descriptions
