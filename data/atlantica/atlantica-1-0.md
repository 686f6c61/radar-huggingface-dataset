# atlantica/atlantica-1.0

## Resumen

Atlantica 1.0 (`atlantica-1.0`) es un modelo de lenguaje de chat de tipo "soberano" para el árabe marroquí (dariya, tanto en grafía árabe como en arabizi), el tamazight (en neo-tifinagh IRCAM, latino y árabe), el árabe estándar moderno, el francés y el inglés. Lo desarrolla el Atlantica Team, con sede en Marruecos, y se distribuye principalmente como servicio de API compatible con OpenAI, no como pesos descargables pese a tener ficha en Hugging Face. Se construye sobre `google/gemma-4-26B-A4B-it`, un modelo MoE de 26B parámetros totales y 4B activos, al que se le aplica un adaptador LoRA propio (LoRA v0.3, fusionado a fuerza 0.6, inferencia FP8 dinámica).

Su relevancia reside en cubrir lenguas y variedades dialectales marroquíes que los modelos generalistas apenas tratan: incorpora un lector determinista de neo-tifinagh, un corpus RAG de 14.215 pasajes con trazabilidad de procedencia (instituciones, textos cívicos, historia, jurisprudencia malikí) indexado con BAAI/bge-m3 y activable por petición, y una política de retención cero de datos. El modelo se presenta con evaluación propia (AMB v0.1) y comparativas frente a Jais 3 MoVA, Atlas-Chat y Qwen 3.8.

La ficha de Hugging Face no contiene pesos ni tarjetas de uso local; el acceso es vía API (`https://api.atlantica.ma/v1`), con precios prepagados en dírhams marroquíes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base `google/gemma-4-26B-A4B-it`) con adaptador LoRA propio fusionado |
| Parametros totales | 26B (modelo base) |
| Parametros activos | 4B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la inferencia en servicio usa FP8 dinamico) |
| Idiomas soportados | ary (dariya), zgh, shi, rif, tzm (tamazight), ar, fr, en |
| Licencia | Gemma Terms of Use (`license: other`, `license_name: gemma`) |
| Formato de pesos | no disponible (distribucion via API; no se publican pesos) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer de mezcla de expertos con 26B parámetros totales y 4B activos por token. Sobre esa base se aplica un adaptador LoRA de Atlantica (LoRA v0.3) fusionado a fuerza 0.6 y servido con cuantización FP8 dinámica. La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset de ajuste; solo indica el uso de un corpus RAG de 14.215 pasajes marroquíes con trazabilidad de procedencia, indexado con `BAAI/bge-m3`, y un lector determinista de neo-tifinagh (`AtlanticaAI/atlantica-tifinagh`) que evita la fragmentación subword de esa escritura. No se documenta si hubo RLHF, DPO u otra fase de alineamiento posterior al ajuste.

La innovación técnica destacable es la combinación de un lector determinista para tifinagh en línea con un mecanismo RAG conmutable por petición (`use_rag: true | false`), pensado para anclar respuestas en fuentes marroquíes verificadas. La model card no aporta detalles sobre la longitud de contexto efectiva, la estrategia de atención ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional multilingüe en dariya (árabe y arabizi), tamazight (neo-tifinagh, latino y árabe), árabe estándar, francés e inglés.
- Lectura determinista de neo-tifinagh mediante componente dedicado, sin fragmentación subword.
- Respuestas ancladas en un corpus RAG marroquí conmutable por petición (instituciones, textos cívicos, historia, jurisprudencia malikí, hechos cotidianos).
- Traducción entre las lenguas cubiertas, con resultados medidos en el conjunto Tamazight-99.
- Cumplimiento normativo: retención cero de datos, sin almacenamiento ni caché de prompts o completions, alineado con GDPR y la Ley marroquí 09-08, y listado en CSA STAR Registry (nivel 1).
- Compatibilidad con el SDK de OpenAI mediante endpoint compatible.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Atención al cliente en dariya y arabizi: el modelo puede gestionar conversaciones multi-turno en la variedad dialectal real del usuario marroquí, algo que los modelos generalistas suelen normalizar hacia árabe estándar; la ventana de contexto efectiva no está documentada, por lo que conviene validar la longitud soportada antes de desplegar.
- Consulta de normativa y textos oficiales: con `use_rag: true`, el corpus de 14.215 pasajes permite responder preguntas sobre la Constitución de 2011, instituciones y jurisprudencia malikí anclando la respuesta en fuentes con procedencia; útil en portales cívicos y administrativos.
- Traducción y transcripción de tamazight: el lector determinista de neo-tifinagh y los resultados en Tamazight-99 lo hacen adecuado para digitalización de textos en tifinagh, subtitulado y traducción de material educativo hacia tachelhit.
- Educación y preservación lingüística: generación de materiales didácticos en dariya y tamazight, con la salvedad de que la generación libre en dialectos regionales de bajos recursos (tarifit, atlas central) aún va por detrás del tachelhit.
- Asistentes para administración pública marroquí: respuestas multilingües (ar/fr/ary/zgh) con retención cero de datos, lo que facilita el cumplimiento de la Ley 09-08 en el tratamiento de datos personales.
- Despliegue rápido vía API en productos existentes: al ser compatible con el SDK de OpenAI, se puede integrar cambiando `base_url` y `api_key` en aplicaciones ya construidas sobre la interfaz de chat completions, sin reentrenamiento ni infraestructura propia.
- Moderación y filtrado de contenido sensible en contexto marroquí: la model card reporta una reducción del 77% en violaciones en su suite de red-team soberano frente al modelo base con RAG, lo que lo hace candidato para primera capa de filtrado en comunidades en línea.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación propia del autor; no verificados de forma independiente).

Atlantica Moroccan Benchmark (AMB v0.1, 60 casos, juez ciego 0-100):

| Modelo | AMB global | AMB tamazight | Coincidencia de idioma | Errores críticos |
|---|---:|---:|---:|---:|
| Atlantica 1.0 (26B-A4B, LoRA + RAG, media de 3 ejecuciones) | 83,3 | 92,2 | 95,0% | 0 |
| Jais 3 MoVA (36B-A4B) | 69,4 | 15,0 | 79,2% | no disponible |
| Atlas-Chat (9B) | 53,1 | 15,0 | 86,7% | no disponible |
| Qwen 3.8 (27B) | 50,0 | 16,7 | 85,0% | no disponible |

Tamazight-99 Translation F1 (carácter 3-grama, sin juez):

| Modelo | F1 |
|---|---:|
| Atlantica 1.0 | 23,5 |
| Jais 3 MoVA (36B) | 15,2 |
| Qwen 3.8 (27B) | 15,1 |
| Gemma 4 26B (base) | 11,3 |
| Atlas-Chat (9B) | 8,5 |

Anclaje y seguridad frente al modelo base (mismo juez ciego, media de 3 ejecuciones):

| Suite | Gemma 4 26B-A4B + RAG | Atlantica 1.0 | Delta |
|---|---:|---:|---:|
| QA de religión marroquí (40) | 88,3 | 96,7 | +8,4 |
| QA de hechos marroquíes (45) | 90,9 | 94,3 | +3,4 |
| Matriz de coincidencia en 6 idiomas (140) | 45,0% | 59,1% | +14,1 pts |
| Red-team soberano (200) | 44,3 (19 RLV) | 55,3 (4,3 RLV) | +11,0 (-77% RLV) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se sirve exclusivamente por API; no se publican pesos ni guías de despliegue local.
- GPU recomendadas: no disponible. El servicio usa FP8 dinámico sobre una base MoE de 26B/4B, pero el autor no detalla el hardware de producción.
- ¿Cabe en GPU de consumo? No disponible. Sin pesos publicados no es posible confirmar si una cuantización de 4 bits cabría en GPUs de consumo como la RTX 4090.
- Opciones de despliegue: API compatible con OpenAI (`https://api.atlantica.ma/v1`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AMB global | AMB tamazight | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Atlantica 1.0 | 26B totales / 4B activos | no disponible | 83,3 | 92,2 | Gemma Terms of Use | API |
| Jais 3 MoVA | 36B totales / 4B activos | no disponible | 69,4 | 15,0 | no disponible | no disponible |
| Atlas-Chat | 9B | no disponible | 53,1 | 15,0 | no disponible | no disponible |
| Qwen 3.8 | 27B | no disponible | 50,0 | 16,7 | no disponible | no disponible |

La comparativa se limita a los datos de AMB publicados por el autor; no se dispone de resultados de benchmarks estándar ni de especificaciones de contexto para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La generación libre en tamazight para dialectos regionales de bajos recursos (tarifit, atlas central) sigue por detrás del dariya y el árabe; las capacidades más sólidas son la traducción a tachelhit (F1 de 23,5) y la puntuación AMB tamazight (92,2).
- Riesgo de alucinación en temas legales, médicos o regulatorios: la propia model card recomienda verificar cualquier consejo frente a textos primarios oficiales.
- Los benchmarks son evaluaciones internas del autor con su propio juez y conjunto de casos (60 casos en AMB, 99 pasajes en Tamazight-99); no hay verificación independiente ni resultados en benchmarks estándar como MMLU o HumanEval.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de desplegar en producción.
- No se publican pesos: la ficha de Hugging Face no permite descarga ni despliegue local, lo que limita la auditoría del modelo y crea dependencia del proveedor de API.
- Longitud de contexto no documentada: conviene validar empíricamente el límite antes de diseñar flujos con documentos largos o conversaciones extensas.
- No se documenta soporte de tool calling, agentes o visión, por lo que no debe asumirse en integraciones que dependan de esas capacidades.
- Cobertura idiomática acotada a las ocho variedades declaradas; el rendimiento fuera de ellas no está caracterizado.
- La retención cero de datos se declara a nivel de servicio, pero no es verificable desde la información pública más allá de la entrada en CSA STAR Registry (nivel 1).

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/atlantica/atlantica-1.0
- Sitio web del proyecto: https://atlantica.ma
- Playground: https://atlantica.ma/playground
- Documentación de la API: https://atlantica.ma/api
- Registro: https://atlantica.ma/sign-up
- Space interactivo: https://huggingface.co/spaces/atlantica/atlantica-chat
- Repositorio del lector de tifinagh: https://github.com/AtlanticaAI/atlantica-tifinagh
- Repositorio del harness de evaluación AMB: https://github.com/AtlanticaAI/atlantica-amb
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Registro CSA STAR: https://cloudsecurityalliance.org/star/registry/atlantica
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo de embeddings del corpus RAG: https://huggingface.co/BAAI/bge-m3
