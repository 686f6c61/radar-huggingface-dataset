# mradermacher/Mark-135M-GGUF

## Resumen

Mark-135M-GGUF es la version cuantizada en formato GGUF del modelo Mark-135M, desarrollado originalmente por el usuario gszauer y empaquetado por mradermacher. Se trata de un modelo de lenguaje de tipo transformer con 134.515.008 parametros (aproximadamente 135 millones), disenado especificamente para tareas de generacion de notas, Markdown, uso de herramientas (tool-use) y asistencia general en ingles. Su reducido tamano lo situa en la categoria de modelos ultra-ligeros, aptos para despliegue en hardware de consumo y entornos con recursos limitados.

La relevancia de esta ficha radica en que el repositorio ofrece una bateria completa de cuantizaciones estaticas (desde Q2_K hasta Q8_0 y f16), lo que permite ajustar el equilibrio entre calidad y consumo de memoria segun el caso de uso. El modelo base esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales significativas. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada: la model card del cuantizador se centra en los aspectos de empaquetado y no aporta detalles tecnicos del modelo original.

El contexto de uso esta claramente orientado a tareas de asistencia ligera en ingles, con etiquetas que indican soporte para notas, Markdown y tool-use. No obstante, al tratarse de un modelo de 135M de parametros, sus capacidades de razonamiento complejo, matematicas avanzadas o generacion de codigo sofisticado son necesariamente limitadas en comparacion con modelos de mayor escala. Su principal valor es la eficiencia: puede ejecutarse en CPU y en GPUs de gama baja con un consumo de memoria minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles especificos no disponibles) |
| Parametros totales | 134.515.008 (aprox. 135M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Mark-135M en la informacion proporcionada. Por el numero de parametros (135M) y la nomenclatura, se trata presumiblemente de un transformer decoder-only de escala reducida, similar en categoria a modelos como SmolLM-135M o Qwen2.5-0.5B, aunque no se confirma la estructura exacta (numero de capas, dimensiones de atencion, tipo de activacion, etc.). La model card del cuantizador no incluye datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado.

La innovacion tecnica destacable en este repositorio no reside en el modelo en si, sino en el proceso de cuantizacion: mradermacher ha generado cuantizaciones estaticas (no ponderadas por imatrix) en multiples niveles, desde Q2_K (0,2 GB) hasta f16 (0,4 GB). El autor indica que las cuantizaciones ponderadas/imatrix no estan disponibles por el momento. Las etiquetas del modelo (notes, markdown, tool-use, assistant) sugieren que el modelo base fue ajustado para tareas de asistencia y generacion de documentacion estructurada, aunque no se detalla la metodologia de ajuste.

## Capacidades

- Generacion de texto en ingles para tareas de asistencia general.
- Generacion y formateo de notas y documentos en Markdown, segun las etiquetas del modelo.
- Soporte de tool-use / function calling, indicado en las etiquetas del repositorio.
- Capacidades de asistente conversacional (etiqueta "assistant").
- No se ha confirmado soporte de razonamiento multi-paso, agentes autonomos, vision, audio ni modo de pensamiento (thinking mode).
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No se dispone de informacion sobre soporte de matematicas avanzadas o generacion de codigo.

## Casos de uso

- Generacion de notas tecnicas y documentacion: el modelo puede producir borradores de notas estructuradas en Markdown, aprovechando su ajuste especifico para este formato y su bajo coste de inferencia en entornos con recursos limitados.
- Asistente de documentacion en editores de texto: integrado en un plugin de editor, puede autocompletar secciones de README, comentarios de codigo o apuntes de reunion, con latencia muy baja gracias a sus 135M de parametros.
- Formateo y conversion de texto a Markdown: util para pipelines que transforman texto plano o HTML en Markdown limpio, una tarea acotada que no requiere razonamiento complejo y donde un modelo pequeno es suficiente.
- Tool-use ligero en agentes de automatizacion: el modelo puede invocar funciones simples (por ejemplo, crear una nota, etiquetar un documento) en flujos de automatizacion personal, aunque la fiabilidad en cadenas largas de llamadas no esta documentada.
- Prototipado rapido de asistentes conversacionales: ideal para validar interfaces de chat y flujos de conversacion en fase de desarrollo antes de migrar a modelos mayores, dado su bajo coste de despliegue en CPU o GPU de gama baja.
- Educacion y experimentacion: adecuado para entornos docentes donde se quiere demostrar el funcionamiento de un LLM sin necesidad de infraestructura GPU, ejecutandolo en portatiles con llama.cpp u Ollama.
- Procesamiento por lotes de bajo coste: para tareas de resumen o reescritura de grandes volumenes de notas en ingles, donde el throughput por vatio es prioritario frente a la calidad maxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB (Q2_K, Q3_K_S, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0) y 0,4 GB (f16), segun los tamanos de fichero indicados en la model card.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; el modelo cabe holgadamente en GTX 1050 Ti, RTX 3050, RTX 4060, e incluso en GPUs integradas con memoria compartida.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de los ultimos 10 anos, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers (library_name: transformers).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia de milisegundos por token en CPU moderna y throughput alto en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mark-135M-GGUF | 135M | No disponible | Apache 2.0 | GGUF | Hugging Face |
| SmolLM-135M | 135M | 2.048 tokens (segun model card publica) | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa se limita a categoria y tamano, ya que no hay datos de rendimiento publicados para Mark-135M. SmolLM-135M y Qwen2.5-0.5B son alternativas de la misma familia de modelos ligeros con documentacion publica mas extensa; la eleccion entre ellos dependera de la necesidad de contexto largo (Qwen2.5) o de un tamano minimo (Mark-135M, SmolLM-135M).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse presumiblemente con datos en ingles, es probable que herede sesgos de ese corpus, pero no se confirma.
- Riesgo de alucinacion: alto en un modelo de 135M de parametros, especialmente en tareas de razonamiento o hechos verificables; no se recomienda su uso en produccion para generacion de contenido factual sin revision humana.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada, lo que impide planificar su uso en conversaciones multi-turno largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se mantenga el aviso de licencia y se indique si se han realizado cambios.
- Caveats para produccion: el modelo base carece de documentacion tecnica detallada (arquitectura, datos de entrenamiento, evaluaciones); las cuantizaciones son estaticas, sin versiones ponderadas/imatrix disponibles; el numero de descargas y likes es cero en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mark-135M-GGUF
- Modelo base: https://huggingface.co/gszauer/Mark-135M
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mark-135M-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
