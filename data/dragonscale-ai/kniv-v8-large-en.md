# dragonscale-ai/kniv-v8-large-en

## Resumen

kniv-v8-large-en es un codificador transformer multi-tarea desarrollado por Dragonscale (dragonscale-ai) que combina un analisis linguistico completo con una capa de extraccion de conocimiento en un unico modelo. Se construye como estudiante destilado sobre answerdotai/ModernBERT-base y se distribuye en formato ONNX con pesos en fp16 e int8. Resuelve el problema de extraer entidades, relaciones y hechos verificados de texto y conversaciones en ingles sin necesidad de definir un esquema de antemano ni de reentrenar el modelo.

La version v8 introduce dos capacidades nuevas respecto a v7.1: un verificador de hechos que relee cada candidato en su contexto para decidir si el texto lo afirma y asignarle polaridad y modalidad, y la extraccion de hechos sin esquema (sujeto, predicado, objeto) decodificados directamente de la capa linguistica. Ademas, la capa de conocimiento se ha reentrenado, mientras que las salidas de etiquetado, parsing, NER, roles semanticos, actos de dialogo y correferencia se mantienen de v7.1.2.

El modelo esta pensado para memoria de agentes, grafos de conocimiento, busqueda y analitica documental en ingles, con una ventana de 1.024 subtokens por ventana. Su licencia Apache-2.0 y su empaquetado autocontenido (grafos ONNX, tokenizador, ajustes y el paquete Python kniv_v8 en el propio repositorio) facilitan el despliegue en entornos de produccion sin dependencias de frameworks de inferencia pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (ModernBERT-base) con verificador de hechos |
| Parametros totales | no disponible (derivado de ModernBERT-base, tamano no declarado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 1.024 subtokens por ventana |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos), tokenizer, settings y paquete Python kniv_v8 incluidos en el repositorio |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multi-tarea basado en ModernBERT-base, con una capa linguistica que produce etiquetas de parte de la oracion, morfologia, lemas, entidades nombradas, arboles de dependencias, roles semanticos, acto de dialogo y sentimiento por oracion, y correferencia. Sobre esa capa se anade una capa de conocimiento que extrae entidades de los tipos indicados en inferencia, hechos para las relaciones indicadas (nombre y descripcion opcional) y, para cada hecho, su polaridad, modalidad, titular y tiempo. En conversaciones, cada hablante se trata como una entidad, de modo que una frase como "I live in Berlin" produce el hecho (user, lives in, Berlin).

La version v8 incorpora un verificador de hechos que relee cada candidato en su contexto y decide si el texto lo afirma, fijando polaridad y modalidad, y anade hechos sin esquema decodificados de la capa linguistica que se mapean a la relacion conocida mas cercana. El modelo large es un estudiante destilado cuyas capas de conocimiento y verificador aprendieron de los dos profesores v8 (kniv-v8-xlarge-u-en y kniv-v8-xlarge-d-en). La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Analisis linguistico completo: parte de la oracion, morfologia, lematizacion, entidades nombradas, dependencias sintacticas, roles semanticos, acto de dialogo y sentimiento por oracion, y correferencia.
- Extraccion de entidades y relaciones definidas en tiempo de inferencia mediante nombre y descripcion, sin fine-tuning.
- Extraccion de hechos sin esquema (sujeto, predicado, objeto) con mapeo a la relacion conocida mas cercana.
- Verificacion de hechos: relee cada candidato en contexto y asigna polaridad, modalidad, titular y tiempo.
- Memoria conversacional: trata a cada hablante como entidad para construir hechos sobre el usuario y el asistente.
- Soporte de multiples turnos de conversacion como entrada (pares hablante, texto).
- Capacidad zero-shot en relaciones no vistas durante el entrenamiento (FewRel 5-way).
- Salida estructurada apta para grafos de conocimiento y pipelines de analitica.
- No incluye generacion de texto, vision, audio ni tool calling; es un encoder de extraccion, no un modelo generativo.

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa los turnos de una conversacion y extrae hechos como (user, lives in, Berlin) o (user, employer, Siemens), que el agente almacena y recupera en interacciones posteriores; la ventana de 1.024 subtokens permite cubrir historicos de varios turnos por ventana.
- Construccion de grafos de conocimiento: a partir de documentos en ingles se extraen entidades de tipos definidos por el usuario y relaciones con descripcion, generando tripletas listas para cargar en una base de datos de grafos sin entrenamiento adicional.
- Verificacion de afirmaciones (fact-checking): el verificador relee cada hecho candidato en su contexto y determina polaridad y modalidad, lo que permite descartar negaciones o afirmaciones hipoteticas antes de publicar un hecho.
- Analitica documental y busqueda semantica: la extraccion de entidades, roles semanticos y hechos sin esquema alimenta indices enriquecidos que mejoran la recuperacion sobre corpus en ingles.
- Procesamiento de conversaciones de negocio: la model card reporta exactitud en 96 de 212 conversaciones de negocio naturales, lo que lo hace util para extraer compromisos y datos de clientes de transcripciones.
- Analisis de sentimiento y actos de dialogo por oracion: util para monitorizacion de calidad en atencion al cliente, clasificando cada intervencion por intencion y tono.
- Preprocesamiento linguistico para pipelines de NLP: lematizacion, POS, dependencias y correferencia como paso previo a tareas posteriores, con salida unificada en una sola pasada.
- Extraccion zero-shot de relaciones nuevas: cuando no existe un esquema previo, los hechos sin esquema cubren relaciones no contempladas y se mapean a la relacion conocida mas cercana.

## Benchmarks y rendimiento

Los datos disponibles comparan v8 large con kniv-v7-large-en (v7.1.2) del mismo tamano, segun la model card:

| Metrica | v7.1 large | v8 large |
|---|---|---|
| Precision en textos cortos held-out (al recall de v7.1 large) | referencia | +17 puntos, 204 hechos falsos menos por 100 textos |
| CoNLL04 (con entidades gold) | 0.265 | 0.429 |
| FewRel zero-shot (5-way) | 0.798 | 0.852 |
| Conversaciones plantilla exactas | 48 de 400 | 231 de 400 |
| Conversaciones de negocio naturales exactas | 5 de 212 | 96 de 212 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 6,0 GB e incluye grafos ONNX en fp16 e int8, por lo que la variante int8 reduce sustancialmente el consumo frente a fp16.
- GPU recomendadas: al tratarse de un encoder de tamano base, cabe en GPUs consumer (RTX 3060, RTX 4070, RTX 4090) y en aceleradores de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: si, con la variante int8 o fp16 en tarjetas con 8 GB o mas.
- Opciones de despliegue: ONNX Runtime (dependencia declarada), con el paquete kniv_v8 incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| kniv-v8-large-en | ModernBERT-base | no disponible | 1.024 subtokens | Apache-2.0 | Extraccion linguistica y de conocimiento multi-tarea |
| kniv-v8-medium-en | ettin-encoder-68m | no disponible | no disponible | no disponible | Estudiante destilado, menor tamano |
| kniv-v8-xlarge-u-en | UltraBERT-380M | no disponible | no disponible | no disponible | Profesor del large |
| kniv-v8-xlarge-d-en | deberta-v3-large | no disponible | no disponible | no disponible | Profesor del large |

La model card no ofrece comparativas con modelos de terceros de la misma categoria (por ejemplo, extractores NER/RE genericos); esos datos figuran como no disponibles.

## Limitaciones y advertencias

- Solo soporta ingles; el resto de idiomas queda fuera del alcance declarado.
- No debe usarse para tomar decisiones medicas, legales, financieras o laborales sobre personas sin revision humana.
- Prohibido el perfilado de individuos sin su consentimiento.
- Riesgo de alucinacion en hechos extraidos: aunque el verificador reduce falsos positivos, la model card reporta 204 hechos falsos menos por 100 textos frente a v7.1, lo que implica que aun puede emitir hechos no afirmados por el texto.
- La ventana se limita a 1.024 subtokens por ventana; documentos mas largos requieren segmentacion.
- La interfaz cambio de paquete (kniv_v7 a kniv_v8); kniv_v7 no ejecuta modelos v8 y omitiria el verificador.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por si mismo.
- La licencia Apache-2.0 permite uso comercial, pero las limitaciones de uso responsable de la model card deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Version anterior: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- Profesor xlarge-u: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Profesor xlarge-d: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Hermano tiny: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- Hermano small: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Hermano medium: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
