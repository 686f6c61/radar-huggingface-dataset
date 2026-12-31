# ggufvault/Qwen3-0.6B-GGUF

## Resumen

`ggufvault/Qwen3-0.6B-GGUF` es una conversión a formato GGUF del modelo Qwen3-0.6B original de Qwen (Alibaba), realizada por el usuario ggufvault mediante llama.cpp. El modelo base tiene 751.632.384 parámetros (aproximadamente 752M), arquitectura `Qwen3ForCausalLM` y una ventana de contexto de 40.960 tokens. Esta versión cuantizada está pensada para despliegue local en herramientas como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El repositorio ofrece cuantizaciones estáticas K-Quant en formatos Q6_K, Q5_K_M y Q4_K_M, lo que permite ejecutar el modelo en hardware muy modesto, incluidas CPU y GPU de consumo. El modelo está orientado a generación de texto conversacional con soporte de plantilla ChatML y de llamada a herramientas (tool calling) mediante etiquetas XML.

La relevancia actual de esta ficha radica en que Qwen3-0.6B es uno de los modelos más pequeños de la familia Qwen3 y su versión GGUF facilita experimentación local, prototipado de agentes y despliegues en entornos con recursos limitados, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, decoder-only) |
| Parametros totales | 751.632.384 (752M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado para llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer causal decoder-only (`Qwen3ForCausalLM`) con 752M de parámetros y una ventana de contexto máxima de 40.960 tokens. La plantilla de chat es ChatML compatible con modo de razonamiento (thinking), con tokens de parada `<|im_end|>` y `<|im_start|>`, y está embebida en el GGUF como `tokenizer.chat_template` (Jinja2, lista para `--jinja` en llama.cpp). Los valores de muestreo por defecto del `generation_config.json` son `temperature=0.6`, `top_p=0.95` y `top_k=20`.

Esta versión GGUF se ha generado mediante cuantización estática K-Quant con llama.cpp. El corpus de calibración empleado es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático y código. La model card no detalla los datos de entrenamiento originales del modelo base, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento (thinking) mediante etiquetas think, listo para su uso con la plantilla Jinja incluida.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de nombre y argumentos.
- Capacidad de razonamiento multi-paso en llamadas a herramientas (la plantilla gestiona `<tool_response>`).
- Generación de código, con calibración específica sobre instrucciones de Python.
- Razonamiento matemático básico (calibración sobre GSM8K).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Compatible con runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatible con la API de transformers mediante el formato GGUF.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo sin GPU dedicada: el modelo cabe en CPU con cuantización Q4_K_M y ofrece una ventana de 40.960 tokens para mantener contexto largo en conversaciones.
- Prototipado de agentes con tool calling: la plantilla ChatML con `<tool_call>` permite integrar el modelo en flujos de agentes que invocan funciones externas, con soporte multi-paso.
- Generación de código asistida en entornos de desarrollo sin conexión: el modelo ha sido calibrado con instrucciones de Python y puede emplearse en asistentes locales integrados en editores.
- Chat embebido en aplicaciones de escritorio o móviles: Ollama y LM Studio facilitan el despliegue del GGUF como backend local de chatbots con baja latencia y sin dependencia de la nube.
- Filtrado y clasificación de texto en pipelines de datos: el bajo coste de inferencia permite procesar lotes grandes de documentos con el modelo en Q4_K_M o Q5_K_M.
- Educación y experimentación: permite a investigadores estudiar comportamiento de modelos pequeños con modo thinking y tool calling sin necesidad de GPUs de gama alta.
- Enrutamiento y preprocesado en sistemas RAG locales: el modelo puede generar consultas iniciales, resumir fragmentos o decidir si se requiere una llamada adicional a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye únicamente datos de calibración (corpus `bartowski_v6`), sin métricas comparativas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización y tamaño de 752M parámetros): aproximadamente 0,5-0,9 GB para Q4_K_M, 0,6-1,0 GB para Q5_K_M, 0,7-1,2 GB para Q6_K, según overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, GTX 1650, RTX 3050, etc.); también funciona en Apple Silicon y en CPU x86/ARM.
- Cabe holgadamente en GPU de consumo y en CPU: es uno de los modelos más pequeños de la familia Qwen3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibilidad con el ecosistema llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dados los 752M de parámetros, se espera una latencia muy baja en hardware moderno, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B (este GGUF) | 752M | 40.960 | Apache 2.0 | Hugging Face (GGUF), llama.cpp, Ollama | Cuantizaciones K-Quant estáticas; tool calling y modo thinking |
| Qwen/Qwen3-0.6B (original) | 752M | 40.960 | Apache 2.0 | Hugging Face (safetensors) | Pesos sin cuantizar; requiere GPU o transformers |
| Qwen3-0.6B-i1-GGUF (ggufvault) | 752M | 40.960 | Apache 2.0 | Hugging Face | Variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) |
| No se dispone de datos comparativos con otros modelos similares | - | - | - | - | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada, pero al tratarse de un modelo de 752M de parámetros, es esperable un sesgo mayor y menor robustez que en modelos grandes; no hay análisis publicado.
- Riesgo de alucinación: alto en tareas complejas por el tamaño reducido del modelo; la model card no reporta evaluaciones de factualidad.
- Limitaciones de contexto: aunque el contexto técnico es de 40.960 tokens, no hay datos sobre el rendimiento efectivo en ventanas largas para un modelo de este tamaño.
- Idiomas soportados: no disponibles; la model card no detalla cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; revise los términos de Qwen3-0.6B original, igualmente Apache 2.0 según los metadatos.
- Caveat de producción: al ser una cuantización K-Quant estática, puede haber degradación en tareas sensibles a precisión (matemáticas, código); no se publican comparativas numéricas frente a los pesos originales.
- La calibración se basa en un corpus mixto, por lo que el equilibrio por dominio puede no ajustarse a casos de uso muy especializados.
- No se ha verificado compatibilidad con el endpoint de Hugging Face pese a la etiqueta `endpoints_compatible`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Variantes iMatrix iQuant: https://huggingface.co/ggufvault/Qwen3-0.6B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
