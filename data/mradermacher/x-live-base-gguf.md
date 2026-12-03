# mradermacher/X-Live-Base-GGUF

## Resumen

X-Live-Base es un modelo de lenguaje conversacional desarrollado por HengtaoWu, publicado originalmente en formato transformers y cuantizado a GGUF por mradermacher. Con 30.532.122.624 parámetros totales (aproximadamente 30,5 mil millones), se trata de un modelo de arquitectura Mixture of Experts (MoE) basado en Qwen3, según indican las etiquetas de la model card. Está diseñado específicamente para conversación, function calling y uso de herramientas (tool use), lo que lo posiciona como un candidato para aplicaciones de agentes y automatización.

El modelo soporta únicamente chino e inglés, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas. La versión aquí descrita es la cuantización GGUF estática realizada por mradermacher, que ofrece múltiples niveles de cuantización (desde Q2_K hasta Q8_0) para adaptarse a distintos presupuestos de hardware, desde GPUs de consumo hasta servidores.

La relevancia de esta ficha radica en que la versión GGUF permite ejecutar un modelo MoE de 30B en hardware más modesto mediante llama.cpp y herramientas compatibles, manteniendo las capacidades de conversación y tool calling del modelo original. La información disponible es limitada: la model card del cuantizador es escueta y no se han publicado benchmarks ni detalles de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen3 (según etiquetas de la model card) |
| Parametros totales | 30.532.122.624 (aproximadamente 30,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original en safetensors |

## Arquitectura y entrenamiento

La arquitectura es Mixture of Experts (MoE) según la etiqueta `moe` de la model card, y está basada en Qwen3 según la etiqueta `qwen3`. No se dispone de información detallada sobre el número de expertos, la dimensionalidad de las capas, el número de parámetros activos por token ni la composición exacta de la arquitectura en la información proporcionada. El recuento de parámetros totales (30.532.122.624) proviene de los datos reales de safetensors del modelo base.

En cuanto al entrenamiento, no se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. La model card del cuantizador no incluye esta información, y no se ha proporcionado la model card del modelo original. Las etiquetas indican capacidades de conversación, function calling y tool use, lo que sugiere que el modelo fue entrenado o ajustado para estos casos de uso, pero no se puede confirmar el proceso concreto.

La innovación técnica destacable en esta versión es la cuantización GGUF estática realizada por mradermacher, que permite ejecutar el modelo en llama.cpp y herramientas compatibles. No se han generado cuantizaciones con imatrix (weighted/imatrix quants) según indica el autor, lo que puede afectar ligeramente a la calidad en comparación con cuantizaciones ponderadas.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational`.
- Function calling y tool use, según las etiquetas `function-calling` y `tool-use`.
- Soporte de agentes y razonamiento multi-paso, implícito en las capacidades de tool use.
- Capacidades multilingües limitadas a chino e inglés.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se dispone de información sobre capacidades de visión, audio, modo thinking u otras capacidades especiales.

## Casos de uso

- Atención al cliente automatizada en chino e inglés: el modelo puede gestionar conversaciones multi-turno gracias a su naturaleza conversacional y su entrenamiento para function calling, permitiendo integrar consultas a sistemas externos (estado de pedidos, bases de conocimiento) mediante tool calling.
- Agentes de automatización de tareas: al soportar tool use y function calling, puede orquestar llamadas a APIs y ejecutar flujos multi-paso, adecuado para asistentes que necesitan consultar servicios externos y encadenar acciones.
- Asistentes de código con integración de herramientas: aunque no se confirman capacidades específicas de generación de código, el soporte de function calling permite integrarlo en pipelines donde el modelo invoca linters, compiladores o APIs de repositorios.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (18,7 GB) y Q5_K_M (21,8 GB) permiten ejecutar el modelo en GPUs de consumo con suficiente VRAM, facilitando prototipado local sin infraestructura de servidor.
- Chatbots especializados en dominios concretos: la licencia Apache 2.0 permite ajuste fino y uso comercial, por lo que puede adaptarse a dominios verticales (legal, sanitario, soporte técnico) en chino e inglés.
- Sistemas de extracción de información estructurada: mediante function calling, el modelo puede invocar funciones que devuelvan datos estructurados a partir de texto libre, útil en pipelines de procesamiento documental.
- Prototipado rápido de agentes en entornos con recursos limitados: la disponibilidad de cuantizaciones desde Q2_K (11,4 GB) permite probar el modelo en equipos con VRAM moderada antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~11,4 GB; Q3_K_S ~13,4 GB; Q3_K_M ~14,8 GB; Q3_K_L ~16,0 GB; IQ4_XS ~16,7 GB; Q4_K_S ~17,6 GB; Q4_K_M ~18,7 GB; Q5_K_S ~21,2 GB; Q5_K_M ~21,8 GB; Q6_K ~25,2 GB; Q8_0 ~32,6 GB. A estas cifras hay que añadir la memoria para el contexto KV, que no se ha especificado.
- GPU recomendadas: para cuantizaciones Q4_K_M y superiores se recomiendan GPUs con 24 GB o más de VRAM (RTX 3090, RTX 4090, A100 40 GB, H100). Para cuantizaciones Q2_K–Q3_K_L, GPUs con 16 GB (RTX 4080, RTX 4060 Ti 16 GB) pueden ser suficientes, dependiendo del contexto.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB con cuantizaciones Q2_K a Q3_K_L.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base también es compatible con transformers y presumiblemente con vLLM/TGI en su formato original safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría, ya que no se han publicado benchmarks ni detalles de arquitectura (parámetros activos, contexto) del modelo original. Se indica "no disponible" para los campos que requerirían datos no proporcionados.

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| X-Live-Base (este) | ~30,5B | no disponible | Apache 2.0 | GGUF + safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de razonamiento, código o matemáticas es desconocido.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se dispone de datos sobre mitigaciones específicas.
- No se dispone de información sobre sesgos conocidos ni sobre el proceso de alineación del modelo original.
- La cuantización GGUF puede degradar la calidad respecto al modelo original en safetensors, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S).
- No se han generado cuantizaciones con imatrix para este modelo, lo que puede reducir la calidad frente a cuantizaciones ponderadas equivalentes.
- La longitud de contexto no está especificada, lo que impide garantizar conversaciones de contexto largo.
- Aunque la licencia Apache 2.0 permite uso comercial, se recomienda verificar la model card del modelo original (HengtaoWu/X-Live-Base) por si hubiera condiciones adicionales no reflejadas en la versión cuantizada.
- El repositorio tiene un tamaño de 208,1 GB, lo que implica descargas considerables si se quieren todas las cuantizaciones; se recomienda descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face (esta versión GGUF): https://huggingface.co/mradermacher/X-Live-Base-GGUF
- Modelo base original: https://huggingface.co/HengtaoWu/X-Live-Base
- Página de overview del cuantizador para este modelo: https://hf.tst.eu/model#X-Live-Base-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
