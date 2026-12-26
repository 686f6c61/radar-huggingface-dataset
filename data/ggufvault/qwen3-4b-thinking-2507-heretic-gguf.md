# ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF

## Resumen

`ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF` es un repositorio de ficheros GGUF cuantizados estáticamente (Q6_K, Q5_K_M, Q4_K_M y Q8_0 como referencia) del modelo `heretic-org/Qwen3-4B-Thinking-2507-heretic`, una variante "abliterada" o sin censura del `Qwen/Qwen3-4B-Thinking-2507` de Alibaba. Lo publica el usuario ggufvault, especializado en conversiones para llama.cpp, y su objetivo es permitir la ejecución local del modelo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de gran formato.

El modelo subyacente es un transformer causal de 4.022 millones de parámetros (`Qwen3ForCausalLM`) con una ventana de contexto máxima declarada de 262.144 tokens. La variante "heretic" se obtiene mediante una modificación de pesos orientada a reducir rechazos: según las cifras facilitadas por el autor del modelo base, los rechazos pasan de 99/100 en el modelo original a 5/100, con una divergencia KL de 0,0033 respecto al original.

Es relevante ahora porque combina tres elementos poco frecuentes a la vez: razonamiento explícito en modo pensamiento, un contexto de 256K tokens y una huella de memoria que cabe con holgura en GPUs de consumo de 8-12 GB en cuantizaciones Q4_K_M. Todo ello bajo licencia Apache 2.0 declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, `Qwen3ForCausalLM` (sin MoE) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | GGUF estático K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M (los iQuant IQ4_NL, IQ4_XS, IQ3_M están en un repositorio aparte) |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI); el repositorio original está en formato Transformers/safetensors |

Datos adicionales del repositorio: tamaño total del repo 9,0 GB; descargas acumuladas 1.664; 0 likes; creado el 2026-12-20, actualizado el 2026-12-24. Plantilla de chat ChatML de Qwen (preparada para modo pensamiento), de 4.049 caracteres, integrada en la cabecera GGUF en `tokenizer.chat_template` y compatible con `--jinja`. Valores de muestreo por defecto: `temperature=0.6`, `top_p=0.95`, `top_k=20`. Tokens de parada: `<|im_end|>` y `<|im_start|>`.

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B-Thinking-2507: un transformer causal denso con atención completa estándar y ventana de 262.144 tokens, entrenado por Qwen (Alibaba) con un régimen de razonamiento (modo pensamiento) que emite cadena de pensamiento mediante etiquetas think antes de la respuesta final. La modelación del "thinking" es opcional y se controla por la plantilla de chat.

Sobre ese modelo, heretic-org aplica una modificación de pesos del tipo "abliteration" o decensuración: se identifica y neutraliza la dirección del espacio de activaciones asociada al rechazo, de modo que el modelo conserva el grueso de las capacidades del original pero responde a peticiones que el modelo original rechazaría. Los datos de entrenamiento originales del Qwen3-4B-Thinking-2507 (número de tokens, composición del dataset, fases de RLHF/DPO) no se detallan en la información disponible.

En la parte de cuantización, ggufvault emplea conversión estática K-Quant con llama.cpp calibrada sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La cuantización se calibra así con un mezcla estratificada multi-dominio, lo que reduce el daño frente a calibraciones solo conversacionales. También existe una familia iQuant separada (`ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF`) con pesos ponderados por iMatrix (IQ4_NL, IQ4_XS, IQ3_M).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo razonamiento explícito (thinking) con etiquetas think, heredado de Qwen3-4B-Thinking-2507.
- Razonamiento matemático y de competición (AIME25, HMMT25, GSM8K como referencia de entrenamiento y evaluación).
- Generación de código (LiveCodeBench v6, CFEval, OJBench en las métricas del modelo base).
- Tool calling y function calling nativo: la plantilla Jinja formaliza las herramientas en `<tools>` y las llamadas en `<tool_call>` con JSON.
- Soporte de agentes y razonamiento multi-paso, con métricas específicas en benchmarks de agente en la tabla de evaluación.
- Cumplimiento de instrucciones (IFEval) y escritura creativa (Arena-Hard v2, Creative Writing v3, WritingBench).
- Política de contenido permisiva: reducción de rechazos de 99/100 a 5/100 según las cifras del autor del modelo base.
- Capacidades multimodales de visión, audio o visión-lenguaje: no disponibles (modelo estrictamente de texto).

## Casos de uso

- Asistente local de razonamiento offline: en un portátil o torre con RTX 4090 (24 GB) o incluso con una GPU de 8-12 GB en Q4_K_M, el usuario puede ejecutar el modelo en Ollama o LM Studio y obtener respuestas con cadena de pensamiento sin enviar datos a la nube. Adecuado por los 4,02 B de parámetros y la licencia Apache 2.0.
- Llamadas a herramientas desde un agente local: la plantilla ChatML con `<tools>` y `<tool_call>` permite orquestar un agente ReAct/function calling en llama.cpp con `--jinja`, invocando APIs locales como bases de datos o scripts, con la ventaja de las métricas de agente del modelo base (BFCL-v3 de 71,2, TAU1-Retail de 66,1 en la tabla heredada).
- Análisis de documentos largos: los 262.144 tokens de contexto permiten procesar libros completos, expedientes o repositorios de código en una sola pasada; útil para resumen de contratos o auditoría de código. Requiere memoria suficiente para el KV cache, por lo que en 8 GB habrá que limitar el contexto efectivo.
- Generación de código asistida en entornos sin conexión: en una estación de trabajo con RTX 4090 y Q6_K, el modelo puede completar y revisar código en IDE mediante extensiones que hablan API OpenAI-compatible con llama.cpp u Ollama, manteniendo la creatividad/ojiva de código de LiveCodeBench v6 del base (55,2).
- Banco de pruebas de seguridad y red teaming: al ser una variante decensurada, es útil para investigadores que necesitan medir comportamientos de modelos "abliterated", evaluar sesgos o probar guardarraíles en pipelines propios, siempre dentro de un entorno aislado y con políticas de uso claras.
- Generación de contenido creativo sin filtros rígidos: escritura de ficción, guiones o diálogos en los que el modelo base solía negarse; las métricas de Creative Writing v3 (75,6) y WritingBench (83,3) en la tabla heredada indican que el base conserva calidad literaria.
- Evaluación de cuantizaciones y calibración: el repo documenta el corpus `bartowski_v6` y las cuantizaciones estáticas; es útil como comparativa para estudiar el impacto de Q4_K_M frente a Q6_K en tareas de pensamiento, algo que la comunidad de llama.cpp necesita.
- Despliegue en Raspberry Pi o CPU sola para prototipado: el GGUFQ4_K_M (alrededor de 2,5-2,7 GB) puede correr en CPU con llama.cpp para demos ligeras, aunque el modo pensamiento ralentiza bastante la salida.

## Benchmarks y rendimiento

Benchmarks heredados del modelo base `heretic-org/Qwen3-4B-Thinking-2507-heretic` (copiados de su model card, medición previa a la cuantización):

| Métrica | Este modelo (heretic) | Original Qwen3-4B-Thinking-2507 |
|---|---:|---:|
| Divergencia KL | 0,0033 | 0 (por definición) |
| Rechazos | 5/100 | 99/100 |

Tabla de comparación de Qwen3-4B-Thinking-2507 frente a Qwen3-4B Thinking y Qwen3-30B-A3B Thinking (heredada de la model card del base; los valores de la columna "Qwen3-4B-Thinking-2507" corresponden al upstream de Qwen, no al "heretic"):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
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

No hay benchmarks específicos de la versión cuantizada en GGUF en la información disponible; las cifras de arriba corresponden al modelo base antes de cuantización y al upstream original.

## Requisitos de hardware

- VRAM estimada por cuantización (4,02 B de parámetros, solo pesos): Q4_K_M ≈ 2,5-2,8 GB; Q5_K_M ≈ 3,0-3,2 GB; Q6_K ≈ 3,5-3,8 GB; Q8_0 ≈ 4,5 GB. A ello hay que sumar el KV cache de la ventana de contexto elegida (unos cientos de MB para 8K-32K tokens en un modelo de 4 B; varios GB si se lleva a 128K-256K).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB para Q6_K con contexto largo; A100/H100 solo si se busca alta concurrencia o ventanas de 256K completas.
- Cabe en GPU de consumo: sí. Q4_K_M y Q5_K_M quedan por debajo de 6-8 GB de VRAM con contexto moderado (8K-16K); en GPUs de 8 GB (RTX 3070, RTX 4060) aconsejable Q4_K_M o las iQuant IQ4_XS/IQ4_NL del repositorio `i1-GGUF`. También funciona en Apple Silicon (M1/M2/M3 con 16 GB unificados) vía LM Studio o llama.cpp.
- Opciones de despliegue: llama.cpp (con `--jinja` para tool calling), Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles OpenAI vía `llama-server`. También puede ejecutarse en CPU mediante llama.cpp para prototipos.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia cualitativa, un modelo denso de 4 B en RTX 4090 con Q4_K_M suele superar decenas de tokens por segundo en generación, pero el modo pensamiento consume muchos tokens antes de responder y reduce la latencia percibida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| `ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF` (este) | 4,02 B denso | 262.144 | Apache 2.0 | GGUF estático (Q8_0, Q6_K, Q5_K_M, Q4_K_M) + iQuant en repo aparte | Decensurado (5/100 rechazos), razonamiento en modo think |
| `Qwen/Qwen3-4B-Thinking-2507` (upstream original) | 4,0 B denso | 262.144 | Apache 2.0 | Safetensors y GGUF oficiales | Base del heretic; 99/100 rechazos; mismas capacidades con censura estándar |
| `Qwen3-4B-Thinking` (versión anterior) | 4,0 B denso | 32.768 (según tabla del base) | Apache 2.0 | Safetensors y GGUF | Rendimiento inferior en todos los benchmarks listados (p. ej., AIME25 65,6 frente a 81,3) |
| `Qwen3-30B-A3B-Thinking` | 30 B MoE (≈3 B activos) | No disponible en la info | Apache 2.0 | Safetensors y GGUF | Familia MoE de más capacidad; comparable en benchmarks pero requiere mucha más memoria total |

Alternativas "abliterated" de otros tamaños (p. ej. variantes uncensored de Llama o Mistral): no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una decensuración por ablación de dirección de rechazo, el modelo puede reproducir más fácilmente sesgos, estereotipos o contenido sensible del corpus de entrenamiento de Qwen. No se han publicado evaluaciones de seguridad del modelo "heretic" en la información disponible.
- Riesgo de alucinación: presente como en todo LLM de 4 B; la ausencia de rechazos puede incrementar la confianza aparente en afirmaciones falsas. El modo pensamiento no elimina el riesgo y aumenta el consumo de tokens.
- Limitaciones de contexto: aunque la arquitectura soporta 256K tokens, la cuantización y la VRAM disponible limitan la ventana práctica; en GPUs de 8 GB conviene quedarse en 8K-16K tokens. No hay datos de la pérdida de calidad a contextos muy largos.
- Licencia: el repositorio declara Apache 2.0, pero al ser un derivado de Qwen3 (Apache 2.0) y una modificación de pesos, conviene revisar la licencia del modelo base `heretic-org` antes de uso comercial; la model card del GGUF no añade términos adicionales.
- Idiomas: no hay lista publicada; Qwen3 suele cubrir chino e inglés con soltura y otros idiomas con menor calidad, pero no está documentado en la ficha.
- Advertencia de contenido: por su naturaleza "uncensored/decensored", no es adecuado en aplicaciones orientadas al público sin guardarraíles propios (moderación de entrada y salida) ni en entornos donde se exija cumplimiento de políticas de contenido estrictas.
- Calidad tras cuantización: no hay métricas específicas de las versiones GGUF; los benchmarks mostrados son del base antes de cuantizar. Q4_K_M puede degradar el razonamiento matemático largo más que Q6_K.
- Fecha de corte de conocimiento del Qwen3-4B-Thinking-2507: no disponible en la información proporcionada.
- Repositorio con 0 likes y 1.664 descargas en cuatro días: nivel de adopción moderado; el autor ggufvault no es el desarrollador original de los pesos, por lo que la trazabilidad y las actualizaciones dependen de un tercero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF
- Modelo base (heretic-org): https://huggingface.co/heretic-org/Qwen3-4B-Thinking-2507-heretic
- Modelo original upstream: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de cuantizaciones iQuant del mismo autor: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Assets de marca: https://huggingface.co/datasets/ggufvault/brand-assets
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración citados: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` (en Hugging Face)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
