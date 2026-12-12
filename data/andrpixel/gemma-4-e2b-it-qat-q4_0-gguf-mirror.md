# AndrPixel/gemma-4-E2B-it-qat-q4_0-GGUF-mirror

## Resumen

Este repositorio no contiene un modelo original, sino un espejo no oficial (mirror) del fichero `gemma-4-E2B_q4_0-it.gguf` publicado por Google en `google/gemma-4-E2B-it-qat-q4_0-gguf`, en la revisión `675cff42a74c774d6cb76f76d8eacb49b48c9b93`. El autor del espejo, AndrPixel, declara que la copia es byte a byte idéntica al original y que el hash SHA-256 coincide (`fa401b55b07ee70a54c6dae3903c783a6e65064312529ea57175cb5f8dec6634`). Por tanto, todas las capacidades, limitaciones y comportamiento del modelo corresponden a Gemma 4 E2B instruct, cuantizado con QAT en formato q4_0 y empaquetado en GGUF.

El interés de esta ficha es doble: por un lado, documenta el artefacto que realmente se descarga (un GGUF de 3,3 GB con 4.628.569.635 parámetros declarados en safetensors según los metadatos de Hugging Face); por otro, advierte de que el repositorio no es una publicación oficial y de que no incluye model card técnica propia, datos de entrenamiento ni resultados de benchmarks. La licencia declarada es Apache 2.0, heredada del fichero `LICENSE` del repositorio original.

La relevancia práctica es la de un modelo de instrucciones de tamano medio, pensado para ejecución local en entornos con recursos limitados, con cuantización q4_0 generada mediante quantisation-aware training (QAT) para reducir la pérdida de calidad respecto a una cuantización post-entrenamiento convencional. Al tratarse de un espejo, la trazabilidad depende del hash SHA-256 y de la revisión citada, no de una firma del desarrollador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un espejo GGUF; no se detalla en la información proporcionada) |
| Parametros totales | 4.628.569.635 (dato de safetensors en los metadatos de Hugging Face) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_0 (QAT), formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `gemma-4-E2B_q4_0-it.gguf`) |
| Tamano del repositorio | 3,3 GB |
| Revision de origen | `675cff42a74c774d6cb76f76d8eacb49b48c9b93` |
| SHA-256 del fichero | `fa401b55b07ee70a54c6dae3903c783a6e65064312529ea57175cb5f8dec6634` |
| Modelo base | `google/gemma-4-E2B-it-qat-q4_0-gguf` |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible ninguna descripción de la arquitectura interna (tipo de transformer, uso de mezcla de expertos, atención lineal u otras variantes), ni el volumen de tokens de entrenamiento, ni la composición del dataset, ni si hubo fases de RLHF o DPO. El único dato técnico verificable es que el artefacto distribuido es una cuantización q4_0 obtenida mediante quantisation-aware training, es decir, que el proceso de cuantización se integró en el entrenamiento o ajuste fino para que los pesos de 4 bits mantuvieran una calidad cercana a la del modelo en precisión completa.

El repositorio de AndrPixel no aporta información adicional sobre el entrenamiento: es una copia sin modificaciones del fichero de Google, y su model card se limita a declarar la procedencia, el hash y la finalidad del espejo (pruebas de la aplicación «Мой сервер с ИИ»). Cualquier detalle sobre arquitectura, contexto nativo o datos de entrenamiento debe consultarse en el repositorio original de Google, no en este.

## Capacidades

- Generación de texto conversacional en modo instrucciones (sufijo `-it` en el nombre del fichero).
- Razonamiento y respuesta multi-turno, según la naturaleza del modelo base Gemma 4 E2B instruct.
- Capacidades de código y matemáticas: no verificadas en la información disponible para esta variante concreta.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el artefacto puede servirse en infraestructura de inferencia compatible con Hugging Face Endpoints.

## Casos de uso

- Inferencia local en estaciones de trabajo: el fichero GGUF de 3,3 GB puede cargarse con llama.cpp u Ollama en equipos sin GPU dedicada de gama alta, lo que permite prototipar asistentes conversacionales sin depender de la nube.
- Pruebas de aplicaciones de servidor de IA: el autor declara que el espejo existe para testear la aplicación «Мой сервер с ИИ», de modo que sirve como artefacto de referencia reproducible gracias al hash SHA-256 fijado.
- Evaluación de cuantización QAT frente a cuantización post-entrenamiento: al disponer del mismo modelo en q4_0, se puede comparar la degradación de calidad respecto a pesos en mayor precisión en tareas de generación y razonamiento.
- Despliegue en entornos con memoria limitada: 4,6 mil millones de parámetros en 4 bits caben en GPUs de consumo de 8 GB o superiores, lo que habilita asistentes de texto en portátiles con GPU discreta.
- Integración en pipelines de CI para pruebas de regresión de prompts: un GGUF pequeño y de hash fijo permite ejecutar suites de evaluación deterministas sin depender de pesos remotos que cambien.
- Generación de texto asistida en herramientas de escritorio: al ser un formato GGUF, se integra en clientes tipo LM Studio, Jan o interfaces basadas en llama.cpp para resúmenes, redacción y chat sin conexión.
- Reproducibilidad y auditoría de artefactos: el hash y la revisión documentados permiten verificar que el fichero descargado coincide con el original de Google, útil en entornos con requisitos de cadena de custodia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio es un espejo y no incluye evaluaciones propias; para datos de MMLU, HumanEval, GSM8K u otras métricas debe consultarse la documentación oficial de Gemma 4 E2B instruct en Google.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5–4,5 GB con la cuantización q4_0 de 3,3 GB, más overhead de contexto KV; el valor exacto depende de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 6–8 GB de VRAM para contexto moderado; tarjetas de 8 GB como RTX 3060 Ti, RTX 4060 o RTX 3070 son suficientes para uso conversacional. Para contextos largos o lotes mayores, se recomienda 12–16 GB (RTX 4070 Ti, RTX 4080) o GPUs de datacenter (A10, L4, A100).
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 8 GB o más; también puede ejecutarse en CPU con llama.cpp, con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, servidores compatibles con GGUF; no es compatible directamente con vLLM o TGI en su forma GGUF sin conversión.
- Latencia y throughput estimados: no disponibles; dependerán del hardware, del backend y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AndrPixel/gemma-4-E2B-it-qat-q4_0-GGUF-mirror (este) | 4.628.569.635 | no disponible | GGUF q4_0 | apache-2.0 | espejo no oficial |
| google/gemma-4-E2B-it-qat-q4_0-gguf (original) | no disponible en la información | no disponible | GGUF q4_0 | apache-2.0 | repositorio oficial de Google |
| Otras variantes de Gemma 4 E2B (si existen en otros formatos) | no disponible | no disponible | safetensors / GGUF | apache-2.0 | no disponible |

No se dispone de datos de rendimiento comparado con modelos de la misma categoría (por ejemplo, Llama 3.2 3B, Qwen2.5 3B o Phi-3.5-mini) en la información proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- El repositorio no es una publicación oficial: el autor del modelo y titular de derechos es Google; este espejo solo replica un fichero. Cualquier garantía de calidad o soporte debe buscarse en el repositorio original.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluaciones publicadas en este repositorio que cuantifiquen la tasa de error.
- Idiomas soportados no declarados: no se puede confirmar el rendimiento en castellano ni en otros idiomas sin consultar la documentación oficial.
- Longitud de contexto no disponible: planificar el despliegue sin asumir una ventana concreta hasta verificarla en el modelo original.
- La cuantización q4_0, aunque sea QAT, introduce pérdida de precisión respecto a pesos en fp16/bf16; conviene validar en las tareas objetivo.
- Restricciones de licencia: se declara apache-2.0, pero al ser un espejo conviene verificar el fichero `LICENSE` del repositorio original en la revisión citada antes de uso comercial.
- Trazabilidad: la integridad depende del hash SHA-256 indicado; si el fichero del espejo cambia, el hash dejaría de coincidir y el artefacto no sería equivalente al original.
- Sin métricas de rendimiento ni datos de entrenamiento en este repositorio: no es posible evaluar sesgos conocidos ni comparar con alternativas a partir de la información disponible.

## Enlaces

- Repositorio espejo: https://huggingface.co/AndrPixel/gemma-4-E2B-it-qat-q4_0-GGUF-mirror
- Repositorio original: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Revisión de origen: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf/tree/675cff42a74c774d6cb76f76d8eacb49b48c9b93
- Documentación de Gemma: no disponible en la información proporcionada
- Paper técnico: no disponible en la información proporcionada
