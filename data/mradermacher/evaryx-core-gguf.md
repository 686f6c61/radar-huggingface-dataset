# mradermacher/Evaryx-Core-GGUF

## Resumen

Evaryx-Core-GGUF es la recopilación de cuantizaciones en formato GGUF del modelo Evaryx-Core, publicada por el usuario mradermacher. El modelo original lo desarrolla Evaryx Technologies y está orientado a generación de texto conversacional y razonamiento, con la etiqueta `qwen2` que indica que se basa en la familia arquitectónica Qwen2. El repositorio cuantizado está pensado para facilitar la ejecución de Evaryx-Core en entornos locales o con herramientas basadas en llama.cpp/Ollama, sin depender de GPUs de gran VRAM.

Los metadatos del Hub indican 7.615.616.512 parámetros en pesos completos (aproximadamente 7,6 miles de millones), lo que lo sitúa en la categoría de modelos 7B-8B. El repositorio contiene cuantizaciones estáticas desde Q2_K (3,1 GB) hasta f16 (15,3 GB). La licencia es la evaryx-community-license-1.0, de tipo "other" y con enlace al archivo LICENSE.md incluido en el repositorio.

La relevancia actual reside en que permite evaluar y desplegar Evaryx-Core con herramientas estándar de inferencia cuantizada. Sin embargo, la información disponible sobre el modelo original es muy limitada: no se detallan la longitud de contexto, los idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen2 (etiqueta `qwen2`); detalles internos no disponibles |
| Parametros totales | 7.615.616.512 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (según la model card); no se detalla más |
| Licencia | evaryx-community-license-1.0 (categoría "other", con LICENSE.md) |
| Formato de pesos | GGUF (repositorio cuantizado); el modelo base probablemente en safetensors/transformers |

## Arquitectura y entrenamiento

La etiqueta `qwen2` sugiere que Evaryx-Core se construye sobre la arquitectura transformer de la familia Qwen2, caracterizada por atención causal estándar, tokenizador de Qwen y soporte nativo en la librería transformers. El campo `library_name: transformers` y la etiqueta `qwen2` confirman compatibilidad con el ecosistema Hugging Face. No se documentan en la información disponible detalles sobre número de capas, dimensiones ocultas, número de cabezas de atención ni mecanismos específicos como decodificación especulativa o atención lineal.

No hay información sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación. La model card del repositorio cuantizado no incluye detalles del modelo base más allá de la referencia al enlace `EvaryxTechnologies/Evaryx-Core`. Tampoco se documenta el proceso de cuantización específico más allá de que se trata de cuantizaciones estáticas (no hay cuantizaciones ponderadas/imatrix generadas por mradermacher, según indica la propia model card).

## Capacidades

- Generación de texto conversacional, según las etiquetas `conversational` y `text-generation`.
- Razonamiento, según la etiqueta `reasoning`.
- Compatible con endpoints de la plataforma de Hugging Face (`endpoints_compatible`).
- Soporte básico de transformers y de inferencia con formatos GGUF para llama.cpp/Ollama y similares.
- Capacidades multilingües: limitadas al inglés según la model card (no se detallan más idiomas).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Prototipado local de asistentes conversacionales: gracias a las cuantizaciones Q4_K_M (4,8 GB) o Q5_K_M (5,5 GB), se puede ejecutar el modelo en portátiles o estaciones con GPU de 8-12 GB mediante llama.cpp u Ollama, manteniendo una calidad razonable para pruebas de chat.
- Inferencia en equipos sin GPU dedicada: la cuantización Q2_K (3,1 GB) permite ejecutar el modelo en CPU con memoria RAM moderada, útil para demos y validaciones funcionales en entornos de desarrollo.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un rango completo desde Q2_K hasta f16, lo que permite medir el impacto de la cuantización en calidad (perplejidad), latencia y consumo de memoria en un mismo modelo.
- Despliegue con endpoints compatibles: la etiqueta `endpoints_compatible` facilita el uso con la infraestructura de inferencia gestionada de Hugging Face o servidores compatibles, reduciendo el tiempo de integración.
- Integración en pipelines de generación de texto en inglés: para tareas de resumen, redacción o respuesta a preguntas en inglés donde un modelo 7B cuantizado ofrece un equilibrio de coste y rendimiento.
- Tests de razonamiento en entornos educativos o de investigación: la etiqueta `reasoning` indica que está destinado a tareas que requieren pasos intermedios, aunque sin benchmarks publicados la validación cuantitativa queda pendiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4,5 GB para Q2_K; 4,5-5,5 GB para Q4_K_M; 6-7 GB para Q6_K; 8-9 GB para Q8_0; alrededor de 15-16 GB para f16 (valores aproximados según tamaño de archivo más overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060/4060 Ti de 8-12 GB para cuantizaciones Q4-Q6; RTX 4090 o A100/H100 para f16 o contextos muy largos; también viable en Apple Silicon con memoria unificada de 16 GB o más.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas de 8 GB o más con cuantizaciones Q2-Q5; las Q6-Q8 requieren 12 GB o más para contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; vLLM no es compatible directamente con GGUF (requiere el modelo original en safetensors).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato cuantizado | Notas |
|---|---|---|---|---|---|
| Evaryx-Core-GGUF | ~7,6B | No disponible | evaryx-community-license-1.0 | GGUF (Q2_K a f16) | Modelo base: EvaryxTechnologies/Evaryx-Core |
| Qwen2-7B (referencia arquitectónica) | ~7,6B | No disponible en esta ficha | Apache 2.0 (Qwen2) | GGUF disponible en otros repos | Misma familia arquitectónica según etiqueta |
| Otros modelos 7B cuantizados de la comunidad | 7-8B | Variable | Variable | GGUF | No se dispone de comparación directa con Evaryx-Core |

La comparación detallada con alternativas concretas no está disponible en la información proporcionada; se recomienda consultar el modelo base y repositorios equivalentes de tamaño similar para una evaluación comparativa.

## Limitaciones y advertencias

- Riesgo de alucinación: como modelo conversacional 7B sin benchmarks publicados, no hay evidencia cuantitativa de fiabilidad factual.
- Idiomas: la model card indica inglés; no se garantiza un buen rendimiento en otros idiomas, incluido el castellano.
- Contexto: no se ha publicado la longitud de contexto soportada; esto limita el diseño de aplicaciones que dependan de ventanas largas.
- Licencia: la evaryx-community-license-1.0 es una licencia personalizada de tipo "other"; es necesario revisar el archivo LICENSE.md del repositorio para conocer las restricciones de uso comercial y redistribución.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S): pueden degradar notablemente la calidad; la propia model card advierte que Q3_K_M tiene "lower quality" y que f16 es "overkill".
- Ausencia de cuantizaciones ponderadas (imatrix): la model card indica que no se han generado, lo que puede afectar a la calidad de las cuantizaciones IQ frente a alternativas con imatrix.
- Fecha de creación reciente (noviembre de 2026) y actualización en diciembre de 2026: el modelo base y estas cuantizaciones pueden estar poco testeadas por la comunidad (0 likes, 640 descargas en el momento de la consulta).
- No se documenta soporte de tool calling, function calling ni agentes; no asumir estas capacidades sin validación previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Evaryx-Core-GGUF
- Modelo base: https://huggingface.co/EvaryxTechnologies/Evaryx-Core
- Página de overview de cuantizaciones de mradermacher: https://hf.tst.eu/model#Evaryx-Core-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa que da soporte a mradermacher: https://www.nethype.de/
