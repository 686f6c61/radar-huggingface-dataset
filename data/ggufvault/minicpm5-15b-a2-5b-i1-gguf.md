# ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-i1-GGUF es una cuantización en formato GGUF del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario ggufvault. El modelo base es un transformer de arquitectura Mixture of Experts (MiniCPM5MoEForCausalLM) con 15.000 millones de parámetros totales y 2.500 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos MoE de eficiencia alta para despliegue en dispositivo.

La relevancia de esta versión radica en que ofrece pesos cuantizados con matriz de importancia (imatrix) en formatos IQ4_NL e IQ4_XS, pensados para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Con una ventana de contexto de 524.288 tokens y soporte de tool calling mediante plantilla ChatML, el modelo apunta a casos de uso de agentes locales, conversación de contexto largo y automatización en hardware de consumo.

El repositorio ocupa 17,2 GB e incluye el fichero de calibración imatrix.dat, lo que permite reproducir el proceso de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (MoE, transformer) |
| Parametros totales | 15.002.556.640 (15,00B) |
| Parametros activos | 2,5B (según nombre del modelo: A2.5B) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix, tensor-locked sota_protect) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura MiniCPM5MoEForCausalLM, una variante de Mixture of Experts con 15,00B de parámetros totales y 2,5B activos. La cuantización se ha realizado con llama.cpp aplicando una matriz de importancia (imatrix) calibrada sobre el corpus bartowski_v6, un mix híbrido de chat, tool calling, código y chain-of-thought que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se procesaron 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibración) y se aplicó protección de tensores mediante la opción sota_protect.

Los datasets de entrenamiento declarados en la model card del modelo base son openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code y openbmb/UltraData-SFT-2605. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y modo thinking mediante plantilla ChatML "Thinking-Ready" (etiquetas think).
- Soporte de tool calling / function calling con formato XML dentro de etiquetas function y param, y formato JSON dentro de tool_call.
- Soporte de agentes con múltiples llamadas a herramientas encadenadas (multi-step tool use) según la plantilla Jinja2.
- Contexto largo de hasta 524.288 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades matemáticas y de código inferidas por los datasets de entrenamiento (UltraData-Math, UltraData-Code) y el corpus de calibración.
- No se declaran capacidades de visión ni audio en la información disponible.

## Casos de uso

- Agentes locales de automatización: el modelo puede encadenar llamadas a herramientas mediante el formato XML/JSON de la plantilla ChatML y ejecutarse en Ollama o llama.cpp, lo que permite construir agentes que consulten APIs, ejecuten comandos o gestionen ficheros sin salir del dispositivo.
- Asistente de contexto largo para análisis documental: con 524.288 tokens de ventana, puede resumir o responder preguntas sobre contratos, informes o bases de código extensas sin trocear el contenido.
- Atención al cliente multilingüe (inglés y chino): la plantilla ChatML con tokens de parada im_end e im_start facilita integrar el modelo en pipelines conversacionales multi-turno con historial persistente.
- Generación de código asistida en local: los datasets UltraData-Code y el corpus de calibración con python_code_instructions sugieren buen rendimiento en tareas de programación; puede desplegarse con LM Studio para autocompletado y refactorización sin conexión.
- Razonamiento matemático con modo thinking: el soporte de etiquetas think permite activar cadenas de razonamiento explícitas para problemas de matemáticas o lógica, útil en tutores educativos.
- Despliegue en edge AI: al tener solo 2,5B parámetros activos y cuantizaciones IQ4, es viable en portátiles y equipos de consumo con GPU modesta, ideal para prototipos de agentes embebidos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye imatrix.dat y los parámetros de calibración, lo que permite reproducir la cuantización y comparar IQ4_NL frente a IQ4_XS en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4 (aprox. 4 bits por peso) y 15,00B parámetros totales, se estiman entre 8 y 10 GB de VRAM para los pesos, más overhead de contexto KV; el tamaño del repo es de 17,2 GB, lo que indica que los ficheros GGUF individuales rondan esa cifra o menos según el nivel de cuantización.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB y H100 para despliegues con contexto muy largo; en GPUs de 12-16 GB (RTX 4080, RTX 4070 Ti) es posible con IQ4_XS y contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con holgura y en RTX 4070/4080 con contexto moderado; también en Apple Silicon con memoria unificada de 16 GB o superior.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la plantilla Jinja2 está embebida en tokenizer.chat_template y requiere --jinja en llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser MoE con 2,5B activos, se espera un throughput superior al de un modelo denso de 15B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-i1-GGUF (este) | 15,00B / 2,5B | 524.288 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS) | Hugging Face |
| MiniCPM5-15B-A2.5B (base) | 15,00B / 2,5B | 524.288 | apache-2.0 | safetensors | Hugging Face |
| MiniCPM5-15B-A2.5B-GGUF (K-Quants) | 15,00B / 2,5B | 524.288 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- La cuantización IQ4 introduce pérdida de precisión frente al modelo base en safetensors; para tareas sensibles conviene usar Q6_K o Q8_0 del repositorio de K-Quants.
- La ventana de 524.288 tokens es la máxima declarada, pero el rendimiento efectivo en contextos muy largos no está verificado con benchmarks.
- La plantilla de chat requiere --jinja en llama.cpp para el soporte completo de tool calling y multi-step; sin ella, el formato de herramientas puede fallar.
- Licencia apache-2.0 permisiva para uso comercial, pero conviene revisar los términos del modelo base openbmb/MiniCPM5-15B-A2.5B por si impone condiciones adicionales.
- El repositorio tiene 0 likes y 710 descargas en el momento de la consulta; es una cuantización de terceros, no oficial de OpenBMB, por lo que la reproducibilidad depende del autor ggufvault.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio de K-Quants: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-GGUF
- Fichero de calibración imatrix.dat: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF/resolve/main/imatrix.dat
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
