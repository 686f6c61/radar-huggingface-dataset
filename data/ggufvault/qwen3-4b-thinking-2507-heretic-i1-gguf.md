# ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF

## Resumen

Qwen3-4B-Thinking-2507-heretic-i1-GGUF es una compilación de cuantizaciones GGUF del modelo heretic-org/Qwen3-4B-Thinking-2507-heretic, una versión "abliterated" (sin censura) del Qwen3-4B-Thinking-2507 de Qwen, publicada por el usuario ggufvault el 20 de diciembre de 2026. El modelo base tiene 4.022.468.096 parámetros (unos 4,02B) en arquitectura Qwen3ForCausalLM con una ventana de contexto declarada de 262.144 tokens.

La particularidad de este repositorio es la cuantización IQ4_XS generada con llama.cpp y protegida con tensores Q8_0 en las capas de entrada/salida, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Incluye plantilla de chat ChatML con soporte de modo "thinking" (etiquetas think) y de tool calling.

Es relevante porque permite ejecutar un modelo de razonamiento de ~4B con ventana de contexto muy amplia en hardware de consumo, y porque el linaje "heretic" elimina las restricciones de alineación del modelo original: conviene tenerlo en cuenta si se busca un modelo sin rechazos. El repositorio tiene 856 descargas y 0 likes a fecha de la última actualización (2026-12-24).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, `Qwen3ForCausalLM` (Qwen3) |
| Parametros totales | 4.022.468.096 (≈4,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_XS (imatrix) con protección Q8_0 en tensores de entrada/salida; el autor enlaza aparte una versión con Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | No disponibles en la información del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); etiquetado también como `transformers` a nivel de repositorio |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 4.049 caracteres, compatible con `--jinja` |
| Tokens de parada | `<\|im_end\|>`, `<\|im_start\|>` |
| Muestreo por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Tamaño del repositorio | 2,4 GB |
| Modelo base | heretic-org/Qwen3-4B-Thinking-2507-heretic (a su vez derivado de Qwen/Qwen3-4B-Thinking-2507) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 en su variante "Thinking" con la actualización de pesos 2507, con 4,02B de parámetros y sin mezcla de expertos. La cuantización IQ4_XS se generó con llama.cpp usando una matriz de importancia (imatrix) y un perfil de protección de tensores (`kaggle_27b_q8`, corpus de referencia `bartowski_v6`), de modo que las capas más sensibles (embeddings y salida) permanecen en Q8_0 para limitar la degradación de calidad.

El corpus de calibración es un mix estratificado de chat multiturno, function/tool calling, razonamiento matemático con cadena de pensamiento y código: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se documenta en la información disponible el corpus de entrenamiento original del modelo base, ni si hubo RLHF o DPO, ni el número de tokens de entrenamiento. Tampoco se documenta el procedimiento de "abliteration" aplicado por heretic-org sobre el Qwen3 original.

## Capacidades

- Generación de texto conversacional multiturno con plantilla ChatML.
- Razonamiento explícito en modo thinking (el modelo emite etiquetas think antes de responder); admite desactivarlo mediante la plantilla.
- Razonamiento matemático: el modelo base reporta resultados en AIME25, HMMT25 y GSM8K dentro de su calibración.
- Generación y comprensión de código (LiveCodeBench, CFEval y OJBench reportados sobre el modelo base).
- Tool calling / function calling mediante bloques XML `<tools>` y `<tool_call>` con argumentos en JSON, compatible con el formato de la comunidad Qwen.
- Soporte de agentes y razonamiento multi-paso: la plantilla Jinja incrustada incluye lógica de `multi_step_tool`.
- Contexto de 262.144 tokens, útil para documentos largos y conversaciones extensas.
- Variante sin alineación restrictiva ("heretic/abliterated"): reduce rechazos y filtros editoriales propios de modelos alineados.
- Capacidades multimodales, de audio o de visión: no disponibles en esta variante (es un modelo solo de texto).

## Casos de uso

- Atención al cliente automatizada: con 262K tokens de contexto se puede mantener el historial completo de una conversación larga o adjuntar manuales extensos sin troceado agresivo, y el soporte de tool calling permite consultar pedidos o bases de datos internas.
- Agentes locales de automatización: las herramientas en formato `<tool_call>` con JSON y la lógica multi-paso de la plantilla permiten construir agentes que encadenan llamadas a funciones (calendario, correo, shell) ejecutados en la propia máquina.
- Generación de código en pipelines de desarrollo: el modelo base obtiene 55,2 en LiveCodeBench v6; con IQ4_XS cabe en una GPU de consumo y puede integrarse en asistentes de IDE o revisores de pull requests.
- Tutoría matemática y resolución de problemas paso a paso: el modo thinking expone el razonamiento intermedio, lo que resulta útil en entornos educativos para mostrar el proceso además de la respuesta.
- Resumen y análisis de documentación técnica extensa: con 256K de ventana se pueden pasar contratos, especificaciones o repositorios completos en una sola petición, reduciendo la pérdida de información de los pipelines RAG clásicos.
- Experimentación con modelos sin censura en investigación de alineación: la variante "heretic" permite estudiar el comportamiento de un modelo sin restricciones editoriales, comparándolo con el Qwen3-4B original en los mismos prompts.
- Despliegue en portátil u ordenador sin conexión: al ser GGUF IQ4_XS de ~2,4 GB, funciona en Ollama o llama.cpp en un portátil con 8 GB de RAM, útil para prototipos sin coste de API.

## Benchmarks y rendimiento

Los datos disponibles proceden del modelo base Qwen/Qwen3-4B-Thinking-2507 (cifras previas a la cuantización). No se publican métricas específicas de la versión "heretic" ni de la cuantización IQ4_XS.

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro (conocimiento) | 78,5 | 70,4 | 74,0 |
| MMLU-Redux (conocimiento) | 89,5 | 83,7 | 86,1 |
| GPQA (conocimiento) | 65,8 | 55,9 | 65,8 |
| SuperGPQA (conocimiento) | 51,8 | 42,7 | 47,8 |
| AIME25 (razonamiento) | 70,9 | 65,6 | 81,3 |
| HMMT25 (razonamiento) | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 (razonamiento) | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (código) | 57,4 | 48,4 | 55,2 |
| CFEval (código) | 1940 | 1671 | 1852 |
| OJBench (código) | 20,7 | 16,1 | 17,9 |
| IFEval (alineación) | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 (alineación) | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 (alineación) | 79,1 | 61,1 | 75,6 |
| WritingBench (alineación) | 77,0 | 73,5 | 83,3 |
| BFCL-v3 (agentes) | 69,1 | 65,9 | 71,2 |
| TAU1-Retail (agentes) | 61,7 | 33,9 | 66,1 |
| TAU1-Airline (agentes) | 32,0 | 32,0 | 48,0 |
| TAU2-Retail (agentes) | 34,2 | 38,6 | 53,5 |
| TAU2-Airline (agentes) | 36,0 | 28,0 | 58,0 |

## Requisitos de hardware

- VRAM estimada para el archivo IQ4_XS publicado: ~2,4 GB de pesos; en inferencia práctica, unos 4-6 GB contando KV cache para contextos moderados.
- Con 262K de contexto la KV cache crece de forma sustancial; para ventanas muy largas se recomienda GPU con 16-24 GB o compresión de KV cache (flash attention y offload a RAM).
- GPU recomendadas para el tamaño completo en contexto largo: NVIDIA A100 40/80 GB, H100, L40S o RTX 6000 Ada.
- GPU de consumo: cabe cómodamente en RTX 3060 6/12 GB, RTX 4060 Ti 16 GB, RTX 4070 o RTX 4090, así como en Apple Silicon con 8-16 GB de memoria unificada. También es viable en CPU (~8 GB de RAM).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos ellos mencionados por el autor); el repositorio se etiqueta como `endpoints_compatible`, pero no se documenta soporte verificado de vLLM o TGI para este formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (original, Qwen) | 4,02B | 262.144 | Apache 2.0 | Safetensors, GGUF de la comunidad | Referencia de benchmarks; con alineación y filtros estándar |
| Qwen3-4B-Thinking-2507-heretic (heretic-org) | 4,02B | 262.144 | Apache 2.0 | Safetensors | Modelo base de este repositorio, sin cuantizar |
| ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Misma familia con k-quants estáticos en lugar de IQ4_XS |
| Este repositorio (i1-GGUF, IQ4_XS) | 4,02B | 262.144 | Apache 2.0 | GGUF IQ4_XS con imatrix | Menor tamaño de archivo; calidad a validar frente a k-quants |

No se dispone de comparativas con otros modelos de 4B de la misma categoría (Gemma 3, Llama 3.2, Phi-4-mini) en la información proporcionada; los datos de benchmark del modelo base solo se ofrecen frente a Qwen3-30B-A3B Thinking y Qwen3-4B Thinking.

## Limitaciones y advertencias

- La variante "heretic/abliterated" ha sido modificada para eliminar la alineación conversacional; puede producir contenido sensible, sesgado o inapropiado sin aviso y no está recomendada para producción sin filtros propios.
- No se publican evaluaciones de seguridad ni de toxicidad de la versión heretic; su comportamiento puede desviarse de las métricas del Qwen3-4B original.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en tareas de conocimiento denso (MMLU-Pro 74,0 frente a 78,5 en el modelo de 30B).
- La cuantización IQ4_XS introduce pérdida adicional de precisión; no se publican mediciones de degradación de calidad en benchmarks para este archivo.
- La plantilla exige ChatML con tokens de parada específicos; usar prompts sin la plantilla correcta degrada la calidad y puede provocar salidas incoherentes.
- El modo thinking añade latencia y consume más tokens de salida; el muestreo recomendado (temperature=0.6, top_p=0.95, top_k=20) es distinto del habitual para modelos no thinking.
- No se documentan los idiomas soportados en el repositorio; el Qwen3 original es multilingüe, pero la cobertura tras la cuantización y la modificación heretic no está verificada.
- Aunque la licencia declarada es Apache 2.0, conviene revisar la del modelo base heredado (Qwen3-4B-Thinking-2507) y la de la versión heretic antes de uso comercial.
- El modelo solo procesa texto; no tiene visión ni audio.
- El repositorio tiene 856 descargas y 0 likes, con solo 4 días de antigüedad a última fecha: no hay verificación comunitaria significativa ni informes de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Versión con k-quants estáticos: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF
- Modelo base heretic: https://huggingface.co/heretic-org/Qwen3-4B-Thinking-2507-heretic
- Modelo Qwen3 original (upstream): https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibración bartowski: https://huggingface.co/bartowski
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions Alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
