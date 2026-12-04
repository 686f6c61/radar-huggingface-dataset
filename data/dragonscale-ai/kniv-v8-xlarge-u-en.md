# dragonscale-ai/kniv-v8-xlarge-u-en

## Resumen

kniv-v8-xlarge-u-en es un codificador transformer multi-tarea desarrollado por Dragonscale (dragonscale-ai) que combina un analisis linguistico completo del ingles con una capa de extraccion de conocimiento. Se construye sobre el modelo base dmis-lab/UltraBERT-380M y se distribuye en formato ONNX con cuantizaciones fp16 e int8. Su proposito es convertir texto en ingles (prosa y conversaciones) en entidades, hechos y estructura linguistica sin necesidad de fine-tuning, aceptando tipos de entidad y relaciones definidos por el usuario en tiempo de inferencia.

La version v8 incorpora dos novedades tecnicas: un verificador de hechos que relee cada candidato en su contexto para decidir si el texto lo afirma y fijar su polaridad y modalidad, y la extraccion de hechos sin esquema (sujeto, predicado, objeto) decodificada directamente de la capa linguistica. El modelo es uno de los dos docentes (teachers) de la familia v8 y lee ventanas de hasta 1.024 subtokens.

Es relevante para desarrolladores que construyen memorias de agentes, grafos de conocimiento, motores de busqueda o pipelines de analisis documental, porque unifica en un solo encoder tareas que normalmente requieren varios modelos especializados (POS, morfologia, lematizacion, NER, dependencias, roles semanticos, correferencia, actos de dialogo, sentimiento y extraccion de relaciones). Su licencia Apache-2.0 y su empaquetado autocontenido facilitan el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea con verificador de hechos |
| Parametros totales | no disponible (modelo base UltraBERT-380M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 1.024 subtokens por ventana |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con tokenizer, settings y paquete Python kniv_v8 incluidos) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multi-tarea construido sobre UltraBERT-380M. Su salida se organiza en dos capas: una capa linguistica que produce etiquetado gramatical (part of speech), morfologia, lemas, entidades nombradas, arboles de dependencia, roles semanticos, acto de dialogo y sentimiento por frase, y correferencia; y una capa de conocimiento que extrae entidades de los tipos indicados por el usuario, hechos para las relaciones indicadas (nombre mas descripcion opcional) y, para cada hecho, su polaridad, modalidad, titular y tiempo. En conversaciones, cada hablante se trata como una entidad, de modo que "I live in Berlin" genera el hecho (user, lives in, Berlin).

La version v8 conserva el encoder y la capa linguistica de v7.1 y reentrena la capa de conocimiento. Incorpora un verificador de hechos (identificador `ultrabert-380m-v8p3-d123-ver3g`) que relee cada candidato en su contexto y decide si el texto lo afirma, y anade hechos sin esquema decodificados de la capa linguistica, que el verificador filtra y mapea a la relacion conocida mas cercana. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Analisis linguistico completo: part of speech, morfologia, lematizacion, entidades nombradas, dependencias sintacticas, roles semanticos, correferencia, acto de dialogo y sentimiento por frase.
- Extraccion de entidades de tipos definidos por el usuario en tiempo de inferencia, sin fine-tuning.
- Extraccion de hechos para relaciones definidas por el usuario (nombre mas descripcion opcional).
- Extraccion de hechos sin esquema (sujeto, predicado, objeto) sin necesidad de definir relaciones.
- Verificacion de hechos: decide si el texto afirma un candidato y fija polaridad, modalidad, titular y tiempo.
- Modelado de hablantes como entidades en conversaciones, util para memoria de agentes.
- Soporte de zero-shot en relaciones y tipado de entidades.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Memoria de agentes conversacionales: el modelo convierte cada turno en hechos verificados con hablante, polaridad y tiempo, de modo que un agente puede almacenar y recuperar "el usuario vive en Berlin" sin esquema predefinido y con ventanas de 1.024 subtokens para turnos largos.
- Construccion de grafos de conocimiento: a partir de documentos en ingles, extrae entidades y relaciones definidas por el usuario y produce tripletas verificadas listas para cargar en una base de datos de grafo, con la ventaja de que el verificador reduce hechos falsos.
- Analisis documental y busqueda empresarial: indexa contratos, informes o correos extrayendo entidades (organizacion, ubicacion, persona) y hechos con polaridad y modalidad, lo que permite consultas estructuradas sobre texto no estructurado.
- Enriquecimiento de pipelines de NLP: sustituye varios modelos especializados (POS, NER, dependencias, roles semanticos) por un unico encoder ONNX, simplificando el despliegue y reduciendo el coste de mantenimiento.
- Analisis de conversaciones de atencion al cliente: clasifica actos de dialogo y sentimiento por frase y extrae hechos sobre el cliente y la empresa, util para resumenes y deteccion de incidencias.
- Verificacion de afirmaciones (fact checking): el verificador integrado evalua si un texto afirma un hecho candidato y su polaridad, lo que sirve como componente en pipelines de validacion de contenido.
- Extraccion de informacion sin esquema en dominios nuevos: cuando no se conocen las relaciones de antemano, el modelo produce tripletas libres que el verificador filtra y mapea a relaciones conocidas, acelerando la exploracion de corpus.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan v8 con v7.1.2 (mismo tamano). No se ofrecen resultados frente a modelos de terceros.

| Benchmark | v7.1.2 | v8 |
|---|---|---|
| CoNLL04 (con entidades gold) | 0.456 | 0.519 |
| FewRel zero-shot 5-way | 0.729 | 0.747 |
| FewRel zero-shot 10-way | 0.675 | 0.772 |
| FewRel zero-shot 15-way | 0.550 | 0.645 |
| CrossNER (tipado de entidades) | 0.574 | 0.593 |
| Conversaciones plantilla exactas (de 400) | 121 | 317 |
| Conversaciones de negocio naturales exactas (de 212) | 19 | 45 |

Ademas, la model card indica 17 puntos mas de precision en textos cortos held-out con el recall de v7.1 xlarge-u, con 89 hechos falsos menos por cada 100 textos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 12,1 GB e incluye las variantes fp16 e int8 junto con el tokenizer y el paquete Python; la VRAM en ejecucion depende de la variante cargada y del tamano de lote, dato no disponible de forma explicita.
- GPU recomendadas: no disponible de forma explicita; al tratarse de un encoder de 380M de parametros base en ONNX, es apto para GPU de consumo y de datacenter.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base, aunque no se publica una cifra concreta de VRAM.
- Opciones de despliegue: ONNX Runtime (dependencia declarada en la model card), con el paquete `kniv_v8` incluido en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kniv-v8-xlarge-u-en | no disponible (base UltraBERT-380M) | 1.024 subtokens | Multi-tarea linguistico + extraccion de conocimiento | Apache-2.0 | Hugging Face (ONNX) |
| kniv-v8-xlarge-d-en | no disponible (base deberta-v3-large) | no disponible | Docente de la familia v8 | Apache-2.0 | Hugging Face |
| kniv-v7-xlarge-u-en | no disponible (base UltraBERT-380M) | no disponible | Version anterior (v7.1.2) | Apache-2.0 | Hugging Face |

No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa ingles; el resto de idiomas queda fuera de alcance.
- No debe usarse para actuar sobre hechos extraidos sin revision en dominios donde los errores importan (decisiones medicas, legales, financieras o de empleo sobre personas).
- No debe emplearse para perfilar individuos sin su consentimiento.
- Riesgo de alucinacion y de hechos falsos, mitigado pero no eliminado por el verificador; la model card reporta 89 hechos falsos menos por cada 100 textos respecto a v7.1, lo que implica que aun se producen errores.
- Ventana limitada a 1.024 subtokens por ventana, lo que exige trocear documentos largos.
- El paquete `kniv_v7` no ejecuta modelos v8 (se saltaria el verificador); es necesario usar `kniv_v8`.
- No se publican datos sobre sesgos, composicion del dataset de entrenamiento ni proceso de alineacion.
- El repositorio es grande (12,1 GB) por incluir varias cuantizaciones y el paquete Python, lo que afecta al tiempo de descarga y al almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Version anterior: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-u-en
- Docente alternativo de la familia v8: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Estudiante destilado large: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- Estudiante destilado medium: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- Estudiante destilado small: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Estudiante destilado tiny: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
