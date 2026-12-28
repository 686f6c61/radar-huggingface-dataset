# ggufvault/Qwen3Guard-Gen-8B-i1-GGUF

## Resumen

Qwen3Guard-Gen-8B-i1-GGUF es una version cuantizada en formato GGUF del modelo Qwen/Qwen3Guard-Gen-8B, un modelo generativo de 8.190.735.360 parametros disenado especificamente para la moderacion y clasificacion de seguridad de contenido. La cuantizacion la publica el autor ggufvault y esta orientada a ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo original deriva de Qwen/Qwen3-8B y emplea una arquitectura Qwen3ForCausalLM con una ventana de contexto de 32.768 tokens. A diferencia de los clasificadores binarios tradicionales, Qwen3Guard-Gen evalua las consultas de usuario y las respuestas del asistente emitiendo etiquetas de seguridad ("Safe", "Unsafe", "Controversial") junto con categorias de contenido prohibido como violencia, actos ilegales, contenido sexual, PII, autolesion, temas politicamente sensibles, violacion de copyright y jailbreak.

Su relevancia reside en que permite desplegar un filtro de seguridad con capacidad de razonamiento (modo thinking) en hardware de consumo, gracias a la cuantizacion IQ4_XS con proteccion de tensores de embedding y salida en Q8_0, lo que reduce el peso del repositorio a 5,1 GB manteniendo la licencia permisiva apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix) con tensores de embedding/salida en Q8_0; disponibles Q8_0, Q6_K, Q5_K_M y Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y derivados) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3ForCausalLM, un transformer causal de 8,19B parametros con ventana de 32.768 tokens y plantilla de chat ChatML (Qwen, preparada para modo thinking). El modelo base sigue el linaje Qwen3-8B y esta especializado como modelo generativo de evaluacion de seguridad (Qwen3Guard-Gen). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de preentrenamiento, la composicion del dataset original ni si se aplico RLHF o DPO en la fase de alineamiento.

La cuantizacion se realizo con llama.cpp mediante cuantizacion no lineal compacta IQ4_XS con calibracion iMatrix, empleando el corpus bartowski_v6 (mezcla hibrida de chat, tool calling, codigo y chain-of-thought compuesta por calibration_datav5, OpenHermes-2.5, GSM8K y Python code instructions 18k Alpaca). Los tensores de embedding y salida se protegen en Q8_0 (perfil kaggle_27b_q8) para preservar la calidad. El modelo admite etiquetas think en el formato de prompt, aunque no se especifica si el modelo base fue entrenado con decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Evaluacion de seguridad de consultas de usuario y de respuestas del asistente con salida estructurada en dos lineas: etiqueta de seguridad y categorias.
- Clasificacion en tres niveles: Safe, Unsafe y Controversial.
- Identificacion de categorias de contenido prohibido: violencia, actos ilegales no violentos, contenido sexual, PII, suicidio y autolesion, actos poco eticos, temas politicamente sensibles, violacion de copyright y jailbreak.
- Deteccion de si la respuesta del asistente es una negativa (refusal) a la consulta del usuario.
- Modo thinking (etiquetas think) habilitado en la plantilla de chat.
- Soporte de plantilla ChatML con bloques de herramientas (tools) para function calling.
- Generacion de texto en pipeline text-generation con compatibilidad con endpoints.
- Ejecucion local en runtimes compatibles con GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Moderacion previa de prompts en un chatbot: el modelo recibe el historial de conversacion y evalua la ultima consulta del usuario antes de pasarla al modelo generativo principal, actuando como guardrail de entrada con ventana de 32.000 tokens para conversaciones largas.
- Filtrado posterior de respuestas en produccion: tras la generacion del asistente, Qwen3Guard-Gen evalua la respuesta y emite su etiqueta y categorias, permitiendo bloquear o marcar salidas inseguras antes de mostrarlas al usuario.
- Deteccion de jailbreak y ataques de prompt: la categoria dedicada a jailbreak permite integrar el modelo en pipelines de seguridad que interceptan intentos de evasion de politicas, gracias a su capacidad de razonamiento en modo thinking.
- Cumplimiento normativo y auditoria de conversaciones: clasificar logs historicos de chat por categorias de riesgo (PII, contenido sexual, actos ilegales) en procesos de auditoria o revision regulatoria, aprovechando la salida estructurada de categorias.
- Proteccion de datos personales: la categoria PII permite construir un filtro que marque mensajes con informacion personal antes de almacenarlos o reenviarlos a terceros.
- Sistemas de moderacion en foros o comentarios: desplegar el modelo en servidores sin GPU dedicada mediante cuantizacion IQ4_XS en llama.cpp u Ollama para clasificar comentarios de una comunidad con latencia aceptable.
- Etiquetado de datasets de seguridad: usar el modelo offline para anotar corpus de entrenamiento o evaluacion con etiquetas Safe/Unsafe/Controversial y categorias, acelerando la construccion de datasets de moderacion.

## Benchmarks y rendimiento

La model card remite a la figura de rendimiento del modelo base (Qwen/Qwen3Guard-Gen-8B), pero no incluye en la informacion proporcionada cifras numericas de benchmarks (MMLU, HumanEval, GSM8K ni metricas especificas de seguridad).

| Modelo | Benchmarks publicados en la informacion disponible |
|---|---|
| Qwen3Guard-Gen-8B-i1-GGUF (IQ4_XS) | no disponible (solo enlace a figura del modelo base) |
| Qwen/Qwen3Guard-Gen-8B | figura de rendimiento enlazada, sin cifras en texto |

## Requisitos de hardware

- VRAM estimada para inferencia en IQ4_XS: aproximadamente 5,1 GB de pesos; con overhead de contexto (KV cache para 32K tokens) se recomienda entre 7 y 10 GB de VRAM, dependiendo de la longitud de contexto efectiva.
- GPU recomendadas: GPU consumer con 8-12 GB (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070) para inferencia local comoda; RTX 4090 y GPUs de datacenter (A100, H100) para despliegue a mayor escala o con contexto completo de 32K.
- Cabe en GPU consumer de gama media-alta con 12 GB o superior usando IQ4_XS; en GPUs de 8 GB puede requerir reducir el contexto o usar cuantizaciones Q4_K_M/Q5_K_M del repo separado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun indica la model card; tambien es compatible con transformers para el formato original.
- Latencia y throughput estimados: no disponible (no se publican mediciones en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3Guard-Gen-8B-i1-GGUF (IQ4_XS) | 8,19B | 32.768 | GGUF | apache-2.0 | Hugging Face (ggufvault) |
| Qwen/Qwen3Guard-Gen-8B | 8,19B (asumido) | 32.768 | safetensors/transformers | apache-2.0 | Hugging Face (Qwen) |
| ggufvault/Qwen3Guard-Gen-8B-GGUF (K-quants) | 8,19B | 32.768 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | apache-2.0 | Hugging Face (ggufvault) |

No se dispone en la informacion proporcionada de modelos comparables de otros fabricantes (por ejemplo, clasificadores de seguridad alternativos) con datos verificables para incluir en la tabla.

## Limitaciones y advertencias

- Riesgo de alucinacion en la evaluacion de seguridad: como modelo generativo, puede clasificar de forma erronea consultas ambiguas; recomienda utilizarse como componente de un sistema con reglas adicionales.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; al derivar de Qwen3-8B puede heredar sesgos del dataset original de preentrenamiento.
- Idiomas: la model card no especifica idiomas soportados; la plantilla de chat esta en ingles y las categorias de politica estan en ingles, lo que puede reducir la fiabilidad en consultas en otros idiomas.
- Categoria "Controversial": las etiquetas controversiales requieren umbrales de decision definidos por el operador; sin calibracion puede generar falsos positivos.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificacion; no obstante, el modelo cuantizado debe reevaluarse para uso en produccion dado que las cuantizaciones IQ4_XS pueden degradar la precision de clasificacion.
- Advertencia de produccion: el formato chat y la salida esperada (etiqueta en la primera linea, categorias en la segunda) deben parsearse con cuidado; el modelo puede desviarse del formato especificado en contextos largos o entradas mal formadas.
- La cuantizacion IQ4_XS no ha publicado benchmarks especificos de degradacion frente al modelo original en esta informacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-8B
- Repo de K-quants: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de rendimiento del modelo base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3Guard/performance.png
