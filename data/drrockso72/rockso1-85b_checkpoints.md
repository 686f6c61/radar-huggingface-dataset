# drrockso72/rockso1.85b_checkpoints

## Resumen

Rockso 1.85B es un modelo de lenguaje de 1.846.878.764 parámetros únicos desarrollado por el usuario drrockso72, publicado en Hugging Face como un "checkpoint soup" que promedia diez checkpoints de la iteración 2 de Rockso V2 (pasos 157.000 a 166.000, con un 10% de peso cada uno). Se trata de un PrefixLM nativo con 32 capas, anchura 2.048, 32 cabezas de consulta y 8 de clave-valor, SwiGLU de anchura 6.832, vocabulario de 65.536 tokens y una ventana de contexto de solo 2.048 tokens.

El modelo se entrena sobre datasets de razonamiento y datos sintéticos de RSI (recursive self-improvement), y su relevancia radica en que es un experimento independiente que reutiliza el tokenizador BPE de 65.536 tokens y las convenciones de instrucción/respuesta de HRM-Text de Sapient Intelligence. No es un lanzamiento oficial de Sapient y no declara compatibilidad con Transformers, vLLM ni llama.cpp, por lo que su uso requiere el cargador nativo incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PrefixLM nativo (transformer) con RoPE parcial, value embeddings, XSA, attention gates y MUDD en capas 16 y 31 |
| Parametros totales | 1.846.878.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en FP32/BF16 según dtype original; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt) con 565 entradas de estado; no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

Rockso es un PrefixLM: el prefijo de la instrucción se codifica de forma bidireccional y la respuesta se genera de forma causal a partir del token de fin de instrucción (ID 3). La arquitectura usa 32 capas con anchura 2.048, 32 cabezas de consulta y 8 de clave-valor (GQA), SwiGLU de anchura 6.832, RoPE parcial, value embeddings, XSA (cross-attention o mecanismo similar según nomenclatura del autor) y attention gates. En las capas 16 y 31 (indexadas desde cero) incorpora bloques MUDD con reducción compartida. El vocabulario es de 65.536 tokens BPE, heredado byte a byte del release de Sapient HRM-Text.

El checkpoint publicado es un promedio (checkpoint soup) de diez checkpoints de la iteración 2 de Rockso V2, del paso 157.000 al 166.000 en intervalos de 1.000 pasos, calculado en FP32 y almacenado en el dtype original de cada tensor. El contador de tokens embebido es de 54.394.880.000 tokens (perteneciente al padre más reciente, no una suma). Los datasets citados son `sapientinc/hrm-text-rsi-sampled-20260923` y `reasoning-core/procedural-pile`. No se documenta el uso de RLHF ni DPO. El export portable elimina rutas locales de entrenamiento y excluye estado de optimizador y RNG, por lo que no sirve para reanudar entrenamiento.

## Capacidades

- Generación de texto con contrato de prompt específico: respuesta directa (IDs iniciales [2, 4]) y razonamiento paso a paso `synth,cot` (IDs iniciales [2, 9, 5]).
- Razonamiento matemático: GSM8K (subconjunto local de 500) con 80,00% estricto y MATH álgebra (subconjunto de 120) con 74,17% estricto.
- Generación de código: HumanEval pass@1 de 60,37% y MBPP pass@1 de 41,48%.
- Comprensión lectora y QA: DROP (3-shot) EM 79,60% / F1 82,84%; SQuAD (5-shot) EM 87,50% / F1 91,14%; CoQA (0-shot) EM 67,10% / F1 75,44%.
- Tool calling / function calling: pantalla local BFCL de 96 ítems con 80,21% (68/80 llamadas requeridas, 9/16 abstenciones correctas).
- Conocimiento general y razonamiento múltiple opción: MMLU 52,74% (generación directa), ARC-Challenge 72,80%, ARC-Easy 84,60%, BoolQ 82,70%, HellaSwag 40,10%, PIQA 67,70%, SciQ 97,60%, SIQA 67,50%, WinoGrande 64,20%.
- No se documentan capacidades de visión, audio, agentes multi-paso autónomos ni modo thinking explícito más allá del prompt `synth,cot`.

## Casos de uso

- Evaluación de investigación en arquitecturas PrefixLM: el modelo permite reproducir experimentos de preentrenamiento con datos RSI y comparar el efecto del checkpoint soup frente a checkpoints individuales, usando el cargador CPU incluido y los ficheros de procedencia y resultados.
- Razonamiento matemático de ámbito académico: con el prompt `synth,cot` y un límite de generación de 1.280 tokens, puede resolver problemas de álgebra y aritmética de nivel escolar (GSM8K 80%), adecuado para prototipos de tutores matemáticos fuera de producción.
- Generación de código asistida en entornos controlados: con pass@1 del 60,37% en HumanEval, puede emplearse como generador de borradores de funciones en pipelines internos donde se revise manualmente la salida, siempre con el contrato de prompt nativo.
- Extracción de respuestas sobre documentos cortos: su ventana de 2.048 tokens limita el uso a pasajes breves, pero los resultados en SQuAD (F1 91,14%) y DROP (F1 82,84%) lo hacen útil para tareas de QA extractivo sobre párrafos.
- Clasificación y respuesta a preguntas de opción múltiple: los modos de ranking (rank-best, rank-space) permiten usar el modelo como scorer para MMLU, ARC o BoolQ en experimentos de evaluación sin generación libre.
- Screening de tool calling en prototipos: el 80,21% en la pantalla local BFCL lo hace apto para validar esquemas de llamadas a funciones en un entorno de desarrollo, no para producción con SLA.
- Estudio de destilación y tokenizadores: al preservar byte a byte el tokenizador BPE de 65.536 tokens de Sapient HRM-Text, sirve como base para experimentos de comparación de tokenizadores y transferencia de vocabulario.

## Benchmarks y rendimiento

| Tarea | Evaluados | Resultado nativo |
|---|---:|---|
| GSM8K (subconjunto local) | 500 | 400/500 (80,00%) estricto y laxo; 7 inválidos estrictos |
| MATH álgebra (solo subconjunto) | 120 | 89/120 (74,17%) estricto |
| HumanEval | 164 | Pass@1 99/164 (60,37%) |
| MBPP | 499 | Pass@1 207/499 (41,48%); 1 de 500 descartado |
| DROP (3-shot) | 1.000 | EM 79,60%; F1 82,84% |
| SQuAD (5-shot) | 1.000 | EM 87,50%; F1 91,14% |
| CoQA (0-shot) | 1.000 | EM 67,10%; F1 75,44% |
| BFCL (pantalla local) | 96 | 77/96 (80,21%); 68/80 llamadas requeridas, 9/16 abstenciones correctas |

| Opción múltiple · Directo | Evaluados | Shots | Generate | Rank-best | Rank-space |
|---|---:|---:|---:|---:|---:|
| MMLU | 14.042 | 0 | 52,74% | 52,94% | 53,28% |
| ARC-Challenge | 1.000 | 5 | 72,80% | 72,80% | 73,00% |
| ARC-Easy | 1.000 | 5 | 84,60% | 84,60% | 85,00% |
| BoolQ | 1.000 | 0 | 82,70% | 82,70% | 83,80% |
| HellaSwag | 1.000 | 0 | 40,10% | 40,10% | 40,90% |
| PIQA | 1.000 | 0 | 67,70% | 67,70% | 70,20% |
| SciQ | 1.000 | 5 | 97,60% | 97,60% | 97,40% |
| SIQA | 1.000 | 5 | 67,50% | 67,50% | 67,40% |
| WinoGrande | 1.000 | 5 | 64,20% | 64,20% | 64,10% |

Notas del autor: matemáticas en zero-shot `synth,cot` con tope de 1.280 tokens; el subconjunto de álgebra no es una puntuación completa de MATH; código en zero-shot `synth,cot` con tope de 512 tokens, no EvalPlus; BFCL es una pantalla local de un solo turno, no un resultado oficial de leaderboard. Los resultados son evaluaciones nativas guardadas del U10, no ejecuciones nuevas de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1,85B parámetros en FP16 serían aproximadamente 3,7 GB de pesos más overhead de activaciones y KV cache (contexto de 2.048 tokens con 8 cabezas KV y 32 capas).
- GPU recomendadas: no disponibles en la documentación; el cargador incluido (`load_checkpoint_cpu.py`) valida en CPU y no genera texto.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en FP16, pero no hay confirmación oficial ni soporte de cuantización publicado.
- Opciones de despliegue: únicamente el cargador PyTorch nativo del repositorio; el autor declara explícitamente que no reclama compatibilidad con Transformers, vLLM ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas oficiales en la información disponible. Como referencia de categoría (modelos de ~1,8B parámetros), las alternativas habituales serían Qwen2.5-1.5B, Llama-3.2-1B o Gemma-2-2B, pero no hay datos en la información proporcionada para establecer una comparación rigurosa de parámetros, contexto, rendimiento, licencia y disponibilidad frente a Rockso.

## Limitaciones y advertencias

- Ventana de contexto muy corta (2.048 tokens), lo que limita tareas de documento largo, conversaciones multi-turno extensas y agentes con memoria.
- No hay licencia declarada, por lo que el uso comercial queda sin marco legal claro y debe consultarse con el autor antes de cualquier despliegue.
- Idiomas soportados no disponibles; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación inherente a un modelo de 1,85B con MMLU del 52,74% y HellaSwag del 40,10%, por debajo de modelos de tamaño similar más maduros.
- El contrato de prompt es estricto: requiere codificar el prompt completo como prefijo bidireccional, congelar el límite tras el ID 3 y detener la generación en el ID 7 (`<|box_end|>`), no en el EOS genérico (ID 1). Sustituir el formato por uno tipo Qwen o un prefill totalmente causal degrada los resultados.
- No es un checkpoint reanudable para entrenamiento: excluye estado de optimizador y RNG.
- El checkpoint es un promedio de diez checkpoints; el contador de tokens embebido (54.394.880.000) pertenece al padre más reciente, no es una suma.
- Los resultados de benchmarks son evaluaciones nativas guardadas, no ejecuciones nuevas, y dependen del prompt, subconjunto y protocolo de puntuación.
- BFCL es una pantalla local de desarrollo, no una puntuación oficial de leaderboard.
- No se declara compatibilidad con ecosistemas estándar (Transformers, vLLM, llama.cpp), lo que complica la integración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/drrockso72/rockso1.85b_checkpoints
- Checkpoint U10: `./soup_u10_157k_166k.pt` (en el repositorio)
- Procedencia: `./soup_u10_157k_166k.provenance.json`
- Resultados: `./soup_u10_157k_166k.results.json`
- Checksums: `./SHA256SUMS`
- Configuración nativa: `./config.json`
- Cargador CPU: `./load_checkpoint_cpu.py`
- Validación CPU: `./CPU_VALIDATION.json`
- Plantilla de chat: `./chat_template.jinja`
- Contrato de inferencia: `./inference_contract.json`
- Código fuente y tokenizador: `rockso_current_source_2026-11-02.zip`
- Datasets citados: `sapientinc/hrm-text-rsi-sampled-20260923`, `reasoning-core/procedural-pile`
- Referencias arXiv citadas en tags: arxiv:2605.20613, arxiv:2608.05148
