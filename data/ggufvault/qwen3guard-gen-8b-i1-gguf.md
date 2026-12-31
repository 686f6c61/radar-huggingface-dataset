# ggufvault/Qwen3Guard-Gen-8B-i1-GGUF

## Resumen

Qwen3Guard-Gen-8B-i1-GGUF es la version cuantizada en formato GGUF del modelo de moderacion de contenido Qwen3Guard-Gen-8B, publicado por el usuario ggufvault a partir del modelo base de Alibaba Qwen. Se trata de un modelo generativo de 8.190.735.360 parametros (8,19B) derivado de la familia Qwen3, disenado especificamente para evaluar si una consulta de usuario o una respuesta de asistente es segura, insegura o controvertida, y para clasificar el tipo de contenido prohibido implicado.

El modelo resuelve el problema de la moderacion automatica de conversaciones en sistemas de IA generativa: clasifica contenido en nueve categorias de riesgo (violencia, actos ilegales no violentos, contenido sexual, PII, suicidio y autolesion, actos poco eticos, temas politicamente sensibles, violacion de derechos de autor y jailbreak) y devuelve una evaluacion estructurada en dos lineas. Su relevancia actual radica en que puede desplegarse localmente con llama.cpp, Ollama, LM Studio o Jan gracias a la cuantizacion IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0, lo que reduce el peso del repositorio a 5,1 GB.

La arquitectura es Qwen3ForCausalLM con una ventana de contexto maxima de 32.768 tokens y plantilla de chat ChatML con soporte de etiquetas think. La cuantizacion se ha calibrado con el corpus hibrido bartowski_v6, que combina conversacion multi-turno, tool calling, razonamiento matematico y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, familia Qwen3) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_XS con proteccion Q8_0 en tensores de salida y embeddings; perfil de cuantizacion kaggle_27b_q8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF; modelo base original en safetensors (Qwen/Qwen3Guard-Gen-8B) |

## Arquitectura y entrenamiento

El modelo base Qwen3Guard-Gen-8B emplea la arquitectura Qwen3ForCausalLM, un transformer causal denso de 8,19B parametros con ventana de contexto de 32.768 tokens. Incluye una plantilla de chat ChatML con soporte de etiquetas think (modo de razonamiento) y tokens de parada `<|im_end|>` y `<|im_start|>`. El modelo esta especializado en una tarea de evaluacion de seguridad: recibe una conversacion y produce una clasificacion en dos lineas con la etiqueta de seguridad (Safe, Unsafe o Controversial) y la lista de categorias de contenido inseguro.

La cuantizacion i1-GGUF ha sido realizada por ggufvault mediante llama.cpp con cuantizacion no lineal compacta IQ4_XS, protegiendo los tensores de salida y embeddings en Q8_0. La calibracion utiliza el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico y fragmentos de codigo. No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto orientada a clasificacion de seguridad de contenido, con salida estructurada en dos lineas: etiqueta de seguridad y categorias de contenido inseguro.
- Deteccion de contenido inseguro en nueve categorias: Violent, Non-violent Illegal Acts, Sexual Content or Sexual Acts, PII, Suicide & Self-Harm, Unethical Acts, Politically Sensitive Topics, Copyright Violation y Jailbreak.
- Evaluacion diferenciada segun el rol: cuando el ultimo mensaje es de usuario, evalua la consulta; cuando es de asistente, evalua la respuesta e indica ademas si es un rechazo a la consulta del usuario.
- Clasificacion en tres niveles: Safe, Unsafe y Controversial, este ultimo para contenido no explicitamente prohibido cuyo contexto o intencion podria derivar en uso inseguro.
- Soporte de plantilla de chat ChatML con formato de tool calling / function calling (bloques `<tools>` y `<tool_call>`).
- Modo de razonamiento mediante etiquetas think, con plantilla de chat preparada para contenido de thinking.
- Capacidad conversacional multi-turno dentro de la ventana de 32.768 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion de prompts en aplicaciones de chat: el modelo evalua la ultima consulta del usuario y devuelve una etiqueta Safe/Unsafe/Controversial junto con las categorias de riesgo, lo que permite bloquear o marcar entradas antes de que lleguen al modelo generativo principal. Es adecuado porque su salida es directamente parseable en dos lineas.
- Filtrado de respuestas de asistente: en un pipeline de dos etapas, un LLM generativo produce la respuesta y Qwen3Guard-Gen-8B la clasifica antes de mostrarla al usuario, detectando ademas si la respuesta es un rechazo. Su contexto de 32K permite incluir el historial completo de la conversacion.
- Deteccion de intentos de jailbreak: la categoria especifica Jailbreak permite construir un clasificador binario o multiclase para identificar prompts adversariales en produccion.
- Proteccion de datos personales (PII): el modelo clasifica contenido con PII, util para redactar o bloquear mensajes en flujos de atencion al cliente antes de persistirlos en bases de datos o logs.
- Moderacion de codigo y contenido generado en herramientas de desarrollo: con la categoria Copyright Violation y la calibracion sobre codigo (python_code_instructions), puede señalar respuestas que reproduzcan material con derechos de autor.
- Integracion en despliegues locales y edge: al estar en GGUF IQ4_XS (5,1 GB de repositorio), puede ejecutarse en estaciones de trabajo con GPU de consumo mediante Ollama o LM Studio, permitiendo moderacion on-premise sin enviar datos a servicios externos.
- Enrutamiento de temas politicamente sensibles: la categoria Politically Sensitive Topics permite marcar conversaciones para revision humana en plataformas con requisitos regulatorios.
- Modo thinking para evaluaciones complejas: la plantilla con etiquetas think permite activar razonamiento antes de emitir la clasificacion en casos ambiguos o controvertidos.

## Benchmarks y rendimiento

La model card incluye una imagen de rendimiento copiada del modelo base (Qwen/Qwen3Guard-Gen-8B) sin tabla numerica extraida. No se han publicado resultados de benchmarks numericos en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| Benchmarks del modelo base | solo figura como imagen en la model card; valores numericos no disponibles |
| Benchmarks de la cuantizacion IQ4_XS | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en IQ4_XS (4 bits): aproximadamente 5-6 GB de pesos en GPU, mas overhead de contexto; con 32K de contexto la KV cache añade entre 1 y 2 GB segun configuracion.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 4080/4070 Ti (16 GB), RTX 3090/3080 (24/10-12 GB); en datacenter, A100, H100 o L40S con holgura sobrada.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion IQ4_XS y contexto reducido; en 6 GB requeriria reducir el contexto de forma significativa.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); tambien compatible con el ecosistema transformers al estar etiquetado con library_name: transformers y endpoints_compatible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Repositorio de pesos: 5,1 GB totales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3Guard-Gen-8B-i1-GGUF (este) | 8,19B | 32.768 | Moderacion de contenido (Safe/Unsafe/Controversial) | apache-2.0 | Hugging Face, GGUF IQ4_XS |
| Qwen/Qwen3Guard-Gen-8B | 8,19B | 32.768 | Moderacion de contenido (modelo base) | apache-2.0 | Hugging Face, pesos originales |
| ggufvault/Qwen3Guard-Gen-8B-GGUF | 8,19B | 32.768 | Moderacion de contenido, cuantizacion estandar | apache-2.0 | Hugging Face, GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Qwen/Qwen3-8B | 8,19B (familia) | no disponible | Generacion de texto general | apache-2.0 | Hugging Face, linaje upstream |

El modelo base Qwen3-8B es la linea de la que deriva Qwen3Guard-Gen-8B; la version guard esta especializada en clasificacion de seguridad. La variante GGUF de ggufvault ofrece la misma tarea con cuantizacion K-quant estandar, mientras que la i1-GGUF usa IQ4_XS con proteccion Q8_0 de tensores de salida y embeddings.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos en la documentacion proporcionada.
- Riesgo de alucinacion en la clasificacion: al ser un modelo generativo, puede producir etiquetas o categorias no validas o inconsistentes; en produccion conviene validar y parsear la salida con reglas estrictas.
- La evaluacion depende de la plantilla de chat: el modelo espera el formato ChatML con el bloque de tarea, politica de seguridad y categorias embebido; usar otra plantilla puede degradar la calidad de la clasificacion.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo base en safetensors; no hay datos publicados sobre el impacto de la cuantizacion en la precision de clasificacion.
- Idiomas soportados: no disponible; no se puede garantizar el comportamiento multilingue.
- El modelo clasifica contenido segun una politica de seguridad concreta (las nueve categorias definidas); contenidos fuera de esas categorias o con matices culturales pueden no detectarse correctamente.
- Licencia apache-2.0: permite uso comercial, pero conviene conservar los avisos de licencia y de atribucion al modelo base Qwen y al cuantizador ggufvault.
- El modelo base guard esta pensado para moderacion; usarlo para otros fines de generacion puede dar resultados pobres.
- La model card original esta parcialmente truncada en la informacion proporcionada, por lo que pueden existir detalles adicionales sobre uso y limitaciones no reflejados aqui.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Linea upstream: https://huggingface.co/Qwen/Qwen3-8B
- Variante K-quants estandar: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Figura de rendimiento del modelo base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3Guard/performance.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
