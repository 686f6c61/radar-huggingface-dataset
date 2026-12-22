# klyce-ai/Quill-500M-Instruct

## Resumen

Quill-500M-Instruct es un modelo de lenguaje conversacional de 505 millones de parámetros desarrollado desde cero por Klyce AI. Se construye sobre el modelo base Quill-500M-Base y se somete a un post-entrenamiento en dos fases: ajuste supervisado (SFT) multi-turno y optimización directa de preferencias (DPO). Su objetivo es ofrecer un asistente ligero capaz de mantener conversaciones naturales, responder a saludos, explicar conceptos y ayudar en tareas básicas de programación.

El modelo emplea una arquitectura LlamaForCausalLM con 31 capas, dimensión oculta de 1024, FFN de 4096 y atención GQA con 16 cabezas de consulta y 4 de clave/valor, además de embeddings compartidos. Con una ventana de contexto de 2048 tokens y formato de chat ChatML, está pensado para despliegues en hardware muy modesto, incluyendo CPU o GPU de consumo, y se distribuye en safetensors BF16, GGUF (Q8_0 y Q4_K_M) y ficheros para Ollama.

Su relevancia actual radica en que demuestra que es posible entrenar desde cero un asistente conversacional funcional con un presupuesto de cómputo reducido, publicando pesos abiertos bajo licencia Apache 2.0 y con cuantizaciones listas para usar en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (31 capas, 1024 de dimensión oculta, FFN 4096, GQA 16Q/4KV, embeddings compartidos) |
| Parametros totales | 504.953.856 (~505M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ficheros Ollama (Modelfile) |

## Arquitectura y entrenamiento

Quill-500M-Instruct es un transformer causal denso de la familia Llama, con 31 capas, dimensión oculta de 1024, capa feed-forward de 4096 y atención con query grouping (16 cabezas de consulta y 4 de clave/valor). Los embeddings de entrada y salida están compartidos, lo que reduce el número total de parámetros. El formato de conversación es ChatML, con los tokens especiales `<|im_start|>` y `<|im_end|>`.

El entrenamiento parte de Quill-500M-Base, entrenado desde cero sobre datos que incluyen smollm-corpus y codeparrot-clean. El post-entrenamiento combina SFT multi-turno sobre smoltalk y ultrachat_200k (con una pérdida de validación de 1.9331) y una fase de DPO sobre ultrafeedback_binarized, que alcanza una precisión de preferencia del 71,9 %. El modelo incluye una identidad explícita como Quill de Klyce AI y se le ha entrenado para no inventar comandos slash ni tool calls ficticios, ni simular acceso a ficheros locales o navegación web.

## Capacidades

- Generación de texto conversacional en inglés con mantenimiento de contexto multi-turno dentro de los 2048 tokens.
- Identidad propia: se presenta como Quill, desarrollado por Klyce AI, y no reclama ser ChatGPT, Gemini, Claude ni otros modelos.
- Respuesta natural a saludos y fórmulas cotidianas (Hi, Hello, Good morning, etc.).
- Asistencia en explicaciones, redacción, brainstorming y preguntas generales de conocimiento.
- Ayuda en programación estándar: explicación de código y preguntas habituales de desarrollo.
- Honestidad declarada sobre límites: no fabrica comandos slash, tool calls ni flags de CLI inexistentes, y no simula ejecutar acciones en el sistema del usuario ni navegar por internet.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en portátil o equipo sin GPU dedicada: gracias a sus ~505M de parámetros y a las cuantizaciones GGUF Q4_K_M y Q8_0, puede ejecutarse con Ollama o llama.cpp en CPU con latencia baja para chats de una sola consulta.
- Chatbot de atención básica en inglés: mantiene conversaciones multi-turno dentro de 2048 tokens, adecuado para saludos, preguntas frecuentes y derivación a un humano cuando el modelo declara no saber.
- Apoyo a la escritura y brainstorming: útil para generar borradores breves, listas de ideas o reformulaciones en inglés en entornos donde no se quiere depender de una API externa.
- Explicación de fragmentos de código en documentación técnica: el modelo se ha entrenado con codeparrot-clean y puede comentar qué hace una función o un snippet sencillo, siempre con verificación humana posterior.
- Prototipado de pipelines de transformers: sirve como modelo de referencia pequeño para probar plantillas ChatML, integración con text-generation-inference o endpoints compatibles.
- Educación y demos de IA: al ser un modelo entrenado desde cero con licencia Apache 2.0, es adecuado para talleres y demostraciones sobre SFT y DPO en modelos compactos.
- Base para experimentos de ajuste fino: al tener un modelo base publicado (Quill-500M-Base) y una versión instruct, permite investigar técnicas de alineación con presupuesto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de entrenamiento: pérdida de validación de 1.9331 en la fase SFT y precisión de preferencia del 71,9 % en DPO.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en BF16 (505M parámetros × 2 bytes más overhead), en torno a 550 MB en GGUF Q8_0 y unos 350 MB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en RTX 3050, RTX 4060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo y también en CPU: al ser un modelo de ~0,5B, es viable en portátiles y equipos sin GPU dedicada.
- Opciones de despliegue: transformers (BF16), llama.cpp (GGUF Q8_0 y Q4_K_M), Ollama (Modelfile incluido), text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una generación interactiva en GPU de consumo y aceptable en CPU con cuantización Q4_K_M, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Quill-500M-Instruct | ~505M | 2.048 | Apache 2.0 | safetensors, GGUF, Ollama | Entrenado desde cero por Klyce AI, SFT + DPO |
| SmolLM2-360M-Instruct | ~360M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar de HuggingFaceTB; no se dispone de comparación de benchmarks en la información proporcionada |
| Qwen2.5-0.5B-Instruct | ~0,5B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo multilingüe de Alibaba; no se dispone de comparación de benchmarks en la información proporcionada |

No se han publicado comparativas de benchmarks entre Quill-500M-Instruct y estos modelos en la información disponible, por lo que la tabla solo refleja datos de tamaño y licencia.

## Limitaciones y advertencias

- Alucinación: al ser un modelo de ~500M entrenado con presupuesto de cómputo modesto, puede cometer errores factuales y perder coherencia en contextos largos.
- Razonamiento matemático: la model card advierte de dificultades en problemas de matemáticas multi-paso.
- Contexto limitado: la ventana es de 2048 tokens, insuficiente para documentos extensos o conversaciones muy largas.
- Idioma: solo inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Sin capacidades de herramientas: no soporta tool calling, function calling ni ejecución de acciones, y está entrenado para no simularlas.
- Sesgos: no se documentan análisis de sesgos; al entrenarse sobre datasets públicos (smollm-corpus, ultrachat_200k, ultrafeedback_binarized), es esperable heredar sesgos de esas fuentes.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero se recomienda verificar el contenido generado antes de llevarlo a producción.
- Verificación obligatoria: la propia model card recomienda revisar información crítica y código antes de ejecutarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klyce-ai/Quill-500M-Instruct
- Modelo base: https://huggingface.co/klyce-ai/Quill-500M-Base
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset ultrafeedback_binarized: https://huggingface.co/datasets/trl-lib/ultrafeedback_binarized
