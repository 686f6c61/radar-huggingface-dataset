# ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF

## Resumen

Qwen3-4B-Thinking-2507-i1-GGUF es una version cuantizada en formato GGUF del modelo Qwen3-4B-Thinking-2507, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 4.022 millones de parametros, orientado al razonamiento ("thinking"), derivado de la familia Qwen3 de Alibaba y distribuido bajo licencia Apache 2.0. El repositorio ofrece unicamente las variantes de cuantizacion no lineal IQ4_NL, IQ4_XS e IQ3_M, generadas con llama.cpp sobre una matriz de importancia (imatrix) y con proteccion de los tensores de salida y de embeddings en Q8_0.

El modelo hereda una ventana de contexto de 262.144 tokens, plantilla de chat ChatML compatible con razonamiento y soporte de llamadas a herramientas mediante el formato XML de tool_call. Su publicacion responde a la necesidad de ejecutar un modelo de 4B con capacidades de razonamiento y agentes en hardware de consumo, sin depender de GPUs de datacenter. El repositorio acumula 2.918 descargas y un tamano total de 7,0 GB.

La relevancia de esta ficha radica en que permite evaluar rapidamente una alternativa local de bajo coste para tareas de razonamiento matematico, generacion de codigo y uso de herramientas, con una licencia permisiva y un formato directamente consumible por Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal de tipo decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con tensores de salida y embeddings protegidos en Q8_0); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo etiquetado tambien como transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de la familia Qwen3 (clase `Qwen3ForCausalLM`) con 4,02B de parametros y una ventana de contexto maxima de 262.144 tokens. La version "-2507" corresponde a una revision de la variante Thinking de Qwen3-4B, en la que el modelo genera trazas de razonamiento antes de la respuesta final. La model card no detalla el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron etapas de RLHF o DPO; esos datos figuran en la documentacion del modelo base y no en este repositorio.

La cuantizacion la realiza ggufvault con llama.cpp usando una matriz de importancia (imatrix) y el perfil de proteccion de tensores `sota_protect`, con corpus de calibracion `bartowski_v6`. Ese corpus es una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, chat multi-turno, llamadas a funciones, matematicas con cadena de pensamiento y codigo Python. La plantilla Jinja2 de ChatML se copia del modelo base e incluye la gestion de herramientas y de respuestas de herramienta multi-paso. Los valores por defecto de muestreo son temperatura 0,6, top_p 0,95 y top_k 20.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y etiquetas think para el modo de razonamiento.
- Razonamiento matematico y de logica (cadena de pensamiento previa a la respuesta), con buen rendimiento declarado en AIME25 y HMMT25.
- Generacion y resolucion de codigo, incluyendo problemas de programacion competitiva.
- Llamada a herramientas y funciones mediante el formato `<tool_call>` con argumentos JSON, segun la plantilla embebida en el GGUF.
- Ejecucion de agentes y razonamiento multi-paso, con soporte de respuestas de herramienta (`<tool_response>`) segun la plantilla Jinja2.
- Seguimiento de instrucciones y escritura creativa, con resultados altos en IFEval y WritingBench.
- Capacidad de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de razonamiento matematico local: el modelo genera cadenas de pensamiento antes de responder, lo que lo hace adecuado para resolver problemas de algebra y calculo en un portatil sin conexion a un servicio en la nube.
- Generacion de codigo en entornos sin red: con la cuantizacion IQ4_XS cabe en una GPU de consumo y puede usarse desde LM Studio o Ollama para autocompletar y resolver ejercicios de programacion.
- Agentes con llamadas a herramientas: la plantilla ChatML con tool_call permite integrarlo en Open WebUI o en un bucle de agente propio para consultar APIs y encadenar pasos.
- Atencion al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones largas con historial y contexto documental, aunque requiere vigilar el consumo de memoria.
- Evaluacion y prototipado de pipelines RAG: su licencia Apache 2.0 y su formato GGUF facilitan desplegarlo en pruebas locales antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion con razonamiento: el modo thinking ayuda a justificar decisiones en tareas de extraccion estructurada y en la generacion de informes tecnicos.

## Benchmarks y rendimiento

Los resultados siguientes estan copiados del modelo base antes de la cuantizacion; no son mediciones del GGUF.

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3,0 GB para IQ3_M, 3,0-3,5 GB para IQ4_XS y 3,5-4,5 GB para IQ4_NL, dado un modelo de 4,02B y el tamano de repo de 7,0 GB que incluye varias cuantizaciones.
- GPU recomendadas: A100, H100 o RTX 4090 para el contexto maximo de 262.144 tokens, que exige mucha memoria de KV cache; para uso normal, cualquier GPU con 6-8 GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, RX 7600); con 4 GB solo caben las variantes IQ3_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y el backend transformers con los GGUF; requiere `--jinja` para la plantilla de herramientas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-i1-GGUF | 4,02B | 262.144 | apache-2.0 | GGUF cuantizado, 2.918 descargas | Benchmarks del base incluidos en la ficha |
| Qwen3-4B-Thinking-2507 (base) | 4,02B | 262.144 | apache-2.0 | Pesos completos en HF | Mismo rendimiento sin perdida por cuantizacion |
| Qwen3-4B-Thinking | 4,02B | no disponible | apache-2.0 | Pesos completos en HF | Inferior en AIME25 (65,6 frente a 81,3) y Arena-Hard v2 (13,7 frente a 34,9) |
| Qwen3-30B-A3B Thinking | 30B (MoE) | no disponible | apache-2.0 | Pesos completos en HF | Superior en MMLU-Pro (78,5 frente a 74,0) y MMLU-Redux (89,5 frente a 86,1), inferior en AIME25 y TAU2 |

No se dispone de datos de benchmarks medidos sobre el propio GGUF cuantizado; la comparativa se apoya en las cifras del modelo base y en modelos de la misma familia.

## Limitaciones y advertencias

- Solo se ofrecen cuantizaciones de baja precision (IQ3_M, IQ4_XS, IQ4_NL); la perdida de calidad frente al modelo base no esta medida en la model card.
- El modelo base es de 4,02B parametros; en tareas de conocimiento general queda por debajo de modelos mayores de la misma familia, como se ve en MMLU-Pro (74,0 frente a 78,5).
- Riesgo de alucinacion en preguntas factuales y en problemas con contexto muy largo; conviene validar salidas en produccion.
- Idiomas soportados no declarados en la informacion disponible; el rendimiento en castellano no esta verificado.
- El modo thinking incrementa la longitud de las respuestas y el consumo de tokens; en produccion debe controlarse el presupuesto de contexto.
- Licencia Apache 2.0: permisiva para uso comercial, pero exige conservar avisos de copyright y la licencia.
- La plantilla de herramientas requiere el flag `--jinja` en llama.cpp; sin el, el formato de tool_call puede no reproducirse correctamente.
- Repositorio mantenido por un tercero (ggufvault), no por el equipo de Qwen; la trazabilidad de los archivos GGUF recae en dicho autor.
- Los benchmarks incluidos no miden el efecto de la cuantizacion IQ; no deben interpretarse como rendimiento garantizado del GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- K-quants estaticos del mismo autor: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
