# mradermacher/Luna_Sanguinea_12B-GGUF

## Resumen

Luna_Sanguinea_12B-GGUF es la colección de cuantizaciones en formato GGUF (estáticas e imatrix) del modelo de linguaje Luna_Sanguinea_12B, publicado por el usuario mradermacher el 25 de diciembre de 2026 a partir del checkpoint base de SicariusSicariiStuff. El modelo original es un fine-tune de 12.247.802.880 parámetros (12B) orientado a escritura creativa, ficción, roleplay y personajes con estilo de prosa libre, derivado del dataset UBW_Tapestries.

Su relevancia práctica radica en que permite ejecutar un modelo de 12B en hardware de consumo mediante cuantización de 2 a 8 bits (desde 4,9 GB en Q2_K hasta 13,1 GB en Q8_0), compatible con llama.cpp, Ollama y el ecosistema GGUF, sin necesidad de GPU de datacenter. La licencia Apache 2.0 facilita su integración en proyectos comerciales.

La ficha se centra en el artefacto cuantizado publicado por mradermacher; no se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformers; estructura interna no documentada en la información disponible) |
| Parametros totales | 12.247.802.880 (12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (disponibles además cuantizaciones ponderadas/imatrix en el repo Luna_Sanguinea_12B-i1-GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto de este repo); el modelo base se distribuye en formato de transformers con bfloat16 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Luna_Sanguinea_12B más allá de que se distribuye a través de la librería transformers y que el repositorio original es de tipo conversacional. Los metadatos de Hugging Face indican que el checkpoint tiene 12.247.802.880 parámetros completos.

En cuanto al entrenamiento, la información disponible indica que el modelo es un fine-tune derivado del dataset SicariusSicariiStuff/UBW_Tapestries, con etiquetas que describen su propósito como escritura creativa, ficción, roleplay, personajes, prosa sin censura y generación de historias. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF, DPO o similares, por lo que estos datos deben considerarse no disponibles. El artefacto distribuido en este repositorio es una conversión y cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) realizada por mradermacher.

## Capacidades

- Generación de texto creativo en inglés: ficción, prosa, generación de historias y escritura narrativa.
- Roleplay y simulación de personajes con estilo de persona definida.
- Chat multi-turno de tipo conversacional.
- Escritura sin censura ("uncensored"), lo que implica menor rechazo ante contenido sensible.
- Estilo de prosa asociado a "shitposting" y "schizorambling" según las etiquetas del autor, orientado a textos libres y poco convencionales.
- Compatibilidad con endpoints estándar del ecosistema transformers/GGUF.
- Soporte de tool calling, function calling, agentes, visión, audio, razonamiento matemático o modo de razonamiento extendido: no disponible en la información consultada.
- Multilingüismo: limitado al inglés según el campo language de la model card.

## Casos de uso

- Motor de roleplay local: el modelo puede sostener conversaciones impersonando personajes con voz propia, ejecutándose en un PC con GPU de consumo gracias a las cuantizaciones Q4_K_M (7,6 GB) o Q5_K_M (8,8 GB).
- Generación asistida de ficción: útil para redactar borradores de relatos y capítulos en inglés con un estilo narrativo marcado, aprovechando su especialización declarada en fiction writing.
- Prototipado de videojuegos narrativos: integrable como backend de diálogos de personajes y PNJ mediante llama.cpp u Ollama, con baja huella de memoria en cuantización Q4.
- Investigación sobre modelos sin alineación restrictiva: sirve como caso de estudio de fine-tunes "uncensored" para medir sesgos y tasas de rechazo en tareas creativas.
- Generación de contenido de escritura creativa por lotes: ejecutable en un servidor pequeño con una GPU de 16 GB, procesando prompts de historia en paralelo con cuantización Q6_K o Q8_0.
- Entorno de desarrollo sin conexión: al ser un modelo de 12B en GGUF, permite experimentar con fine-tunes conversacionales en portátiles con 16 GB de RAM sin depender de APIs en la nube.
- Evaluación comparativa de cuantizaciones: los múltiples niveles (Q2_K a Q8_0) permiten estudiar el impacto de la cuantización en la calidad de prosa generada, ya que el autor recomienda Q4_K_S/Q4_K_M para velocidad y Q8_0 para máxima calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~4,9 GB; Q3_K_S ~5,6 GB; Q3_K_M ~6,2 GB; Q3_K_L ~6,7 GB; IQ4_XS ~6,9 GB; Q4_K_S ~7,2 GB; Q4_K_M ~7,6 GB; Q5_K_S ~8,6 GB; Q5_K_M ~8,8 GB; Q6_K ~10,2 GB; Q8_0 ~13,1 GB (tamaños de archivo; la VRAM real añade overhead de contexto KV).
- GPU recomendadas: para Q8_0, tarjetas con 16 GB o más (RTX 4080/4090, RTX 5080, A5000); para Q4_K_M, tarjetas con 8-10 GB (RTX 3070/4060 Ti 16 GB, RTX 4070).
- Cabe en GPU de consumo: sí, desde Q2_K en GPU de 6 GB hasta Q6_K en GPU de 12 GB; Q8_0 cabe en 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en formato transformers puede servirse con frameworks como vLLM o TGI si se dispone de la VRAM suficiente para bfloat16 (unos 24 GB o más).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de benchmarks que permitan una comparativa cuantitativa fiable con alternativas de la misma categoría (fine-tunes de 12B para escritura y roleplay). A continuación se presenta una comparativa preliminar basada únicamente en metadatos disponibles de este modelo:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Luna_Sanguinea_12B-GGUF | 12,25B | No disponible | Apache 2.0 | GGUF | Fine-tune de escritura/roleplay |
| Luna_Sanguinea_12B (base) | 12,25B | No disponible | Apache 2.0 | transformers (bfloat16) | Checkpoint original de SicariusSicariiStuff |
| Modelos similares de 12B-13B para roleplay | No disponible | No disponible | Variable | GGUF | No hay datos en la información consultada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al tratarse de un fine-tune con etiquetas "uncensored" y "shitposting", es previsible un estilo poco filtrado, pero no hay evaluación de sesgos disponible.
- Riesgo de alucinación: no valorado; el modelo está orientado a generación creativa, donde la fidelidad factual no es el objetivo principal.
- Contexto e idioma: solo se declara inglés; no hay información sobre la longitud de contexto soportada, lo que limita el diseño de aplicaciones que requieran ventanas largas.
- Restricciones de uso comercial: la licencia Apache 2.0 permite uso comercial del artefacto GGUF y del modelo base según los metadatos, pero no se dispone de más detalles del autor original sobre condiciones de uso.
- Caveats de producción: el modelo está orientado a ficción y roleplay, no a tareas factuales ni de razonamiento estructurado; la cuantización Q2_K y Q3_K_M tiene calidad reducida según el propio autor (Q3_K_M marcada como "lower quality"), y se recomienda Q4_K_S/Q4_K_M o superiores para calidad equilibrada.
- No hay resultados de benchmarks ni datos de arquitectura, por lo que la evaluación del modelo en producción requiere pruebas propias.

## Enlaces

- Repositorio del artefacto cuantizado: https://huggingface.co/mradermacher/Luna_Sanguinea_12B-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Luna_Sanguinea_12B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Luna_Sanguinea_12B-i1-GGUF
- Página de resumen del modelo en nethype: https://hf.tst.eu/model#Luna_Sanguinea_12B-GGUF
- Repositorio de peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Dataset de entrenamiento: https://huggingface.co/datasets/SicariusSicariiStuff/UBW_Tapestries
- Gráfica de calidad de cuantizaciones por ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
