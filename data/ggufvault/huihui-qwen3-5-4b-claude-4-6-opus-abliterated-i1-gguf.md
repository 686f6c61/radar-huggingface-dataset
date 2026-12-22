# ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF

## Resumen

Esta ficha corresponde a `ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF`, una cuantizacion en formato GGUF (perfil `IQ4_XS`, generada con llama.cpp e iMatrix) del modelo `huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated`, a su vez derivado de `Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled`. Se trata de un modelo denso de la familia Qwen 3.5 con aproximadamente 4,66 mil millones de parametros (4.326.350.848 segun los metadatos del Hub), disenado para generacion de texto con capacidades de razonamiento y modo "thinking", y con la particularidad de haber sido sometido a un proceso de *abliteration* que elimina las capas de rechazo del modelo original.

La relevancia de esta publicacion es practica: empaqueta el modelo en archivos GGUF listos para ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. El perfil de cuantizacion `i1` (iMatrix) aplica cuantizacion no lineal compacta con proteccion en tensores de salida y embeddings en `Q8_0`, lo que busca preservar calidad respecto a los K-quants estaticos clasicos.

El modelo combina tres capas de intervencion: destilacion de razonamiento desde Claude 4.6 Opus (segun la nomenclatura del autor), abliteration para eliminar rechazos y cuantizacion IQ4_XS. Es un modelo de nicho, orientado a usuarios que priorizan ejecucion local, bajo consumo de VRAM y ausencia de filtros de contenido, no a entornos regulados o de produccion con requisitos de conformidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, clase `Qwen3_5ForConditionalGeneration` (según la model card; los tags también indican `image-text-to-text`) |
| Parametros totales | 4,66B (badge de la model card); 4.326.350.848 en metadatos del Hub |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_XS` con proteccion `Q8_0` en tensores de salida y embeddings; K-quants estaticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) en repositorio separado |
| Idiomas soportados | no disponible (metadatos sin listado; la plantilla ChatML y el linaje Qwen sugieren multilingue, pero no se documenta) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 2,8 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), Jinja2 embebida, 4.047 caracteres |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Metodo de cuantizacion | iMatrix (`i1`), perfil `kaggle_27b_q8`, corpus de calibracion `bartowski_v6` |
| Repositorio base | `huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated` |
| Linaje upstream | `Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled` |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `Qwen3_5ForConditionalGeneration`, es decir, la clase de modelo condicional de la familia Qwen 3.5, con un backbone transformer denso de ~4,66B parametros. Los tags incluyen `image-text-to-text` y `Dense`, lo que sugiere que el modelo base Qwen 3.5 podria tener capacidad multimodal de entrada imagen-texto, aunque la model card de esta cuantizacion no documenta detalles de la torre de vision ni del proyector. Tampoco se especifica la longitud de contexto nativa ni la configuracion de atencion (GQA, RoPE, etc.).

El entrenamiento se describe en tres etapas encadenadas: (1) destilacion de razonamiento desde Claude 4.6 Opus sobre Qwen3.5-4B, segun el nombre del modelo upstream de Jackrong; (2) abliteration aplicada por huihui-ai para eliminar direcciones de rechazo en el espacio de activaciones; y (3) cuantizacion IQ4_XS con iMatrix por ggufvault. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de destilacion, ni si hubo etapas de RLHF o DPO. La calibracion de la cuantizacion si esta detallada: corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo declarado de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo.

La innovacion tecnica destacable de esta publicacion es el perfil de cuantizacion `i1`: cuantizacion no lineal `IQ*` con proteccion `Q8_0` en los tensores de salida y de embeddings, lo que reduce la degradacion tipica de los K-quants de 4 bits en modelos pequenos. La plantilla Jinja2 embebida soporta tool calling con etiquetas XML `<tools>` y `<tool_call>`, y un mecanismo de `multi_step_tool` para encadenar llamadas a herramientas.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y soporte de system prompt.
- Razonamiento con modo "thinking" (chain-of-thought), heredado de la destilacion de Claude 4.6 Opus; la plantilla se describe como "Thinking-Ready".
- Tool calling / function calling estructurado mediante etiquetas `<tool_call>` con JSON de nombre y argumentos.
- Razonamiento multi-paso con soporte de tool responses encadenadas (`<tool_response>`).
- Generacion de codigo, reforzada por la inclusion de `python_code_instructions_18k_alpaca` en el corpus de calibracion.
- Razonamiento matematico, reforzado por `openai/gsm8k` en la calibracion.
- Capacidad multimodal de entrada imagen-texto segun los tags (`image-text-to-text`), no documentada en detalle en la model card.
- Comportamiento sin filtros de rechazo (abliterated / uncensored), por diseno del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local sin conexion: el modelo cabe en un repositorio de 2,8 GB y se ejecuta con Ollama o LM Studio en un portatil con GPU consumer, lo que permite un asistente conversacional privado sin enviar datos a la nube.
- Generacion de codigo en entornos aislados: la plantilla soporta tool calling y el modelo ha sido calibrado con instrucciones de codigo Python, por lo que puede integrarse en pipelines locales de autocompletado o generacion de scripts sin exponer el codigo a APIs externas.
- Razonamiento matematico paso a paso: el modo thinking y la calibracion con GSM8K lo hacen adecuado para resolver problemas aritmeticos y algebraicos con traza intermedia visible al usuario.
- Agentes multi-paso con herramientas: el soporte de `<tool_call>` y `<tool_response>` permite construir agentes que consulten APIs locales, ejecuten funciones y encadenen resultados en una misma conversacion.
- Evaluacion de seguridad y red-teaming: al ser un modelo abliterated, es util como referencia para estudiar como la eliminacion de direcciones de rechazo afecta a la tasa de respuestas daninas, en entornos de investigacion controlados.
- Prototipado de asistentes con contexto de sistema personalizado: la plantilla ChatML y el system prompt permiten definir roles y restricciones por aplicacion, util para demos y pruebas de concepto.
- Analisis de documentos con entrada imagen-texto (si se confirma la capacidad multimodal): extraccion de informacion de capturas o diagramas en un flujo local, aunque la model card no detalla el soporte.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible provienen del modelo upstream `Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled`, antes de la cuantizacion:

| Benchmark | Baseline (4B) | Distilled (4B) |
|---|---|---|
| GPQA Diamond (0-shot) | 33,82 | 38,88 |
| AI2 ARC-Challenge (25-shot) | 64,59 | 66,38 |

No se han publicado resultados de benchmarks especificos para la version abliterated ni para la cuantizacion IQ4_XS en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de tool calling para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `IQ4_XS` ocupa aproximadamente 2,8 GB en disco; en ejecucion, con overhead de contexto y KV cache, se estima un consumo de 3,5-4,5 GB de VRAM para contextos moderados (estimacion propia, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM, como RTX 3060 6GB, RTX 4060 8GB, RTX 4070, RTX 4090; tambien funciona en Apple Silicon con Metal y en CPU con llama.cpp.
- Cabe en GPU consumer: si, en la mayoria de GPU consumer con 6 GB o mas; en CPU funciona con throughput reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); tambien es compatible con endpoints tipo OpenAI segun el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Requisito de runtime: llama.cpp con soporte de plantilla Jinja (`--jinja`) para el tool calling correcto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF | 4,66B | no disponible | apache-2.0 | GGUF IQ4_XS | Abliterated, thinking, tool calling |
| ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF | 4,66B | no disponible | apache-2.0 | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo, cuantizacion estatica clasica |
| huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated | 4,66B | no disponible | apache-2.0 | safetensors (presumible) | Modelo base sin cuantizar |
| Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled | 4,66B | no disponible | no disponible | no disponible | Modelo destilado sin abliteration |

La comparativa con alternativas de otros autores (por ejemplo, Llama 3.2 3B, Gemma 3 4B o Phi-4-mini) no esta disponible en la informacion proporcionada; no se han publicado datos que permitan una comparacion directa de rendimiento.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o eticamente problematica sin filtros; no es apto para entornos de produccion con requisitos de conformidad o moderacion automatica.
- Riesgo de alucinacion: como todo modelo de 4B parametros, la tasa de alucinacion es alta en tareas de conocimiento factual; los benchmarks disponibles (GPQA Diamond 38,88) indican un rendimiento modesto en razonamiento experto.
- La cuantizacion IQ4_XS introduce perdida adicional de calidad respecto al modelo en safetensors; no hay evaluacion publicada del impacto de la cuantizacion en este modelo concreto.
- No se documenta la longitud de contexto nativa ni el comportamiento mas alla de la ventana de contexto; en produccion conviene validar el contexto efectivo antes de desplegar.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y el linaje de destilacion pueden tener condiciones adicionales no reflejadas en esta ficha; conviene revisar las licencias de `huihui-ai` y `Jackrong`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-22); no hay evidencia de uso en produccion ni de validacion por la comunidad.
- La plantilla Jinja2 embebida es extensa (4.047 caracteres) y requiere un runtime con soporte Jinja (`--jinja` en llama.cpp); sin el, el tool calling puede fallar.
- La capacidad multimodal (`image-text-to-text`) aparece en los tags pero no se documenta en la model card; no debe asumirse su funcionamiento sin pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated
- Linaje upstream (Jackrong): https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
