# ggufvault/Qwen3-4B-Base-i1-GGUF

## Resumen

Qwen3-4B-Base-i1-GGUF es una distribucion cuantizada en formato GGUF del modelo base Qwen/Qwen3-4B-Base, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 4.022 millones de parametros (4,02 B) con arquitectura Qwen3ForCausalLM y una ventana de contexto maxima de 32.768 tokens. No es un modelo entrenado desde cero: su valor anadido reside en las cuantizaciones no lineales de la familia IQ (IQ3_M, IQ4_XS e IQ4_NL) generadas con llama.cpp e imatrix sobre un corpus de calibracion hibrido.

El modelo resuelve el problema de ejecutar un LLM de ~4 B con contexto de 32K en equipos con VRAM limitada, sin recurrir a pesos en precision completa. Al estar en GGUF, es directamente consumible por llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y la model card incluye una plantilla de chat ChatML con soporte de herramientas y modo de razonamiento (etiquetas think). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Su relevancia ahora es practica: es una via rapida para desplegar localmente un modelo base Qwen3 de 4 B con soporte de tool calling y think mode reutilizando el formato Qwen3 ya integrado en el ecosistema de herramientas locales. Las cuantizaciones estaticas clasicas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se ofrecen en un repositorio hermano, ggufvault/Qwen3-4B-Base-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, IQ4_NL (cuantizaciones no lineales con imatrix y proteccion de tensores de salida/embedding en Q8_0); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien compatible con transformers segun la libreria declarada en el Hub) |
| Modelo base | Qwen/Qwen3-4B-Base |
| Cuantizado por | ggufvault |
| Tamano del repositorio | 7,0 GB |
| Perfil de proteccion de tensores | sota_protect sobre el corpus de referencia bartowski_v6 |
| Plantilla de chat | ChatML Qwen, lista para modo razonamiento, con soporte `--jinja` |
| Tokens de parada / EOS | `<|im_start|>` y `<|im_end|>` |
| Fecha de creacion | 2026-12-23 (actualizado 2026-12-28) |
| Descargas | 2475 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3 de 4,02 B parametros en la clase Qwen3ForCausalLM, es decir, un autoencoder causal transformer denso (no MoE) con ventana de contexto de 32.768 tokens. Sobre esa arquitectura, este repositorio no entrena un modelo nuevo: produce pesos cuantizados en GGUF mediante llama.cpp con cuantizaciones no lineales IQ* y calibracion con imatrix. La model card indica proteccion de tensores de salida y de embedding en Q8_0 y un perfil de proteccion de tensores denominado sota_protect, calibrado contra el corpus de referencia bartowski_v6.

El corpus de calibracion es "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)" y se compone de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Es decir, se busca que la cuantizacion conserve calidad de forma estratificada en conversacion multi-turno, llamadas a herramientas, razonamiento matematico de cadena de pensamiento y codigo, en lugar de optimizar solo perplejidad sobre un unico dominio. No hay informacion en la model card sobre datos de entrenamiento del modelo base, numero de tokens, RLHF ni DPO: esos datos pertenecen a la publicacion original de Qwen/Qwen3-4B-Base.

En cuanto a la innovacion tecnica relevante del repositorio, se documenta la distribucion IQ (IQ4_NL, IQ4_XS, IQ3_M) pensada para reducir el tamano en disco y en VRAM manteniendo ciertas capas criticas en precision superior, junto con una plantilla Jinja2 embebida en `tokenizer.chat_template` que reutiliza el formato ChatML de Qwen con soporte para tool calls y para bloques de razonamiento (etiquetas think).

## Capacidades

- Generacion de texto autoregresiva en un modelo base denso de 4,02 B parametros con ventana de 32.768 tokens.
- Razonamiento de cadena de pensamiento: la plantilla de chat incluye soporte de bloques de razonamiento mediante etiquetas think, con campo `reasoning_content` para el mensaje del asistente.
- Tool calling / function calling: la plantilla embebida describe las herramientas en XML `<tools></tools>` y las respuestas como objetos JSON dentro de `<tool_call></tool_call>`.
- Razonamiento de varios pasos con herramientas: la plantilla mantiene un indice de "ultima consulta de usuario" (multi-step tool) para respetar la alternancia de mensajes `<tool_response>` y no mezclar contenido de razonamiento con respuestas finales.
- Conversacion multi-turno mediante formato ChatML (`<|im_start|>` / `<|im_end|>`).
- Generacion de codigo y resolucion de tareas de matematicas de tipo GSM8K, domaines presentes en el corpus de calibracion (lo que indica que la cuantizacion se ha ajustado para preservar estos dominios).
- Compatibilidad de endpoints con el entorno del Hub (etiqueta endpoints_compatible) y uso con transformers, llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponible en la informacion proporcionada (no se declara lista de idiomas).
- Vision: no disponible (el repositorio no incluye componentes de vision; es un modelo de texto).
- Audio: no disponible.

## Casos de uso

- Asistentes conversacionales locales en portatil: con cuantizaciones IQ4/XS o IQ3/M se puede ejecutar el modelo en Ollama o LM Studio en equipos de consumo, manteniendo la ventana de 32.768 tokens para conversaciones largas y el formato ChatML para el historial.
- Agentes de herramientas en local: la plantilla ChatML embebida define `<tools>` y `<tool_call>` con JSON, de modo que el modelo puede invocarse como planificador en un bucle de agente que ejecute funciones (consulta de APIs, acceso a ficheros, busqueda) sin reescribir el prompt a mano.
- Razonamiento matematico de un solo turno: el corpus de calibracion incluye openai/gsm8k y el modo think permite separar el razonamiento intermedio de la respuesta final, util para generadores de soluciones paso a paso o evaluacion de problemas aritmeticos.
- Generacion y explicacion de codigo en IDE local: el perfil de calibracion incluye python_code_instructions_18k_alpaca, por lo que la cuantizacion conserva mejor la calidad en dominios de codigo; se presta a autocompletado asistido, generacion de scripts y explicacion de fragmentos dentro de editores con backend GGUF.
- Prototipado y evaluacion de pipelines con transformers: al estar etiquetado como `transformers` y `endpoints_compatible`, puede cargarse y probarse en pipelines Python antes de elegir la cuantizacion final (IQ4_NL frente a IQ4_XS frente a IQ3_M) segun el equilibrio tamano/calidad buscado.
- Despliegue de solo lectura de base con fine-tuning posterior: al ser el modelo base Qwen3-4B, sirve como punto de partida cuantizado para pruebas de inferencia local antes de decidir si se afina en precision completa o se usa el formato GGUF ya cuantizado.
- Reproduccion de referencias en entornos con poca GPU: con 4,02 B de parametros y cuantizaciones IQ3/IQ4, cabe en GPU consumer y permite servir endpoints locales de texto sin depender de APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el trabajo de cuantizacion (metodo, imatrix, corpus de calibracion y proteccion de tensores) y no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas frente al modelo base en precision completa o a cuantizaciones clasicas.

## Requisitos de hardware

- Parametros totales: 4.022.468.096 (4,02 B). El repositorio completo ocupa 7,0 GB, que corresponde al conjunto de ficheros GGUF de las tres cuantizaciones (IQ3_M, IQ4_XS, IQ4_NL) mas los tensores de salida/embedding en Q8_0.
- VRAM estimada para inferencia: no disponible en la documentacion, ya que no se indican cifras exactas por cuantizacion. Como referencia de orden de magnitud, un modelo de 4 B en 4 bits ronda los 2,5-3 GB de pesos y en 3 bits los 1,8-2,2 GB, a lo que hay que sumar la cache KV para 32.768 tokens, que crece con la longitud de contexto y con el tamano de la arquitectura.
- GPU recomendadas: no se especifican en la model card. No hay recomendaciones explicitas de A100, H100, RTX 4090 ni similares.
- GPU de consumo: no se enumera compatibilidad concreta con consumer GPU (RTX 4090, 3090, 4080, tarjetas de 8 GB o 12 GB) en la informacion proporcionada; hay que verificar la VRAM disponible frente al tamano del fichero GGUF elegido mas la cache KV.
- Opciones de despliegue: llama.cpp (constructor de las cuantizaciones), Ollama, LM Studio, Jan, Open WebUI, y transformers segun la libreria declarada en el Hub. La model card indica que la plantilla Jinja esta lista para `--jinja`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Comentario |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-Base-i1-GGUF | ~4,02 B | 32.768 | GGUF (IQ3_M, IQ4_XS, IQ4_NL) | apache-2.0 | Distribucion cuantizada con imatrix y proteccion de tensores, 7,0 GB de repo, 2475 descargas |
| ggufvault/Qwen3-4B-Base-GGUF | ~4,02 B | 32.768 (segun modelo base) | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | apache-2.0 | Repositorio hermano con cuantizaciones K clasicas |
| Qwen/Qwen3-4B-Base | ~4,02 B | 32.768 (segun la model card de este repo) | safetensors (transformers) | apache-2.0 | Modelo base original sin cuantizar, del que derivan ambos repositorios GGUF |

Otras alternativas de modelos de 3-4 B no se han aportado en la informacion disponible, por lo que no se puede establecer una comparativa numerica de rendimiento ni de contexto con modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La model card no documenta evaluacion de sesgo ni de seguridad.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad. Al ser un modelo base con modo think y tool calling, conviene usar verificacion externa en produccion.
- Limitaciones de contexto e idioma: la ventana es de 32.768 tokens; no se declara lista de idiomas soportados en la informacion disponible, por lo que la calidad multilingue no esta garantizada por documentacion del repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de licencia. No se han declarado restricciones adicionales en la model card.
- Caveat de calidad de cuantizacion: al tratarse de cuantizaciones IQ de 3 y 4 bits (IQ3_M, IQ4_XS, IQ4_NL), hay una perdida de precision frente al modelo base en safetensors. La model card no publica una comparativa de perplejidad ni de benchmarks frente al original, por lo que la degraded performance en tareas concretas no esta cuantificada.
- Dependencia de llama.cpp: el formato GGUF requiere versiones de llama.cpp/Ollama que soporten las cuantizaciones IQ referenciadas y la plantilla Jinja (`--jinja`); versiones antiguas pueden no cargar estos ficheros o no aplicar correctamente la plantilla de chat.
- Plantilla de chat orientada a razonamiento: la model card indica "Thinking-Ready" y la plantilla embebida maneja etiquetas think; en cliente hay que asegurar que el backend respete `reasoning_content` y los tokens de parada `<|im_start|>` / `<|im_end|>` para no truncar respuestas.
- Datos del modelo base: la model card no documenta el entrenamiento de Qwen/Qwen3-4B-Base (tokens, RLHF/DPO, datasets); esa informacion debe consultarse en la publicacion original del modelo base.
- El repositorio tiene 0 likes y 2475 descargas; no hay evidencia en los datos proporcionados de validacion exhaustiva por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio hermano con K-Quants clasicos: https://huggingface.co/ggufvault/Qwen3-4B-Base-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion citado: bartowski calibration_datav5.txt (referenciado en la model card; no se aporta URL directa)
- Dataset citado: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset citado: https://huggingface.co/datasets/openai/gsm8k
- Dataset citado: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Recursos de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets
