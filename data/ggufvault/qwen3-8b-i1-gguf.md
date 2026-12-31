# ggufvault/Qwen3-8B-i1-GGUF

## Resumen

Qwen3-8B-i1-GGUF es una version cuantizada en formato GGUF del modelo Qwen/Qwen3-8B, publicada por el usuario ggufvault. El modelo original pertenece a la familia Qwen3 de Alibaba y esta disenado para generacion de texto, razonamiento, codigo y uso conversacional con soporte de tool calling. Esta version concreta aplica cuantizacion no lineal IQ4_XS con iMatrix (perfil tensor-protected) generada con llama.cpp, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo cuenta con 8.190.735.360 parametros (aproximadamente 8,19 mil millones), una arquitectura Qwen3ForCausalLM de tipo transformer causal con una ventana de contexto maxima de 40.960 tokens y plantilla ChatML compatible con modo de razonamiento (etiquetas think). La cuantizacion IQ4_XS reduce el tamano a 5,1 GB en el repositorio, lo que permite ejecutarlo en GPU de consumo con 8-12 GB de VRAM.

Su relevancia ahora radica en que ofrece un modelo de 8B de calidad con contexto de 40K, tool calling y licencia Apache 2.0 en un formato directamente consumible por los runners locales mas populares, lo que lo convierte en una opcion practica para prototipado, agentes locales y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil tensor-protected con Q8_0 en output/embeddings) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer causal de tipo decoder-only con 8,19 mil millones de parametros y ventana de contexto nativa de 40.960 tokens. Qwen3 incorpora la plantilla ChatML con soporte de etiquetas think para modo de razonamiento, y su plantilla de chat en el GGUF es compatible con tool calling mediante etiquetas XML tool_call y tool_response.

Esta publicacion no reentrena el modelo: lo cuantiza a IQ4_XS usando llama.cpp con iMatrix, un esquema de cuantizacion no lineal con proteccion de tensores criticos (Q8_0 en output y embeddings). El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de muestreo por defecto del modelo base son temperature=0.6, top_p=0.95 y top_k=20. No se han publicado detalles sobre datos de entrenamiento del modelo original (tokens, composicion, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Modo de razonamiento (etiquetas think) segun la plantilla Qwen3.
- Soporte de tool calling / function calling mediante etiquetas XML tool_call.
- Razonamiento multi-paso y uso como agente con llamadas a funciones encadenadas.
- Generacion de codigo y resolucion de problemas matematicos (el corpus de calibracion incluye Python y GSM8K).
- Capacidad multilingue del modelo base: no disponible en la informacion proporcionada.
- No se describen capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente automatizada: con 40.960 tokens de contexto, el modelo puede mantener conversaciones largas y recordar el historial de paginas o interacciones previas sin truncar.
- Asistente de codigo en local: la cuantizacion IQ4_XS y el soporte de tool calling permiten integrarlo en editores como LM Studio o Jan para autocompletar y revisar codigo sin enviar datos a la nube.
- Agente local con herramientas: la plantilla ChatML tool-ready admite flujos de llamada a funciones encadenados, adecuados para automatizar tareas de escritorio o scripts locales.
- Clasificacion y resumen de documentos largos: la ventana de 40K permite procesar contratos, informes o articulos completos en una sola pasada.
- Prototipado de chatbots RAG: combinado con Ollama o llama.cpp se puede conectar a bases vectoriales para responder preguntas sobre documentacion interna con datos privados.
- Razonamiento matematico y resolucion de problemas: el modo think y el entrenamiento original orientado a CoT son utiles para tutoria educativa o generacion de soluciones paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card solo indica que el repositorio tiene la etiqueta eval-results y que la calibracion se realizo con el corpus bartowski_v6, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni comparaciones.

## Requisitos de hardware

- VRAM estimada: con cuantizacion IQ4_XS (5,1 GB de pesos) se recomienda entre 8 y 12 GB de VRAM para inferencia comoda con contexto completo de 40K.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090, A10G, L4, A100/H100 para mayor throughput.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM (por ejemplo RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y teoricamente vLLM mediante conversion; la model card recomienda los runners de llama.cpp y afines.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/Qwen3-8B-i1-GGUF (este) | 8,19B | 40.960 | apache-2.0 | GGUF para llama.cpp/Ollama |
| ggufvault/Qwen3-8B-GGUF (K-quants estandar) | 8,19B | 40.960 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Qwen/Qwen3-8B (original) | 8,19B | 40.960 | apache-2.0 | safetensors en Hugging Face |
| Qwen/Qwen3-8B-Base (no instruct) | 8,19B | no disponible | apache-2.0 | safetensors en Hugging Face |

Los modelos comparables de otros autores no estan disponibles en la informacion proporcionada; solo se pueden citar las variantes del propio Qwen3-8B.

## Limitaciones y advertencias

- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo original en BF16; no se han publicado mediciones de esa perdida.
- Riesgo de alucinacion propio de un modelo de 8B, mayor en tareas con contexto muy largo o dominios especializados.
- Los idiomas soportados no estan documentados en la ficha; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias de calidad ni soporte.
- La plantilla de chat usa etiquetas XML especificas (tool_call, tool_response) y etiquetas think; si el cliente no las respeta puede degradar el comportamiento.
- El repositorio de 5,1 GB necesita espacio local y un runner actualizado que soporte IQ4_XS (llama.cpp reciente u Ollama actual).
- Los parametros de muestreo (temperature 0.6, top_p 0.95, top_k 20) deben respetarse para evitar respuestas pobres o incoherentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-8B-i1-GGUF
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen/Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante K-quants: https://huggingface.co/ggufvault/Qwen3-8B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- OpenHermes-2.5 (dataset de calibracion): https://huggingface.co/teknium/OpenHermes-2.5
- GSM8K (dataset de calibracion): https://huggingface.co/openai/gsm8k
- python_code_instructions_18k_alpaca (dataset de calibracion): https://huggingface.co/iamtarun/python_code_instructions_18k_alpaca
