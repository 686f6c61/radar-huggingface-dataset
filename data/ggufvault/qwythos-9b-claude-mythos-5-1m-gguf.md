# ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M-GGUF es la distribucion en formato GGUF cuantizado del modelo Qwythos-9B-Claude-Mythos-5-1M, publicado por el usuario ggufvault a partir del modelo original de empero-ai. Esta pensado para ejecucion local en entornos con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, e incluye cuantizaciones estaticas K-Quant en Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El modelo cuenta con aproximadamente 9,41 mil millones de parametros (8.953.803.264 segun los metadatos del Hub), arquitectura Qwen3_5ForConditionalGeneration y una ventana de contexto anunciada de 1M tokens. La ficha se centra en las capacidades de razonamiento, generacion de codigo, function calling y tool use, con plantilla de chat ChatML preparada para modo pensamiento y un perfil "uncensored". El repositorio ocupa 30,9 GB y acumula 2.289 descargas desde su creacion el 14 de diciembre de 2026.

Su relevancia actual radica en que permite desplegar en hardware de consumo un modelo de casi 9B con contexto muy largo y soporte de herramientas, compitiendo directamente con otros modelos Qwen 3.5 de tamano similar. La licencia Apache 2.0 y la disponibilidad de multiples niveles de cuantizacion facilitan su integracion en prototipos y despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen 3.5) |
| Parametros totales | 9,41B (8.953.803.264 en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens (segun tag 1M-context y nombre del modelo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes IQ4_NL, IQ4_XS, IQ3_M en el repo i1 |
| Idiomas soportados | Ingles (tag language: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), repo de origen en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, propia de la familia Qwen 3.5, con atencion estandar de transformer y soporte para entradas multimodales en la plantilla Jinja (referencias a imagen y video con tokens de vision). La ventana de contexto anunciada alcanza 1M tokens, lo que lo situa en la categoria de modelos de contexto largo. El modelo pasa por una fase de SFT (tag sft) y no se documentan en la informacion disponible datos de RLHF, DPO ni el volumen o composicion del corpus de entrenamiento.

La cuantizacion GGUF se ha realizado con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion) orientados a chat multiturno, function calling, matematicas con chain-of-thought y codigo. La plantilla de chat ChatML se copia del modelo base y esta embebida en el campo tokenizer.chat_template del GGUF; los tokens de parada son <|im_end|> y <|im_start|>, con soporte de etiquetas think para modo razonamiento y formato de tool call basado en JSON dentro de etiquetas tool_call.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML y modo pensamiento (etiquetas think).
- Razonamiento de tipo chain-of-thought, reforzado por la presencia de gsm8k en la calibracion.
- Generacion de codigo y asistencia de programacion, con instrucciones de codigo Python en la calibracion.
- Function calling y tool use estructurado mediante JSON en etiquetas tool_call.
- Soporte de agentes y razonamiento multi-paso, con un contexto de hasta 1M tokens.
- Perfil "uncensored", con menor rechazo a peticiones.
- Plantilla con soporte de vision y video en tokens de entrada (vision_start, image_pad, video_pad), aunque el alcance real multimodal del modelo base no se documenta en la informacion disponible.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Asistente local de programacion: con Q4_K_M o Q5_K_M puede ejecutarse en una GPU de consumo de 24 GB y usarse como copiloto que recibe contexto de un repositorio completo gracias a la ventana de 1M tokens.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno con historial extenso; la plantilla ChatML y los tokens de parada definidos facilitan la integracion en servidores de chat.
- Agentes que llaman a herramientas: con el formato JSON en etiquetas tool_call se puede montar un agente que consulte APIs, busque informacion y ejecute acciones encadenadas.
- Analisis de documentos largos: resumen y preguntas sobre contratos, manuales o bases de codigo que superan el contexto de modelos 8K, aprovechando la ventana anunciada de 1M tokens.
- Pipeline de razonamiento matematico: generar soluciones paso a paso con modo pensamiento en entornos educativos o de evaluacion automatica.
- Despliegue local con Ollama o LM Studio: usuarios que quieren privacidad total sin enviar datos a la nube pueden cargar los GGUF directamente en escritorio con interfaz grafica.
- Prototipado en CI/CD: usar Q8_0 para evaluar calidad de salida y Q4_K_M para inferencia rapida en servidores de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (contexto corto a medio): Q8_0 en torno a 9-10 GB; Q6_K en torno a 7-8 GB; Q5_K_M en torno a 6-7 GB; Q4_K_M en torno a 5-6 GB. Con contexto de 1M tokens la KV cache puede consumir decenas de GB adicionales segun configuracion.
- GPUs recomendadas: A100 40/80 GB o H100 80 GB para contexto largo completo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones Q5_K_M y superiores con contexto moderado.
- Cabida en GPU de consumo: si, en RTX 3090, 4090, 4080 (16 GB) y tarjetas de 12 GB con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el autor no menciona vLLM ni TGI para esta distribucion GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M-GGUF | 9,41B | 1M tokens | sin benchmarks publicados | Apache 2.0 | HF ggufvault |
| Qwen/Qwen3.5-9B (upstream) | no disponible | no disponible | no disponible | Apache 2.0 | HF Qwen |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M (base) | 9,41B | 1M tokens | no disponible | Apache 2.0 | HF empero-ai |

Los tres modelos comparten linaje (Qwen 3.5 9B como origen) y licencia Apache 2.0; la diferencia principal de esta distribucion es el formato GGUF cuantizado para inferencia local.

## Limitaciones y advertencias

- El modelo solo declara ingles como idioma soportado; no hay garantias de calidad en castellano ni otros idiomas.
- No existen benchmarks publicados en la informacion disponible; el rendimiento real debe validarse en tareas propias.
- El perfil "uncensored" puede producir respuestas sin filtros, lo que implica riesgo en aplicaciones de cara al publico.
- Riesgo de alucinacion estandar en modelos de 9B; en contextos de 1M tokens la atencion a la informacion central puede degradarse sin tecnicas como retrieval.
- La ventana de 1M tokens anunciada puede no estar soportada de forma efectiva en llama.cpp con las cuantizaciones mas agresivas; verificar limite real con cada runtime.
- Aunque la plantilla menciona vision y video, no hay documentacion que confirme que el repo GGUF incluya pesos de vision utilizables en llama.cpp.
- La cuantizacion se realizo con solo 20.480 tokens de calibracion, lo que puede afectar la calidad de los niveles Q4_K_M y Q5_K_M frente a cuantizaciones con calibracion mas extensa.
- La licencia Apache 2.0 permite uso comercial; no obstante, el modelo base no detalla restricciones adicionales en esta ficha.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Repo de cuantizaciones i1 (IQ): https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Upstream Qwen 3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
