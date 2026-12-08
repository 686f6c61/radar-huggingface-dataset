# 114514nsyg/Qwen3-8B

## Resumen

Qwen3-8B es un modelo de lenguaje causal de tipo dense (no MoE) desarrollado por el equipo Qwen de Alibaba, publicado originalmente bajo licencia Apache 2.0. Esta ficha describe la réplica alojada por el usuario 114514nsyg en Hugging Face, que constituye un fine-tune del modelo base Qwen/Qwen3-8B-Base y conserva la misma arquitectura y licencia que el modelo original. Con 8.190.735.360 parámetros totales (6,95B no-embedding) y 36 capas, se posiciona en la gama media de la familia Qwen3, ofreciendo un equilibrio entre capacidad de razonamiento y requisitos de hardware.

La característica diferencial de la familia Qwen3 es el soporte de conmutación entre modo de razonamiento (thinking) y modo directo (non-thinking) dentro de un mismo modelo, controlable mediante el parámetro `enable_thinking` en la plantilla de chat. Esto permite usar el mismo checkpoint tanto para tareas de lógica compleja, matemáticas y código como para diálogo general de baja latencia, sin necesidad de cargar dos modelos distintos.

El modelo soporta de forma nativa 32.768 tokens de contexto, ampliables a 131.072 mediante escalado YaRN, y está orientado a generación de texto, instrucciones, agentes con tool calling y soporte multilingüe de más de 100 idiomas. La réplica aquí descrita no presenta descargas ni interacciones en el momento de la consulta y no incluye información adicional sobre el proceso de fine-tune aplicado respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (dense) |
| Parametros totales | 8.190.735.360 (8,2B); 6,95B no-embedding |
| Parametros activos | no aplica (modelo dense, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (safetensors en el repo; soporte de GGUF via llama.cpp/Ollama segun la model card) |
| Idiomas soportados | mas de 100 idiomas y dialectos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal decoder-only con 36 capas y atención con Grouped Query Attention (GQA): 32 cabezas para queries y 8 para keys/values, lo que reduce el coste de memoria del KV cache en inferencia. Al ser un modelo dense de 8,2B parámetros, activa todos sus pesos en cada token generado, a diferencia de las variantes MoE de la familia. El contexto nativo es de 32.768 tokens y puede extenderse hasta 131.072 mediante YaRN, técnica de interpolación de posiciones que requiere configuración explícita en el tokenizador y en el motor de inferencia.

Según la model card, el modelo pasa por fases de preentrenamiento y post-entrenamiento (pretraining & post-training), e incorpora alineación con preferencias humanas orientada a escritura creativa, role-play, diálogo multi-turno y seguimiento de instrucciones. La familia Qwen3 se entrena con un volumen extenso de tokens y refuerza capacidades de razonamiento, agentes y multilingüismo, aunque la model card no detalla el número exacto de tokens ni la composición del dataset. La innovación técnica principal es la conmutación entre modo thinking y non-thinking dentro del mismo modelo, con etiquetas think para delimitar el contenido de razonamiento. Para el modo thinking se recomienda temperatura 0,6, TopP 0,95, TopK 20 y MinP 0, evitando decodificación greedy por riesgo de repeticiones.

## Capacidades

- Generación de texto y diálogo multi-turno con alineación a preferencias humanas.
- Razonamiento complejo en modo thinking: matemáticas, lógica y código.
- Modo non-thinking para respuestas rápidas y diálogo general de baja latencia.
- Generación de código y soporte de instrucciones técnicas.
- Tool calling / function calling en ambos modos (thinking y non-thinking).
- Capacidades de agente y razonamiento multi-paso para tareas con herramientas externas.
- Soporte multilingüe de más de 100 idiomas y dialectos, con traducción e instrucciones multilingües.
- Escritura creativa y role-play.
- Contexto largo de hasta 131.072 tokens con YaRN.
- Etiquetas think para separar el razonamiento de la respuesta final, parseables por el motor de inferencia.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto nativo, suficiente para historiales largos y base de conocimiento inyectada, usando el modo non-thinking para minimizar latencia.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o explicación de errores, activando el modo thinking cuando la tarea requiera razonamiento.
- Asistentes de razonamiento matemático: con el modo thinking y los parámetros de muestreo recomendados, es adecuado para resolución paso a paso de problemas y verificación de resultados.
- Agentes autónomos con herramientas: la model card destaca su rendimiento en tareas de agente con integración precisa de herramientas externas, útil para orquestación de APIs, consultas a bases de datos y flujos multi-paso.
- Traducción y atención multilingüe: con más de 100 idiomas soportados, sirve para localización de contenido y soporte en múltiples lenguas desde un único despliegue.
- Procesamiento de documentos largos: mediante YaRN y 131.072 tokens, puede resumir contratos, informes o expedientes extensos en una sola pasada.
- Escritura creativa y role-play: la alineación orientada a preferencias humanas lo hace adecuado para generación de contenido narrativo y personajes conversacionales.
- Despliegue en infraestructura propia: al ser Apache 2.0 y 8,2B, permite servir una API compatible con OpenAI mediante vLLM o SGLang en hardware de gama media-alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog, GitHub y documentación oficiales de Qwen3 para consultar la evaluación comparativa, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para pesos, más KV cache y overhead; se recomienda 24 GB o más para contexto largo.
- Cuantización a 8 bits: en torno a 8-9 GB de pesos, viable en GPUs consumer de 12-16 GB.
- Cuantización a 4 bits: en torno a 4-5 GB de pesos, viable en GPUs consumer de 8 GB con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 para serving de alta concurrencia; RTX 4090 (24 GB) para FP16 con contexto limitado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU consumer: sí, en RTX 4090 en BF16 con contexto moderado y en GPUs de 8-16 GB con cuantización 4/8 bits.
- Opciones de despliegue: vLLM >= 0.8.5, SGLang >= 0.4.6.post1, llama.cpp, Ollama, LM Studio, MLX-LM, KTransformers y text-generation-inference (etiqueta del repo).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a la documentación oficial para métricas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-8B (esta replica) | 8,2B dense | 32.768 nativo / 131.072 con YaRN | Apache 2.0 | Fine-tune de Qwen/Qwen3-8B-Base; sin descargas ni benchmarks propios publicados |
| Qwen/Qwen3-8B (original) | 8,2B dense | 32.768 nativo / 131.072 con YaRN | Apache 2.0 | Modelo de referencia de Alibaba; benchmarks publicados en blog y GitHub oficiales |
| Qwen3-4B | ~4B dense | 32.768 nativo / 131.072 con YaRN | Apache 2.0 | Menor huella de VRAM, menor capacidad de razonamiento |
| Qwen3-14B | ~14B dense | 32.768 nativo / 131.072 con YaRN | Apache 2.0 | Mayor capacidad a costa de más VRAM |

La comparativa se limita a la familia Qwen3 porque la información proporcionada no incluye datos de benchmarks que permitan contrastar con modelos de otros fabricantes. No disponible para métricas de rendimiento comparadas.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos específicos; al ser un modelo entrenado con datos web a gran escala, es esperable heredar sesgos sociales y culturales, aunque no se cuantifican en la información disponible.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de factualidad para esta réplica concreta.
- Limitaciones de contexto: el contexto nativo es de 32.768 tokens; superar esa cifra requiere configuración YaRN y puede degradar la calidad si no se ajusta correctamente.
- Modo thinking: la model card advierte de no usar decodificación greedy en modo thinking por riesgo de degradación y repeticiones infinitas; deben respetarse los parámetros de muestreo recomendados.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar el archivo LICENSE enlazado en la model card original de Qwen.
- Réplica sin validación: el repositorio no presenta descargas ni interacciones, y no se documenta el proceso de fine-tune ni evaluaciones propias; para producción se recomienda partir del modelo oficial Qwen/Qwen3-8B salvo que se valide esta variante.
- Idiomas: aunque se declaran más de 100 idiomas, el rendimiento puede variar notablemente entre lenguas de altos y bajos recursos.
- Fecha de creación del repo (2026-12-08) posterior a la información de referencia del modelo original; conviene comprobar la integridad de los pesos antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/114514nsyg/Qwen3-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Modelo original Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Blog oficial Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Documentación SGLang (modos thinking/non-thinking): https://qwen.readthedocs.io/en/latest/deployment/sglang.html#thinking-non-thinking-modes
- Documentación vLLM (modos thinking/non-thinking): https://qwen.readthedocs.io/en/latest/deployment/vllm.html#thinking-non-thinking-modes
- Chat Qwen: https://chat.qwen.ai/
- Paper referenciado en tags (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado en tags (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
