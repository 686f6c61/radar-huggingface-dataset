# mradermacher/Dragan-4B-Croatian-Qwen3.5-GGUF

## Resumen

Dragan-4B-Croatian-Qwen3.5-GGUF es la version cuantizada en formato GGUF del modelo Dragan-4B-Croatian-Qwen3.5, un modelo de lenguaje de 4.326 millones de parametros (aproximadamente 4,3B) afinado para croata y construido sobre la arquitectura Qwen 3.5. Lo publica el usuario mradermacher, que genera cuantizaciones estaticas a partir del modelo base de xtools-at, y esta pensado para su uso en entornos de inferencia local mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF.

El modelo se presenta como un ajuste supervisado (SFT) orientado a razonamiento, generacion de codigo, uso de herramientas y conversacion, con etiquetas que indican que ha sido destilado a partir de trazas de modelos mayores (DeepSeek V4, Claude Opus 4.6 y 4.7) y marcado como "uncensored" o "decensored". Su interes principal radica en cubrir un nicho poco atendido, el croata, con un tamano que cabe en GPU de consumo y con soporte multilingue declarado para croata, ingles, chino, espanol, ruso y japones.

La relevancia actual es doble: por un lado, ofrece una alternativa ligera para aplicaciones en croata sin depender de modelos de 70B; por otro, el repositorio incluye ficheros multimodales (mmproj) y una amplia matriz de cuantizaciones (de Q2_K a f16) que facilitan el despliegue en hardware muy diverso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen 3.5 (familia Qwen3.5), no disponible el detalle exacto de capas y atencion |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 para multimodal; existe una variante i1-GGUF con cuantizaciones ponderadas/imatrix |
| Idiomas soportados | hr (croata), en, zh, es, ru, ja |
| Licencia | other (no se especifican los terminos concretos en la informacion disponible) |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en transformers/safetensors presumiblemente, no confirmado |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen 3.5, un transformer decoder-only, aunque la model card no detalla el numero de capas, cabezas de atencion ni si emplea mecanismos especificos como atencion lineal o decodificacion especulativa. El modelo base, xtools-at/Dragan-4B-Croatian-Qwen3.5, ha sido ajustado mediante SFT sobre una mezcla de datasets que incluyen datos sinteticos de razonamiento en croata (xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x, croguana/hy4-croatian-synthetic-v1), instrucciones de Wikipedia croata (croguana/hr-wiki-instruct), NER conversacional (croguana/hr-ner-chat), aritmetica (croguana/hr-arithmetic) y trazas de destilacion de modelos mayores (Jackrong/DeepSeek-V4-Distill-8000x, Jackrong/Claude-opus-4.6-TraceInversion-9000x, Jackrong/Claude-opus-4.7-TraceInversion-5000x, lambda/hermes-agent-reasoning-traces).

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas "uncensored", "decensored" y "heretic" sugieren que el ajuste ha eliminado o reducido filtros de seguridad del modelo original, pero no se documenta el procedimiento. La presencia de ficheros mmproj indica que el modelo base admite entrada multimodal (vision), aunque no se detalla el codificador visual empleado.

## Capacidades

- Generacion de texto conversacional multi-turno en croata y en los demas idiomas declarados (en, zh, es, ru, ja).
- Razonamiento paso a paso, con etiquetas think segun las etiquetas del repositorio y las trazas de destilacion incluidas en el entrenamiento.
- Generacion de codigo, segun las etiquetas "coding" y los datasets de trazas de modelos mayores.
- Uso de herramientas y function calling (etiqueta "tool-use" y dataset lambda/hermes-agent-reasoning-traces).
- Capacidades de agente y razonamiento multi-paso, inferidas del entrenamiento con trazas de agentes.
- Capacidad multimodal (vision) indicada por la presencia de ficheros mmproj-Q8_0 y mmproj-f16, aunque no se detalla que tareas visuales cubre.
- Aritmetica basica y extraccion de entidades nombradas en croata, por los datasets croguana/hr-arithmetic y croguana/hr-ner-chat.
- Comportamiento "uncensored"/"decensored": el modelo no aplica los filtros de rechazo habituales, lo que amplia su rango de respuestas pero incrementa el riesgo de contenido inapropiado.

## Casos de uso

- Atencion al cliente en croata: el modelo puede gestionar conversaciones multi-turno en croata con un tamano de 4,3B que permite desplegarlo en una unica GPU de consumo; es adecuado para pymes croatas que necesitan un asistente local sin coste por token.
- Generacion de codigo asistida en entornos de desarrollo: gracias al entrenamiento con trazas de modelos mayores y la etiqueta "coding", puede integrarse en editores o pipelines de CI/CD para autocompletar, explicar o revisar codigo, aunque su tamano limita la calidad frente a modelos de 30B o superiores.
- Agentes con tool calling: el soporte de function calling y el entrenamiento con trazas de agentes (hermes-agent-reasoning-traces) permiten construir agentes que consulten APIs, bases de datos o herramientas externas en flujos multi-paso.
- Procesamiento de documentacion en croata: con los datasets de Wikipedia croata y NER conversacional, es util para resumir, extraer entidades y responder preguntas sobre textos en croata.
- Razonamiento matematico y aritmetico basico: el dataset croguana/hr-arithmetic lo hace apto para tutoria o resolucion de problemas aritmeticos sencillos en croata, con la cautela de que no se han publicado benchmarks que confirmen su precision.
- Despliegue en edge o entornos sin conexion: las cuantizaciones Q4_K_M (2,9 GB) y Q5_K_M (3,3 GB) caben en GPUs de 8 GB o incluso en CPU con llama.cpp, lo que permite usar el modelo en portatiles o dispositivos sin acceso a la nube.
- Analisis de imagenes (si se usa con los ficheros mmproj): la variante multimodal permite describir o responder preguntas sobre imagenes, aunque no se documenta el rendimiento en esta tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (Q2_K) y 4,7 GB (Q8_0) para los pesos cuantizados; con f16 se necesitan aproximadamente 8,8 GB. A esto hay que sumar la memoria para la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM es suficiente para Q4_K_M o Q5_K_M; para Q8_0 se recomienda 8 GB o mas. En gamas profesionales, A100, H100 o L40S permiten mayor throughput y contextos mas largos, pero no son necesarias.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; en GPUs de 8 GB (RTX 3070, RTX 4060) funciona con Q4_K_M o Q5_K_M dejando margen para la cache KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el repositorio tambien es compatible con endpoints (etiqueta "endpoints_compatible") y con la libreria transformers para el modelo base.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Dragan-4B-Croatian-Qwen3.5-GGUF | 4,3B | no disponible | hr, en, zh, es, ru, ja | other | GGUF |
| Qwen3.5 base (familia) | no disponible | no disponible | multilingue | no disponible | safetensors/GGUF |
| Modelos croatas de 7B (p. ej. variantes de Llama/Mistral ajustadas) | 7B aprox. | no disponible | hr, en | variable | GGUF/safetensors |

No se dispone de datos de benchmarks ni de comparativas publicadas que permitan establecer una comparacion cuantitativa con alternativas. La comparativa se limita a parametros y disponibilidad; el rendimiento relativo no puede evaluarse con la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero el entrenamiento con datos sinteticos y trazas de modelos mayores puede heredar sesgos de esos modelos; el etiquetado "uncensored" implica que no se han aplicado salvaguardas de contenido.
- Riesgo de alucinacion: al ser un modelo de 4,3B ajustado con datos sinteticos, es probable que alucine en tareas de conocimiento factual, especialmente fuera del croata y el ingles; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte de espanol, ruso, chino y japones es declarado pero no verificado, y el entrenamiento se centra en croata.
- Restricciones de licencia: la licencia es "other" y no se especifican los terminos; antes de un uso comercial es imprescindible consultar la licencia del modelo base (xtools-at/Dragan-4B-Croatian-Qwen3.5) y de la familia Qwen 3.5.
- Caveats para produccion: el modelo no tiene benchmarks publicados, por lo que no se recomienda su uso en produccion sin una evaluacion propia; la naturaleza "uncensored" puede incumplir politicas de contenido en entornos corporativos; y el repositorio ocupa 41,3 GB por la multiplicidad de cuantizaciones, lo que exige seleccionar cuidadosamente el fichero a descargar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Dragan-4B-Croatian-Qwen3.5-GGUF
- Modelo base: https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Dragan-4B-Croatian-Qwen3.5-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Dragan-4B-Croatian-Qwen3.5-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Datasets citados: https://huggingface.co/datasets/xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x, https://huggingface.co/datasets/croguana/hy4-croatian-synthetic-v1, https://huggingface.co/datasets/croguana/hr-wiki-instruct, https://huggingface.co/datasets/croguana/hr-ner-chat, https://huggingface.co/datasets/croguana/hr-arithmetic, https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x, https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x, https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x, https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
