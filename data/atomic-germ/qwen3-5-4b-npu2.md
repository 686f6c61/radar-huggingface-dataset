# Atomic-Germ/Qwen3.5-4B-NPU2

## Resumen

Qwen3.5-4B-NPU2 es una conversión cuantizada del modelo multimodal Qwen3.5-4B (familia Qwen, Alibaba) empaquetada en formato Q4NX para ejecutarse sobre el runtime OpenFlowLM (OFLM) en unidades de procesamiento neuronal (NPU) AMD XDNA. El autor de esta conversión es Atomic-Germ, que parte del GGUF `Qwen3.5-4B-Q4_K_M.gguf` publicado por lmstudio-community para producir un contenedor de 4,00 GB con pesos en Q8_0, Q4_1 y BF16, junto con un fichero separado `vision_weight.q4nx` para la torre visual.

El modelo resuelve un problema de despliegue: permitir inferencia local de un modelo de lenguaje y visión de 4.000 millones de parámetros sobre hardware NPU de AMD en lugar de GPU, reduciendo el consumo energético y liberando la GPU del sistema. No es un GGUF ni un safetensors estándar, sino un formato propietario del runtime OFLM (versión 0.1.0), lo que implica que solo puede ejecutarse con la herramienta `oflm` y el instalador `oflm-add`.

Es relevante en el contexto de la inferencia en el borde (edge) y en equipos con aceleradores NPU integrados, donde las alternativas de cuantización tradicionales (GGUF, AWQ, GPTQ) no están soportadas de forma nativa. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque la madurez del ecosistema OFLM es todavía limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), familia qwen3_5; detalles internos no disponibles |
| Parametros totales | 4B (según el nombre del modelo y el modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4NX con mezcla de Q8_0, Q4_1 y BF16; origen Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.q4nx` (4,00 GB) + `vision_weight.q4nx`; no es GGUF |
| Runtime | OpenFlowLM (OFLM) 0.1.0, sobre NPU AMD XDNA |
| Tamano del repositorio | 9,3 GB |
| Modalidad | Lenguaje y visión (pipeline image-text-to-text) |
| Fecha de conversión | 2026-10-09 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-4B: se sabe que pertenece a la familia qwen3_5, que es un transformer multimodal con torre de visión (etiquetas `qwen3_5`, `qwen3_5_text`, `image-text-to-text`) y que el repositorio incluye un fichero de pesos específico para el modelo visual. No se especifican número de capas, dimensiones ocultas, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Tampoco hay datos sobre el entrenamiento: no se indica el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Lo que sí está documentado es el proceso de conversión: el autor partió del GGUF `Qwen3.5-4B-Q4_K_M.gguf` de lmstudio-community y lo empaquetó con el comando `oflm pack`, generando un contenedor con pesos cuantizados en Q8_0, Q4_1 y BF16 y un fichero `config.json` específico del runtime OFLM. Esta conversión es reproducible para fine-tunes del mismo modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational`.
- Comprensión de imágenes y texto combinados (image-text-to-text), con torre visual empaquetada aparte.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3.5-4B, aunque no se documentan explícitamente en esta ficha.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integración con APIs de tipo OpenAI en el runtime OFLM.
- Plantilla de chat incluida (`chat_template.jinja`), lo que permite formatear conversaciones con roles.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional local en portátiles con NPU AMD XDNA: el modelo se ejecuta sobre la NPU en lugar de la GPU, liberando esta para otras tareas y reduciendo el consumo energético en sesiones de chat prolongadas.
- Procesamiento de documentos con imágenes en el borde: al ser multimodal, puede extraer texto de capturas, diagramas o formularios y responder preguntas sobre ellos sin enviar datos a la nube, algo relevante en entornos con requisitos de privacidad.
- Automatización de atención al cliente en hardware de bajo consumo: con 4B parámetros y cuantización Q4, cabe en equipos modestos y permite desplegar un chatbot multi-turno en kioscos o dispositivos empotrados.
- Prototipado de pipelines image-text-to-text: la plantilla de chat y el formato `config.json` de OFLM permiten integrar el modelo en aplicaciones que combinan visión y lenguaje sin depender de CUDA.
- Evaluación de hardware NPU para investigación: sirve como banco de pruebas para medir latencia y throughput de modelos de 4B en aceleradores AMD XDNA frente a GPU convencionales.
- Fine-tuning y reempaquetado: el comando `oflm pack` documentado permite a un equipo empaquetar sus propios fine-tunes del mismo base en formato Q4NX para desplegarlos en NPU.
- Inferencia en entornos sin GPU dedicada: útil en servidores o estaciones de trabajo donde la GPU está reservada para otras cargas y se quiere aprovechar la NPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA con soporte para el runtime OpenFlowLM 0.1.0; se requiere el fichero `xclbin` correspondiente (el comando de instalación lo toma de `Qwen3.5-4B-NPU2`).
- Pesos cuantizados de 4,00 GB (`model.q4nx`) más el fichero de visión `vision_weight.q4nx`; el repositorio completo ocupa 9,3 GB.
- VRAM estimada: no aplica directamente, ya que el destino es NPU; para una ejecución equivalente en GPU con cuantización Q4 se estimarían en torno a 3-5 GB, aunque este dato no está confirmado en la información disponible.
- GPU recomendadas: no disponible; el modelo está compilado para NPU AMD XDNA, no para CUDA.
- Compatibilidad con GPU de consumo: no disponible; el formato Q4NX no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Opciones de despliegue: exclusivamente el runtime OpenFlowLM mediante `oflm-add` y `oflm run`, con variables `OFLM_CONFIG_PATH` y `OFLM_XCLBIN_PATH`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Runtime | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-4B-NPU2 (este) | 4B | no disponible | Q4NX | OpenFlowLM / NPU AMD XDNA | Apache 2.0 |
| Qwen3.5-4B (base) | 4B | no disponible | safetensors | transformers, vLLM, etc. | Apache 2.0 (según modelo base) |
| Qwen3.5-4B-GGUF (lmstudio-community) | 4B | no disponible | GGUF (Q4_K_M) | llama.cpp, Ollama, LM Studio | Apache 2.0 |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento que permitan contrastarlo con otras familias. La diferencia principal entre las tres variantes es el formato y el runtime: la versión NPU2 solo funciona con OpenFlowLM sobre NPU AMD, mientras que la versión GGUF es portable a CPU y GPU mediante llama.cpp y la versión original en safetensors requiere frameworks de deep learning convencionales.

## Limitaciones y advertencias

- El formato Q4NX es propietario del runtime OpenFlowLM y no es compatible con llama.cpp, Ollama, vLLM, TGI ni transformers estándar, a pesar de que la librería declarada sea `transformers`.
- Dependencia de un ecosistema joven (OFLM 0.1.0) y de hardware específico (NPU AMD XDNA); la disponibilidad de drivers y del fichero `xclbin` puede ser limitada.
- No se documentan sesgos conocidos, pero al derivar de un modelo entrenado con datos web es previsible que herede sesgos sociales y culturales; no hay información específica al respecto.
- Riesgo de alucinación inherente a los modelos de lenguaje de 4B parámetros, especialmente en tareas de razonamiento complejo o matemáticas.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar un rendimiento adecuado en castellano o en conversaciones de contexto largo.
- La cuantización Q4 puede degradar la calidad respecto al modelo original en BF16, especialmente en tareas de código y matemáticas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-4B y del GGUF de origen antes de un despliegue comercial.
- El repositorio tiene muy poca tracción (19 descargas, 0 likes) y no hay benchmarks publicados, por lo que no se recomienda para producción sin una evaluación previa propia.
- La fecha de creación del repositorio (2026-08-22) y la de conversión (2026-10-09) indican un proyecto reciente, con posible inestabilidad en el tooling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atomic-Germ/Qwen3.5-4B-NPU2
- Modelo base referenciado: https://huggingface.co/Atomic-Germ/Qwen3.5-4B-NPU2
- GGUF de origen: https://huggingface.co/lmstudio-community/Qwen3.5-4B-GGUF
- Modelo base original (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio OpenFlowLM referenciado en las etiquetas: https://huggingface.co/OpenFlowLM/Qwen3.5-4B-NPU2
