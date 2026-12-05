# drrockso72/rockso1.85b_checkpoints

## Resumen

Rockso 1.85B es un modelo de lenguaje de tipo PrefixLM con 1.846.878.764 parámetros únicos, publicado por el usuario drrockso72 en Hugging Face. Se trata de un "checkpoint soup" (promedio de pesos) de cuatro guardados intermedios del entrenamiento de Rockso V2, Iteración 2, espaciados 1.000 actualizaciones entre sí (pasos 131.000 a 134.000) y combinados al 25% cada uno en FP32. El resultado es un único modelo de evaluación, no un conjunto de cuatro modelos para hacer ensemble.

El modelo emplea una arquitectura PrefixLM nativa con 32 capas, anchura 2.048, 32 cabezas de consulta y 8 cabezas KV, SwiGLU de anchura 6.832, vocabulario de 65.536 tokens y una ventana de contexto de solo 2.048 tokens. Incorpora innovaciones como RoPE parcial, value embeddings, XSA, puertas de atención y MUDD en las capas 16 y 31 (indexadas desde cero). Construye sobre recursos abiertos de Sapient Intelligence, en particular HRM-Text, su dataset de pretraining RSI muestreado y su tokenizador BPE original.

La relevancia de esta ficha es doble: por un lado, documenta un modelo con resultados de benchmark nativos publicados (MMLU 51,67%, GSM8K 76,60% estricto, HumanEval 53,05% pass@1); por otro, advierte de que no existe compatibilidad plug-and-play con Transformers, vLLM ni llama.cpp, y de que la carga requiere un loader nativo propio. El checkpoint no incluye estado de optimizador ni de RNG, por lo que no sirve para reanudar entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PrefixLM nativa (transformer con prefijo bidireccional y generación causal) |
| Parametros totales | 1.846.878.764 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (el export se almacena en sus dtypes originales; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | .pt nativo (PyTorch); sin GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

Rockso es un PrefixLM nativo: el prompt completo, incluido el token de fin de turno, se codifica como prefijo bidireccional, se congela esa frontera y la generación comienza inmediatamente después, con atención causal sobre los tokens de respuesta previos y sobre todo el prefijo. La arquitectura consta de 32 capas con anchura 2.048, 32 cabezas de consulta y 8 cabezas KV (GQA), SwiGLU de anchura 6.832, vocabulario de 65.536 tokens y contexto de 2.048 tokens. Emplea RoPE parcial, value embeddings, XSA, puertas de atención y MUDD en las capas 16 y 31 (indexadas desde cero).

El entrenamiento parte de recursos de Sapient Intelligence: el dataset de pretraining RSI muestreado `sapientinc/hrm-text-rsi-sampled-20260923`, el modelo HRM-Text y su tokenizador BPE de 65.536 tokens. El contador de tokens de entrada del padre más reciente es de 43.909.120.000 tokens (no la suma de los cuatro padres). El checkpoint publicado es un promedio de pesos en FP32 de cuatro guardados separados 1.000 actualizaciones, almacenado en sus dtypes originales, sin estado de optimizador ni de RNG. No se documentan fases de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y respuesta directa a preguntas, con contrato de prompt específico basado en etiquetas especiales.
- Razonamiento trabajado en modo `synth,cot` (cadena de pensamiento) con inicio de prompt distinto al de respuesta directa.
- Matemáticas: GSM8K 76,60% estricto y MATH Algebra 67,50% estricto en subconjuntos locales.
- Generación de código: HumanEval 53,05% pass@1 y MBPP 36,87% pass@1 (no EvalPlus).
- Comprensión lectora: DROP (EM 78,10%), SQuAD (EM 88,90%) y CoQA (EM 59,30%).
- Tool calling / function calling: pantalla local BFCL con 68,75% (66/96), incluyendo 54/80 llamadas requeridas correctas y 12/16 abstenciones correctas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento: sí, mediante el prefijo `synth,cot` que activa respuestas con pasos intermedios.
- Sin soporte documentado de visión, audio ni agentes multi-paso más allá del tool calling de un turno.

## Casos de uso

- Evaluación comparativa de modelos pequeños: el modelo publica 17 evaluaciones nativas con recuentos de ítems y protocolos, lo que permite reproducir y contrastar resultados frente a otros modelos de ~2B en MMLU, ARC, GSM8K o HumanEval.
- Investigación sobre PrefixLM: su contrato de prompt con prefijo bidireccional y generación causal lo hace útil para estudiar diferencias entre atención bidireccional y causal en tareas de razonamiento y lectura.
- Respuesta a preguntas extractivas sobre documentos cortos: con 2.048 tokens de contexto y resultados de SQuAD (EM 88,90%) y CoQA (EM 59,30%), encaja en pipelines de QA sobre pasajes acotados.
- Razonamiento matemático de un paso: GSM8K 76,60% estricto con modo `synth,cot` y tope de generación de 1.280 tokens permite integrarlo en flujos de resolución de problemas aritméticos con verificación posterior.
- Generación de código en entornos controlados: HumanEval 53,05% pass@1 y MBPP 36,87% pass@1 lo sitúan como candidato para autocompletado o generación de funciones simples en herramientas internas, no para producción crítica.
- Tool calling en asistentes de un turno: la pantalla BFCL (68,75%) sugiere uso en selección de funciones y llamadas simples dentro de agentes ligeros, siempre con validación externa de argumentos.
- Reproducción de experimentos de checkpoint soup: el repositorio incluye hashes de padres, receta de promedio, checksums y validación en CPU, útil para estudiar técnicas de fusión de pesos.

## Benchmarks y rendimiento

| Prueba | Ítems puntuados | Shots | Resultado nativo |
|---|---:|---:|---|
| MMLU (generate) | 14.042 | 0 | 51,67% |
| MMLU (rank-best) | 14.042 | 0 | 52,09% |
| MMLU (rank-space) | 14.042 | 0 | 52,40% |
| ARC-Challenge | 1.000 | 5 | 71,10% |
| ARC-Easy | 1.000 | 5 | 82,70% |
| BoolQ | 1.000 | 0 | 80,60% |
| HellaSwag | 1.000 | 0 | 42,00% |
| PIQA | 1.000 | 0 | 67,90% |
| SciQ | 1.000 | 5 | 96,60% |
| SIQA | 1.000 | 5 | 65,40% |
| WinoGrande | 1.000 | 5 | 61,50% |
| GSM8K (subconjunto local) | 500 | 0 | 76,60% estricto; 77,40% laxo; 2,00% inválidos |
| MATH Algebra (subconjunto local) | 120 | 0 | 67,50% estricto; 5,83% inválidos |
| HumanEval | 164 | 0 | 53,05% pass@1 |
| MBPP | 499 | 0 | 36,87% pass@1 |
| DROP | 1.000 | 3 | EM 78,10%; F1 80,99% |
| SQuAD | 1.000 | 5 | EM 88,90%; F1 92,27%; recall 93,00% |
| CoQA | 1.000 | 0 | EM 59,30%; F1 65,54%; recall 63,00% |
| BFCL (pantalla local) | 96 | 0 | 68,75% (66/96) |

Los resultados son evaluaciones nativas guardadas para este soup exacto, no reejecutadas ni seleccionadas por puntuación durante el empaquetado. En MMLU y ARC, `generate` es la letra de respuesta generada; `rank-best` y `rank-space` son lecturas separadas del evaluador, no un oráculo por pregunta. Las matemáticas son zero-shot `synth,cot` con tope de 1.280 tokens; el código es greedy `synth,cot`, zero-shot, con tope de 512 tokens y no es EvalPlus. BFCL es una pantalla local de un turno, no un resultado oficial de leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1,85B parámetros, en FP16 rondaría 3,7 GB de pesos más activaciones y caché KV (32 capas, 8 cabezas KV, contexto 2.048), por lo que se estima un rango de 6-10 GB en FP16, aunque es una estimación no confirmada por el autor.
- GPU recomendadas: no disponibles; el loader documentado es exclusivamente de CPU (`load_checkpoint_cpu.py`), que verifica el modelo, el tokenizador y los IDs de prompt, pero no genera texto.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con 8-12 GB o más, pero no hay compatibilidad declarada con ningún runtime estándar.
- Opciones de despliegue: no se reclama compatibilidad plug-and-play con Transformers, vLLM ni llama.cpp. El repositorio incluye un archivo de código fuente (`rockso_current_source_2026-11-02.zip`) con el código y el tokenizador correspondientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Rockso 1.85B | 1,85B | 2.048 | 51,67% | 53,05% pass@1 | No disponible | Pesos .pt nativos con loader propio |
| Alternativas de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificables de modelos comparables en la información proporcionada, por lo que no se ofrece una comparativa cuantitativa adicional. Cualquier comparación con modelos de tamaño similar debe hacerse con cautela, dado que los resultados de Rockso proceden de evaluaciones nativas con prompts y reglas de puntuación propios.

## Limitaciones y advertencias

- Contexto muy limitado: 2.048 tokens, insuficiente para documentos largos, conversaciones multi-turno extensas o bases de código grandes.
- Sin compatibilidad con el ecosistema estándar: no hay soporte declarado para Transformers, vLLM ni llama.cpp; la integración requiere el código fuente y el loader nativos.
- Contrato de prompt estricto: es obligatorio codificar el prompt completo (incluido el token de fin de turno, ID 3) como prefijo bidireccional y detener la generación en el token ID 7, no en el EOS genérico (ID 1). Sustituir el formato por el de Qwen o usar prefill totalmente causal invalida el comportamiento esperado.
- Licencia no disponible: no se especifican términos de uso comercial, por lo que no debe asumirse permiso para producción sin aclaración del autor.
- Idiomas no documentados: se desconoce la cobertura multilingüe real.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni tasas de alucinación; los resultados de BoolQ (80,60%) y HellaSwag (42,00%) sugieren un rendimiento moderado en sentido común.
- Resultados no comparables directamente: las métricas de matemáticas y código usan subconjuntos locales y protocolos propios, no los harness oficiales (no es EvalPlus); BFCL es una pantalla local, no un leaderboard oficial.
- Checkpoint no reanudable: no contiene estado de optimizador ni de RNG, por lo que no sirve para continuar el entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Validación en CPU limitada: el loader solo verifica la carga de tensores, el tokenizador y los IDs de prompt; no genera texto, por lo que la validación funcional completa queda fuera del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drrockso72/rockso1.85b_checkpoints
- Release anterior (pesos y documentación previos): https://huggingface.co/drrockso72/rockso1.85b_checkpoints/tree/88cd93c4bec7be7ba51d62fa4c07f2a39852b3ac
- Pesos nativos: https://huggingface.co/drrockso72/rockso1.85b_checkpoints/blob/main/soup_u4_131k_134k.pt
- Procedencia y receta: https://huggingface.co/drrockso72/rockso1.85b_checkpoints/blob/main/soup_u4_131k_134k.provenance.json
- Checksums: https://huggingface.co/drrockso72/rockso1.85b_checkpoints/blob/main/SHA256SUMS
- Validación en CPU: https://huggingface.co/drrockso72/rockso1.85b_checkpoints/blob/main/CPU_VALIDATION.json
- Métricas legibles por máquina: https://huggingface.co/drrockso72/rockso1.85b_checkpoints/blob/main/soup_u4_131k_134k.results.json
- Configuración de arquitectura: https://huggingface.co/drrockso72/rockso1.85b_checkpoints/blob/main/config.json
- Loader nativo en CPU: https://huggingface.co/drrockso72/rockso1.85b_checkpoints/blob/main/load_checkpoint_cpu.py
- Plantilla de chat original: https://huggingface.co/drrockso72/rockso1.85b_checkpoints/blob/main/chat_template.jinja
- Contrato de inferencia legible por máquina: https://huggingface.co/drrockso72/rockso1.85b_checkpoints/blob/main/inference_contract.json
- Dataset de pretraining: https://huggingface.co/datasets/sapientinc/hrm-text-rsi-sampled-20260923
- Paper de referencia (arXiv): https://arxiv.org/abs/2605.20613
