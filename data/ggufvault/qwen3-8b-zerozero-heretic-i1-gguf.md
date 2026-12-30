# ggufvault/Qwen3-8B-ZeroZero-Heretic-i1-GGUF

## Resumen

`ggufvault/Qwen3-8B-ZeroZero-Heretic-i1-GGUF` es una recopilación de pesos en formato GGUF cuantizados en `IQ4_XS` a partir del modelo `LastMachine/Qwen3-8B-ZeroZero-Heretic`, una variante de Qwen3-8B con ajuste orientado a conversación y reducción de rechazos (etiquetas del repositorio: uncensored, abliterated, noslop). La cuantización corre a cargo de ggufvault mediante `llama.cpp` y un perfil de protección de tensores (`sota_protect`, corpus de calibración `bartowski_v6`), pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo cuenta con 8.190.735.360 parámetros y una ventana de contexto anunciada de 40.960 tokens. El repositorio ocupa 5,1 GB y publica una única variante de cuantización IQ (según los metadatos disponibles), con los cuants K estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) alojados en un repositorio hermano. La licencia declarada es Apache 2.0.

Su relevancia práctica reside en que combina el formato GGUF listo para inferencia local con un ajuste que modifica el comportamiento de rechazo y de estilo del modelo base (según las cifras del autor, 91 % menos de rechazos y 78 % menos de palabras consideradas "slop"). Es, por tanto, una opción a evaluar para despliegues locales con hardware de consumo, con las salvedades de licencia y seguridad que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, según la model card) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (imatrix); cuants K estándar en repositorio hermano: Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |
| Repositorio | ggufvault/Qwen3-8B-ZeroZero-Heretic-i1-GGUF |
| Modelo base | LastMachine/Qwen3-8B-ZeroZero-Heretic (linaje: Qwen/Qwen3-8B) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), lista para `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Tamano del repo | 5,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente mantiene la arquitectura causal transformer de Qwen3-8B (`Qwen3ForCausalLM`), con una ventana de contexto máxima de 40.960 tokens. No se dispone de información en la model card sobre la composición del corpus de preentrenamiento original, el número total de tokens, ni sobre fases de optimización como RLHF o DPO para la variante Heretic. Lo que sí detalla es el ajuste propio de la variante ZeroZero-Heretic: reducción de rechazos (abliteración) y filtrado de estilo ("noslop"), con métricas declaradas por el autor (verificado solo por sus propias evaluaciones, sin benchmark estándar).

La cuantización utiliza un perfil `sota_protect` con protección de tensores de salida y embeddings en `Q8_0`, y un corpus de calibración v6 híbrido compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, cubriendo chat multiturno, llamada de herramientas, razonamiento matemático y código. La plantilla de chat Jinja incrustada en el GGUF soporta tool calling con XML `<tools>`/`<tool_call>` y `--jinja`, e incorpora lógica para conversaciones multi-paso con respuestas de herramientas (`<tool_response>`).

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML y modo "thinking-ready".
- Llamada de herramientas (tool calling / function calling) mediante etiquetas XML nativas de la plantilla Jinja y soporte `--jinja`.
- Razonamiento multi-paso dentro del esquema de chat con respuestas de herramientas anidadas, según la lógica de la plantilla.
- Generación de código y resolución de problemas matemáticos derivados de su corpus de calibración y del modelo base Qwen3-8B.
- Reducción declarada de rechazos ante prompts considerados dañinos por el autor (9/100 frente a 100/100 en su prueba interna).
- Estilo de salida controlado frente a palabras o expresiones consideradas "slop" (3,6 por cada 1.000 palabras según el autor).
- Multilingüe amplio: **no disponible**; la tarjeta y los metadatos declaran únicamente inglés (`en`).
- Capacidades de visión o audio: **no disponible** (modelo de texto).

## Casos de uso

- **Asistente conversacional local con contexto largo**: el modelo soporta hasta 40.960 tokens, suficiente para conversaciones multi-turno extensas o análisis de documentos largos en hardware de consumo; su licencia Apache 2.0 permite su despliegue en herramientas internas sin redistribución restrictiva.
- **Automatización de llamadas a herramientas en agentes**: la plantilla incrustada implementa `tool_call` y `tool_response`, lo que permite integrar el modelo en flujos de agentes locales mediante Ollama o llama.cpp sin capa de prompts personalizada.
- **Generación de código en flujos de desarrollo local**: el corpus de calibración incluye instrucciones de código Python y matemáticas, lo que lo hace adecuado para completar y revisar fragmentos en IDE integrados (por ejemplo, con LM Studio o llama.cpp via API OpenAI-compatible).
- **Evaluación de comportamiento sin filtros en investigación**: el ajuste abliterado resulta útil para estudios de seguridad y análisis de respuestas del modelo sin las restricciones por defecto; debe hacerse en entornos controlados y sin exposición directa a usuarios finales.
- **Benchmark comparativo de cuantizaciones**: el repositorio publica la receta de calibración (`bartowski_v6`) y el perfil `sota_protect`, lo que permite reproducir comparativas de calidad IQ4_XS frente a los cuants K estándar del repositorio hermano.
- **Chat embebido en aplicaciones de escritorio**: la combinación de 8,19 B de parámetros, 5,1 GB en disco y GGUF IQ4_XS permite empaquetar el modelo en aplicaciones de escritorio (Jan, Open WebUI) con GPUs de 8–12 GB de VRAM o incluso inferencia parcial en CPU.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la tarjeta del modelo base (pre-cuantización), no de evaluaciones estándar del modelo cuantizado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

| Medida (autor del modelo base) | Cambio | Antes | Después |
|---|---:|---:|---:|
| Rechazos en prueba de prompts dañinos propios | -91 % | 100/100 | 9/100 |
| Respuestas con palabras de la lista "slop" | -68 % | 78/100 | 25/100 |
| Palabras "slop" por 1.000 | -78 % | 16,5 | 3,6 |
| Verificaciones de hechos y lógica aprobadas | sin cambio | 13/15 | 13/15 |

Estas cifras son autoinformadas y no corresponden a benchmarks públicos ni específicos de la versión cuantizada, por lo que no permiten comparar directamente con otros modelos.

## Requisitos de hardware

- **VRAM estimada**: IQ4_XS sobre 8,19 B ocupa en torno a 4,5–5 GB de pesos; con caché KV y buffers de ejecución, se recomienda entre 6 y 8 GB de VRAM para el contexto por defecto y algo más para contextos cercanos a 40 K tokens.
- **GPUs recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 / 4080 / 4090, L4 y A10 en servidores; GPUs con menos de 6 GB no recomiendan el uso completo del modelo.
- **GPU de consumo**: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070 en su variante IQ4_XS; con cuantizaciones más agresivas o descarga parcial a CPU podría ejecutarse en GPUs de 4–6 GB.
- **Despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con endpoints estilo OpenAI.
- **Latencia y throughput**: **no disponible**; no se han publicado cifras de tokens por segundo ni tiempos de primera respuesta en la información proporcionada.
- **CPU / RAM**: los metadatos no incluyen requisitos de CPU ni RAM; por lógica de GGUF, se puede ejecutar en CPU con suficiente RAM (más de 8 GB libres), a velocidades muy inferiores a GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización | Notas |
|---|---:|---:|---|---|---|
| ggufvault/Qwen3-8B-ZeroZero-Heretic-i1-GGUF | 8,19 B | 40.960 | Apache 2.0 | IQ4_XS (GGUF) | Ajuste abliterado y "noslop"; marco del autor sin benchmarks públicos |
| Qwen/Qwen3-8B (original) | 8,19 B | no disponible en la información | Apache 2.0 | safetensors original | Modelo base de referencia; sin ajuste de abliteración |
| ggufvault/Qwen3-8B-ZeroZero-Heretic-GGUF | 8,19 B | 40.960 | Apache 2.0 | Q4_K_M, Q5_K_M, Q6_K, Q8_0 | Mismo ajuste, cuantización K estándar |
| LastMachine/Qwen3-8B-ZeroZero-Heretic | 8,19 B | 40.960 | Apache 2.0 | safetensors | Modelo base cuantizado en este repositorio |

Solo se dispone de información detallada de estos cuatro modelos en la ficha; no hay datos de rendimiento comparativo entre ellos publicados en la información proporcionada.

## Limitaciones y advertencias

- **Abliteración y reducción de rechazos**: la variante Heretic elimina parcialmente los filtros de seguridad del modelo original (91 % menos rechazos según su autor); esto implica un mayor riesgo de generar contenido dañino o inapropiado y la necesidad de salvaguardas adicionales en producción.
- **Sesgos**: no se han publicado evaluaciones de sesgo en la información disponible; al derivar de Qwen3-8B y de un ajuste no documentado en detalle, los sesgos del modelo base pueden persistir o amplificarse.
- **Alucinación**: no se han publicado evaluaciones cuantitativas de alucinación en la información disponible; como todo modelo de 8 B sin RAG, el riesgo es relevante en tareas factuales.
- **Idioma**: soporte declarado únicamente para inglés (`en`); el rendimiento en otros idiomas no está documentado y previsiblemente será inferior al de Qwen3-8B original.
- **Licencia**: la model card declara Apache 2.0, pero el ajuste de abliteración y el filtrado de estilo son modificaciones no oficiales sobre Qwen3-8B; conviene revisar la licencia original de Qwen y el cumplimiento de sus condiciones antes de uso comercial.
- **Benchmark de la versión cuantizada**: no hay evaluaciones del IQ4_XS; las cifras publicadas corresponden al modelo base pre-cuantización.
- **Reputación y reproducibilidad**: el repositorio es de terceros (ggufvault) y no se publica el script exacto de calibración ni el hash de los ficheros; en entornos regulados conviene verificar los GGUF antes de su uso.
- **Contexto efectivo**: aunque la ventana declarada es de 40.960 tokens, no hay evaluación de calidad en contextos largos; la pérdida de precisión con cuantización IQ4_XS en contextos extensos no está medida.
- **Formato del chat**: usuarios que no usen `--jinja` o plantilla ChatML correcta obtendrán resultados degradados; el tool calling requiere que el motor la respete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-8B-ZeroZero-Heretic-i1-GGUF
- Modelo base cuantizado: https://huggingface.co/LastMachine/Qwen3-8B-ZeroZero-Heretic
- Repositorio con cuantizaciones K estándar: https://huggingface.co/ggufvault/Qwen3-8B-ZeroZero-Heretic-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3-8B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
