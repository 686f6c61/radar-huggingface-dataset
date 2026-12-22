# axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1

## Resumen

Axiomorph-Qwen3.5-9B-Text-v1 es un modelo de lenguaje causal de solo texto con 8.953.803.264 parámetros (8,95B) publicado por axiomorph-research, derivado mediante ajuste fino de Qwen/Qwen3.5-9B (Apache-2.0). Su objetivo declarado es la inferencia local de código, matemáticas y chat en hardware de consumo de 16 GB, incluyendo Apple Silicon M4 Mac Mini con memoria unificada de 16 GB y GPU de escritorio de 8 a 12 GB.

El modelo se distribuye como un Qwen3_5ForCausalLM independiente (model_type "qwen3_5_text", vocab_size 248.320) en safetensors bfloat16, ejecutable directamente con transformers >= 5.0 sin trust_remote_code. El autor afirma que el ajuste reduce la huella de pesos en 4 bits (MLX q4_g64) a 4,69 GB frente a los 5,06 GB del modelo base, lo que deja margen para contextos de 32K a 64K en un presupuesto de 10,5 GB sin swap.

Su relevancia radica en que es una adaptación de bajo perfil (2 descargas, 0 likes en el momento de la consulta) orientada a un nicho muy concreto: despliegue local en Apple Silicon con MLX y GPU de gama media, con una evaluación pública limitada a tres benchmarks de código y matemáticas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3_5ForCausalLM, model_type "qwen3_5_text") |
| Parámetros totales | 8.953.803.264 (8,95B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K–64K (perfil de memoria declarado; no se especifica la longitud máxima nativa) |
| Tipos de cuantización | bfloat16 (repo principal); 4-bit MLX q4_g64 (repo complementario) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16); MLX 4-bit en repo separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal estándar de la familia Qwen 3.5, con vocabulario de 248.320 tokens y clase Qwen3_5ForCausalLM. El modelo es de solo texto: no acepta entradas de imagen ni vídeo. El repositorio principal almacena pesos en bfloat16; el autor publica además un repositorio complementario con cuantización 4-bit MLX (group_size=64) de 4,69 GB para Apple Silicon.

El entrenamiento consiste en un ajuste fino post-entrenamiento sobre Qwen/Qwen3.5-9B. La model card declara que no hay solapamiento entre los datos de adaptación y los benchmarks de evaluación, pero no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se describen innovaciones técnicas propias más allá de la reducción de huella de pesos en cuantización 4-bit. El modelo soporta etiquetas think (parámetro enable_thinking en el chat template), desactivadas por defecto en la configuración de evaluación.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas (etiqueta multilingual).
- Generación de código: evaluado en HumanEval y MBPP Sanitized con decodificación greedy.
- Razonamiento matemático: evaluado en GSM8K con exact match.
- Modo de razonamiento explícito mediante etiquetas think, activable o desactivable con enable_thinking en el chat template.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Ejecución local en Apple Silicon mediante MLX y en PyTorch con transformers >= 5.0.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo de solo texto).

## Casos de uso

- Asistente de código local en portátil Apple Silicon: el modelo puede ejecutarse con mlx-lm en un Mac Mini de 16 GB con cuantización 4-bit (4,69 GB de pesos, ~5,73 GB totales a 32K de contexto), lo que permite autocompletado y generación de funciones sin conexión a servicios en la nube.
- Servidor de API compatible con OpenAI en local: mlx_lm.server expone el modelo en el puerto 8080, lo que facilita integrarlo como backend en herramientas de desarrollo que ya hablan el protocolo OpenAI.
- Resolución de problemas matemáticos de nivel escolar: con un 90,60% de exact match en GSM8K en 4-bit, es adecuado para tutores automáticos o validación de ejercicios en pipelines educativos.
- Generación de tests unitarios y refactorización: el modelo responde bien a prompts de código estructurado (HumanEval 80,49% en 4-bit) y puede integrarse en scripts de pre-commit o revisión de PR para proponer pruebas.
- Chat multilingüe en inglés y chino: la etiqueta multilingual y el vocabulario de 248.320 tokens permiten atender consultas en ambos idiomas, útil para soporte técnico bilingüe en entornos locales.
- Prototipado de agentes con razonamiento controlado: el parámetro enable_thinking permite activar o desactivar el modo de razonamiento según el coste de latencia que se quiera asumir en cada paso de un flujo multi-turno.
- Evaluación comparativa de cuantizaciones: al publicar resultados en bfloat16 y q4_g64 sobre los mismos benchmarks, sirve como referencia para medir la pérdida de precisión al cuantizar modelos Qwen 3.5 de 9B.

## Benchmarks y rendimiento

Evaluación con decodificación greedy (do_sample=False, enable_thinking=False, max_new_tokens=512) sobre splits de test oficiales completos:

| Benchmark | Split (N) | Métrica | Qwen/Qwen3.5-9B (bf16 / q4_g64) | Axiomorph-Qwen3.5-9B-Text-v1 (bf16 / q4_g64) |
|---|---|---|---|---|
| HumanEval | test (164) | pass@1 | 82,32% / 79,88% | 82,93% / 80,49% |
| MBPP Sanitized | sanitized/test (257) | pass@1 | 78,21% / 75,49% | 76,65% / 75,49% |
| GSM8K | main/test (1.319) | Exact Match | 89,76% / 89,39% | 90,45% / 90,60% |
| Media macro (3 benchmarks) | 1.740 | Media | 83,43% / 81,59% | 83,34% / 82,19% |

El autor reporta una mejora de +0,60 pp en la media macro en 4-bit y de +0,61 pp en HumanEval y +0,69 pp en GSM8K en bfloat16. En MBPP Sanitized en bfloat16 el modelo queda 1,56 pp por debajo del base. No se han publicado resultados de benchmarks adicionales (MMLU, razonamiento, multilingüe) en la información disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia en 4-bit MLX q4_g64: 4,69 GB de pesos, ~5,73 GB totales a 32K de contexto y ~6,73 GB a 64K de contexto.
- Presupuesto de referencia: Mac Mini M4 de 16 GB con 5,5 GB reservados para macOS y aplicaciones, dejando 10,5 GB de margen sin swap (4,77 GB a 32K y 3,77 GB a 64K).
- GPU de escritorio: el autor indica compatibilidad con GPU de 8 a 12 GB, aunque no detalla modelos concretos ni cifras de VRAM para bfloat16 (los pesos en bfloat16 rondarían los 18 GB, por lo que no caben en GPU de consumo sin cuantizar).
- Apple Silicon: recomendado el repositorio complementario MLX 4-bit con mlx-lm; velocidad estimada de decodificación ~20,5 tok/s en M4 de 16 GB (120 GB/s de ancho de banda), frente a ~19,0 tok/s del modelo base.
- Opciones de despliegue: mlx-lm (generate y server con API compatible con OpenAI) en Apple Silicon; transformers >= 5.0 con device_map="auto" en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: solo se reporta la velocidad de decodificación estimada en el perfil de hardware de referencia; no hay datos de latencia de prefill ni de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (3 benchmarks, bf16 / 4-bit) | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Qwen3.5-9B-Text-v1 | 8,95B | 32K–64K (perfil de memoria) | Apache-2.0 | 83,34% / 82,19% | Hugging Face (repo principal + MLX 4-bit) |
| Qwen/Qwen3.5-9B (base) | no disponible en la información | no disponible | Apache-2.0 | 83,43% / 81,59% | Hugging Face |
| Alternativas de otros fabricantes de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos verificables es frente al modelo base Qwen/Qwen3.5-9B, del que deriva. No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de solo texto: no acepta imágenes ni vídeo.
- El repositorio principal guarda pesos bfloat16 (unos 18 GB en disco, repo de 53,8 GB), por lo que para hardware de 16 GB es necesario usar el repositorio MLX 4-bit o cuantizar localmente.
- La evaluación pública se limita a tres benchmarks (HumanEval, MBPP Sanitized, GSM8K) en inglés; no hay datos de MMLU, razonamiento, seguridad ni rendimiento multilingüe.
- En MBPP Sanitized en bfloat16 el modelo obtiene 76,65% frente al 78,21% del base, es decir, empeora 1,56 pp en esa tarea.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- Sesgos conocidos: no se documentan en la información disponible.
- Idioma: la model card declara en, zh y multilingual, pero no se especifica el nivel de competencia en castellano ni en otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo hereda las condiciones del base Qwen/Qwen3.5-9B, que también es Apache-2.0.
- Adopción muy baja (2 descargas, 0 likes en el momento de la consulta) y fecha de creación en diciembre de 2026: conviene validar el modelo en el caso de uso concreto antes de llevarlo a producción.
- Los datos de velocidad (~20,5 tok/s) son estimaciones del autor sujetas a carga del sistema, longitud del prompt y versión de mlx-lm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1
- Repositorio MLX 4-bit: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark Hub del autor: https://github.com/axiomorph-research/benchmarks
- Contacto de evaluación: evals@axiomorph-research.org
