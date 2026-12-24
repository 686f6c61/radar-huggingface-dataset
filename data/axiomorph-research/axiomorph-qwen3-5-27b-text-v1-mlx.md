# axiomorph-research/Axiomorph-Qwen3.5-27B-Text-v1-MLX

## Resumen

Axiomorph-Qwen3.5-27B-Text-v1-MLX es una distribución cuantizada a 3 bits en formato MLX del modelo Qwen/Qwen3.5-27B, empaquetada por axiomorph-research para ejecutar inferencia local en Apple Silicon. Reduce el peso original en bfloat16 (53,8 GB) a 12,10 GiB (12,99 GB), un factor de 4,44x, con la intención de que modelos de unos 27B de parámetros quepan en Macs de 16 GB de memoria unificada (M4 Mac Mini, MacBook Air/Pro) mediante mlx-lm.

La relevancia de esta ficha está en la relación capacidad/huella: mantiene el 98,85 % de la precisión media del modelo base en los tres benchmarks reportados (HumanEval, MBPP y GSM8K) y supera en +7,80 puntos porcentuales a la variante de 9B en cuantización MLX 4-bit ejecutada en el mismo hardware. El bundle es solo texto, con shards safetensors estándar de mlx-lm, sin archivos Python personalizados.

El modelo se publica bajo Apache-2.0, con fecha de creación y actualización del 24 de diciembre de 2026, 0 descargas y 0 likes en el momento de la consulta. La arquitectura base se hereda de Qwen/Qwen3.5-27B y no se detalla en la model card publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada de Qwen/Qwen3.5-27B; no especificada en la model card (tipo transformer, según el formato mlx-lm) |
| Parametros totales | 27B (según el nombre del modelo y el modelo base; no verificados) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Se reportan configuraciones de 32K y 64K con KV en Q4; no se declara el máximo del modelo base |
| Tipos de cuantizacion | 3-bit configurada en MLX (group_size=64, media de 3,865 bits por peso); KV cache cuantizada a 4 bits |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | Shards safetensors de mlx-lm (group_size=64), con config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento de Qwen/Qwen3.5-27B. Lo único verificable es que este repositorio es una cuantización en formato MLX del modelo base y que no añade entrenamiento propio reportado: se habla de "adaptation data" con separación respecto a los benchmarks, pero no se especifica volumen, composición ni método (SFT, RLHF, DPO).

Los detalles técnicos documentados son de empaquetado: se usan shards safetensors nativos de mlx-lm, vocab_size de 248.320, plantilla de chat jinja estándar y cuantización a 3 bits con group_size=64, alcanzando una media de 3,865 bits por peso. Requiere mlx >= 0.33.0 y mlx-lm >= 0.32.2. No se documentan innovaciones como decodificación especulativa, atención lineal ni mecanismos híbridos.

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe, con plantilla de chat integrada.
- Programación: HumanEval pass@1 de 90,24 % en la evaluación reportada del autor.
- Matemáticas y razonamiento aritmético: GSM8K exact match de 92,34 %.
- Resolución de problemas de código de nivel competitivo: MBPP (Sanitized) pass@1 de 85,60 %.
- Modo de pensamiento configurable mediante etiquetas think (la plantilla de chat admite enable_thinking), desactivado en las evaluaciones publicadas.
- Servidor local compatible con la API de OpenAI mediante mlx_lm.server.
- Solo texto: no acepta ni genera imágenes, vídeo o audio.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de código local en un portátil Apple Silicon: con 12,10 GiB de pesos y 32K de contexto en Q4-KV cabe en un Mac de 16 GB y permite autocompletado, generación de funciones y tests sin enviar código a la nube.
- Tutoría o generación de problemas matemáticos: con 92,34 % en GSM8K, es adecuado para resolver y explicar ejercicios de aritmética y álgebra elemental en local.
- Backend de chat para pruebas y demos de producto: el servidor mlx_lm.server expone una API compatible con OpenAI en el puerto local, útil para prototipos de aplicaciones conversacionales en inglés y chino.
- Copiloto de refactorización en editor: con 90,24 % en HumanEval y 85,60 % en MBPP, puede generar funciones, parches y casos de prueba con latencia estimada de 9–10 tok/s en M4 16 GB.
- Evaluación de modelos y generación de datasets sintéticos: su fidelidad del 98,85 % frente al bfloat16 lo hace útil como sustituto cuantizado en pipelines de anotación o clasificación de texto cuando no se dispone de una máquina con suficiente memoria para el base.
- Despliegue en entornos con privacidad estricta: al ejecutarse 100 % en local, sirve para tareas de soporte interno, redacción técnica o resumen de documentos en inglés y chino sin salida de datos.

## Benchmarks y rendimiento

Evaluados por el autor con decodificación greedy (`do_sample=False`, `enable_thinking=False`, `max_new_tokens=512`) sobre los splits de test oficiales.

| Benchmark | Metrica | Qwen3.5-9B (MLX 4-bit) | Qwen3.5-27B (bfloat16) | Axiomorph-Qwen3.5-27B-Text-v1-MLX |
|---|---|---|---|---|
| HumanEval | pass@1 | 79,88 % | 92,68 % | 90,24 % (97,37 % del bf16) |
| MBPP (Sanitized) | pass@1 | 75,49 % | 87,55 % | 85,60 % (97,77 % del bf16) |
| GSM8K | Exact Match | 89,39 % | 91,05 % | 92,34 % (101,42 % del bf16) |
| Media macro de tres benchmarks | Media | 81,59 % | 90,43 % | 89,39 % (98,85 % del bf16) |

## Requisitos de hardware

- VRAM/memoria unificada: 12,10 GiB de pesos; 12,73 GiB totales con contexto de 32K y KV en Q4; 13,30 GiB con 64K y KV en Q4.
- Equipo de referencia del autor: Apple M4 Mac Mini con 16 GB de memoria unificada (120 GB/s de ancho de banda y límite de memoria wired Metal de 12,8 GiB por defecto).
- Cabe en GPU de consumo: encaja en Macs de 16 GB (M4 Mac Mini, MacBook Air/Pro); los modelos de 24 GB o más ejecutan 64K sin ajustes.
- Para 64K en un Mac de 16 GB hay que elevar el límite: `sudo sysctl iogpu.wired_limit_mb=14336`.
- No aplica a GPU NVIDIA en este formato: es un bundle MLX para Apple Silicon; no se publican pesos GGUF ni safetensors estándar para CUDA.
- Velocidad estimada: 9–10 tok/s de decodificación en M4 de 16 GB; comparado con el 9B en MLX 4-bit (~19–22 tok/s), es aproximadamente 2x más lento a cambio de +7,80 pp de media macro.
- Despliegue: mlx-lm (CLI `mlx_lm.generate` y servidor `mlx_lm.server`), consumo desde Python con `mlx_lm.load` y `mlx_lm.generate`.
- No se proporcionan cifras de throughput con lotes ni de latencia de preprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto documentado | Rendimiento (media macro 3 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Qwen3.5-27B-Text-v1-MLX | 27B (no verificado) | 32K/64K con KV en Q4 | 89,39 % | Apache-2.0 | Hugging Face, formato MLX 3-bit |
| Qwen/Qwen3.5-27B (bfloat16) | 27B | No disponible en la informacion | 90,43 % | Apache-2.0 | Hugging Face, 53,8 GB |
| Qwen/Qwen3.5-9B (MLX 4-bit) | 9B | No disponible en la informacion | 81,59 % | No indicada en la informacion | Hugging Face, 5,04 GB |
| Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit | 9B | No disponible en la informacion | No disponible | No indicada en la informacion | HF, 4,69 GB, ~20 tok/s |

## Limitaciones y advertencias

- Solo texto: no acepta entradas de imagen o vídeo.
- La cuantización a 3 bits media (3,865 bits/peso) introduce pérdidas medibles frente al bfloat16: cae entre 2,63 y 2,23 puntos en HumanEval y MBPP, aunque sube 1,29 puntos en GSM8K.
- Riesgo de alucinación y de código incorrecto sintácticamente válido: comportamiento esperado en modelos de este tamaño y cuantización; conviene validar las salidas en producción.
- No se publican datos del cutoff de conocimiento, sesgos ni cobertura lingüística fina más allá de en, zh y "multilingual".
- La evaluación es de "adaptation data" separada de benchmarks, pero el autor no detalla el proceso de adaptación ni su impacto.
- Rendimiento de 9–10 tok/s en M4 de 16 GB: insuficiente para cargas interactivas de baja latencia con prompts largos.
- A 16 GB, el contexto de 64K requiere ajustar el límite wired de macOS; por encima de 32K en 16 GB hay que vigilar el headroom de memoria.
- Licencia Apache-2.0 permite uso comercial, pero el repositorio no añade garantías ni soporte; contacto del autor: evals@axiomorph-research.org.
- El recuento de parámetros del repositorio figura como "sin verificar" según la información de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-27B-Text-v1-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 9B MLX 4-bit: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit
- Hub de benchmarks: https://github.com/axiomorph-research/benchmarks
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
