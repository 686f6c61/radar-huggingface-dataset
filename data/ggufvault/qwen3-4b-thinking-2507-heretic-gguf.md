# ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF

## Resumen

`ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF` es un repositorio de cuantizaciones GGUF estáticas (`Q6_K`, `Q5_K_M`, `Q4_K_M` y `Q8_0`) generadas con `llama.cpp` a partir de `heretic-org/Qwen3-4B-Thinking-2507-heretic`, una variante "descenorizada" (etiquetada como *abliterated* / *uncensored*) del modelo Qwen3-4B-Thinking-2507 de Alibaba. El modelo base es un transformer causal de 4.022.468.096 parámetros (4,02 B) con arquitectura `Qwen3ForCausalLM` y una ventana de contexto máxima declarada de 262.144 tokens.

El interés práctico del repositorio es doble: por un lado, ofrece pesos listos para ejecución local en `llama.cpp`, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de gran tamaño; por otro, el ajuste *heretic* reduce drásticamente las negativas del modelo original (5/100 frente a 99/100 en la referencia publicada) con una divergencia KL de 0,0033 respecto al original, lo que lo hace relevante para evaluación de modelos sin filtros restrictivos y para investigación sobre alineación y seguridad.

El modelo conserva el modo de razonamiento de la familia Qwen3-Thinking (etiquetas `think` en la plantilla ChatML), soporte de *tool calling* mediante etiquetas XML `<tool_call>` y pesos bajo licencia Apache 2.0. La cuantización se calibró con el corpus híbrido `bartowski_v6` (chat multi-turno, herramientas, código y cadena de pensamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, `Qwen3ForCausalLM` |
| Parametros totales | 4,02 B (4.022.468.096 según metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (K-Quants estáticos); iQuants (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) en repositorio separado `ggufvault/...-i1-GGUF` |
| Idiomas soportados | no disponible en los metadatos del Hub (plantilla ChatML multilingüe heredada de Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también `transformers`) |
| Tamano del repositorio | 9,0 GB (conjunto completo de cuantizaciones) |
| Metodo de cuantizacion | Conversión K-Quant estática con `llama.cpp` |
| Corpus de calibracion | `bartowski_v6` (Bartowski `calibration_datav5` + OpenHermes-2.5 + GSM8K + Python Code Instructions 18K) |
| Valores de muestreo por defecto | `temperature=0.6`, `top_p=0.95`, `top_k=20` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), compatible con `--jinja` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer causal denso de la familia Qwen3, con 4,02 B de parámetros y sin capas MoE. El modelo deriva de `Qwen/Qwen3-4B-Thinking-2507`, versión de julio de 2025 orientada a razonamiento con modo de pensamiento largo (etiquetas `think`) y ventana ampliada a 256K tokens. Sobre esa base, `heretic-org` aplicó un proceso de eliminación de rechazos (*abliteration*) que, según las cifras de la model card, reduce las negativas de 99/100 a 5/100 con una divergencia KL de 0,0033 respecto al modelo original, es decir, una modificación mínima de la distribución de salida.

No se dispone de información detallada sobre el número exacto de tokens de entrenamiento ni de la composición del dataset de preentrenamiento del modelo Qwen3 original en esta ficha (no disponible). Sí se documenta el proceso de cuantización: conversión estática con `llama.cpp` calibrada sobre un corpus híbrido de chat, *tool calling*, código y razonamiento matemático (`bartowski_v6`), con el objetivo de preservar la calidad en los cuatro dominios. La plantilla de chat incluye la lógica de herramientas en XML (`<tools>` y `<tool_call>`) embebida en `tokenizer.chat_template`, lo que permite invocación de funciones con servidores compatibles con Jinja (`--jinja`).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explícito en modo *thinking* mediante etiquetas `think` (modo de pensamiento de la variante Thinking-2507).
- Razonamiento matemático de competición: AIME25 81,3 y HMMT25 55,5 en la versión original 2507.
- Generación de código: LiveCodeBench v6 55,2 y CFEval 1852 en la versión original.
- Soporte de *tool calling* / *function calling* mediante bloques `<tool_call>` en JSON dentro de XML.
- Capacidad de agente y razonamiento multi-paso: BFCL-v3 71,2, TAU1-Airline 48,0 y TAU2-Airline 58,0 (referencia Qwen3-4B-Thinking-2507).
- Cumplimiento de instrucciones: IFEval 87,4 en la 2507.
- Escritura creativa y generativa: WritingBench 83,3 y Creative Writing v3 75,6.
- Capacidades multilingües: no detalladas en los metadatos del repositorio (no disponible).
- Comportamiento sin rechazos (*decensored*): 5/100 negativas frente a 99/100 del original.
- No consta soporte de visión, audio ni modalidades adicionales (no disponible).

## Casos de uso

- Asistente de razonamiento local en estaciones de trabajo: con 4,02 B de parámetros y cuantización `Q4_K_M`, el modelo cabe en 8-12 GB de VRAM y permite ejecutar cadenas de pensamiento largas sin depender de la nube, lo que resulta adecuado para prototipado de agentes en máquinas de gama media.
- Agentes con *function calling* en flujos de automatización: el soporte nativo de `<tool_call>` en JSON dentro de la plantilla ChatML permite integrar el modelo en orquestadores (Open WebUI, servidores compatibles con OpenAI) para consultar APIs, bases de datos o herramientas externas en varios pasos.
- Generación de código asistida en entornos aislados: con LiveCodeBench v6 de 55,2 en la versión 2507, es viable para autocompletado, generación de scripts y tests en repositorios privados donde no se quiere enviar código a un servicio externo.
- Investigación sobre alineación y seguridad: la variante *heretic* con 5/100 negativas y KL de 0,0033 es útil para estudiar el efecto de la eliminación de rechazos sobre la utilidad, los sesgos y la adherencia a instrucciones sensibles, comparando contra el Qwen3-4B-Thinking-2507 original.
- Análisis de documentos largos: los 262.144 tokens de contexto permiten resumir o extraer información de informes, contratos o expedientes extensos en una sola ventana, aunque conviene validar el comportamiento en el extremo superior del contexto.
- Chat conversacional con memoria larga en aplicaciones de escritorio: al ejecutarse en Ollama, LM Studio o Jan con `Q5_K_M` o `Q6_K`, se puede incrustar en clientes de escritorio para conversaciones multi-turno con historial extenso y sin latencia de red.
- Evaluación comparativa de cuantizaciones: los archivos `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M` del mismo modelo base permiten medir la degradación de calidad por cuantización en tareas de matemáticas y código.

## Benchmarks y rendimiento

Las cifras siguientes proceden de la model card del modelo base y corresponden al modelo **antes** de cuantizar; la cuantización GGUF puede introducir degradación adicional no medida en el repositorio.

| Metrica | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (25.02-25.05) | 57,4 | 48,4 | 55,2 |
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

| Metrica del ajuste heretic | Herec-org 4B-Thinking-2507 | Qwen3-4B-Thinking-2507 original |
|---|---|---|
| Divergencia KL | 0,0033 | 0 (por definicion) |
| Rechazos | 5/100 | 99/100 |

## Requisitos de hardware

- VRAM estimada para inferencia con pesos en BF16 (transformers): entorno a 8-10 GB, más la caché KV, que crece con el contexto; para 256K tokens la caché KV excede ampliamente la VRAM de una GPU de consumo.
- VRAM con cuantización GGUF:
  - `Q8_0`: ~4,5 GB de pesos.
  - `Q6_K`: ~3,4 GB de pesos.
  - `Q5_K_M`: ~2,9 GB de pesos.
  - `Q4_K_M`: ~2,5 GB de pesos.
- GPU recomendadas para servidor: A100 40/80 GB, H100, L40S o similares para contexto muy largo o despliegue concurrente con vLLM o TGI.
- GPU de consumo: cabe con holgura en RTX 4090, RTX 4080, RTX 3090, RTX 4070 Ti; también en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) usando `Q4_K_M` con contexto moderado.
- Ejecución en CPU: viable con `llama.cpp`, Ollama y LM Studio usando los cuantizados `Q4_K_M` o `Q5_K_M`, con throughput reducido.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, Jan, Open WebUI; en servidor, vLLM o TGI si se sirve el modelo en safetensors (no incluido en este repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento (AIME25 / MMLU-Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF | 4,02 B denso | 256K | 81,3 / 74,0 (referencia 2507) | Apache 2.0 | GGUF en HF, Ollama, LM Studio |
| Qwen/Qwen3-4B-Thinking-2507 | 4,02 B denso | 256K | 81,3 / 74,0 | Apache 2.0 | safetensors y GGUF oficiales |
| Qwen3-4B Thinking (versión previa) | 4,02 B denso | no disponible | 65,6 / 70,4 | Apache 2.0 | HF |
| Qwen3-30B-A3B Thinking | 30 B totales, 3 B activos | no disponible | 70,9 / 78,5 | Apache 2.0 | HF |

La diferencia clave frente al Qwen3-4B-Thinking-2507 original es el ajuste *abliterated* (5/100 negativas frente a 99/100, KL 0,0033); frente al Qwen3-30B-A3B, el modelo es mucho más pequeño y manejable en local, aunque inferior en conocimiento general (MMLU-Pro 74,0 frente a 78,5).

## Limitaciones y advertencias

- El ajuste *heretic* elimina la mayor parte de los rechazos; esto implica un riesgo elevado de generar contenido inapropiado, inseguro o prohibido según la legislación aplicable. Debe evaluarse antes de cualquier uso en producción expuesto a usuarios finales.
- Riesgo de alucinación presente, como en cualquier modelo de 4 B; el modo de razonamiento largo no elimina las afirmaciones incorrectas.
- Las cifras de benchmarks corresponden al modelo base antes de cuantizar. La cuantización `Q4_K_M` y `Q5_K_M` puede degradar ligeramente matemáticas y código; no se publican mediciones específicas de la cuantización.
- Idiomas soportados no documentados en el repositorio; la calidad multilingüe dependerá del modelo Qwen3 base y no está verificada aquí.
- Contexto de 262.144 tokens: la caché KV necesaria en ese extremo puede imposibilitar su uso en GPUs de consumo; conviene limitar la ventana real en producción.
- Licencia Apache 2.0 permite uso comercial, pero el uso responsable recae en el integrador; las restricciones derivadas del ajuste *decensored* no están cubiertas por la licencia.
- El repositorio no publica evaluación de seguridad del modelo cuantizado ni del modelo base tras la ablación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF
- Modelo base heretic: https://huggingface.co/heretic-org/Qwen3-4B-Thinking-2507-heretic
- Modelo Qwen3 original: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Cuantizaciones iQuant separadas: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
