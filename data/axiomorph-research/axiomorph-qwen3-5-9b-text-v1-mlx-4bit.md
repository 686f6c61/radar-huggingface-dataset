# axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit

## Resumen

Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit es una distribucion cuantizada a 4 bits en formato MLX del modelo Axiomorph-Qwen3.5-9B-Text-v1, un modelo de lenguaje causal de solo texto con 8,95B de parametros derivado de Qwen/Qwen3.5-9B. Lo publica axiomorph-research bajo licencia Apache-2.0 y esta empaquetado especificamente para inferencia local en Apple Silicon mediante la libreria mlx-lm.

El modelo resuelve el problema de ejecutar un LLM de ~9B en Macs de 16 GB de memoria unificada sin swap: los pesos en 4 bits ocupan 4,69 GB (group_size=64), frente a los 18 GB del checkpoint en bfloat16. Con 32K de contexto el consumo total estimado es de 5,73 GB y con 64K de 6,73 GB, dejando entre 3,77 GB y 4,77 GB de margen bajo un presupuesto de 10,5 GB en un M4 Mac Mini de 16 GB.

Es relevante ahora porque ofrece una distribucion lista para usar (sin conversion local) orientada a codigo, matematicas y chat, con un vocabulario de 248.320 tokens y soporte de plantilla de chat con etiquetas think desactivables mediante enable_thinking=False.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de solo texto (familia Qwen3.5) |
| Parametros totales | 8,95B (solo texto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K y 64K evaluados en el perfil de memoria |
| Tipos de cuantizacion | 4-bit affine MLX (bits=4, group_size=64) |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm |

## Arquitectura y entrenamiento

El modelo es un transformer causal de solo texto con 8,95B de parametros y un vocabulario de 248.320 tokens, derivado del modelo base Qwen/Qwen3.5-9B de Qwen. La distribucion publicada es una cuantizacion de 4 bits en formato MLX con group_size=64, generada a partir del repositorio canonico en bfloat16 de axiomorph-research.

La model card indica que se realizo una adaptacion post-entrenamiento sobre el modelo base y que no existe solapamiento entre los datos de adaptacion y los benchmarks de evaluacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La plantilla de chat admite el parametro enable_thinking, lo que indica soporte de un modo de razonamiento con etiquetas think que puede activarse o desactivarse.

## Capacidades

- Generacion de texto conversacional con plantilla de chat.
- Generacion de codigo: evaluado en HumanEval y MBPP Sanitized.
- Razonamiento matematico: evaluado en GSM8K.
- Modo de razonamiento opcional mediante etiquetas think, controlable con enable_thinking.
- Capacidades multilingues limitadas a ingles, chino y otros idiomas multilingues heredados del modelo base.
- Inferencia local en Apple Silicon mediante mlx-lm, con servidor compatible con la API de OpenAI (mlx_lm.server).
- Solo texto: no admite entradas de imagen, video ni audio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar funciones y tests (por ejemplo, fusionar intervalos solapados o implementar una cache LRU) ejecutandose en un M4 Mac Mini de 16 GB con 4,69 GB de pesos, sin conexion a la nube y con ~20,5 tok/s estimados.
- Servidor de API local compatible con OpenAI: mediante mlx_lm.server en el puerto 8080 se puede exponer el modelo a herramientas de desarrollo que esperan la API de OpenAI, aprovechando los 32K-64K de contexto para prompts largos de codigo.
- Razonamiento matematico asistido: con un 90,60% de exact match en GSM8K en cuantizacion q4_g64, es adecuado para resolver problemas aritmeticos de varios pasos en entornos educativos o de prototipado.
- Generacion de codigo en pipelines de desarrollo: su rendimiento en HumanEval (80,49% pass@1) permite usarlo como asistente de autocompletado y generacion de tests en flujos locales de CI sin depender de servicios externos.
- Chat multilingue ingles-chino: el soporte declarado de en, zh y multilingue permite atender conversaciones en esos idiomas con una unica instancia local.
- Prototipado de agentes y evaluacion de modelos: el repositorio de benchmarks de axiomorph-research y la separacion entre datos de adaptacion y evaluacion facilitan reproducir evaluaciones comparativas frente al Qwen/Qwen3.5-9B original en la misma precision de 4 bits.
- Despliegue en portatiles con memoria limitada: con 3,77 GB de margen a 64K de contexto bajo un presupuesto de 10,5 GB, es viable en MacBook Air/Pro de 16 GB para tareas de chat y codigo de contexto medio.

## Benchmarks y rendimiento

Evaluacion en MLX q4_g64 con decodificacion greedy (do_sample=False, enable_thinking=False, max_new_tokens=512) sobre los splits de test oficiales completos:

| Benchmark | Split (N) | Metrica | Qwen/Qwen3.5-9B (q4_g64) | Axiomorph-Qwen3.5-9B-Text-v1 (q4_g64) |
|---|---|---|---|---|
| HumanEval | test (164) | pass@1 | 79,88% | 80,49% |
| MBPP Sanitized | sanitized/test (257) | pass@1 | 75,49% | 75,49% |
| GSM8K | main/test (1.319) | Exact Match | 89,39% | 90,60% |
| Media macro de 3 benchmarks | 1.740 | Media | 81,59% | 82,19% |

Rendimiento estimado en un M4 Mac Mini de 16 GB (120 GB/s de ancho de banda): ~20,5 tok/s en decodificacion, frente a ~19,0 tok/s del Qwen/Qwen3.5-9B en 4 bits. Estas cifras son estimaciones derivadas del ancho de banda, no mediciones sobre todas las configuraciones de hardware macOS.

## Requisitos de hardware

- Pesos en 4 bits: 4,69 GB (group_size=64).
- Huella total estimada: 5,73 GB con 32K de contexto (1,04 GB de KV/estado) y 6,73 GB con 64K (2,04 GB de KV/estado).
- Margen sin swap en 16 GB: 4,77 GB a 32K y 3,77 GB a 64K, bajo un presupuesto de 10,5 GB (5,5 GB reservados para macOS y aplicaciones).
- GPU recomendadas: Apple Silicon de 16 GB o superior (M4 Mac Mini, MacBook Air/Pro). No se proporcionan datos para GPU NVIDIA (A100, H100, RTX 4090); el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo Apple Silicon de 16 GB; no hay datos sobre GPUs de consumo NVIDIA.
- Opciones de despliegue: mlx-lm (mlx_lm.generate, mlx_lm.server con API compatible con OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~20,5 tok/s estimados en decodificacion sobre M4 de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro 3 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit | 8,95B | 32K-64K | 82,19% (q4_g64) | Apache-2.0 | Hugging Face, formato MLX 4-bit |
| Qwen/Qwen3.5-9B (4-bit MLX) | no disponible | 32K | 81,59% (q4_g64) | Apache-2.0 | Hugging Face |
| Axiomorph-Qwen3.5-9B-Text-v1 (bfloat16) | 8,95B | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face, repositorio canonico |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de solo texto: no acepta ni genera imagenes, video o audio.
- Las estimaciones de memoria y velocidad (tok/s) para 16 GB de memoria unificada Apple M4 se derivan del ancho de banda y no son mediciones en todas las configuraciones de hardware macOS.
- Hereda las limitaciones del modelo base Qwen/Qwen3.5-9B en cuanto a cobertura de idiomas, fecha de corte de conocimiento y sesgos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; aplican las advertencias habituales de modelos de ~9B.
- Cobertura de idiomas declarada: en, zh y multilingue; no se garantiza un rendimiento especifico en castellano.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y las limitaciones heredadas del modelo base.
- La cuantizacion a 4 bits puede degradar tareas no evaluadas (razonamiento complejo, contextos muy largos); los benchmarks publicados solo cubren HumanEval, MBPP Sanitized y GSM8K.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es minima.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit
- Repositorio canonico bfloat16: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark Hub: https://github.com/axiomorph-research/benchmarks
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Contacto: evals@axiomorph-research.org
