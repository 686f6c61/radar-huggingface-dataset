# ExclusiveMoviesOfficial/Qwen3-8B

## Resumen

Qwen3-8B es un modelo de lenguaje causal de 8.190.735.360 parámetros (aproximadamente 8,2B, de los cuales 6,95B son no-embedding) desarrollado por el equipo Qwen (Alibaba). Se trata de la generación Qwen3, que combina modelos densos y de mezcla de expertos (MoE), y está entrenado a partir de Qwen3-8B-Base. El modelo resuelve el problema de equilibrar razonamiento complejo y diálogo eficiente mediante un mecanismo de conmutación entre modo "thinking" (pensamiento extendido para lógica, matemáticas y código) y modo "non-thinking" (conversación general de baja latencia) dentro de un único modelo.

Con 36 capas, atención con GQA (32 cabezas de consulta y 8 de clave/valor) y una longitud de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN, Qwen3-8B está orientado a despliegue en producción con soporte de tool calling, capacidades de agente y más de 100 idiomas y dialectos. Su relevancia actual radica en que ofrece razonamiento de nivel QwQ-32B en un tamaño de 8B desplegable en GPU de consumo, bajo licencia Apache 2.0.

La ficha corresponde a la réplica publicada por el usuario ExclusiveMoviesOfficial (ID `ExclusiveMoviesOfficial/Qwen3-8B`), un finetune de Qwen/Qwen3-8B-Base con 43 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 Q / 8 KV) |
| Parametros totales | 8.190.735.360 (8,2B); 6,95B no-embedding |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | 100+ idiomas y dialectos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 16,4 GB) |

## Arquitectura y entrenamiento

Qwen3-8B es un transformer causal denso con 36 capas y atención con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor), lo que reduce el coste de memoria KV respecto a atención multi-cabeza completa. El modelo se entrenó en dos fases: pretraining y post-training, partiendo de la base Qwen/Qwen3-8B-Base. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset.

La innovación principal es la conmutación sin fricción entre modo thinking y non-thinking dentro del mismo modelo, controlada mediante el parámetro `enable_thinking` en `tokenizer.apply_chat_template`. En modo thinking, el modelo genera contenido de razonamiento delimitado por etiquetas think antes de la respuesta final. La model card recomienda para modo thinking `Temperature=0.6`, `TopP=0.95`, `TopK=20`, `MinP=0` y advierte explícitamente contra la decodificación greedy por riesgo de repeticiones infinitas. No se especifica en la información disponible si se emplearon RLHF, DPO u otras técnicas de alineación, aunque la model card menciona "superior human preference alignment".

## Capacidades

- Generación de texto conversacional multi-turno con alineación de preferencias humanas.
- Razonamiento complejo en modo thinking (lógica, matemáticas, código).
- Conmutación entre modo thinking y non-thinking dentro del mismo modelo.
- Generación de código y razonamiento sobre código.
- Tool calling / function calling en ambos modos (thinking y non-thinking).
- Capacidades de agente y razonamiento multi-paso con integración de herramientas externas.
- Soporte multilingüe de instrucciones y traducción en más de 100 idiomas y dialectos.
- Escritura creativa, role-playing y seguimiento de instrucciones.
- Contexto largo de hasta 32.768 tokens nativos, ampliable a 131.072 con YaRN.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto nativo, suficiente para historiales extensos y documentación de soporte, con modo non-thinking para respuestas de baja latencia.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y explicación de cambios, activando modo thinking para tareas de depuración compleja.
- Agentes autónomos con herramientas externas: la model card destaca su rendimiento en tareas de agente complejas entre modelos open source, permitiendo orquestar llamadas a APIs en modo thinking o non-thinking según la latencia requerida.
- Razonamiento matemático y análisis: el modo thinking mejora el rendimiento en matemáticas y razonamiento lógico, adecuado para asistencia en análisis cuantitativo y resolución de problemas paso a paso.
- Traducción y procesamiento multilingüe: con soporte de más de 100 idiomas y dialectos, sirve para pipelines de traducción y atención multilingüe sin modelos adicionales.
- Asistente de escritura y role-playing: la alineación de preferencias humanas y el entrenamiento en escritura creativa lo hacen apto para generación de contenido editorial y personajes conversacionales.
- Despliegue en entornos con recursos limitados: al ser un modelo denso de 8B, puede servirse en una única GPU de consumo con cuantización, cubriendo casos de uso de razonamiento local sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen (https://qwenlm.github.io/blog/qwen3/) para obtener las evaluaciones detalladas, pero los números concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 16,4 GB en safetensors (probablemente FP16/BF16), por lo que se requiere aproximadamente 16-18 GB de VRAM para cargar los pesos en precisión completa, más memoria para el contexto KV.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o más para precisión completa; RTX 4090 (24 GB) es suficiente para FP16/BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en precisión completa; en GPUs de 8-12 GB requiere cuantización (no se detallan los tipos de cuantización en la información disponible).
- Opciones de despliegue: vLLM (>=0.8.5, con `--enable-reasoning --reasoning-parser deepseek_r1`), SGLang (>=0.4.6.post1, con `--reasoning-parser qwen3`), Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-8B (este) | 8,2B (6,95B no-embedding) | 32.768 nativo / 131.072 con YaRN | Apache 2.0 | Modo thinking/non-thinking conmutable, agentes, 100+ idiomas |
| Qwen2.5-7B-Instruct | ~7,6B | 32.768 (ampliable a 131.072) | Apache 2.0 | Generación anterior, sin modo thinking conmutable |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community License | Contexto largo nativo, licencia con restricciones para uso comercial en algunos casos |
| QwQ-32B | 32B | 32.768 | Apache 2.0 | Modelo de razonamiento de mayor tamaño; Qwen3-8B lo supera en modo thinking segun la model card |

## Limitaciones y advertencias

- La model card advierte explícitamente contra la decodificación greedy en modo thinking, que puede provocar degradación de rendimiento y repeticiones infinitas; se recomienda usar los parámetros de muestreo indicados.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas concretas en la información disponible.
- La información sobre sesgos conocidos no está disponible en la model card proporcionada.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero la réplica publicada por ExclusiveMoviesOfficial es un finetune de terceros y no se documentan sus datos de entrenamiento ni posibles sesgos introducidos.
- El modelo requiere `transformers>=4.51.0`; con versiones anteriores se produce el error `KeyError: 'qwen3'`.
- La longitud de contexto ampliada a 131.072 tokens requiere configuración explícita de YaRN; el contexto nativo es de 32.768 tokens.
- No se dispone de información sobre el proceso de post-training (RLHF, DPO) ni sobre la composición del dataset, lo que limita la evaluación de riesgos de alineación.
- La réplica tiene muy baja adopción (43 descargas, 0 likes) y no se ha verificado su equivalencia con el modelo oficial Qwen/Qwen3-8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen3-8B
- Modelo oficial Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Licencia oficial: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Paper de referencia (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
