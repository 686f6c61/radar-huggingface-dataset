# dragonscale-ai/kniv-v7-ultrabert-380m-en

## Resumen

kniv-v7-ultrabert-380m-en (identificador interno kniv-v7-xlarge-u-en) es un encoder transformer multi-tarea en inglés desarrollado por Dragonscale (dragonscale-ai) que combina un analisis linguistico completo con extraccion de conocimiento contra un esquema definido en tiempo de inferencia. Se construye sobre dmis-lab/UltraBERT-380M y suma 485M de parametros, ofreciendo una capa linguistica (POS, morfologia, lemas, entidades, arboles de dependencias, roles semanticos, acto de dialogo, sentimiento y correferencia) y una capa de conocimiento (entidades de tipos arbitrarios y hechos para relaciones arbitrarias, con polaridad, modalidad, portador y tiempo).

El modelo resuelve el problema de la extraccion de informacion estructurada sin fine-tuning: el usuario define en inferencia los tipos de entidad y las relaciones que le interesan, y el modelo devuelve hechos normalizados. Esto lo hace util para memoria de agentes conversacionales, grafos de conocimiento y analitica documental, donde cada interlocutor se modela como entidad (por ejemplo, "I live in Berlin" produce el hecho (user, lives in, Berlin)).

Es relevante ahora porque los sistemas de agentes necesitan memoria estructurada y verificable, y este modelo la ofrece con una ventana de 1.024 subwords (hasta 512 palabras) y cuantizaciones fp16 e int8 en formato ONNX. Es el modelo "teacher" de la familia kniv v7 junto a kniv-v7-xlarge-d-en, y el autor recomienda esta variante cuando priman el rendimiento zero-shot y la extraccion de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (base UltraBERT-380M) |
| Parametros totales | 485M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 palabras por ventana (1.024 subwords) |
| Tipos de cuantizacion | fp16, int8 (pesos ONNX cuantizados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos), tokenizer y paquete Python kniv_v7 incluidos en el repo |

## Arquitectura y entrenamiento

Se trata de un encoder transformer multi-tarea construido sobre UltraBERT-380M de dmis-lab, con 485M de parametros y una ventana de entrada de hasta 512 palabras (1.024 subwords). El modelo combina varias cabezas de token-classification y text-classification que resuelven en una sola pasada tareas de analisis linguistico (POS, morfologia, lemas, NER, parsing de dependencias, etiquetado de roles semanticos, acto de dialogo y sentimiento por oracion, correferencia) y de extraccion de conocimiento (entidades y relaciones definidas en inferencia, con polaridad, modalidad, portador y tiempo asociados a cada hecho).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO; esa informacion no esta disponible. La innovacion principal es la extraccion guiada por esquema en tiempo de inferencia (zero-shot para tipos de entidad y relacion nuevos) y la integracion de una capa de memoria conversacional donde los hablantes se modelan como entidades. El autor publica la version v7.1.2 (ultrabert-380m-v7b8ev, 2026-11-13) y recomienda consultar GUIDE.md para conocer y mitigar los modos de fallo conocidos. El repositorio incluye los grafos ONNX, el tokenizer, la configuracion y el paquete Python kniv_v7, de modo que no requiere dependencias externas adicionales.

## Capacidades

- Analisis linguistico completo: part-of-speech, morfologia, lematizacion, entidades nombradas, arboles de dependencias, roles semanticos, correferencia.
- Clasificacion por oracion: acto de dialogo y analisis de sentimiento.
- Extraccion de entidades de tipos definidos por el usuario en inferencia (zero-shot NER).
- Extraccion de hechos para relaciones definidas por el usuario, con polaridad, modalidad, portador y tiempo.
- Extraccion de relaciones a nivel de documento y clasificacion de relaciones zero-shot.
- Memoria conversacional y de agentes: cada hablante se trata como entidad, permitiendo hechos del tipo (user, lives in, Berlin).
- Construccion de grafos de conocimiento a partir de texto y conversaciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad generativa; el modelo es encoder de extraccion, no genera texto.
- Capacidades multilingues: solo ingles.
- Capacidad especial: disenado para ejecutarse en ONNX con cuantizacion fp16 e int8.

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa cada turno y extrae hechos estructurados con portador y tiempo ("I live in Berlin" produce (user, lives in, Berlin)), lo que permite persistir y recuperar el estado del usuario entre sesiones sin fine-tuning.
- Construccion de grafos de conocimiento: a partir de documentos en ingles, se definen en inferencia los tipos de entidad y relacion y el modelo devuelve tripletas con polaridad y modalidad, adecuadas para alimentar una base de datos de grafo.
- Busqueda semantica y enriquecimiento documental: la capa linguistica (lemas, POS, dependencias, correferencia) permite indexar documentos con estructura sintactica y resolver menciones antes de la busqueda.
- Analitica de conversaciones de soporte: la clasificacion de acto de dialogo y sentimiento por oracion permite medir la evolucion de una conversacion multi-turno y detectar turnos problematicos.
- Extraccion de informacion en pipelines de compliance: la deteccion de polaridad y modalidad (negacion, hedging) ayuda a distinguir afirmaciones de hipotesis en contratos o informes, aunque el autor advierte que no debe usarse sin revision en decisiones medicas, legales, financieras o de empleo.
- Procesamiento por lotes de bajo coste en CPU: al distribuirse como grafos ONNX con cuantizacion int8, puede desplegarse en servidores sin GPU para analisis linguistico masivo de texto en ingles.
- Resolucion de correferencia previa a resumen o traduccion: la capa de coreferencia (CoNLL F1 0.709 en LitBank) permite sustituir pronombres por sus antecedentes antes de pasos posteriores del pipeline.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente).

| Tarea | Dataset (split test) | Metrica | Valor |
|---|---|---|---|
| Part-of-speech tagging | UD English EWT | UPOS accuracy | 0,978 |
| Dependency parsing | UD English EWT | LAS | 0,927 |
| Named entity recognition | OntoNotes 5.0 | span F1 | 0,860 |
| Semantic role labeling | PropBank EWT | end-to-end argument F1 | 0,797 |
| Coreference resolution | LitBank | CoNLL F1 | 0,709 |
| Document-level relation extraction | Re-DocRED | F1 (gold entities) | 0,728 |
| Document-level relation extraction | Re-DocRED | F1 (end to end) | 0,616 |
| Zero-shot relation classification | FewRel (15 unseen) | macro F1, m=5 | 0,729 |
| Zero-shot named entity recognition | CrossNER | span F1, media de 4 dominios | 0,580 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 485M de parametros, en fp16 requiere aproximadamente 1 GB de pesos; en int8, alrededor de 0,5 GB. El consumo real depende de los grafos ONNX cargados y del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100 y RTX 4090 ofrecen margen amplio para lotes grandes y multiples cabezas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU gracias a la cuantizacion int8.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); el paquete kniv_v7 incluido gestiona el pipeline de texto a resultados. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no estan disponibles para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| kniv-v7-ultrabert-380m-en | 485M | 512 palabras (1.024 subwords) | Encoder multi-tarea con extraccion guiada por esquema | Apache-2.0 |
| kniv-v7-xlarge-d-en | 538M | no disponible | Encoder multi-tarea (teacher alternativo, base deberta-v3-large) | Apache-2.0 |
| kniv-v7-large-en | 221M | no disponible | Estudiante destilado (base ModernBERT-base) | Apache-2.0 |
| dmis-lab/UltraBERT-380M | 380M (base) | no disponible | Encoder base sin cabezas de extraccion | no disponible |

El autor indica que kniv-v7-ultrabert-380m-en ofrece mejor rendimiento zero-shot para tipos nuevos de entidad y relacion, mejor extractor de memoria y ventanas mas largas (1.024 subwords) con unos 50M de parametros menos que kniv-v7-xlarge-d-en. No se dispone de comparativas con encoders de extraccion de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa ingles; cualquier otro idioma queda fuera del alcance declarado.
- No debe usarse para actuar sobre hechos extraidos sin revision en decisiones medicas, legales, financieras o de empleo sobre personas.
- Prohibido el perfilado de individuos sin su consentimiento.
- Riesgo de alucinacion y de extraccion incorrecta: el autor remite a GUIDE.md para conocer los modos de fallo conocidos y mitigarlos en codigo propio.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Ventana limitada a 512 palabras por ventana; documentos mas largos requieren segmentacion y posible perdida de contexto entre ventanas.
- No es un modelo generativo: no soporta tool calling ni razonamiento multi-paso por si mismo.
- El repositorio ocupa 13,4 GB, lo que implica una descarga considerable aunque los pesos efectivos sean mucho menores.
- Existe una version posterior (kniv-v8-xlarge-u-en) que anade verificador de hechos, veredictos de negacion y hedging y hechos sin esquema; el autor sugiere v7.1 cuando prima la velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v7-ultrabert-380m-en
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Version posterior recomendada: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Modelo hermano (teacher alternativo): https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-d-en
- Modelo destilado grande: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- Modelo destilado medio: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- Modelo destilado pequeno: https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- Modelo destilado tiny: https://huggingface.co/dragonscale-ai/kniv-v7-tiny-en
- Guia de la familia (GUIDE.md): https://huggingface.co/dragonscale-ai/kniv-v7-ultrabert-380m-en/blob/main/GUIDE.md
