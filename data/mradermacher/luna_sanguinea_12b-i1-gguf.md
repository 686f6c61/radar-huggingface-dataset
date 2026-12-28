# mradermacher/Luna_Sanguinea_12B-i1-GGUF

## Resumen

Luna_Sanguinea_12B-i1-GGUF es una cuantización en formato GGUF del modelo Luna_Sanguinea_12B, un ajuste fino (fine-tune) de 12,25 mil millones de parámetros orientado a escritura creativa, ficción, roleplay y conversación con personajes. El modelo original lo desarrolla SicariusSicariiStuff y las cuantizaciones las produce mradermacher, un autor habitual en el ecosistema de cuantizaciones GGUF para llama.cpp.

El modelo está pensado para generación de texto narrativo sin censura, con énfasis en personas (persona), roleplay y escritura de ficción, según las etiquetas de la model card. Se distribuye como pesos GGUF cuantizados con imatrix (método i1), lo que permite ejecutarlo en hardware de consumo con requisitos de VRAM que van desde unos 3 GB (IQ1_S) hasta unos 10 GB (Q6_K), a costa de pérdida variable de calidad en los niveles más agresivos.

La relevancia de esta ficha radica en que ofrece un punto de entrada práctico para ejecutar un modelo de 12B especializado en escritura creativa en local, con licencia Apache 2.0 y disponibilidad inmediata en Hugging Face. No obstante, la información pública disponible es escasa: no se documentan benchmarks, arquitectura detallada ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo transformer de 12B; la model card no detalla la arquitectura) |
| Parametros totales | 12.247.802.880 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; además imatrix e i1-IQ3_XXS |
| Idiomas soportados | Inglés (en); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el base model también en bfloat16 safetensors según etiquetas Hub |

## Arquitectura y entrenamiento

La información disponible indica que Luna_Sanguinea_12B es un modelo de 12,25 mil millones de parámetros, presumiblemente basado en una arquitectura transformer (etiqueta `transformers`, pesos en bfloat16 en el modelo base), pero la model card no documenta el número de capas, cabezas de atención, dimensión de embeddings ni la longitud de contexto nativa. Tampoco se detalla si emplea atención multi-cabeza estándar, grouped-query attention u otras innovaciones.

Respecto al entrenamiento, la model card únicamente referencia el dataset SicariusSicariiStuff/UBW_Tapestries y etiquetas que apuntan a un ajuste fino orientado a escritura creativa, ficción, roleplay y conversación. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO u otras técnicas de alineamiento. Las etiquetas incluyen «uncensored» y «shitposting», lo que sugiere un ajuste orientado a reducir rechazos y fomentar estilos de escritura más libres, pero no se aportan detalles técnicos sobre cómo se logró.

## Capacidades

- Generación de texto narrativo y escritura creativa: ficción, historias y prosa en inglés.
- Roleplay y conversación con personas (character, persona), con etiqueta `conversational`.
- Estilo «uncensored»: menor propensión a rechazos en temas creativos, según las etiquetas del modelo.
- Generación de ficción y construcción de tramas (story generation).
- Modo chat y conversación multi-turno (etiqueta `chat`).
- Escritura con estilo informal o provocador («shitposting», «schizorambling»), según etiquetas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés documentado; no disponible para otros idiomas.
- Capacidades especiales (modo pensamiento, visión, audio): no disponible.

## Casos de uso

- Escritura creativa asistida en local: el modelo puede generar relatos, diálogos y descripciones en inglés para autores que quieran una herramienta privada y sin dependencia de API, ejecutándose con llama.cpp u Ollama en GPU de consumo con cuantizaciones Q4_K_M (7,6 GB).
- Roleplay y personajes interactivos: su ajuste como modelo de personaje y las etiquetas de roleplay permiten construir chatbots de personaje con conversaciones multi-turno, siempre que se ajuste la longitud de contexto al hardware disponible (no documentada).
- Generación de ficción serializada: para proyectos de ficción por entregas, el modelo sirve como generador de borradores de capítulos en inglés, reduciendo costes frente a APIs comerciales en volúmenes altos de texto.
- Prototipado de narrativa interactiva: desarrolladores de videojuegos o ficción interactiva pueden integrar el GGUF mediante llama.cpp y generar respuestas de personajes no jugadores (NPC) en tiempo real en hardware modesto.
- Exploración de estilos de escritura sin filtros: investigadores de generación creativa pueden estudiar estilos «uncensored» y comparar la calidad de variantes cuantizadas (por ejemplo, i1-Q2_K frente a i1-Q4_K_M) de un mismo modelo.
- Experimentación con cuantizaciones imatrix: el repositorio incluye el fichero imatrix y una amplia gama de cuantizaciones, útil para medir el impacto de la cuantización en un modelo de 12B con hardware limitado, como GPU de 8 GB o Apple Silicon.
- Generación de borradores en pipelines de escritura: para equipos editoriales que necesiten borradores en inglés, el modelo puede ejecutarse con vLLM (si se usa el formato safetensors del base model) o llama.cpp (formato GGUF) según el presupuesto de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente entre 3,1 GB (i1-IQ1_S) y 10,2 GB (i1-Q6_K) de pesos en disco; en memoria se requiere algo más para el contexto y overhead de ejecución. Las opciones de compromiso habituales son i1-Q4_K_S (7,2 GB) e i1-Q4_K_M (7,6 GB), recomendadas en la model card.
- GPU recomendadas: no se indican por el autor; por tamaño, encajan en GPUs de consumo como RTX 3060 12 GB, RTX 4070/4080 y RTX 4090, así como en Apple Silicon con memoria unificada de 12 GB o más. GPUs de datacenter (A100, H100) son compatibles pero sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones IQ4_XS (6,8 GB), Q4_K_S (7,2 GB) y Q4_K_M (7,6 GB); las versiones IQ2/IQ3 (entre 3,3 y 5,8 GB) caben en GPUs de 6-8 GB con contexto limitado.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, KoboldCpp) para los GGUF; la librería `transformers` se indica para el modelo base. vLLM y TGI no están documentados para esta cuantización GGUF.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto, ninguno de los cuales se documenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luna_Sanguinea_12B-i1-GGUF | 12,25 B | No disponible | Benchmarks no disponibles | Apache 2.0 | GGUF con ~25 cuantizaciones en Hugging Face; base en safetensors bf16 |
| Alternativas de la misma categoría | No disponible (no se han proporcionado modelos comparables) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el ajuste «uncensored» y las etiquetas de escritura sin filtros pueden producir contenido sensible, ofensivo o inapropiado sin las salvaguardas habituales de modelos alineados.
- Riesgo de alucinación: inherente a todos los modelos de lenguaje; no hay benchmarks de fidelidad factual en la información disponible.
- Limitaciones de contexto o idioma: el contexto máximo no está documentado; el único idioma soportado es el inglés. No se garantiza calidad en castellano u otros idiomas.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, pero el autor del ajuste fino no documenta condiciones adicionales; conviene revisar el modelo base original (SicariusSicariiStuff/Luna_Sanguinea_12B) antes de producción.
- Caveats para producción: la cuantización introduce pérdida de calidad; las etiquetas de la model card advierten de que las cuantizaciones IQ1/IQ2 son de calidad «desesperada» o «muy baja». Para uso serio, usar Q4_K_M o superior.
- La model card está orientada a un público de roleplay/escritura y no documenta aspectos de seguridad, evaluación de sesgos ni límites de contexto, por lo que no se recomienda para aplicaciones reguladas o sensibles sin evaluación propia.
- El tamaño del repo (141,9 GB) contiene todas las cuantizaciones; para descargar solo una variante se recomienda usar los ficheros individuales o el enlace «model page» de mradermacher.
- Idioma del autor de cuantizaciones: mradermacher. Repositorio huérfano de benchmarks: no hay datos de evaluación publicados.

## Enlaces

- Modelo cuantizado: https://huggingface.co/mradermacher/Luna_Sanguinea_12B-i1-GGUF
- Página de resumen y descarga de mradermacher: https://hf.tst.eu/model#Luna_Sanguinea_12B-i1-GGUF
- Cuantizaciones estáticas (no imatrix): https://huggingface.co/mradermacher/Luna_Sanguinea_12B-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Luna_Sanguinea_12B
- Dataset: SicariusSicariiStuff/UBW_Tapestries (referenciado en la model card; sin URL directa en la información)
- Guía de uso de GGUF (referencia de la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
