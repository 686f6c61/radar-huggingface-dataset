# jackjdjdhdh/Qwen3-8B

## Resumen

Qwen3-8B es un modelo de lenguaje causal denso de 8.190.735.360 parámetros (8,2 mil millones, de los cuales 6,95 mil millones son no-embedding) desarrollado por el equipo Qwen de Alibaba. Este repositorio concreto (`jackjdjdhdh/Qwen3-8B`) es una réplica del modelo oficial `Qwen/Qwen3-8B`, construida sobre el checkpoint base `Qwen/Qwen3-8B-Base` y publicada bajo licencia Apache 2.0. Forma parte de la tercera generación de la familia Qwen, que combina modelos densos y de mezcla de expertos (MoE) orientados a razonamiento, seguimiento de instrucciones, capacidades de agente y soporte multilingüe.

La innovación principal de la familia es la capacidad de alternar entre un modo de razonamiento (thinking) y un modo de diálogo directo (non-thinking) dentro de un mismo modelo, controlable mediante el parámetro `enable_thinking` del chat template. Esto permite usar el mismo checkpoint para tareas de lógica compleja, matemáticas y código, o para conversación general de baja latencia, sin necesidad de cargar dos modelos distintos.

El modelo emplea una arquitectura transformer con 36 capas y atención GQA (32 cabezas de consulta y 8 de clave-valor), con una longitud de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN. Está pensado para desarrolladores que necesitan un modelo de tamaño medio, desplegable en hardware asequible, con soporte de tool calling y razonamiento multi-paso, y con integración directa en vLLM, SGLang, llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, atención GQA (32 cabezas Q / 8 KV) |
| Parametros totales | 8.190.735.360 (8,2B); 6,95B no-embedding |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (soporte habitual en llama.cpp/Ollama: GGUF; en transformers: bfloat16/float16) |
| Idiomas soportados | mas de 100 idiomas y dialectos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB); compatible con GGUF via conversiones de terceros |

## Arquitectura y entrenamiento

Qwen3-8B es un transformer causal denso con 36 capas. Usa Grouped Query Attention con 32 cabezas de consulta y 8 de clave-valor, lo que reduce el coste de memoria del KV cache frente a atención multi-cabeza completa. El modelo se distribuye en dos fases: preentrenamiento sobre el checkpoint `Qwen/Qwen3-8B-Base` y post-entrenamiento (instrucción y alineación con preferencias humanas). La model card menciona mejoras en alineación con preferencias humanas, razonamiento, escritura creativa, role-play y seguimiento de instrucciones multi-turno, aunque no detalla el número exacto de tokens de entrenamiento ni la composición del dataset.

La innovación técnica más destacable es el modo dual de razonamiento: el modelo puede generar un bloque de contenido de razonamiento (delimitado por etiquetas think) antes de la respuesta final, o responder directamente. Este comportamiento se controla con `enable_thinking` en `apply_chat_template`, y también está expuesto en las APIs de SGLang y vLLM. Para el modo thinking la model card recomienda `Temperature=0.6`, `TopP=0.95`, `TopK=20`, `MinP=0` y advierte explícitamente contra la decodificación greedy, que puede provocar degradación y repeticiones infinitas. La extensión de contexto a 131.072 tokens se realiza mediante YaRN.

## Capacidades

- Generación de texto y diálogo multi-turno con alineación orientada a preferencias humanas.
- Razonamiento explícito en modo thinking para lógica, matemáticas y código.
- Generación y explicación de código en modo thinking y non-thinking.
- Razonamiento matemático y resolución de problemas de múltiples pasos.
- Soporte de tool calling / function calling en ambos modos (thinking y non-thinking).
- Capacidades de agente: integración con herramientas externas y tareas complejas multi-paso.
- Multilingüe: más de 100 idiomas y dialectos, con instrucciones y traducción.
- Escritura creativa y role-play.
- Conmutación entre modo thinking y non-thinking dentro de un mismo modelo.
- No se menciona soporte de visión ni audio en la información disponible.

## Casos de uso

- Asistente de atención al cliente: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto nativo (131.072 con YaRN), suficiente para hilos largos con historial e información de producto, usando el modo non-thinking para respuestas rápidas.
- Generación de código en producción: con tool calling y modo thinking, puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests o explicación de errores de compilación, invocando herramientas del entorno.
- Agente autónomo con herramientas: en modo thinking puede planificar pasos, llamar APIs externas y razonar sobre resultados intermedios, lo que encaja en orquestadores tipo ReAct o frameworks de agentes.
- Razonamiento matemático y análisis cuantitativo: útil para resolver problemas de varios pasos, verificar cálculos y explicar el razonamiento, con la posibilidad de activar el modo thinking solo cuando la tarea lo requiera.
- Traducción y localización multilingüe: al cubrir más de 100 idiomas, sirve para traducción de documentación técnica, subtítulos o contenido de producto, con instrucciones de estilo por prompt.
- Generación de documentación técnica: a partir de código o especificaciones, el modelo puede redactar READMEs, docstrings y guías, usando el modo non-thinking para reducir latencia en tareas repetitivas.
- Despliegue local en estación de trabajo: al ser un modelo de 8B, puede ejecutarse con cuantización en GPUs de consumo mediante llama.cpp u Ollama para prototipado y asistentes personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog oficial de Qwen3, al repositorio de GitHub y a la documentación para obtener las evaluaciones detalladas, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K u otras.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16/float16: aproximadamente 16-17 GB solo para pesos, más KV cache; se recomienda al menos 24 GB para contexto moderado.
- En cuantización de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB, aunque el KV cache añade overhead según la longitud de contexto.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S o A10G para servicio concurrente con vLLM o SGLang.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con margen limitado, y en RTX 3090/4080 con cuantización; en GPUs de 8-12 GB requiere cuantización agresiva (4 bits) y contexto reducido.
- Opciones de despliegue: transformers (>=4.51.0), vLLM (>=0.8.5), SGLang (>=0.4.6.post1), llama.cpp, Ollama, LM Studio, MLX-LM, KTransformers y text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del backend, la cuantización y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-8B (este repo) | 8,2B (6,95B no-embedding) | 32.768 nativo / 131.072 con YaRN | Apache 2.0 | Modo thinking/non-thinking, tool calling, 100+ idiomas |
| Qwen2.5-7B-Instruct | ~7,6B | 32.768 nativo / 131.072 con YaRN | Apache 2.0 | Generación anterior; sin modo thinking dual |
| Llama 3.1 8B Instruct | 8B | 128.000 | Llama 3.1 Community License | Contexto largo nativo; licencia con restricciones de uso comercial para grandes entidades |
| Mistral 7B Instruct | 7,3B | 32.768 | Apache 2.0 | Modelo más antiguo; sin razonamiento explícito ni tool calling nativo equivalente |

No se dispone de cifras de benchmark en la información proporcionada para comparar rendimiento numérico entre estos modelos.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de error específicas para este checkpoint.
- La decodificación greedy en modo thinking puede degradar el rendimiento y provocar repeticiones sin fin; la model card recomienda muestreo con los parámetros indicados.
- El repositorio `jackjdjdhdh/Qwen3-8B` es una réplica no oficial del modelo de Qwen; conviene verificar la integridad de los pesos frente al repositorio oficial `Qwen/Qwen3-8B` antes de usarlo en producción.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar sesgos presentes en los datos de preentrenamiento de la familia Qwen.
- Limitaciones de contexto: por encima de 32.768 tokens es necesario configurar YaRN; sin él, el rendimiento decae fuera de la ventana nativa.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el enlace de licencia oficial del modelo base para confirmar términos y atribuciones.
- El modelo no incluye visión ni audio según la información disponible; no debe usarse para tareas multimodales.
- El rendimiento multilingüe puede variar entre idiomas; la model card afirma soporte de más de 100 idiomas, pero no detalla métricas por idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jackjdjdhdh/Qwen3-8B
- Modelo oficial de referencia: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
