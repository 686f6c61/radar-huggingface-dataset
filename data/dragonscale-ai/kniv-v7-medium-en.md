# dragonscale-ai/kniv-v7-medium-en

## Resumen

kniv-v7-medium-en es un encoder multi-tarea en ingles desarrollado por Dragonscale (dragonscale-ai) que combina en un unico modelo un analisis linguistico completo y una capa de extraccion de conocimiento contra un esquema definido en tiempo de inferencia. Se construye como estudiante destilado de los dos modelos profesores de la familia (kniv-v7-xlarge-u-en y kniv-v7-xlarge-d-en) sobre el encoder jhu-clsp/ettin-encoder-68m, con 122 millones de parametros incluyendo las cabezas de tarea. Resuelve el problema de tener que encadenar varios modelos especializados (POS, NER, parsing, SRL, coreference, relation extraction) en un unico paso de inferencia con salidas, grafos y runtime identicos a los de los modelos grandes.

La propuesta diferencial es la capa de conocimiento: entidades de los tipos que el usuario nombre y hechos para las relaciones que el usuario nombre, sin fine-tuning, incluyendo polaridad, modalidad, titular y tiempo de cada hecho. En conversaciones cada hablante se trata como entidad, de modo que "I live in Berlin" produce la tupla (user, lives in, Berlin), lo que lo hace directamente util para memoria de agentes y construccion de grafos de conocimiento.

El modelo se distribuye en formato ONNX con variantes fp16 e int8, licencia Apache-2.0 y solo ingles. Esta pensado para entornos de produccion con requisitos de latencia y coste moderados: rinde cerca de los profesores en etiquetado, parsing y roles semanticos, y algo por debajo en NER, coreferencia y tipos de entidad. La version v8 anade un verificador de hechos, veredictos de negacion y hedging y hechos sin esquema; la v7.1 se mantiene como opcion cuando prima la velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (base ModernBERT-style ettin-encoder-68m) con cabezas de token-classification y text-classification |
| Parametros totales | 122M (68M del encoder + cabezas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 512 palabras por ventana (1.024 subwords) |
| Tipos de cuantizacion | fp16, int8 (distribucion ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (variantes fp16 e int8); libreria onnx |
| Version | kniv v7.1.2 (ettin-68m-s30-coref), 2026-11-13 |
| Modelo base | jhu-clsp/ettin-encoder-68m |
| Tamano del repo | 3,3 GB |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multi-tarea construido sobre ettin-encoder-68m, un encoder de 68M de parametros de la familia ModernBERT, al que se anaden cabezas de prediccion para cada tarea linguistica y de extraccion. El total asciende a 122M de parametros. Se entrena como estudiante destilado de dos profesores de mayor tamano (kniv-v7-xlarge-u-en, 485M, sobre UltraBERT-380M, y kniv-v7-xlarge-d-en, 538M, sobre deberta-v3-large), de modo que reproduce las mismas salidas, grafos y runtime que los modelos grandes con una fraccion del coste.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni confirma el uso de RLHF o DPO (no aplica de forma directa a un encoder de extraccion). La innovacion tecnica principal es la unificacion de multiples tareas en una sola pasada de inferencia: analisis linguistico (POS, morfologia, lemas, NER, arboles de dependencias, roles semanticos, acto de dialogo y sentimiento por frase, coreferencia) y capa de conocimiento guiada por esquema en tiempo de inferencia (entidades y hechos con polaridad, modalidad, titular y tiempo). La version 7.1.2 corresponde a la variante interna ettin-68m-s30-coref.

## Capacidades

- Etiquetado gramatical (POS/UPOS) y morfologia: precision de 0,975 en UD English EWT.
- Lematizacion y analisis morfologico.
- Parsing de dependencias: LAS de 0,919 en UD English EWT.
- Reconocimiento de entidades nombradas (NER): span F1 de 0,835 en OntoNotes 5.0.
- Etiquetado de roles semanticos (SRL): F1 end-to-end de 0,792 en PropBank EWT.
- Resolucion de coreferencia: CoNLL F1 de 0,644 en LitBank.
- Extraccion de relaciones a nivel de documento: F1 de 0,703 con entidades gold y 0,605 end-to-end en Re-DocRED.
- Clasificacion de relaciones zero-shot: macro F1 de 0,749 (m=5) en FewRel con 15 relaciones no vistas.
- NER zero-shot: span F1 medio de 0,452 en cuatro dominios de CrossNER.
- Clasificacion de actos de dialogo y analisis de sentimiento por frase.
- Extraccion de conocimiento guiada por esquema en inferencia: entidades de tipos definidos por el usuario y hechos para relaciones definidas por el usuario, con polaridad, modalidad, titular y tiempo.
- Tratamiento de hablantes como entidades en conversaciones (memoria de agente).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible como tal; el modelo es un encoder de extraccion, no un generador.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: salida en formato de grafo linguistico y de conocimiento, cuantizacion int8/fp16 para despliegue.

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa cada turno y extrae hechos con titular y tiempo ("I live in Berlin" produce (user, lives in, Berlin)), lo que permite mantener un grafo de memoria persistente por usuario sin fine-tuning y con contexto de hasta 512 palabras por ventana.
- Construccion de grafos de conocimiento: a partir de documentos en ingles, se define en inferencia el esquema de entidades y relaciones y el modelo devuelve entidades y hechos listos para cargar en una base de datos de grafos, con polaridad y modalidad para distinguir afirmaciones de negaciones.
- Analisis documental y busqueda semantica: el analisis linguistico completo (POS, dependencias, SRL, coreferencia) permite indexar documentos con estructura sintactica y semantica, mejorando el ranking y la extraccion de pasajes en motores de busqueda internos.
- Enriquecimiento de datos para pipelines de NLP: como preprocesador unico que sustituye a varios modelos especializados, reduce el numero de dependencias y el coste de orquestacion en pipelines de extraccion de informacion.
- Analisis de conversaciones de atencion al cliente: la clasificacion de actos de dialogo y el sentimiento por frase permiten segmentar y etiquetar conversaciones multi-turno, y la capa de hechos extrae compromisos y datos del cliente con su titular.
- Procesamiento de resenas y opiniones: el sentimiento por frase junto con la extraccion de entidades y relaciones permite asociar opiniones a productos o caracteristicas concretas en resenas en ingles.
- Extraccion zero-shot en dominios nuevos: con F1 de 0,749 en relaciones no vistas y 0,452 en NER zero-shot entre cuatro dominios, sirve para arrancar proyectos de extraccion sin datos etiquetados propios antes de invertir en anotacion.
- Despliegue en entornos con recursos limitados: al ser un encoder de 122M en ONNX int8/fp16, cabe en CPU y GPUs de consumo, lo que permite ejecutar el analisis en el borde o en servicios con presupuesto ajustado.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Part-of-speech tagging | UD English EWT (test) | UPOS accuracy | 0,975 |
| Dependency parsing | UD English EWT (test) | LAS | 0,919 |
| Named entity recognition | OntoNotes 5.0 (test) | span F1 | 0,835 |
| Semantic role labeling | PropBank EWT (test) | end-to-end argument F1 | 0,792 |
| Coreference resolution | LitBank (test) | CoNLL F1 | 0,644 |
| Document-level relation extraction | Re-DocRED (test) | F1 (gold entities) | 0,703 |
| Document-level relation extraction | Re-DocRED (test) | F1 (end to end) | 0,605 |
| Zero-shot relation classification | FewRel (15 unseen, train+validation) | macro F1, m=5 | 0,749 |
| Zero-shot named entity recognition | CrossNER (test) | span F1, media de 4 dominios | 0,452 |

Segun la model card, el modelo queda cerca de los profesores en etiquetado, parsing y roles semanticos, y en relaciones end-to-end (0,605 frente a 0,608 de kniv-v7-large-en, 1,8 veces mas grande), y es mas debil en NER, coreferencia y tipos de entidad.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo (122M de parametros); en fp16 el peso ronda los 0,25 GB y en int8 aproximadamente 0,12 GB, mas el overhead de runtime ONNX y los buffers de activacion para ventanas de 1.024 subwords.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias y quedan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en iGPU y CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo, variantes fp16 e int8); no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Relaciones end-to-end (Re-DocRED) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kniv-v7-medium-en (este) | 122M | 512 palabras / 1.024 subwords | 0,605 | Apache-2.0 | Hugging Face, ONNX fp16/int8 |
| kniv-v7-large-en | 221M | no disponible | no disponible (la model card lo cita como referencia de calidad) | Apache-2.0 | Hugging Face |
| kniv-v7-xlarge-d-en | 538M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| kniv-v7-xlarge-u-en | 485M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| kniv-v7-tiny-en | 55M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| kniv-v7-small-en | 76M | no disponible | no disponible | Apache-2.0 | Hugging Face |

La model card solo aporta el dato comparativo de relaciones end-to-end frente a kniv-v7-large-en (0,605 frente a 0,608). Para el resto de alternativas de la familia no se publican cifras comparativas en la informacion disponible. No se dispone de comparaciones con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el resto de idiomas queda fuera del alcance declarado.
- La model card reconoce que el modelo es mas debil que los profesores en NER, coreferencia y tipos de entidad (coreferencia CoNLL F1 de 0,644 y NER zero-shot de 0,452).
- Los resultados de benchmarks estan declarados por el autor y no verificados; deben tomarse como orientativos.
- La model card remite a GUIDE.md para los modos de fallo conocidos de la familia v7, que aplican tambien a este modelo; conviene revisarlo antes de produccion.
- Ventana limitada a 512 palabras por ventana (1.024 subwords): documentos largos requieren segmentacion y posiblemente fusion de resultados.
- Riesgo de alucinacion: al ser un encoder de extraccion no genera texto libre, pero puede producir entidades o hechos incorrectos en dominios alejados del entrenamiento, especialmente en modo zero-shot.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de licencia y atribucion.
- La version recomendada por el autor para maxima calidad a tamano moderado es kniv-v7-large-en; la v8 anade verificacion de hechos y hechos sin esquema, por lo que la v7.1 debe elegirse solo cuando prime la velocidad.
- No se documentan capacidades de tool calling ni de razonamiento multi-paso; no debe emplearse como sustituto de un modelo generativo para esas funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Version siguiente (v8): https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- kniv-v7-tiny-en: https://huggingface.co/dragonscale-ai/kniv-v7-tiny-en
- kniv-v7-small-en: https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- kniv-v7-large-en: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- kniv-v7-xlarge-d-en: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-d-en
- kniv-v7-xlarge-u-en: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-u-en
- Guia de modos de fallo (GUIDE.md): referenciada en la model card como GUIDE.md dentro del repositorio del modelo
- Organizacion del autor: https://huggingface.co/dragonscale-ai
