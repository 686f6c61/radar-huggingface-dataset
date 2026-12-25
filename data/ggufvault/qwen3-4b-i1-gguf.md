# ggufvault/Qwen3-4B-i1-GGUF

## Resumen

Qwen3-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-4B de Alibaba, publicada por el usuario ggufvault bajo el metodo de cuantizacion no lineal iMatrix (perfil IQ4_XS). El modelo base, Qwen/Qwen3-4B, es un transformer causal de 4.022 millones de parametros con una ventana de contexto maxima de 40.960 tokens, pensado para generacion de texto conversacional con soporte de razonamiento tipo "thinking" y llamadas a herramientas.

Esta publicacion concreta resuelve el problema del despliegue local: empaqueta el modelo en ficheros GGUF listos para llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con los tensores de salida y embedding protegidos en Q8_0. El repositorio ocupa 2,4 GB y su cuantizacion IQ4_XS reduce significativamente el peso frente a los pesos originales, manteniendo la plantilla de chat ChatML de Qwen con soporte para etiquetas think y function calling.

Es relevante ahora porque permite ejecutar un modelo de 4.000 millones de parametros con 40K de contexto en GPU de consumo, sin depender de infraestructura en la nube, y con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix); Q8_0 y K-quants en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer causal denso de 4.022 millones de parametros. La model card no detalla el numero de capas, dimensiones del modelo, cabezas de atencion ni si incorpora innovaciones especificas de atencion, limitandose a indicar la clase de arquitectura y el contexto maximo de 40.960 tokens. Tampoco se detalla la composicion del entrenamiento original, el numero de tokens de preentrenamiento ni si hubo fases de RLHF o DPO; toda esa informacion corresponde al modelo base Qwen/Qwen3-4B y no esta incluida en la model card de esta cuantizacion.

La informacion especifica de esta publicacion se centra en el proceso de cuantizacion. Se ha usado el metodo iMatrix (calibracion con importancia) con un perfil de proteccion de tensores denominado "kaggle_27b_q8", que mantiene los tensores de salida y embedding en Q8_0. El corpus de calibracion, "bartowski_v6", es un mix hibrido de chat, tool calling, codigo y cadena de pensamiento compuesto por el dataset de calibracion de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. La model card indica que existe una serie aparte con K-quants estandares (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en el repositorio ggufvault/Qwen3-4B-GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento tipo "thinking" mediante etiquetas think, con extraccion de `reasoning_content` en la plantilla.
- Soporte de tool calling / function calling con salida en XML `tool_call` y argumentos en JSON.
- Soporte de agentes con multi-step tool use, reconocido en la plantilla Jinja2 mediante `tool_response`.
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python).
- Razonamiento matematico basico de grado escolar (el corpus de calibracion incluye GSM8K).
- Contexto de hasta 40.960 tokens para conversaciones o documentos largos.
- Idiomas especificos no disponibles en la informacion; no se declaran idiomas soportados.

## Casos de uso

- Asistente local en escritorio: desplegado via Ollama o LM Studio en una GPU de consumo, con el modelo en IQ4_XS que cabe en 3-4 GB de VRAM, gestionando conversaciones multi-turno con hasta 40.960 tokens de contexto.
- Atencion al cliente con base de conocimiento: el contexto largo permite incluir manuales o politicas extensas en el prompt de sistema y mantener sesiones de soporte largas sin reentrenar.
- Agente de automatizacion de tareas con herramientas: el soporte nativo de function calling permite conectar el modelo a APIs como busqueda web, calendario o bases de datos mediante llamadas estructuradas en XML `tool_call`.
- Generacion de codigo asistida en el editor: con 4B de parametros en cuantizacion IQ4_XS cabe en portatiles con GPU de 6-8 GB y puede integrarse en extensiones tipo Continue o similares.
- Analisis de documentos largos: los 40.960 tokens permiten resumir o responder preguntas sobre informes extensos sin truncar el contexto.
- Prototipado de razonamiento agentico en entornos con datos sensibles: al ejecutarse en local bajo llama.cpp no requiere enviar prompts a servicios en la nube, lo que es util en entornos con restricciones de confidencialidad.
- Base para fine-tuning o distillation con LoRA: el modelo base Qwen3-4B con licencia Apache 2.0 sirve como punto de partida para ajustes especificos de dominio con coste bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3 a 3,5 GB con cuantizacion IQ4_XS (repositorio de 2,4 GB mas overhead de contexto KV); para el contexto de 40.960 tokens completo el consumo de la cache KV puede sumar varios GB adicionales segun la implementacion.
- GPU recomendada: aunque no hay datos oficiales, un modelo de 4B en IQ4_XS cabe en GPU de consumo con 6-8 GB de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4070). Para contextos muy largos o mayor paralelismo, GPU de 16 GB o superior (RTX 4080, RTX 4090) o profesionales (A100, H100) si se precisa serving multi-usuario.
- GPU de consumo: si cabe en GPUs consumer modernas con 6 GB o mas; en CPU tambien es viable, aunque la latencia sera mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo tambien se anuncia como compatible con la libreria transformers y el pipeline text-generation.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-i1-GGUF (este) | 4,02B | 40.960 | Apache 2.0 | GGUF IQ4_XS | Cuantizacion iMatrix con proteccion Q8_0 en salida/embedding |
| ggufvault/Qwen3-4B-GGUF | 4,02B | 40.960 | Apache 2.0 | GGUF K-quants | K-quants estandares (Q8_0, Q6_K, Q5_K_M, Q4_K_M) del mismo modelo base |
| Qwen/Qwen3-4B (original) | 4,02B | 40.960 | Apache 2.0 | safetensors | Pesos sin cuantizar; requiere mas VRAM |

No se dispone de otros modelos comparables fuera del entorno Qwen3-4B en la informacion suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos especificos; al estar ajustado sobre corpus de calibracion occidentales y de codigo en ingles, el comportamiento en dominios o culturas no representadas puede degradarse.
- Riesgo de alucinacion: inherente a modelos de 4B; el contenido generado puede inventar datos, citas o codigo incorrecto en tareas complejas.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados en esta publicacion; el contexto maximo es de 40.960 tokens, y superarlo implica truncamiento, pero no se describe mecanismo de compresion.
- La cuantizacion IQ4_XS introduce perdida adicional de precision frente a los pesos originales; para tareas criticas puede requerir K-quants superiores o pesos sin cuantizar.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero debe conservarse el aviso de licencia y atribucion al modelo base.
- La plantilla de chat esta embebida en el GGUF; es necesario usar `--jinja` en llama.cpp para aprovechar el formateo completo con tool calling.
- Procede de un usuario de terceros (ggufvault); conviene verificar integridad de los ficheros antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Lineage upstream (Base): https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio con K-quants estandares: https://huggingface.co/ggufvault/Qwen3-4B-GGUF
- Perfil de autor: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion mencionado: teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (en Hugging Face)
- Asset de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
