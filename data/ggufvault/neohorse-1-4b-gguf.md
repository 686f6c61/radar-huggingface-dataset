# ggufvault/NeoHorse-1-4B-GGUF

## Resumen

NeoHorse-1-4B-GGUF es la publicacion cuantizada en formato GGUF del modelo TokenRhythm/NeoHorse-1-4B, un modelo de lenguaje causal de 4,21 mil millones de parametros construido sobre la arquitectura Qwen3_5ForCausalLM (linea `qwen3_5_text`) y derivado de Qwen/Qwen3.5-4B. La cuantizacion corre a cargo de ggufvault y ofrece cuatro variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp.

El modelo esta orientado a generacion de texto conversacional, razonamiento, programacion, uso de herramientas (*tool calling*) y seguimiento de instrucciones en flujos agenticos. Su rasgo mas destacable es la ventana de contexto de 262.144 tokens, muy por encima de lo habitual en modelos de su tamano, lo que permite cargar repositorios completos o historiales largos en memoria local.

La relevancia practica de esta ficha reside en que los ficheros GGUF permiten desplegar un modelo de 4B con contexto de 256K en hardware de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin depender de infraestructura en la nube. La plantilla de chat ChatML (compatible con modo razonamiento) viene embebida en cada GGUF, verificada con 7.756 caracteres copiados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (`qwen3_5_text`), transformer causal denso |
| Parametros totales | 4.205.751.296 (4,21B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); las variantes ponderadas IQ4_NL, IQ4_XS e IQ3_M se publican en un repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el repositorio tambien declara `transformers` como libreria |

Otros datos de la tarjeta: plantilla de chat ChatML embebida en `tokenizer.chat_template`, tokens de parada `<|im_end|>` y `<|im_start|>`, tamano del repositorio de 14,5 GB, 1.153 descargas y fecha de creacion 2026-12-27.

## Arquitectura y entrenamiento

La arquitectura es `Qwen3_5ForCausalLM` dentro de la familia `qwen3_5_text`, un transformer causal denso de 4,21B parametros. La plantilla Jinja2 embebida reconoce marcadores de contenido multimodal (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`) que se usan para contar imagenes y videos en la conversacion, aunque el pipeline declarado del repositorio es unicamente `text-generation`; no se documentan modulos de vision activos en esta version.

La informacion de entrenamiento del modelo base no esta publicada en la tarjeta: no se indica el numero de tokens de preentrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Esta ficha solo documenta la conversion a GGUF mediante K-Quant estaticas, no el entrenamiento original. La tarjeta incrusta una figura de evaluacion del modelo base (`4B_head_fig.jpg`), pero los numeros concretos de esa evaluacion no estan transcritos en el texto disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con prompt en formato ChatML.
- Razonamiento en modo *thinking* (etiquetas think) y modo no razonamiento, segun la plantilla Qwen "Thinking-Ready".
- Generacion de codigo e instrucciones tecnicas, segun la etiqueta `coding` del autor.
- *Tool calling* / *function calling* con el formato de la tarjeta: bloque `# Tools` con el JSON de herramientas y respuesta en `<tool_call>`.
- Flujos agenticos de varios pasos y seguimiento de instrucciones complejas (etiquetas `agentic`, `instruction-following`).
- Contexto extendido de hasta 262.144 tokens para documentos largos y conversaciones extensas.
- Compatibilidad con endpoints y runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Multilinguismo: no disponible (no se declaran idiomas en los metadatos del Hub).

## Casos de uso

- **Asistente conversacional local**: conversaciones multi-turno con contexto de 256K tokens permiten mantener el hilo de sesiones muy largas en un portatil con GPU de 8 GB usando Q4_K_M.
- **Programacion en editor y CLI**: el modelo genera codigo y puede recibir contexto de varios ficheros gracias a la ventana de 262.144 tokens; encaja como backend de asistentes tipo autocompletado o refactorizacion en herramientas de desarrollo.
- **Agentes con uso de herramientas**: la plantilla soporta el bloque `# Tools` y respuestas `<tool_call>`, por lo que se puede encadenar el modelo en un agente que llame a APIs o ejecute consultas de forma local y privada.
- **Procesamiento de documentos largos**: resumen, extraccion de datos estructurados o preguntas sobre contratos, manuales o repositorios de cientos de miles de tokens sin dividir en trozos.
- **Atencion al cliente interna**: despliegue en Ollama o vLLM para gestionar conversaciones multi-turno con memoria larga en entornos sin salida a internet, reduciendo coste frente a APIs externas.
- **Automatizacion de tareas de oficina**: generacion de correos, actas y borradores con instrucciones en lenguaje natural a traves de Open WebUI o LM Studio, aprovechando la licencia Apache 2.0 para uso comercial.
- **Pruebas y prototipado de pipelines agenticos**: al ser un modelo de 4B cuantizable, sirve como banco de pruebas barato antes de escalar a modelos mayores con la misma interfaz ChatML.

## Benchmarks y rendimiento

La tarjeta incluye una figura de evaluacion del modelo base (`4B_head_fig.jpg`), pero sin la tabla numerica transcrita. No hay cifras de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 14,5 GB en total para las cuatro variantes; el modelo de 4,21B en Q8_0 ronda los 4,5 GB, en Q6_K alrededor de 3,5 GB, en Q5_K_M en torno a 3 GB y en Q4_K_M cerca de 2,5 GB. Para la ventana completa de 262.144 tokens hay que anadir la KV cache, que puede superar varias veces el peso del modelo en cuantizacion alta; se recomienda reducir `--ctx-size` en equipos modestos.
- **GPU recomendadas**: A100 40/80 GB o H100 para servidor con contexto completo; RTX 4090 (24 GB) o L40S para pruebas largas; RTX 3060/4060 Ti (8-16 GB) para uso cotidiano con cuantizaciones bajas.
- **GPU de consumo**: si cabe en GPU de consumo. Un modelo de 4B en Q4_K_M (~2,5 GB) funciona con holgura en RTX 4060 (8 GB), RTX 3060 (12 GB) y tambien en CPU con 8 GB de RAM si se sacrifica velocidad.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la tarjeta; compatibilidad con endpoints declarada en los tags.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Runtimes |
|---|---|---|---|---|---|
| NeoHorse-1-4B-GGUF (esta ficha) | 4,21B | 262.144 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| TokenRhythm/NeoHorse-1-4B | 4,21B | 262.144 | Apache 2.0 | pesos originales (transformers) | transformers |
| Qwen/Qwen3.5-4B | 4B (linea base) | no disponible en la informacion | no disponible en la informacion | pesos originales | transformers y derivados |
| ggufvault/NeoHorse-1-4B-i1-GGUF | 4,21B | 262.144 | Apache 2.0 | GGUF con iQuants ponderadas (IQ4_NL, IQ4_XS, IQ3_M) | llama.cpp, Ollama, LM Studio, Jan |

Comparativa adicional con modelos de otra familia no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos ni la composicion del dataset de entrenamiento, por lo que no hay base para estimar su comportamiento en dominios sensibles.
- **Alucinacion**: modelo denso de 4B con entrenamiento no detallado; como cualquier modelo causal, puede generar contenido falso con seguridad aparente, especialmente con contexto muy largo.
- **Contexto**: la ventana nominal es de 262.144 tokens, pero el coste de KV cache y el rendimiento real a esa longitud no estan medidos en la tarjeta.
- **Idiomas**: no se declara lista de idiomas; no asumir cobertura multilingue amplia.
- **Multimodalidad parcial**: la plantilla Jinja2 incluye marcadores de vision, pero el pipeline declarado es solo texto y no se documentan pesos de vision.
- **Licencia**: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; revisar su condiciones de patentes.
- **Repositorio ggufvault**: el autor de la cuantizacion es un tercero (ggufvault), no el creador del modelo base; los resultados cualitativos dependen de la fidelidad de las K-Quant.
- **Version minima de llama.cpp**: las cuantizaciones Qwen3.5 requieren builds recientes de llama.cpp; usar versiones antiguas puede provocar errores al cargar el GGUF.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/ggufvault/NeoHorse-1-4B-GGUF
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Modelo de Qwen de origen: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de cuantizaciones iQuants: https://huggingface.co/ggufvault/NeoHorse-1-4B-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
