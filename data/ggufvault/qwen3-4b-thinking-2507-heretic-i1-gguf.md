# ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF

## Resumen
`ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF` es un repositorio de ficheros GGUF cuantizados del modelo `heretic-org/Qwen3-4B-Thinking-2507-heretic`, una variante "abliterated" o decensurada de `Qwen/Qwen3-4B-Thinking-2507` (familia Qwen3 de Alibaba, orientada a razonamiento). Lo publica el usuario `ggufvault` con cuantización `IQ4_XS` generada con llama.cpp y una matriz de importancia (imatrix) calibrada sobre un corpus híbrido de chat, herramientas, código y cadenas de razonamiento.

Con 4.022.468.096 parámetros (4,02 B) y una arquitectura `Qwen3ForCausalLM` de tipo decoder-only, el paquete ocupa 2,4 GB y está pensado para ejecución local en Ollama, llama.cpp, LM Studio o Jan. El modelo declara una ventana de contexto máxima de 262.144 tokens y plantilla ChatML con soporte de modo thinking (etiquetas think) y tool calling.

Su relevancia práctica es doble: ofrece el perfil de razonamiento del Qwen3-4B-Thinking-2507 en un formato cuantizado de 4 bits asequible en GPU de consumo, y lo hace con las restricciones de alineación relajadas propias de las variantes heretic, lo que interesa a quien prioriza libertad de generación frente a los filtros del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (decoder-only, transformer denso) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS (imatrix, perfil tensor-protected `kaggle_27b_q8`, corpus `bartowski_v6`); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo en librería `transformers` |

## Arquitectura y entrenamiento
El modelo base upstream es `Qwen/Qwen3-4B-Thinking-2507`, de la familia Qwen3. La arquitectura declarada en los metadatos es `Qwen3ForCausalLM`: un transformer decoder-only denso de 4,02 B parámetros con ventana de contexto de 262.144 tokens. La variante `heretic-org/Qwen3-4B-Thinking-2507-heretic` es una edición "abliterated"/decensurada del modelo oficial: no se describe en la model card el procedimiento exacto de ablación ni los datos de ajuste empleados.

Sobre esa variante, `ggufvault` aplica cuantización `IQ4_XS` mediante llama.cpp con matriz de importancia. El corpus de calibración (`bartowski_v6`, "GGUFVault v6 Hybrid") combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matemático CoT y código. Se protegen con Q8_0 los tensores de salida y de embedding. No se documentan datos de entrenamiento propios del modelo upstream (número de tokens, composición, RLHF/DPO) en la información disponible.

## Capacidades
- Generación de texto conversacional con plantilla ChatML (`<|im_start|>`, `<|im_end|>`), orientada a razonamiento explícito con etiquetas think.
- Razonamiento matemático y de cadena de pensamiento: la model card reporta cifras de AIME25 y HMMT25 para el modelo base.
- Generación de código y evaluación de código competitivo (LiveCodeBench, CFEval, OJBench en los benchmarks del base).
- Tool calling / function calling: plantilla Jinja2 embebida en GGUF con bloque `<tools>` y `<tool_call>` en JSON.
- Capacidades de agente multi-paso: el template incorpora lógica `multi_step_tool` y los benchmarks incluyen BFCL-v3 y TAU.
- Seguimiento de instrucciones (IFEval) y generación creativa/escritura (Creative Writing v3, WritingBench) según las cifras del base.
- Ventana de contexto muy amplia (262.144 tokens) para documentos largos y conversaciones extensas.
- Restricciones de seguridad reducidas deliberadamente (variante "heretic"/"uncensored"), lo que permite contenido que el modelo original rechazaría.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Razonamiento matemático local: el modelo hereda el perfil de Qwen3-4B-Thinking-2507 (AIME25 81,3 en el base). Se usaría como asistente de resolución paso a paso en escritorio o portátil con GPU de 8-12 GB, activando el modo thinking para problemas de competición.
- Generación de código en un IDE local: los ficheros IQ4_XS caben en una GPU de consumo y pueden servirse con Ollama o llama.cpp; el soporte de tool calling permite integrarlo en flujos de autocompletado y refactorización con ejecución de herramientas.
- Agentes con uso de herramientas: la plantilla Jinja2 con `<tools>`/`<tool_call>` y la lógica multi-step permiten construir agentes que consulten APIs, ejecuten búsquedas o manejen formularios. Las cifras de BFCL-v3 (71,2) y TAU2 (53,5/58,0) del base son el punto de partida, aunque la cuantización IQ4_XS puede degradarlas.
- Procesamiento de documentos largos: con 262.144 tokens de contexto se pueden cargar informes, contratos o expedientes completos y hacer preguntas sobre ellos sin troceado, en una máquina individual.
- Atención al cliente o chat multi-turno: la plantilla ChatML y el corpus de calibración orientado a chat/tool calling hacen del modelo una opción para asistentes conversacionales autoalojados.
- Experimentación con modelos sin filtros: investigadores que estudian el efecto de la ablación de alineación o que necesitan generación sin rechazos en tareas creativas, literarias o de análisis sensible.
- Generación de código en pipelines de CI/CD: el formato GGUF es portable y puede servirse en un contenedor con llama.cpp para tareas de resumen de diffs, generación de mensajes de commit o revisión automática.

## Benchmarks y rendimiento
La model card copia las cifras publicadas por `Qwen/Qwen3-4B-Thinking-2507` (antes de cuantizar), comparándolo con Qwen3-4B Thinking y Qwen3-30B-A3B Thinking. No hay benchmarks propios de la variante heretic ni del GGUF IQ4_XS.

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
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

Nota: estas cifras corresponden al modelo upstream sin cuantizar; la cuantización IQ4_XS y la ablación en la variante heretic pueden alterar los resultados.

## Requisitos de hardware
- VRAM estimada (cuantización IQ4_XS, ~4-4,5 bits por peso): alrededor de 2,5-3 GB para los pesos, más 0,5-1 GB de overhead de contexto y KV cache en ventanas moderadas. Con contexto de 262.144 tokens la KV cache crece de forma significativa y requiere decenas de GB si se llena.
- GPU recomendadas: cualquier GPU con 6 GB o más para contexto corto (RTX 3060, RTX 4060, RTX 2070, GTX 1660 Ti con 6 GB). RTX 4090, A100 o H100 son innecesarias; si se busca mucho throughput conviene un modelo mayor.
- Cabida en GPU de consumo: sí, es su caso natural. Cabe en RTX 3060/4060/4070/4090, Apple Silicon con 8-16 GB unificados (M1/M2/M3) y GPUs integradas con memoria compartida amplia.
- Opciones de despliegue: llama.cpp (directo con el GGUF), Ollama (importación con Modelfile), LM Studio, Jan, Open WebUI, y servidores compatibles con la API de OpenAI mediante llama.cpp (`llama-server`). vLLM y TGI no se citan para GGUF en la información disponible; para Safetensors del base habría que usar vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como orientación, un 4B IQ4_XS en RTX 4090 suele superar ampliamente la velocidad de generación de un usuario humano, pero no hay cifras oficiales publicadas para este repositorio.
- Sampling recomendado por el autor: `temperature=0.6`, `top_p=0.95`, `top_k=20`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Este repo (Qwen3-4B-Thinking-2507-heretic IQ4_XS) | 4,02 B | 262.144 | apache-2.0 | GGUF IQ4_XS, llama.cpp/Ollama/LM Studio |
| Qwen/Qwen3-4B-Thinking-2507 | 4 B | 262.144 | apache-2.0 | Safetensors, vLLM/TGI |
| heretic-org/Qwen3-4B-Thinking-2507-heretic | 4 B | no disponible (heredado) | no disponible | Safetensors del modelo base |
| ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF (K-quants Q8_0 a Q4_K_M) | 4,02 B | 262.144 | apache-2.0 | GGUF estándar |
| Qwen/Qwen3-4B-Thinking-2507 oficial GGUF (si existe) | 4 B | 262.144 | apache-2.0 | Safetensors |

Frente al modelo oficial sin cuantizar, este repo pierde precisión por la cuantización IQ4_XS pero reduce a 2,4 GB el tamaño de disco. Frente a los cuantizados K-quants Q5_K_M o Q4_K_M del mismo autor, IQ4_XS es más compacto y conserva los tensores de salida/embedding en Q8_0, con una calidad esperable similar a Q4_K_M. Frente a la variante heretic original, la diferencia es únicamente el formato GGUF.

## Limitaciones y advertencias
- Las variantes heretic/abliterated relajan las restricciones de alineación; pueden generar contenido sensible, sesgado o dañino que el modelo original rechazaría. El uso en producción requiere filtros externos y revisión humana.
- La model card no documenta el procedimiento de ablación ni evalúa el efecto sobre seguridad y fiabilidad; no hay benchmarks propios de la variante decensurada.
- Riesgo de alucinación: inherente a un modelo de 4 B; el modo thinking puede incrementar la longitud de las respuestas sin garantizar exactitud.
- La cuantización IQ4_XS introduce degradación, especialmente en tareas de razonamiento largo y código; los benchmarks reportados son del modelo sin cuantizar.
- Contexto de 262.144 tokens: nomenclatura declarada en la model card; no se reportan mediciones reales de calidad en contextos extremos ni de la memoria KV necesaria.
- Idiomas soportados: no disponibles. No se puede asumir calidad en castellano sin evaluar.
- Licencia apache-2.0 heredada; ni el modelo original heretic ni el GGUF realizan declaraciones adicionales sobre uso comercial, pero conviene revisar la licencia real del repo `heretic-org` antes de producción.
- Los enlaces y repositorios citados en la model card (por ejemplo, el repositorio de K-quants del mismo autor) pueden servir como alternativa si la calidad de IQ4_XS no es suficiente.
- No hay datos de latencia ni throughput medidos para este GGUF concreto.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF
- Modelo base (variante heretic): https://huggingface.co/heretic-org/Qwen3-4B-Thinking-2507-heretic
- Modelo upstream oficial: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- K-quants alternativos del mismo autor: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Calibration dataset de referencia (mencionado): `Bartowski calibration_datav5` y `bartowski_v6`
- No se han proporcionado papers, demos ni blogs adicionales.
