# mradermacher/tuk-cua-4B-i1-GGUF

## Resumen

`mradermacher/tuk-cua-4B-i1-GGUF` es una redistribución en formato GGUF del modelo `noahoksuz/tuk-cua-4B`, un modelo de 4.205.751.296 parámetros orientado a computer use y automatización de interfaces gráficas (GUI agents). Lo publica mradermacher, un conocido cuantizador de la comunidad open source, y la model card lo etiqueta con los descriptores `computer-use`, `gui-agent`, `osworld`, `agent`, `holo`, `gui-automation` y `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5.

El modelo está pensado para agentes que operan entornos de escritorio: interpretan capturas de pantalla y generan acciones sobre la GUI. La versión publicada aquí es una cuantización con imatrix (denominada `i1`) que facilita la ejecución local con llama.cpp y derivados. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante porque los modelos de computer use de tamaño moderado (4B) son poco frecuentes y permiten desplegar agentes de automatización en hardware de consumo, algo crítico para quienes quieren evaluar agentes GUI sin depender de APIs cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tag `qwen3_5`); detalles exactos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es `noahoksuz/tuk-cua-4B` y que la arquitectura pertenece a la familia Qwen 3.5, según la etiqueta `qwen3_5` de la model card. Se trata, por tanto, de un transformer denso de aproximadamente 4,2 mil millones de parámetros. La model card no detalla el número de capas, dimensiones ocultas, cabezas de atención ni la longitud de contexto nativa.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF, DPO o SFT, ni detalles sobre el proceso de entrenamiento específico para computer use (por ejemplo, si se usaron trayectorias de OSWorld u otros benchmarks de agentes GUI). La model card del cuantizador menciona que se trata de un modelo con capacidades de visión ("This is a vision model"), y que los ficheros `mmproj` (proyector multimodal) están en el repositorio estático `mradermacher/tuk-cua-4B-GGUF`.

La cuantización `i1` se ha generado con imatrix, un método que pondera la cuantización según la importancia de cada tensor medida con datos de calibración, lo que suele mejorar la perplejidad frente a cuantizaciones estáticas de igual tamaño.

## Capacidades

- Automatización de interfaces gráficas: el modelo está etiquetado como `gui-agent`, `computer-use` y `gui-automation`, lo que indica que genera acciones sobre pantallas de escritorio.
- Razonamiento multimodal: al ser un modelo de visión, puede procesar capturas de pantalla junto con instrucciones en lenguaje natural.
- Soporte de agentes: etiquetas `agent` y `osworld` sugieren entrenamiento o evaluación en entornos de agentes tipo OSWorld.
- Conversación multi-turno: la etiqueta `conversational` indica que está ajustado para diálogo.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Audio: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas repetitivas de escritorio: el modelo puede recibir una captura de pantalla y una instrucción en inglés para generar clics, escritura o navegación sobre aplicaciones. Su tamaño de 4B permite ejecutarlo en un portátil con GPU de consumo.
- Agentes de prueba de software (QA) sobre GUI: integrado en pipelines que simulan interacciones de usuario para detectar regresiones visuales o de flujo en aplicaciones de escritorio.
- Rellenado de formularios y extracción de datos: el modelo puede leer pantallas de aplicaciones legacy o web y ejecutar acciones de entrada de datos, útil en procesos de digitalización.
- Asistentes de accesibilidad: un agente que interpreta la pantalla y ayuda a usuarios con dificultades motoras a ejecutar acciones mediante instrucciones en lenguaje natural.
- Automatización de flujos RPA ligeros: sustituir o complementar scripts de RPA frágiles con un agente que se adapta a cambios menores de interfaz.
- Evaluación de investigación en agentes GUI: servir como modelo base de 4B para experimentos reproducibles en OSWorld u otros benchmarks de computer use, gracias a la licencia Apache 2.0 y al formato GGUF.
- Prototipado local sin API: desarrolladores que quieren probar ideas de agentes de escritorio sin coste de API ni envío de capturas a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en cuantizaciones Q4_K_M (4,2B parámetros), alrededor de 1,5-2 GB en Q2_K/IQ2 y en torno a 4-5 GB en Q6_K o Q8. Los ficheros `mmproj` para visión añaden varios cientos de MB adicionales.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar cuantizaciones Q4_K_M con holgura. Para Q6_K o Q8 se recomienda 8 GB o más.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más; también es viable en CPU con llama.cpp aunque con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). Para el proyector multimodal se requiere un runtime que soporte `mmproj` (llama.cpp lo soporta).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/tuk-cua-4B-i1-GGUF | 4,2B | no disponible | Computer use / GUI agent | Apache 2.0 | GGUF en Hugging Face |
| noahoksuz/tuk-cua-4B (base) | 4,2B | no disponible | Computer use / GUI agent | Apache 2.0 | Pesos originales en Hugging Face |
| mradermacher/tuk-cua-4B-GGUF (static) | 4,2B | no disponible | Computer use / GUI agent | Apache 2.0 | GGUF estático, incluye mmproj |
| Otros modelos de computer use de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (`language: en`); su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no disponibles en la información proporcionada; al ser un modelo de visión entrenado probablemente con capturas de escritorio, puede heredar sesgos de las interfaces y sistemas operativos presentes en sus datos.
- Riesgo de alucinación: no cuantificado; en agentes GUI, las alucinaciones se traducen en acciones erróneas sobre el escritorio, con riesgo de pérdida de datos si no se supervisa.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar tareas de agente de muchos pasos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `noahoksuz/tuk-cua-4B` y de la familia Qwen 3.5 subyacente por si hubiera condiciones adicionales.
- Cuantizaciones de baja precisión (Q2, IQ1, IQ2): pueden degradar notablemente la calidad en tareas de agente, donde los errores se acumulan; se recomienda Q4_K_M o superior para producción.
- Modelo de visión: requiere ficheros `mmproj` del repositorio estático; sin ellos, el modelo no procesará imágenes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria; conviene probar antes de adoptarlo en producción.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/tuk-cua-4B-i1-GGUF
- Repositorio GGUF estático (incluye mmproj): https://huggingface.co/mradermacher/tuk-cua-4B-GGUF
- Modelo base: https://huggingface.co/noahoksuz/tuk-cua-4B
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#tuk-cua-4B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafo de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
