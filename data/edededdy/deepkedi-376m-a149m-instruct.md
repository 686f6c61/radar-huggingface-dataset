# edededdy/DeepKedi-376M-A149M-Instruct

## Resumen

DeepKedi-376M-A149M-Instruct es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado desde cero por el autor edededdy, como parte de la serie de investigación DeepKedi. Se trata de la versión afinada para instrucciones del modelo base DeepKedi-376M-A149M-Base, con 375,68 millones de parámetros totales y 149,19 millones activos por token (124,02 millones activos sin contar embeddings). Su arquitectura recrea el estilo de DeepSeek-V3: Multi-Head Latent Attention (MLA) combinada con DeepSeekMoE, con dos capas densas SwiGLU iniciales y 16 capas MoE.

El modelo aborda el problema de disponer de un pequeño modelo de lenguaje (SLM) capaz de mantener conversación, razonamiento y llamadas a herramientas con un coste de cómputo reducido. Su relevancia actual radica en que todo el post-entrenamiento (SFT empaquetado de 32K con un 7,5% de replay de pre-entrenamiento y 100 pasos de GRPO verificable en seis dominios con 2.400 rollouts) se ejecutó íntegramente en una GPU integrada AMD Radeon 890M de un portátil, con coste cero en la nube.

El modelo está publicado bajo licencia Apache 2.0, soporta únicamente inglés, se distribuye en safetensors con código nativo de transformers y dispone de builds GGUF (F32, F16, Q8_0, Q5_0 y Q4_0) en un repositorio separado, además de una demo en navegador mediante WebAssembly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-Head Latent Attention (MLA) y DeepSeekMoE; 2 capas densas SwiGLU iniciales + 16 capas MoE |
| Parametros totales | 375,68 M (375.681.312 según metadatos del Hub) |
| Parametros activos | 149,19 M (124,02 M activos sin embeddings) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en F32, F16, Q8_0, Q5_0 y Q4_0 (en repositorio GGUF separado); safetensors en bf16/fp32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers con trust_remote_code=True); GGUF para llama.cpp, LM Studio, Ollama y WASM |

## Arquitectura y entrenamiento

El modelo sigue un diseño inspirado en DeepSeek-V3: atención multi-cabeza latente (MLA) y capas MoE con enrutamiento por expertos, precedidas por dos capas densas SwiGLU. La distribución de carga de expertos se mantiene sana, con 0 de 160 expertos muertos, una mediana de carga de 1,226x y un peor caso de capa de 1,866x. El modelo se entrenó desde cero (from-scratch), sin partir de pesos preentrenados de terceros.

El post-entrenamiento consta de dos fases: Stage 3A, un SFT empaquetado de 32K con un 7,5% de replay de pre-entrenamiento, y Stage 3B, 100 pasos de GRPO verificable en seis dominios con 2.400 rollouts. Los datasets empleados incluyen HuggingFaceTB/smoltalk, allenai/tulu-3-sft-mixture, nvidia/OpenCodeInstruct, openai/gsm8k, NousResearch/hermes-function-calling-v1, HuggingFaceFW/fineweb-edu, codeparrot/codeparrot-clean y google-research-datasets/mbpp. El resultado de la fase GRPO fue un aumento de recompensa media de 0,564 a 0,680 (+0,116), una validez de formato del 90,0% al 96,7% y una puntuación de tarea del 42,9% al 59,2%, con un KL final de 0,0404.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat integrada (`apply_chat_template`).
- Razonamiento con trazas explícitas mediante etiquetas think (`<|think|>` ... `<|/think|>` en la model card).
- Llamadas a herramientas verificadas en dos turnos mediante etiquetas tool_call (`<|tool_call|>`), con calculadora integrada para aritmética exacta.
- Generación de código en Python: función fibonacci, resolución de problemas tipo MBPP y HumanEval.
- Razonamiento matemático de dominio básico mediante GRPO verificable sobre GSM8K y otros dominios.
- Capacidades multilingües limitadas al inglés; no se declara soporte de otros idiomas.
- Modo instruct con respuestas estructuradas y formato controlado (validez del 96,7% tras RL).

## Casos de uso

- Asistente conversacional ligero en el navegador: la demo WebAssembly del Space DeepKedi Cyber Deck permite ejecutar el modelo localmente en el cliente sin servidor, adecuado para prototipos de chat educativo.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y la función de código Python permiten integrar el modelo como generador de utilidades o pruebas unitarias en entornos con presupuesto de cómputo mínimo.
- Atención al cliente de dominio cerrado en inglés: con 149M activos, el modelo cabe en GPU integrada y puede servir respuestas conversacionales en entornos de bajo tráfico con latencia controlada.
- Enrutamiento de herramientas en agentes de dos turnos: el modelo puede decidir cuándo invocar una herramienta (calculadora, búsqueda) y formatear la llamada en dos turnos verificados.
- Educación y experimentación en arquitecturas MoE: el repositorio de investigación (github.com/EdmundMartin/DeepKedi) y las capas MLA+MoE documentadas lo convierten en un banco de pruebas para estudiar enrutamiento y GRPO en modelos pequeños.
- Razonamiento matemático asistido con calculadora: para problemas aritméticos exactos, el modelo delega en su herramienta de calculadora, útil en tareas de contabilidad simple o validación de expresiones.
- Evaluación de cuantizaciones y despliegue en llama.cpp/Ollama: el repositorio GGUF con F32 a Q4_0 permite comparar precisiones y desplegar en portátiles o equipos sin GPU dedicada.

## Benchmarks y rendimiento

| Benchmark | Base (25B) | Instruct | Delta |
|---|---:|---:|---:|
| Open SLM Intelligence Index (3-comp) | 24,78 | 24,87 | +0,09 |
| Open SLM II (con proxy AM3) | 25,53 | 25,44 | -0,09 |
| ARC-Challenge (norm / raw) | 28,33% / 26,37% | 29,01% / 25,.. | +0,68% (norm) |
| PIQA | 66,05% (aprox.) | 66,38% | +0,33% |
| HellaSwag | 39,69% (aprox.) | 39,92% | +0,23% |
| MMLU-Cloze (57 asignaturas, 14.042 preguntas) | 30,05% (aprox.) | 29,93% | -0,12% |
| OpenAI HumanEval (Pass@1 greedy) | no disponible | 17,07% (28/164) | no disponible |
| GRPO verificable 6 dominios (60 prompts) | 42,9% (tarea) | 59,2% (tarea) | +16,3% |
| Recompensa media GRPO | 0,564 | 0,680 | +0,116 |
| Validez de formato GRPO | 90,0% | 96,7% | +6,7% |

Nota: los valores exactos de Base para PIQA, HellaSwag y MMLU-Cloze no aparecen completos en la información proporcionada; se indican aproximaciones calculadas a partir de los deltas publicados. El modelo supera a Llama-2-7B en HumanEval (17,07% frente a 12,8%). Existe un modelo más reciente, DeepKedi-376M-A149M-R1-Instruct, con Open SLM II 25,39, HumanEval 18,90%, HellaSwag 40,25% y MMLU 30,10%.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,75 GB en bf16/fp16 (375,68M parámetros × 2 bytes), ~1,5 GB en fp32 y entre ~0,2 y ~0,4 GB en GGUF Q4_0.
- GPU recomendadas: cabe en cualquier GPU consumer (RTX 3050/4060/4090), GPU integrada AMD Radeon 890M (donde se ejecutó el post-entrenamiento) y CPU con 2-4 GB de RAM libre.
- Cabe sin problema en consumer GPU: RTX 3060, RTX 4060, RTX 4090, Apple Silicon con Metal vía llama.cpp.
- Opciones de despliegue: transformers (trust_remote_code=True), llama.cpp, LM Studio, Ollama y navegador vía WASM con el Space DeepKedi Cyber Deck; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible (los benchmarks en vivo reportan 9/9 en sondas de código Python, pero sin cifras de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| DeepKedi-376M-A149M-Instruct | 375,68 M totales / 149,19 M activos | no disponible | 17,07% | Apache 2.0 | HF + GGUF + WASM |
| DeepKedi-376M-A149M-R1-Instruct | 375,68 M / 149,19 M | no disponible | 18,90% | Apache 2.0 (según serie) | HF + GGUF |
| DeepKedi-376M-A149M-Base | 375,68 M / 149,19 M | no disponible | no disponible | Apache 2.0 (según serie) | HF |
| Llama-2-7B | 7 B | no disponible | 12,8% | Llama 2 (restrictiva) | HF |

El modelo se sitúa por encima de Llama-2-7B en HumanEval con una sexta parte de parámetros activos, y su sucesor R1-Instruct mejora tanto la métrica como la licencia de uso comercial (Apache 2.0 frente a la licencia Llama 2). No se dispone de más comparativas con modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 149M activos desde cero: la model card advierte explícitamente de que puede alucinar hechos oscuros y aritmética mental de varios pasos; recomienda delegar en la calculadora integrada.
- Idiomas: solo inglés; cualquier uso en castellano u otros idiomas no está validado.
- Longitud de contexto: no se puede verificar la ventana máxima a partir de la información disponible.
- Sesgos: no se han documentado análisis de sesgo; al proceder de datasets como fineweb-edu, smoltalk y tulu-3, puede heredar sesgos de esos corpora.
- Confianza en el código: requiere `trust_remote_code=True` por el uso de código personalizado; implica revisar el código del repositorio antes de producción.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara no estar afiliado a DeepSeek y el modelo se presenta como educativo/de investigación.
- La validez de formato del 96,7% tras GRPO deja un 3,3% de salidas con formato incorrecto: en producción conviene añadir validación y reintentos.
- Rendimiento limitado en MMLU-Cloze (29,93%) y ARC-Challenge (29,01%): no es adecuado para razonamiento académico complejo sin herramientas externas.
- Existe un modelo más nuevo (DeepKedi-376M-A149M-R1-Instruct) con mejores resultados; se recomienda evaluar ese para nuevas implantaciones.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/edededdy/DeepKedi-376M-A149M-Instruct
- Modelo base: https://huggingface.co/edededdy/DeepKedi-376M-A149M-Base
- Repositorio GGUF: https://huggingface.co/edededdy/DeepKedi-376M-A149M-Instruct-GGUF
- Sucesor R1-Instruct: https://huggingface.co/edededdy/DeepKedi-376M-A149M-R1-Instruct
- GGUF de R1-Instruct: https://huggingface.co/edededdy/DeepKedi-376M-A149M-R1-Instruct-GGUF
- Demo en navegador (Space): https://huggingface.co/spaces/edededdy/DeepKedi-cyber-deck
- Repositorio de investigación: https://github.com/EdmundMartin/DeepKedi
