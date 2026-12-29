# ggufvault/Qwen3-4B-Base-GGUF

## Resumen
`ggufvault/Qwen3-4B-Base-GGUF` es una cuantizacion en formato GGUF del modelo base `Qwen/Qwen3-4B-Base`, publicada por el usuario ggufvault. Se trata de una conversion estatica mediante llama.cpp en cuatro variantes de K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensada para ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan o Open WebUI. El repositorio tiene 13,3 GB y contabiliza 2.048 descargas y 0 likes.

El modelo subyacente es un transformer causal de 4.022.468.096 parametros (4,02B) con arquitectura `Qwen3ForCausalLM`, una ventana de contexto maxima de 32.768 tokens y plantilla de chat ChatML con soporte de etiquetas think y de llamadas a herramientas. Al ser la variante Base (no la Instruct), el checkpoint no ha sido afinado para seguir instrucciones de forma nativa: la model card indica que la plantilla de chat se copia del modelo base y se marca como "Thinking-Ready".

Su relevancia practica esta en que permite desplegar un modelo de 4B con contexto de 32K en hardware de consumo, con calibracion multi-dominio (chat, tool calling, codigo y chain-of-thought) y licencia Apache 2.0, lo que facilita su evaluacion e integracion sin restricciones comerciales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos via llama.cpp); IQ4_NL, IQ4_XS, IQ3_M en el repo hermano i1-GGUF |
| Idiomas soportados | No disponible en los metadatos del Hub |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo cuantizado); modelo base original en safetensors en Qwen/Qwen3-4B-Base |

## Arquitectura y entrenamiento
El checkpoint cuantizado procede de `Qwen/Qwen3-4B-Base`, un transformer causal decoder-only de 4,02B parametros. La model card no detalla el numero de capas, dimensiones ocultas ni el regimen de entrenamiento del modelo base, por lo que esos datos figuran como no disponibles en esta ficha. La conversion a GGUF se realiza con llama.cpp mediante cuantizacion K-Quant estatica en cuatro niveles, con tamaño total del repositorio de 13,3 GB para el conjunto de ficheros.

La calibracion empleada por ggufvault es el corpus `bartowski_v6` (GGUFVault v6 Hybrid, descrito como mezcla de chat, herramientas, codigo y CoT). La composicion declarada combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de mezclar conversacion multi-turno, function/tool calling, razonamiento matematico y fragmentos de codigo. No se menciona RLHF, DPO ni otro post-entrenamiento adicional en la informacion disponible; el modelo base tampoco incorpora un post-entrenamiento de instrucciones especifico. El repositorio incrusta la plantilla Jinja2 de ChatML en `tokenizer.chat_template`, con logica para inyectar `<tools>` y para separar contenido de razonamiento mediante etiquetas think; los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Capacidades
- Generacion de texto autoregresiva en un contexto de hasta 32.768 tokens.
- Soporte de prompt ChatML con bloques de sistema, usuario y asistente, asi como tokens de parada definidos.
- Soporte de tool calling / function calling mediante plantilla Jinja2 con bloque `<tools>` y respuesta `<tool_call>` en formato JSON con `name` y `arguments`.
- Razonamiento en varios pasos influido por la etiqueta de pensamiento (thinking) en la plantilla y por los datos de calibracion con GSM8K.
- Razonamiento matematico basico y resolucion de problemas de varios pasos, segun la composicion del corpus de calibracion.
- Generacion de codigo, alineada con el uso de `python_code_instructions_18k_alpaca` en el corpus de calibracion.
- Conversacion multi-turno y gestion de contextos largos gracias a la ventana de 32K.
- Despliegue compatible con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y con la libreria `transformers` (`endpoints_compatible`).

## Casos de uso
- Atencion al cliente automatizada en local: conversaciones multi-turno con historial largo, apoyadas en la ventana de 32K y en la plantilla ChatML con bloques de sistema para fijar tono y politicas.
- Agentes con herramientas en entornos restringidos: la plantilla integrada y el formato `<tool_call>` permiten conectar APIs internas sin depender de servicios en la nube.
- Asistentes de programacion en IDE o CLI: uso de Q4_K_M o Q5_K_M para autocompletado y explicacion de fragmentos de codigo en equipos con una unica GPU de consumo.
- Evaluacion e investigacion de modelos cuantizados: comparar calidad de Q8_0 frente a Q4_K_M con el mismo prompt y hardware, usando la calibracion multi-dominio para medir deriva de calidad.
- Procesamiento de documentos extensos: clasificacion, resumen o extraccion de entidades sobre textos que caben en 32K tokens, ejecutados en Ollama o llama.cpp para entornos con requisitos de privacidad.
- Base para fine-tuning y adaptadores: al ser una variante Base, sirve como punto de partida para ajustar sobre dominios concretos antes de cuantizar, o para integrar en pipelines de evaluacion reproducibles en LM Studio o Jan.
- Prototipado de RAG local: indexar documentacion interna y generar respuestas con citas, aprovechando el contexto largo y la ausencia de coste por llamada en API.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe el corpus de calibracion y no reporta metricas de MMLU, HumanEval, GSM8K ni comparativas de perplejidad por nivel de cuantizacion.

## Requisitos de hardware
- VRAM estimada para inferencia (4,02B parametros, sin contar overhead de contexto y KV cache): aproximadamente 4,5 GB con Q8_0, 3,5-3,7 GB con Q6_K, 3,0-3,2 GB con Q5_K_M y 2,5-2,8 GB con Q4_K_M; el KV cache de 32K anade varios GB adicionales segun configuracion.
- GPU recomendadas: RTX 4090/4080/3090 (24/16/24 GB) para Q8_0 con contexto completo; RTX 4070/4060 Ti 16 GB para Q6_K o Q5_K_M con contextos largos; RTX 3060 12 GB o GPU integradas con 8 GB para Q4_K_M con contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB de VRAM usando Q4_K_M o Q5_K_M con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y la libreria `transformers` (repo marcado como `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, cabe senalar que el propio autor publica el repositorio hermano `ggufvault/Qwen3-4B-Base-i1-GGUF` con cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M), que ofrece alternativas de menor tamaño con posible menor calidad; no hay datos de rendimiento publicados para comparar.

## Limitaciones y advertencias
- Es un modelo Base: no ha recibido un post-entrenamiento de instrucciones, por lo que puede no seguir ordenes directas de forma fiable pese a la plantilla ChatML incluida.
- Riesgo de alucinacion: sin datos de evaluacion publicados no se conoce su tasa de error factual; es especialmente relevante en contexto largo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los sesgos dependeran del corpus de entrenamiento de Qwen3-4B-Base.
- Idiomas soportados: no disponibles en los metadatos del Hub; la calibracion emplea corpus predominantemente en ingles (OpenHermes-2.5, GSM8K, Alpaca), lo que puede afectar a la calidad en castellano.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar la licencia del modelo base Qwen/Qwen3-4B-Base antes de produccion.
- Cuantizacion: los K-Quant estaticos implican perdida de precision frente al safetensors original; el corpus de calibracion no esta orientado al castellano, por lo que el deterioro puede ser mayor en ese idioma.
- Contexto: los 32K tokens declarados requieren memoria adicional de KV cache; en tarjetas de 8-12 GB habra que reducir el contexto.
- Tokens de parada: sin configurar `<|im_end|>` y `<|im_start|>` en el runtime, las generaciones pueden continuar indefinidamente.
- El repositorio contiene solo ficheros GGUF; para usarlo en entrenamiento o fine-tuning hay que partir del modelo base original.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Repositorio i1-GGUF (iQuants ponderados): https://huggingface.co/ggufvault/Qwen3-4B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
