# MaestroTOB/Cydonia-24B-v4.3-GGUF

## Resumen

Cydonia 24B v4.3 es un ajuste fino (fine-tune) del modelo Mistral-Small-3.2-24B-Instruct-2506 de Mistral AI, desarrollado por el creador independiente conocido como Drummer (publicado en Hugging Face bajo la cuenta MaestroTOB para esta cuantizacion GGUF). El modelo esta orientado de forma explicita a la creatividad, la escritura literaria y el roleplay, en contraposicion a los modelos fundacionales alineados para seguridad y cumplimiento corporativo. El autor declara que su prioridad no es la inteligencia bruta ni la correccion factual, sino la calidad de la prosa, el dinamismo narrativo y una menor tendencia al rechazo de peticiones.

Arquitectura transformer densa (no MoE) con 23.572.403.200 parametros totales, heredada integramente del modelo base de Mistral. El contexto nativo corresponde al del modelo base Mistral Small 3.2, que emplea el tokenizador Tekken v7 (vocabulario de aproximadamente 131.000 tokens). Esta publicacion concreta es una cuantizacion en formato GGUF, con un tamano de repositorio de 95,9 GB, lo que sugiere la presencia de multiples niveles de cuantizacion (desde alta precision hasta versiones mas comprimidas).

La relevancia de esta ficha radica en que documenta un caso tipico de la comunidad de fine-tuning creativo: un modelo derivado de un base potente y reciente, sin model card tecnica detallada, sin licencia declarada en el repositorio y sin benchmarks publicados. Resulta util para desarrolladores que evaluan modelos para generacion creativa, narrativa interactiva o experimentacion con roleplay, pero requiere cautela por la ausencia de garantias formales de licencia y de datos de rendimiento medibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Small-3.2-24B-Instruct-2506) |
| Parametros totales | 23.572.403.200 (23,57 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Mistral Small 3.2) |
| Tipos de cuantizacion | GGUF (multiples niveles; el tamano del repo de 95,9 GB sugiere varias variantes, niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tokenizador | Mistral Tekken v7 (segun model card) |
| Modelo base | mistralai/Mistral-Small-3.2-24B-Instruct-2506 |
| Tamano del repositorio | 95,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Mistral Small 3.2 de 24B parametros, un transformer denso con atencion por ventanas deslizantes y mecanismos estandar de Mistral, sobre el que se ha aplicado un ajuste fino supervisado por parte del autor. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor describe el objetivo del ajuste como la mejora de cualidades creativas (escritura, dinamismo, imaginacion) y la reduccion de la alineacion corporativa (actitud, moralidad, formateo), lo que implica un entrenamiento orientado a estilo y libertad expresiva mas que a correccion o seguridad.

Como innovacion destacable, la model card menciona que el modelo soporta etiquetas think (etiquetas de razonamiento) y que tambien funciona sin ellas, lo que permite alternar entre un modo de razonamiento explicito y una generacion directa. No se documentan innovaciones arquitectonicas propias; todas las capacidades estructurales provienen del modelo base. El tokenizador Tekken v7 del base influye en la eficiencia de codificacion, especialmente en codigo y en idiomas distintos del ingles.

## Capacidades

- Generacion de texto creativo y narrativo: prosa literaria, relatos, dialogos y descripciones, con enfasis declarado en calidad de escritura.
- Roleplay conversacional multi-turno: la model card reporta buena memoria de contexto, respuestas de longitud adecuada y coherencia entre turnos.
- Iniciativa narrativa: el modelo introduce elementos no mencionados explicitamente en el prompt pero relevantes para la historia, segun la model card.
- Razonamiento explicito opcional mediante etiquetas think; tambien operable sin modo de razonamiento.
- Conversacion general (tag conversational en Hugging Face).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en infraestructura de inferencia compatible.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Escritura creativa asistida: el modelo esta ajustado especificamente para producir prosa literaria con estilo dinamico, por lo que encaja en herramientas de generacion de relatos, novelas por capitulos y borradores narrativos donde la calidad estilistica prima sobre la factualidad.
- Roleplay y narrativa interactiva: su memoria de contexto y su tendencia a la iniciativa narrativa lo hacen adecuado para juegos de rol por texto, simulaciones de personajes y plataformas de ficcion interactiva con tarjetas de personaje.
- Generacion de dialogos para guiones y videojuegos: puede producir dialogos con voz diferenciada por personaje, util en preproduccion de guiones o en prototipado de arboles de dialogo.
- Prototipado de asistentes conversacionales sin filtros corporativos: para entornos internos de experimentacion donde se requiera explorar respuestas menos restrictivas, siempre con supervision humana y revision de contenido.
- Generacion de contenido de entretenimiento: ficcion corta, fan fiction, campañas de rol de mesa y material narrativo para comunidades, aprovechando su creatividad y su menor rigidez de formato.
- Investigacion sobre alineacion y fine-tuning: sirve como caso de estudio de un ajuste fino que prioriza creatividad sobre seguridad, util para comparar comportamientos de rechazo, tono y formato frente al modelo base.
- Despliegue local en formato GGUF: al estar cuantizado en GGUF, puede ejecutarse en estaciones de trabajo con GPU de consumo mediante llama.cpp u Ollama para experimentacion offline sin dependencia de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23,57 mil millones de parametros, una cuantizacion Q4_K_M requiere aproximadamente 14-16 GB de VRAM; Q5_K_M en torno a 17-19 GB; Q8_0 alrededor de 25-27 GB; FP16 completa en torno a 47-48 GB.
- GPU recomendadas: para cuantizaciones altas, A100 40/80 GB, H100 o L40S; para cuantizaciones Q4/Q5, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 16 GB o mas en cuantizaciones Q4; en GPUs de 12 GB solo con cuantizaciones muy agresivas (Q3 o inferiores) y posible degradacion de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con infraestructura de endpoints de Hugging Face. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que para esos motores habria que usar los pesos originales del modelo base ajustado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cydonia 24B v4.3 (este modelo) | 23,57 B | no disponible | Creativo / roleplay | no disponible | GGUF en Hugging Face |
| Mistral-Small-3.2-24B-Instruct-2506 (base) | 24 B | no disponible en esta ficha | Instruccion general alineada | Licencia Mistral (no verificada aqui) | Pesos originales en Hugging Face |
| Fine-tunes creativos de Mistral Small 24B de la comunidad | ~24 B | segun base | Creativo / roleplay | variable | GGUF y safetensors en Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible porque no se han publicado benchmarks de este ajuste. Frente al modelo base, la diferencia principal es el enfoque: el base prioriza instruccion general y alineacion, mientras que Cydonia prioriza estilo creativo y menor rechazo. Frente a otros fine-tunes creativos del mismo tamano, la distincion depende de la calidad subjetiva de la prosa, que la model card describe pero no cuantifica.

## Limitaciones y advertencias

- Ausencia de licencia declarada en el repositorio: no se puede confirmar si el uso comercial esta permitido; habria que verificar la licencia del modelo base Mistral y contactar con el autor antes de usarlo en produccion.
- Riesgo de alucinacion elevado en usos factuales: el autor declara explicitamente que la correccion y la resolucion de problemas no son prioridad, por lo que no es adecuado para tareas que requieran precision verificable.
- Menor alineacion y posible contenido sensible: el ajuste busca reducir los rechazos y la positividad forzada, lo que puede producir respuestas no aptas para entornos corporativos o para audiencias sin supervision.
- Sesgos desconocidos: no se documenta la composicion del dataset de ajuste ni los sesgos resultantes.
- Idiomas soportados no documentados: el comportamiento multilingue depende del modelo base y no esta verificado para este ajuste.
- Longitud de contexto no confirmada en esta ficha: aunque el base soporta ventanas amplias, no se especifica en la informacion proporcionada el contexto efectivo tras el ajuste.
- Sin benchmarks: no hay evidencia cuantitativa de rendimiento frente al base ni frente a alternativas.
- Repositorio con cero descargas y cero likes en el momento de la consulta: senal de que el modelo no ha sido validado por la comunidad en esta publicacion concreta.
- El tag base_model apunta a Mistral-Small-3.2-24B-Instruct-2506, pero la cuenta del autor en Hugging Face es MaestroTOB mientras que la model card atribuye el trabajo a Drummer (TheDrummer); conviene verificar la cadena de custodia del modelo antes de confiar en el.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/MaestroTOB/Cydonia-24B-v4.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Perfil del autor segun la model card: https://huggingface.co/TheDrummer
- Discord del autor (BeaverAI): https://discord.gg/BeaverAI
- Enlaces del autor: https://linktr.ee/thelocaldrummer
- Patreon del autor: https://www.patreon.com/TheDrummer
