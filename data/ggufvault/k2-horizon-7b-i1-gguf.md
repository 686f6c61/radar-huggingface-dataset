# ggufvault/K2-Horizon-7B-i1-GGUF

## Resumen

K2-Horizon-7B-i1-GGUF es una colección de cuantizaciones GGUF del modelo IFM/K2-Horizon-7B, publicada por el usuario ggufvault. El modelo base es un transformer denso de 9.000 millones de parámetros (etiquetado comercialmente como "7B") desarrollado por IFM, con una ventana de contexto declarada de 524.288 tokens y una arquitectura propia denominada `K2HorizonForCausalLM` (tipo `k2_horizon`), que requiere código personalizado.

Este repositorio concreto no contiene los pesos originales, sino versiones cuantizadas en formato GGUF con cuantizaciones no lineales de la familia IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp mediante calibración con matriz de importancia (imatrix). El objetivo es permitir la ejecución local del modelo en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, reduciendo el peso en disco y los requisitos de memoria respecto a los pesos en precisión completa.

Su relevancia radica en que ofrece una vía práctica de despliegue en hardware de consumo para un modelo con contexto muy largo y soporte de tool calling, bajo licencia Apache 2.0. No obstante, la información pública disponible es escasa: no se han publicado resultados de benchmarks del modelo base ni detalles del entrenamiento más allá de los nombres de los datasets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, clase `K2HorizonForCausalLM` (tipo `k2_horizon`), con código personalizado |
| Parametros totales | 8.999.178.240 (9,00B segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con imatrix); las K-quants estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien etiquetado como transformers en el Hub) |
| Tamano del repositorio | 17,4 GB |
| Token de parada / EOS | `<|ifm|endoftext|>` |
| Plantilla de chat | Jinja2 embebida en cada GGUF, compatible con `--jinja` |
| Modelo base | IFM/K2-Horizon-7B |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer densa con implementación personalizada (`K2HorizonForCausalLM`), lo que implica que no es compatible con implementaciones estándar sin el código específico del autor. La ventana de contexto declarada alcanza 524.288 tokens, un valor muy por encima de la media para modelos de este tamaño. Los metadatos indican que el modelo es conversacional y que su tokenizador incluye una plantilla de chat Jinja2 extensa (52.156 caracteres) con lógica explícita para validar y renderizar definiciones de herramientas en formatos JSON, XML y Markdown, incluyendo resolución de referencias `$ref` en esquemas.

Sobre el entrenamiento solo se conocen los nombres de los datasets declarados: `IFM/K2-Horizon-Pretrain-Data` y `IFM/K2-Horizon-Midtrain-Data`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Tampoco se han documentado innovaciones técnicas concretas más allá del soporte nativo de tool calling en la plantilla.

En cuanto a la cuantización, este repositorio aplica cuantizaciones IQ no lineales con protección de tensores de salida y embeddings en Q8_0, usando un perfil denominado `sota_protect`. La calibración se realizó con el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, matemáticas con cadena de pensamiento y código), con `--chunks 40` y `--chunk 512`, lo que supone aproximadamente 20.480 tokens de calibración.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Tool calling / function calling con soporte explícito en la plantilla de chat para formatos JSON, XML y XML tipado, tanto en la presentación de herramientas como en la llamada.
- Razonamiento multi-paso y agentes: la plantilla admite esquemas de herramientas con referencias `$ref`, lo que facilita definir APIs complejas.
- Contexto largo de hasta 524.288 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Generación de código y matemáticas: el corpus de calibración incluye instrucciones de código Python y GSM8K, aunque no hay evidencia publicada de rendimiento en estas tareas.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente local de código: el modelo puede ejecutarse con llama.cpp u Ollama en una estación de trabajo y usarse como autocompletado o chat de programación, aprovechando su contexto largo para incluir varios ficheros en el prompt.
- Atención al cliente automatizada: la ventana de 524.288 tokens permite mantener historiales de conversación muy extensos y adjuntar documentación de producto sin truncar, con tool calling para consultar sistemas internos.
- Agentes con herramientas en local: la plantilla de chat valida y renderiza esquemas de herramientas en JSON o XML, lo que permite integrar el modelo en flujos de agentes que llaman a APIs o funciones definidas por el usuario.
- Análisis de documentos largos: resumen, extracción de entidades o preguntas y respuestas sobre contratos, informes o bases de código que superen ampliamente el contexto de modelos de 8K-32K.
- Despliegue en entornos sin conexión: al ser GGUF con licencia Apache 2.0, puede distribuirse en equipos aislados con LM Studio, Jan u Open WebUI sin depender de servicios en la nube.
- Prototipado de pipelines de razonamiento: la combinación de cadena de pensamiento en el corpus de calibración y contexto largo lo hace apto para experimentos de razonamiento multi-paso en investigación, siempre que se validen los resultados.
- Servidor de inferencia ligero: puede servirse con llama.cpp u Ollama en una GPU de consumo para equipos pequeños o entornos de desarrollo compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantización no incluye métricas de MMLU, HumanEval, GSM8K ni de perplejidad, ni comparaciones con el modelo base en precisión completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en el tamaño de los ficheros GGUF (repositorio de 17,4 GB con varias cuantizaciones), las versiones IQ3_M e IQ4_XS deberían situarse aproximadamente entre 4 y 6 GB de pesos, a los que hay que sumar la caché KV, que con contexto de 512K puede ser muy grande.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo cuantizado a 4 bits es apto para GPU de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) si se limita el contexto; para contexto muy largo se recomienda hardware profesional (A100, H100) o cuantizaciones más agresivas.
- Cabe en GPU de consumo: sí, previsiblemente en las cuantizaciones IQ3_M e IQ4_XS con contexto moderado; el contexto completo de 512K requiere mucha más memoria de la que ofrece una GPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card. El repositorio también está etiquetado como compatible con endpoints y con la librería transformers, aunque el formato principal es GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de comparativas publicadas en la información proporcionada. A continuación se comparan únicamente características estructurales con alternativas de tamaño y propósito similares, marcando los campos sin datos como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| K2-Horizon-7B (i1-GGUF) | 9,00B densos | 524.288 | Apache 2.0 | GGUF (IQ) | No disponible |
| Llama 3.1 8B | 8,03B densos | 131.072 | Llama 3.1 Community | GGUF, safetensors | Publicado por Meta |
| Qwen2.5 7B | 7,62B densos | 131.072 | Apache 2.0 | GGUF, safetensors | Publicado por Alibaba |
| Mistral 7B v0.3 | 7,24B densos | 32.768 | Apache 2.0 | GGUF, safetensors | Publicado por Mistral |

La principal diferencia de K2-Horizon-7B frente a estas alternativas es su ventana de contexto declarada, cuatro veces mayor que la de Llama 3.1 8B y Qwen2.5 7B, y su soporte de tool calling integrado en la plantilla. En contra, carece de benchmarks públicos y de un ecosistema de documentación tan amplio.

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos; el rendimiento en otros idiomas no está garantizado.
- No hay benchmarks publicados, por lo que no se puede evaluar su calidad frente a modelos de tamaño similar.
- La arquitectura requiere código personalizado (`custom_code`), lo que puede complicar la integración en algunos runtimes o frameworks que no lo soporten.
- El contexto de 512K es una capacidad declarada, pero no se ha verificado su degradación en contextos muy largos; la memoria necesaria para la caché KV puede ser prohibitiva.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas de error ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0, el modelo base pertenece a IFM y no se detallan restricciones adicionales de uso; conviene revisar la model card del modelo base antes de un despliegue comercial.
- Las cuantizaciones IQ3_M e IQ4_XS introducen pérdida de precisión; para tareas sensibles se recomienda usar las K-quants de mayor bits del repositorio separado.
- El repositorio tiene 0 likes y 730 descargas en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- La plantilla de chat es muy compleja (más de 52.000 caracteres) y puede no ser compatible con todos los clientes que no soporten Jinja2 completo.

## Enlaces

- Repositorio de cuantización: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Repositorio de K-quants estáticas: https://huggingface.co/ggufvault/K2-Horizon-7B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de preentrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
