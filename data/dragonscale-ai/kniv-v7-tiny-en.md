# dragonscale-ai/kniv-v7-tiny-en

## Resumen

kniv-v7-tiny-en es un codificador transformer multitarea en ingles desarrollado por Dragonscale (dragonscale-ai), destilado a partir de los modelos profesores kniv-v7-xlarge-u-en y kniv-v7-xlarge-d-en. Se construye sobre el encoder jhu-clsp/ettin-encoder-17m y suma 55 millones de parametros en total al incorporar las cabezas de tarea. Su proposito es ofrecer, en una sola pasada, un analisis linguistico completo (POS, morfologia, lemas, entidades, dependencias, roles semanticos, actos de dialogo, sentimiento y correferencia) y una capa de extraccion de conocimiento contra un esquema definido en tiempo de inferencia.

El modelo resuelve el problema de la extraccion estructurada de informacion sin fine-tuning: el usuario declara los tipos de entidad y las relaciones que le interesan y el modelo devuelve hechos con polaridad, modalidad, poseedor y tiempo, lo que lo hace util para memoria de agentes, grafos de conocimiento y analitica documental. Es relevante porque concentra en 55M de parametros un pipeline que normalmente requiere varios modelos especializados, con pesos en ONNX, fp16 e int8, y licencia Apache-2.0.

Se trata del miembro mas pequeno de la familia kniv v7, que escala hasta los 538M de parametros en los modelos profesores. La version documentada es la v7.1.2 (ettin-17m-s-s30-coref, 2026-11-13). La model card advierte de que, aunque se acerca a los profesores en etiquetado y parsing, es claramente mas debil en NER, roles semanticos, correferencia, relaciones y tipos de entidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multitarea (base ModernBERT, ettin-encoder-17m) |
| Parametros totales | 55M (17M del encoder base mas cabezas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 512 palabras por ventana (1.024 subwords) |
| Tipos de cuantizacion | fp16, int8, ONNX cuantizado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (repo de 1,0 GB) |

## Arquitectura y entrenamiento

kniv-v7-tiny-en es un encoder transformer multitarea construido sobre jhu-clsp/ettin-encoder-17m, un encoder de tipo ModernBERT de 17M de parametros. Sobre ese tronco se anaden cabezas de token-classification y text-classification que comparten representacion y producen en una sola pasada POS, morfologia, lemas, entidades nombradas, arboles de dependencias, roles semanticos, actos de dialogo y sentimiento por oracion, y correferencia. El modelo completo suma 55M de parametros y procesa ventanas de hasta 512 palabras (1.024 subwords).

El modelo es el estudiante destilado mas pequeno de la familia kniv v7, entrenado a partir de los profesores kniv-v7-xlarge-u-en (UltraBERT-380M, 485M parametros) y kniv-v7-xlarge-d-en (deberta-v3-large, 538M parametros). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO; esos datos figuran como no disponibles. La innovacion principal es la interfaz de extraccion guiada por esquema en tiempo de inferencia, que permite declarar tipos de entidad y relaciones sin reentrenar, y la salida de hechos enriquecidos con polaridad, modalidad, poseedor y tiempo.

## Capacidades

- Analisis linguistico completo en una sola pasada: part of speech, morfologia, lematizacion, entidades nombradas, dependencias sintacticas, roles semanticos, actos de dialogo y sentimiento por oracion, y correferencia.
- Extraccion de conocimiento guiada por esquema: entidades de los tipos declarados y hechos para las relaciones indicadas (nombre mas descripcion opcional).
- Enriquecimiento de hechos con polaridad, modalidad, poseedor y tiempo.
- Extraccion de relaciones zero-shot (FewRel con 15 relaciones no vistas) y NER zero-shot entre dominios (CrossNER).
- Modelado de conversaciones: cada hablante se trata como entidad, de modo que una frase como "I live in Berlin" produce el hecho (user, lives in, Berlin).
- Orientado a memoria de agentes, grafos de conocimiento, busqueda y analitica documental.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Memoria conversacional para agentes: el modelo procesa cada turno y extrae hechos estructurados con hablante, polaridad y tiempo, lo que permite mantener una memoria persistente de preferencias y datos del usuario sin fine-tuning.
- Construccion de grafos de conocimiento: a partir de un esquema de entidades y relaciones definido por el equipo, se extraen tripletas con poseedor y modalidad para poblar un grafo de forma incremental.
- Analitica documental: analisis de prosa en ingles con POS, dependencias y roles semanticos para enriquecer indices de busqueda o pipelines de comprension lectora.
- Extraccion de informacion en dominios nuevos: gracias al NER y la clasificacion de relaciones zero-shot, se pueden definir tipos de entidad y relaciones no vistos durante el entrenamiento sin reentrenar.
- Procesamiento de resenas y feedback: la clasificacion de sentimiento y actos de dialogo por oracion permite segmentar opiniones y detectar intencion comunicativa en encuestas o tickets.
- Preprocesado ligero en produccion: al ocupar 55M de parametros y distribuirse en ONNX fp16/int8, encaja en pipelines de bajo coste donde se necesita analisis linguistico a gran escala.
- Anonimizacion y enmascarado de entidades: la deteccion de entidades nombradas permite localizar y sustituir datos personales en textos en ingles antes de almacenarlos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset (split test) | Metrica | Valor |
|---|---|---|---|
| Part-of-speech tagging | UD English EWT | UPOS accuracy | 0,968 |
| Dependency parsing | UD English EWT | LAS | 0,904 |
| Named entity recognition | OntoNotes 5.0 | span F1 | 0,818 |
| Semantic role labeling | PropBank EWT | end-to-end argument F1 | 0,754 |
| Coreference resolution | LitBank | CoNLL F1 | 0,608 |
| Document-level relation extraction | Re-DocRED | F1 (gold entities) | 0,644 |
| Document-level relation extraction | Re-DocRED | F1 (end to end) | 0,543 |
| Zero-shot relation classification | FewRel (15 unseen) | macro F1, m=5 | 0,773 |
| Zero-shot named entity recognition | CrossNER | span F1, media de 4 dominios | 0,434 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 55M de parametros, en fp16 el peso ronda los 110 MB y en int8 alrededor de 55 MB, mas el overhead de activaciones y runtime de ONNX.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 e incluso en CPU para cargas moderadas. En A100 o H100 el cuello de botella sera el throughput, no la memoria.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo), y conversion a otros runtimes si se necesita; la model card no documenta integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Encoder base | Parametros | Contexto | Rol | Licencia |
|---|---|---|---|---|---|
| kniv-v7-tiny-en | ettin-encoder-17m | 55M | 512 palabras (1.024 subwords) | estudiante destilado | Apache-2.0 |
| kniv-v7-small-en | ettin-encoder-32m | 76M | no disponible | estudiante destilado | no disponible |
| kniv-v7-medium-en | ettin-encoder-68m | 122M | no disponible | estudiante destilado | no disponible |
| kniv-v7-large-en | ModernBERT-base | 221M | no disponible | estudiante destilado | no disponible |
| kniv-v7-xlarge-d-en | deberta-v3-large | 538M | no disponible | profesor | no disponible |
| kniv-v7-xlarge-u-en | UltraBERT-380M | 485M | no disponible | profesor | no disponible |

La familia kniv v7 ofrece el mismo conjunto de salidas, grafos y runtime en todos sus tamanos. Segun la model card, tiny se acerca a los profesores en tagging y parsing (POS 0,968, LAS 0,904) pero es claramente mas debil en NER, roles semanticos, correferencia, relaciones y tipos de entidad; para mejor calidad a tamano moderado el autor recomienda kniv-v7-large-en.

## Limitaciones y advertencias

- Solo soporta ingles; cualquier otro idioma queda fuera de alcance.
- Calidad claramente inferior a los profesores en NER, roles semanticos, correferencia, relaciones y tipos de entidad; el span F1 zero-shot en CrossNER es de solo 0,434.
- El modelo no actua sobre los hechos extraidos: la model card excluye explicitamente ese uso del alcance previsto.
- Los resultados de benchmarks estan declarados por el autor y no estan verificados.
- La model card remite a GUIDE.md para los modos de fallo conocidos de la familia kniv v7, que aplican tambien a este modelo.
- La model card indica que existe kniv-v8-tiny-en, con verificador de hechos, veredictos de negacion y hedging y hechos sin esquema; conviene evaluar v8 frente a v7.1 segun el caso de uso.
- Riesgo de alucinacion en la extraccion de hechos: no se documentan tasas especificas, por lo que se recomienda validacion posterior en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v7-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Version posterior: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- Hermano mayor: https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- Hermano mayor: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- Hermano mayor: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- Profesor: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-d-en
- Profesor: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-u-en
- Guia de fallos conocidos: GUIDE.md (en el repositorio del modelo)
