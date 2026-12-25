# ggufvault/Qwen3-8B-i1-GGUF

## Resumen

Qwen3-8B-i1-GGUF es una version cuantizada en formato GGUF del modelo Qwen/Qwen3-8B, publicada por el usuario ggufvault. Se trata de una cuantizacion de tipo iMatrix (perfil IQ4_XS) generada con llama.cpp, pensada para desplegar el modelo en local mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI. El modelo base es un transformer causal de 8.190.735.360 parametros (8,19B) con una ventana de contexto maxima de 40.960 tokens.

La relevancia de esta publicacion radica en que reduce un modelo de 8,19B parametros a un repositorio de 5,1 GB gracias a la cuantizacion IQ4_XS con proteccion de tensores de entrada/salida en Q8_0, lo que permite ejecutarlo en GPU de consumo. El autor emplea una calibracion hibrida (chat multi-turno, tool calling, codigo y chain-of-thought) sobre el corpus bartowski_v6, orientada a preservar calidad en tareas de agente y matematicas. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, base Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (edicion i1-GGUF con iMatrix, proteccion de tensores Q8_0); el autor publica Q8_0, Q6_K, Q5_K_M y Q4_K_M por separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer causal denso de 8,19B parametros con 40.960 tokens de contexto, serializado en GGUF mediante llama.cpp. La cuantizacion es IQ4_XS, una cuantizacion no lineal compacta de 4 bits, generada con imatrix y con proteccion de los tensores de salida y embedding en Q8_0 para mitigar la perdida de calidad. El perfil de calibracion es kaggle_27b_q8 con corpus de referencia bartowski_v6.

La calibracion utilizada es un corpus hibrido de GGUFVault v6 con composicion declarada: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado es una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico chain-of-thought y fragmentos de codigo. No se dispone de informacion sobre el proceso de entrenamiento original de Qwen3-8B (tokens, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato ChatML, compatible con el template Qwen3.
- Razonamiento y modo "thinking" (el template usa etiquetas think para separar contenido de razonamiento y respuesta final).
- Tool calling / function calling con sintaxis JSON dentro de etiquetas tool_call y soporte de multi-step tool use.
- Capacidades de codigo, matematicas y chain-of-thought reforzadas por la calibracion de cuantizacion.
- Ventana de contexto de 40.960 tokens para conversaciones largas y documentos extensos.
- Compatibilidad de despliegue con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local de desarrollo: sobre Ollama o llama.cpp, el modelo atiende consultas de codigo y razonamiento con 40.960 tokens de contexto sin enviar datos a la nube.
- Atencion al cliente conversacional: multi-turno con contexto largo, ejecutado en una GPU de consumo para evitar costes de API.
- Agente con herramientas: el soporte de tool calling y multi-step permite orquestar funciones externas (busqueda, calculo, CRUD) en flujos automatizados.
- Resolucion razonada de problemas matematicos: la calibracion con gsm8k favorece tareas de chain-of-thought en entornos educativos o de soporte.
- Generacion de codigo en pipelines: integrable en herramientas de IDE o CI/CD como asistente local de completado y revision.
- RAG sobre documentacion propia: la ventana de 40K tokens permite inyectar varios documentos en el prompt para preguntas y respuestas.
- Evaluacion e investigacion: permite experimentar con modelos de 8B cuantizados en hardware modesto comparando IQ4_XS frente a K-Quants.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5 GB con IQ4_XS (repositorio de 5,1 GB); con K-Quants Q8_0 el consumo sube a unos 9-10 GB.
- GPU recomendadas: GPU de 8 GB o superior (RTX 3060 Ti, RTX 4060, RTX 4090, A100/H100 para mayor throughput).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en IQ4_XS; puede ejecutarse tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el autor indica compatibility con endpoints.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Qwen3-8B-i1-GGUF (este) | 8,19B | 40.960 | GGUF IQ4_XS | Apache 2.0 | no disponible |
| Qwen/Qwen3-8B | 8,19B | 40.960 | safetensors | Apache 2.0 | no disponible |
| ggufvault/Qwen3-8B-GGUF (K-Quants) | 8,19B | 40.960 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Sesgos: no disponibles en la informacion proporcionada; al ser una cuantizacion hereda los sesgos del modelo base Qwen3-8B.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; no se documentan mitigaciones.
- Cuantizacion de 4 bits (IQ4_XS): puede degradar precision en tareas muy sensibles en comparacion con BF16 o K-Quants mayores.
- Idiomas soportados no documentados en esta ficha; el autor no lista idiomas.
- Licencia Apache 2.0 permite uso comercial con atribucion; verificar termos del modelo base Qwen/Qwen3-8B.
- El template ChatML requiere "--jinja" en llama.cpp para el manejo correcto de herramientas y etiquetas think.
- Parametros de muestreo recomendados por el autor: temperature=0.6, top_p=0.95, top_k=20.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Linea upstream base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Version K-Quants: https://huggingface.co/ggufvault/Qwen3-8B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
