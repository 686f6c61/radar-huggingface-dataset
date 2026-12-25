# ggufvault/zet-1-granite-v4-i1-GGUF

## Resumen

`ggufvault/zet-1-granite-v4-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato iMatrix (perfiles `IQ3_M`, `IQ4_XS` e `IQ4_NL`) del modelo `dryson/zet-1-granite-v4`, un modelo de lenguaje de 3,66 mil millones de parámetros derivado de la familia IBM Granite 4.2 (concretamente de `ibm-granite/granite-4.2-3b`). Lo publica el usuario ggufvault el 21 de diciembre de 2026 y está pensado para ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar un LLM conversacional con ventana de contexto muy larga (131.072 tokens) y soporte de tool calling en hardware de consumo, sacrificando precisión mediante cuantización no lineal con protección de tensores de salida y embeddings en `Q8_0`. La plantilla de chat es ChatML compatible con modo de razonamiento (etiquetas think), con soporte de parámetros `enable_thinking`, `low_effort` y `truncate_history_thinking`.

Es relevante ahora porque combina una línea base corporativa con licencia Apache 2.0, contexto de 128K y cuantizaciones agresivas de ~3-4 bits que reducen el peso a un rango manejable en GPU de 8-16 GB, con un corpus de calibración híbrido orientado a chat, código y matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`GraniteForCausalLM`) |
| Parametros totales | 3.659.737.600 (3,66B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF iMatrix: IQ3_M, IQ4_XS, IQ4_NL (con proteccion Q8_0 en salida y embeddings); K-quants estandar en repo separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

Arquitectura `GraniteForCausalLM`, un transformer decoder-only de 3,66B parámetros con contexto máximo de 131.072 tokens, heredado de `ibm-granite/granite-4.2-3b` a través del modelo intermedio `dryson/zet-1-granite-v4`, que es un modelo fusionado (merged-model) según las etiquetas del repositorio. No se dispone de detalles sobre número de capas, dimensiones ocultas, tipo de atención ni datos de preentrenamiento en la información proporcionada.

El repositorio no entrena el modelo: aplica cuantización con llama.cpp usando un perfil de protección de tensores (`sota_protect`) y un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este mix estratifica conversación multiturno, tool calling, razonamiento matemático de cadena de pensamiento y fragmentos de código. Se desconoce si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multiturno con plantilla ChatML.
- Modo de razonamiento configurable mediante etiquetas think y parámetros `enable_thinking`, `reasoning_effort` y `low_effort`.
- Soporte de tool calling / function calling con formato `<tool_call>` en JSON y bloque `<tools>` en el prompt de sistema.
- Revisión de código y corrección de errores (etiquetas `code-review` y `bugfix`).
- Razonamiento matemático de cadena de pensamiento (el corpus de calibración incluye GSM8K).
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos e historiales de conversación largos.
- Compatibilidad con ejecución en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Revisión de código en local: el modelo puede analizar diffs o ficheros completos dentro de su ventana de 128K tokens y devolver sugerencias de corrección; las etiquetas `code-review` y `bugfix` indican que el ajuste está orientado a esta tarea.
- Asistente de programación integrado en el IDE: mediante el formato `<tool_call>` puede invocar funciones como búsqueda en el repositorio o ejecución de tests desde un agente de codificación local.
- Atención al cliente automatizada: la ventana de 131.072 tokens permite mantener conversaciones multiturno con historial extenso sin truncar, ejecutándose en una GPU de consumo.
- Generación de documentación técnica: con contexto de 128K puede resumir y explicar bases de código o manuales largos que no cabrían en modelos de 4K-8K.
- Automatización de agents multi-paso: el soporte de function calling y de modo de razonamiento permite cadenas de planificación-ejecución en entornos locales sin coste de API.
- Tutoría de matemáticas con trazado de razonamiento: el modo think y la calibración con GSM8K permiten mostrar el razonamiento intermedio en ejercicios.
- Despliegue offline en estaciones de trabajo sin conexión: al ser GGUF sobre llama.cpp, funciona en portátiles o servidores sin GPU dedicada mediante Ollama o LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso en disco del repositorio completo: 6,6 GB (incluye varias cuantizaciones; cada fichero individual es menor).
- IQ3_M (~3 bits): estimación orientativa de ~1,8-2,0 GB, puede ejecutarse en GPUs de 4 GB de VRAM o incluso en CPU.
- IQ4_XS / IQ4_NL (~4 bits): estimación orientativa de ~2,3-2,5 GB, cómodo en GPUs de 6-8 GB como RTX 3060, RTX 4060 o RTX 4070.
- Contexto completo de 131.072 tokens: requiere KV cache adicional; con cuantización de KV cache (`q8_0`/`q4_0`) puede caber en GPUs de 16-24 GB (RTX 4090, RTX 3090, A5000); sin cuantizar la KV cache puede necesitar 24-48 GB según capas y batch.
- GPUs de datacenter (A100 80GB, H100) no son necesarias para inferencia, pero pueden usarse en despliegues multi-usuario con batching.
- Opciones de despliegue: llama.cpp (binario `llama-server`), Ollama, LM Studio, Jan, Open WebUI; la plantilla Jinja está integrada en el GGUF (`--jinja`).
- Latencia y throughput: no disponibles en la información proporcionada.
- Ajustes recomendados del autor: `temperature=1.0`, `top_p=0.95` según `generation_config.json` del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ggufvault/zet-1-granite-v4-i1-GGUF` (este) | 3,66B | 131.072 | Apache 2.0 | GGUF iMatrix (IQ3_M, IQ4_XS, IQ4_NL) |
| `ggufvault/zet-1-granite-v4-GGUF` | 3,66B | 131.072 | Apache 2.0 | GGUF K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| `dryson/zet-1-granite-v4` | 3,66B | 131.072 | Apache 2.0 | Pesos base sin cuantizar |
| `ibm-granite/granite-4.2-3b` | ~3B | no disponible en la ficha | Apache 2.0 | Pesos oficiales IBM Granite |

La diferencia principal entre las variantes GGUF es el esquema de cuantización: el repositorio i1-GGUF emplea cuantizaciones no lineales IQ con protección Q8_0 de tensores sensibles, mientras que el repo K-quants ofrece cuantizaciones estandar más conservadoras. No hay benchmarks comparativos publicados en la información disponible para confirmar una ventaja cuantitativa de las IQ sobre las K.

## Limitaciones y advertencias

- Al estar cuantizado a IQ3_M/IQ4_*, se produce degradación de calidad frente a los pesos originales, especialmente en el nivel IQ3_M; en tareas sensibles a precisión (matemáticas de varios pasos, generación de código) conviene probar IQ4_NL antes que IQ3_M.
- No se dispone de evaluación publicada sobre alucinación, sesgos ni robustez de esta cuantización concreta.
- Idiomas soportados no disponibles: no hay confirmación en la ficha de un multilingüismo amplio; el modelo base Granite está orientado principalmente a inglés.
- El modelo base es un merged-model de segunda línea (`dryson/zet-1-granite-v4` sobre `ibm-granite/granite-4.2-3b`); si el autor de la fusión introdujo datos o ajustes no documentados, la procedencia exacta de los pesos no queda garantizada por este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base en `ibm-granite/granite-4.2-3b` y del propio `dryson/zet-1-granite-v4` antes de desplegar en producción.
- El contexto de 131.072 tokens es el máximo teórico; en la práctica la calidad decae en posiciones muy lejanas y la VRAM necesaria crece linealmente con el tamaño de la KV cache.
- El prompt contiene etiquetas think y manejo explícito de `enable_thinking`; si el cliente no soporta estas etiquetas (por ejemplo, configuraciones sin `--jinja` en llama.cpp), el modelo puede emitir tokens de razonamiento en la respuesta visible.
- Requiere un runtime que soporte GGUF IQ* reciente (versiones antiguas de llama.cpp u Ollama pueden no reconocer IQ3_M/IQ4_XS correctamente).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/zet-1-granite-v4-i1-GGUF
- Cuantizaciones K-quants del mismo autor: https://huggingface.co/ggufvault/zet-1-granite-v4-GGUF
- Modelo base fusionado: https://huggingface.co/dryson/zet-1-granite-v4
- Modelo upstream IBM: https://huggingface.co/ibm-granite/granite-4.2-3b
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
