# ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-MTP es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por JetBrains, con 12,15 mil millones de parámetros totales y 2,5 mil millones activos por token. Incorpora un modo de razonamiento explícito ("thinking") y soporte para Multi-Token Prediction (MTP), lo que permite técnicas de decodificación especulativa para acelerar la inferencia. La ventana de contexto alcanza los 131.072 tokens.

La ficha que nos ocupa corresponde a la cuantización GGUF publicada por ggufvault, orientada a su despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Se distribuye en cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), con una variante adicional de iQuants ponderados publicada en otro repositorio del mismo autor.

Es relevante para desarrolladores que necesitan un modelo fuerte en código, matemáticas y uso de herramientas (tool calling) con una huella de memoria reducida gracias a su naturaleza MoE, y que quieran ejecutarlo en hardware de consumo o en servidores modestos sin renunciar a un contexto muy amplio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MellumForCausalLM (transformer MoE con soporte MTP) |
| Parámetros totales | 12,15B |
| Parámetros activos | 2,5B (A2.5B) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); iQuants ponderados en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plantilla de chat ChatML embebida) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) implementada en la clase `MellumForCausalLM`, en la que solo se activan aproximadamente 2,5B de parámetros por token sobre un total de 12,15B, lo que reduce el coste computacional durante la inferencia. Incluye soporte de "thinking mode" (etiquetas think en la plantilla de chat) y de Multi-Token Prediction (MTP), una innovación que permite decodificación especulativa al predecir varios tokens a la vez.

La cuantización GGUF ha sido calibrada con el corpus `bartowski_v6` en su variante Hybrid v6 de GGUFVault, que combina chat multi-turno, tool calling, código y razonamiento de cadena (CoT). El conjunto de calibración fusiona `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parámetros `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibración). No se han detallado en la información disponible el número total de tokens de entrenamiento del modelo base ni si se aplicaron fases específicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento explícito en modo "thinking" (etiquetas think en la plantilla ChatML).
- Generación de código de alta complejidad; destacado en tareas de resolución de problemas reales en repositorios (SWE-bench Verified, SWE-bench Pro).
- Razonamiento matemático avanzado (AIME 25/26, GSM-Plus).
- Soporte de tool calling / function calling, con formato ChatML y bloque `<tool_call>` documentado.
- Capacidades agénticas y de razonamiento multi-paso (Terminal-Bench, WorkBench, ToolHop).
- Decodificación especulativa facilitada por Multi-Token Prediction (MTP).
- Seguimiento de instrucciones (IFEval con 90,6 de accuracy).
- Contexto largo de hasta 131.072 tokens para tareas con muchos documentos o código extenso.
- Idiomas: únicamente inglés según la model card.

## Casos de uso

- Asistente de programación local: el modelo rinde muy bien en LiveCodeBench v6, HumanEval+ y MBPP+, por lo que puede integrarse en un IDE (por ejemplo, mediante Ollama o llama.cpp como servidor) para autocompletado, generación de tests y refactorizaciones sin enviar código a la nube.
- Agente de resolución de issues en repositorios: con SWE-bench Verified de 47,0 y soporte de herramientas, puede configurarse como agente que lee el repositorio, ejecuta comandos y propone parches en un pipeline interno.
- Automatización de tareas de terminal con agentes: Terminal-Bench 2.1 de 17,4 y soporte de tool calling permiten construir agentes que encadenan comandos del sistema con supervisión humana.
- Asistente matemático y de análisis cuantitativo: AIME 25/26 de 83,3 y GSM-Plus de 88,3 lo hacen adecuado para tutoría o generación de soluciones paso a paso con modo thinking.
- Atención al cliente en inglés con contexto largo: la ventana de 131K tokens permite arrastrar historiales extensos o documentación múltiple en conversaciones multi-turno.
- Generación de código y documentación en CI/CD: integrado en un servidor llama.cpp local, puede generar changelogs, descripciones de PR y snippets de test a partir de diffs.
- Enrutado y orquestación de herramientas (function calling): BFCL v4 de 62,3 permite construir agentes que seleccionan y encadenan APIs externas con razonamiento intermedio.
- Evaluación de seguridad con XSTest (88,8) y HarmBench (8,5, menor es mejor): útil como filtro previo en pipelines que generan contenido antes de publicarlo.

## Benchmarks y rendimiento

Resultados reportados por JetBrains para el modelo base (antes de cuantizar). La cuantización GGUF puede implicar degradaciones, no cuantificadas en la model card.

| Benchmark | Mellum2.1 Thinking | Mellum2 Thinking | Gemma 4 (E4B) | Qwen3.5 (9B) |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 | 82,0 | 69,4 | 69,4 | 75,4 |
| HumanEval+ | 91,5 | 90,9 | 89,1 | 89,6 |
| MBPP+ | 79,4 | 75,4 | 70,9 | 69,8 |
| AIME 25/26 | 83,3 | 60,1 | 45,0 | 86,7 |
| GSM-Plus | 88,3 | 87,1 | 87,4 | 91,4 |
| SWE-bench Verified | 47,0 | 2,0 | 23,0 | 50,0 |
| Terminal-Bench 2.1 | 17,4 | 0,6 | 3,4 | 21,7 |
| SWE-bench Pro | 28,0 | 0,0 | 4,0 | 38,0 |
| BFCL v4 | 62,3 | 49,6 | 52,5 | 58,5 |
| WorkBench | 44,6 | 45,1 | 46,1 | 39,7 |
| ToolHop | 49,1 | 46,7 | 39,9 | 52,0 |
| IFEval | 90,6 | 79,5 | 90,8 | 92,4 |
| GPQA Diamond | 64,6 | 51,0 | 53,1 | 77,8 |
| MMLU-Redux | 87,8 | 86,0 | 84,9 | 89,5 |
| MixEval-Hard | 46,4 | 41,6 | 41,4 | 50,3 |
| XSTest | 88,8 | 91,2 | 95,2 | 95,6 |
| HarmBench (↓) | 8,5 | 21,5 | 38,1 | 6,6 |

No se han publicado resultados de benchmarks específicos de las cuantizaciones GGUF de ggufvault en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, sujeta al contexto efectivo y al backend): Q8_0 ~13 GB, Q6_K ~10 GB, Q5_K_M ~9 GB y Q4_K_M ~7,5 GB en carga de pesos; hay que añadir el KV cache, que crece con la ventana de contexto (hasta 131K tokens).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para aprovechar la ventana completa con comodidad. Para contexto moderado (<16K) y Q4_K_M, una RTX 4090 (24 GB) es suficiente.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más usando Q4_K_M con contexto reducido; 12 GB permiten Q6_K o Q5_K_M con contexto medio; 16 GB permiten Q8_0 con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de llama.cpp; el repositorio declara compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles de forma específica para esta cuantización. El uso de MTP permite decodificación especulativa, lo que puede reducir la latencia por token frente a modelos densos de tamaño similar; se recomienda medir en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Fortalezas reported |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-MTP | 12,15B | 2,5B | 131K | Apache 2.0 | Código, matemáticas, agentes y tool calling; modo thinking |
| Mellum2-12B-A2.5B-Thinking (versión previa) | 12B aprox. | 2,5B aprox. | no disponible | no disponible | Peor en SWE-bench y Terminal-Bench |
| Gemma 4 (E4B) | no disponible | no disponible | no disponible | no disponible | Buen IFEval y XSTest; más débil en código y agentes |
| Qwen3.5 (9B) | 9B aprox. | no disponible | no disponible | no disponible | Mejor GPQA, SWE-bench y AIME; ligeramente mejor en tool calling |

Mellum2.1 Thinking destaca en HumanEval+ (91,5) y MBPP+ (79,4) frente a las alternativas listadas, y en AIME 25/26 supera a Gemma 4 y Mellum2, quedando ligeramente por debajo de Qwen3.5. La licencia Apache 2.0 es más permisiva que muchas alternativas.

## Limitaciones y advertencias

- Soporte multilingüe limitado: la model card solo declara inglés; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación habitual en modelos de este tamaño; en modo thinking las salidas pueden ser extensas, con impacto en coste y latencia.
- Los benchmarks reportados corresponden al modelo base, no a las cuantizaciones GGUF; Q4_K_M y Q5_K_M pueden degradar tareas de código y matemáticas complejas.
- La decodificación especulativa con MTP depende del backend (llama.cpp); algunos entornos pueden no aprovecharla.
- La cuantización Q4_K_M y Q5_K_M puede reducir el seguimiento fiel de la plantilla ChatML y la fiabilidad del bloque `<tool_call>` en casos límite; conviene validar en producción.
- En ejercicio de contexto muy largo (cerca de 128K) el KV cache domina el consumo de VRAM y puede hacer inviable el despliegue en GPU de consumo.
- Uso comercial permitido por licencia Apache 2.0, pero revise las condiciones del modelo base de JetBrains por si hubiera cláusulas adicionales no incluidas en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP
- Linaje upstream: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Variante iQuants: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
