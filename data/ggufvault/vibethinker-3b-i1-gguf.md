# ggufvault/VibeThinker-3B-i1-GGUF

## Resumen
VibeThinker-3B-i1-GGUF es la version cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-3B, un modelo de lenguaje de 3.085.938.688 parametros (3,09B) orientado a razonamiento, matematicas y generacion de codigo. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp, aplicando un perfil de cuantizacion no lineal IQ* (IQ4_NL, IQ4_XS, IQ3_M) con proteccion de tensores de salida y embeddings en Q8_0, calibrado con el corpus bartowski_v6.

El modelo base desciende de la familia Qwen2.5-Coder-3B de Qwen y utiliza la arquitectura Qwen2ForCausalLM con una ventana de contexto maxima de 131.072 tokens. Se distribuye bajo licencia MIT y esta pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con plantilla de chat ChatML y soporte de tool calling mediante etiquetas XML.

Su relevancia radica en ofrecer capacidades de razonamiento y codigo en un tamano de 3B que cabe en GPUs de consumo, con cuantizaciones de 3 a 4 bits que reducen el peso del repositorio a 5,3 GB en total para todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con Q8_0 en tensores de salida y embeddings) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Plantilla de chat | ChatML (copiada de WeiboAI/VibeThinker-3B, 2.426 caracteres, compatible con --jinja) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Metodo de cuantizacion | IQ* no lineal con perfil sota_protect, corpus de calibracion bartowski_v6 |
| Calibracion | --chunks 40, --chunk 512 (~20.480 tokens) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Qwen2ForCausalLM, un transformer decoder-only con atencion por ventana deslizante y RoPE, heredada de Qwen2.5-Coder-3B. La ventana de contexto alcanza los 131.072 tokens, lo que permite procesar documentos largos y conversaciones multi-turno extensas.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion GGUF se ha generado con llama.cpp usando un corpus de calibracion hibrido denominado bartowski_v6 (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este corpus estratifica chat multi-turno, function/tool calling, razonamiento matematico encadenado y fragmentos de codigo, lo que busca preservar esas capacidades tras la cuantizacion. Las cuantizaciones IQ* aplican una proteccion especial (sota_protect) que mantiene los tensores de salida y de embedding en Q8_0 para reducir la degradacion.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento matematico y resolucion de problemas tipo GPQA/GSM8K, segun las etiquetas del repositorio.
- Generacion y asistencia de codigo, heredada de la linea Qwen2.5-Coder-3B.
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` y `<tool_response>` con JSON de argumentos.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Contexto largo de hasta 131.072 tokens para documentos extensos.
- Compatibilidad con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso
- Asistente de programacion local: el modelo puede autocompletar y explicar codigo en un portatil con GPU de consumo gracias a las variantes IQ3_M e IQ4_XS, que reducen el peso a pocos GB y mantienen la capacidad de generar fragmentos de codigo.
- Atencion al cliente automatizada en ingles: con 131.072 tokens de contexto puede gestionar conversaciones multi-turno largas y recordar el historial completo de la sesion sin truncar.
- Agentes con tool calling: la plantilla ChatML incluye soporte nativo de `<tool_call>` y `<tool_response>`, lo que permite integrar el modelo en pipelines de agentes que invocan APIs o funciones externas.
- Razonamiento matematico asistido: las etiquetas gpqa y math y la calibracion con gsm8k indican que el modelo es adecuado para resolver problemas paso a paso en entornos educativos o de analisis.
- Despliegue en edge o entornos sin conexion: al ser GGUF y caber en GPUs consumer, se puede ejecutar en estaciones de trabajo sin acceso a la nube mediante Ollama o llama.cpp.
- Prototipado rapido de aplicaciones de IA: los desarrolladores pueden probar prompts y flujos de razonamiento en local con LM Studio o Jan antes de escalar a modelos mayores.
- Generacion de documentacion tecnica y resumenes: con contexto largo puede resumir repositorios o documentacion extensa en ingles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye etiquetas que sugieren evaluacion en gpqa, math y code, pero no se proporcionan cifras numericas.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,5 a 3,5 GB para IQ3_M, 3 a 4 GB para IQ4_XS e IQ4_NL, segun el peso de cada variante y el contexto utilizado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones IQ3/IQ4; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque las GPUs de gama alta no son necesarias.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VibeThinker-3B-i1-GGUF | 3,09B | 131.072 | MIT | GGUF (IQ3_M, IQ4_XS, IQ4_NL) | Cuantizacion IQ* con proteccion Q8_0 |
| Qwen2.5-Coder-3B | 3,09B | 32.768 (segun version) | Apache 2.0 (modelo base) | safetensors / GGUF | Linea upstream del modelo |
| WeiboAI/VibeThinker-3B | 3,09B | 131.072 | MIT | safetensors | Modelo base sin cuantizar |

La comparativa se limita a los modelos de la misma familia mencionados en la informacion disponible; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias
- El modelo solo soporta ingles segun la etiqueta de idioma; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La cuantizacion a 3 y 4 bits puede degradar la precision en tareas de razonamiento y matematicas frente al modelo base en precision completa.
- Riesgo de alucinacion inherente a modelos de 3B; conviene validar las salidas en aplicaciones de produccion.
- No se documentan sesgos especificos, pero al entrenarse principalmente en ingles puede reflejar sesgos del corpus.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-Coder-3B tiene su propia licencia Apache 2.0 que debe respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento de estas cuantizaciones.
- La calibracion se realizo con un corpus limitado (~20.480 tokens), lo que puede afectar a dominios no representados en el mismo.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-3B-i1-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Linea upstream: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Cuantizaciones K-Quants estandar: https://huggingface.co/ggufvault/VibeThinker-3B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
