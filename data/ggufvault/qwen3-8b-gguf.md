# ggufvault/Qwen3-8B-GGUF

## Resumen
Qwen3-8B-GGUF es la conversión a formato GGUF del modelo Qwen3-8B desarrollado por Alibaba Qwen, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 8.190.735.360 parámetros (~8,19 B) orientado a generación de texto conversacional y razonamiento, cuantizado con llama.cpp para su despliegue local en entornos como Ollama, llama.cpp, LM Studio, Jan u Open WebUI.

El modelo base emplea la arquitectura Qwen3ForCausalLM, con una ventana de contexto máxima de 40.960 tokens y una plantilla de chat ChatML compatible con razonamiento (etiquetas think) y con tool calling mediante etiquetas XML `tool_call`. Esta conversión estática de cuantización K-Quant ofrece variantes Q6_K, Q5_K_M y Q4_K_M, además de referencia a una edición de cuantizaciones ponderadas IQ disponibles en otro repositorio del mismo autor.

Su relevancia radica en que permite ejecutar un modelo de 8 B con 40 K de contexto y capacidades de agente y tool calling en hardware de consumo y estaciones de trabajo, manteniendo licencia Apache 2.0 y compatibilidad con el ecosistema de inferencia local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parámetros totales | 8.190.735.360 (~8,19 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticos K-Quant); edición IQ en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base); repositorio de 18,8 GB |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer causal estándar denominada Qwen3ForCausalLM, con 8,19 B de parámetros densos y soporte nativo de una ventana de contexto de hasta 40.960 tokens. La plantilla de chat es ChatML, preparada para razonamiento (etiquetas think) y para invocación de herramientas mediante etiquetas `tool_call` con JSON de nombre y argumentos. La conversión a GGUF se realizó con llama.cpp mediante cuantización estática K-Quant y mantiene la información del tokenizer y la plantilla Jinja2 embebida en el GGUF.

El proceso de cuantización utilizó el corpus de calibración bartowski_v6 en su versión "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por el dataset de calibración de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. Este mix busca preservar el comportamiento en conversación multi-turno, llamada a funciones, razonamiento matemático y generación de código tras la cuantización. Los ajustes de muestreo recomendados por el modelo base son temperature=0,6, top_p=0,95 y top_k=20; los tokens EOS son `<|im_end|>` y `<|im_start|>`.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla ChatML y 40.960 tokens de contexto.
- Razonamiento en cadena de pensamiento mediante etiquetas think en la plantilla.
- Soporte de tool calling y function calling con salida JSON delimitada por etiquetas XML `tool_call`.
- Capacidades de agente y razonamiento multi-paso, con manejo específico de mensajes `tool_response` en la plantilla.
- Generación de código y matemáticas, reflejadas en el corpus de calibración (instrucciones de Python, GSM8K).
- Compatibilidad con endpoints y runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada: conversaciones multi-turno con seguimiento de contexto amplio gracias a los 40.960 tokens, integrable en Ollama o llama.cpp en infraestructura on-premise.
- Agentes locales con tool calling: el modelo emite llamadas a funciones en JSON dentro de `tool_call`, permitiendo encadenar herramientas en flujos multi-paso desde Open WebUI o LM Studio.
- Asistente de código en escritorio: generación y explicación de fragmentos en Python y otros lenguajes, aprovechando el ajuste de calibración sobre instrucciones de código.
- Razonamiento matemático paso a paso: uso en modo razonamiento con etiquetas think para resolver problemas con trazas intermedias antes de la respuesta final.
- Chat corporativo privado: ejecución completamente local con pesos GGUF cuantizados, evitando envío de datos a la nube y con licencia Apache 2.0 para uso comercial.
- Prototipado de investigaciones sobre cuantización: el repositorio sirve para comparar calidad entre Q8_0, Q6_K, Q5_K_M y Q4_K_M sobre el mismo modelo base.
- Integración en pipelines de evaluación: el tag eval-results sugiere su uso para medir degradación por cuantización frente a Qwen/Qwen3-8B original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 4,5 GB y 9 GB según cuantización (Q4_K_M aprox. 4,5-5 GB; Q5_K_M aprox. 5,5-6 GB; Q6_K aprox. 6,5-7 GB; Q8_0 aprox. 8,5-9 GB), más espacio para la clave-valor de contexto.
- GPU recomendadas: adecuado para RTX 3090/4090, A10, L4, A100 y H100; también funciona en CPU con cuantizaciones bajas.
- Cabe en GPU de consumo: sí en GPU con 8 GB o más para Q4_K_M/Q5_K_M, y 12-16 GB para cuantizaciones mayores con contexto extenso.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tag endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-GGUF (este) | 8,19 B | 40.960 | Apache 2.0 | Hugging Face, GGUF | Cuantizaciones Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Qwen/Qwen3-8B | 8,19 B | 40.960 | Apache 2.0 | Hugging Face, safetensors | Modelo base original sin cuantizar |
| ggufvault/Qwen3-8B-i1-GGUF | 8,19 B | 40.960 | Apache 2.0 | Hugging Face, GGUF | Cuantizaciones ponderadas IQ4_NL, IQ4_XS, IQ3_M |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; conviene asumir sesgos típicos de modelos entrenados con datos web.
- Riesgo de alucinación propio de modelos de 8 B, especialmente en contextos largos de hasta 40.960 tokens.
- Idiomas soportados no especificados en la ficha, aunque el modelo base se publicita como multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar condiciones del modelo base Qwen/Qwen3-8B.
- La cuantización introduce pérdida de precisión; el autor no publica resultados de evaluación comparativos.
- La plantilla de chat depende de `--jinja` en runtime; sin ella, el tool calling y el formato de thinking pueden romperse.
- Repositorio de 18,8 GB con solo 1.430 descargas y 0 likes al momento de la consulta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Linaje base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Edición IQ: https://huggingface.co/ggufvault/Qwen3-8B-i1-GGUF
- Organización: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
