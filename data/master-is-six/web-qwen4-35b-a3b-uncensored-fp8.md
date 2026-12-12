# master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Web-Qwen4-35B-A3B-Uncensored-FP8 es una cuantización en FP8 (formato `float8_e4m3fn`, esquema Block-128×128) del modelo Web-Qwen4-35B-A3B-Uncensored, un post-entrenamiento de dominio realizado por el usuario master-is-six sobre el modelo base Qwen/Qwen4-35B-A3B. El resultado es un modelo multimodal (image-text-to-text) de arquitectura MoE con 56.823 millones de parámetros totales según los safetensors reales, orientado a despliegue de alta concurrencia en vLLM y SGLang sobre GPUs de centro de datos (H100, H200 o configuraciones de 2×48 GB).

El modelo es una variante "uncensored" o "abliterated" que elimina los mecanismos de rechazo del modelo original, presentada por el autor como "dual-mode uncensored". Se distribuye bajo licencia Apache-2.0 y está pensado para ejecución local o en servidor propio, con un pipeline declarado de image-text-to-text y soporte para inglés y chino. El repositorio ocupa 80,7 GB y contiene 18 shards.

La relevancia de esta ficha radica en que documenta una de las múltiples variantes de formato de la familia Web-Qwen4-35B (GGUF, MLX, NVFP4, W4A16, BF16 y FP8), lo que permite elegir el formato adecuado según el hardware disponible. Es importante señalar que los datos de rendimiento publicados en la model card proceden del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe), transformer con atención lineal/SSM, shared experts, routers y hyper-connections |
| Parametros totales | 56.823.261.843 (≈56,8 B) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3 B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 Block-128×128 (float8_e4m3fn); la familia incluye GGUF, MLX 4-bit y 6-bit, NVFP4, W4A16+FP8 PLE y BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 para tensores de expertos; visión, atención, SSM/Linear-Attn, shared experts, routers, hyper-connections, PLE y MTP en BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con componentes híbridos: atención lineal o SSM, shared experts, routers, hyper-connections y un módulo PLE (probablemente positional/latent embedding), además de un componente de decodificación especulativa MTP (multi-token prediction) actualizado el 2026-12-07. La cuantización FP8 afecta únicamente a los 31.488 tensores de proyección de expertos, manteniendo el resto de componentes en BF16 para preservar la fidelidad. El autor reporta una similitud coseno mínima de desquantización por experto de 0,999647 y cero valores NaN/Inf en los 31.488 tensores cuantizados, con la torre de visión íntegra en BF16 (333/333).

El post-entrenamiento de dominio ("multi-stage domain post-training") y el proceso de abliteration no están detallados técnicamente en la información disponible: no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. El autor menciona trazas de Playwright en el repositorio BF16 fuente, lo que sugiere datos de interacción web para el ajuste, pero no se aportan métricas de entrenamiento verificables.

## Capacidades

- Generación de texto y razonamiento multi-turno.
- Procesamiento multimodal image-text-to-text (torre de visión conservada en BF16).
- Generación de código y matemáticas (capacidad heredada del modelo base Qwen4, no verificada en la información disponible).
- Modo "uncensored" o "dual-mode uncensored": el modelo no aplica rechazos de contenido, según declara el autor.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües limitadas a inglés y chino según los tags de la model card.
- Decodificación especulativa mediante MTP (multi-token prediction).

## Casos de uso

- Despliegue de alta concurrencia en servidor: el formato FP8 Block-128 es compatible con el esquema oficial de Qwen y con vLLM/SGLang, lo que permite servir el modelo con tensor-parallel-size 1 en una H100 o H200 y maximizar el throughput en entornos de producción.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, resulta útil para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar respuestas frente al modelo base alineado.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados combinados con consultas textuales.
- Asistentes conversacionales en inglés y chino: el modelo cubre ambos idiomas y puede gestionar diálogos multi-turno, aunque la longitud de contexto no está documentada.
- Evaluación comparativa de formatos de cuantización: al existir versiones GGUF, MLX, NVFP4, W4A16 y BF16, sirve para medir el impacto de la precisión en tareas concretas.
- Fine-tuning posterior: la versión BF16 fuente (105,9 GiB) permite reentrenar o ajustar el modelo, y la FP8 sirve como referencia de despliegue tras el ajuste.
- Experimentación con decodificación especulativa: el módulo MTP permite probar técnicas de aceleración de inferencia en pipelines de vLLM o SGLang.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Metrica | Resultado declarado |
|---|---|
| Auditoria completa (3.196 + 1.559 registros) | 89,27 % (frente al stock, +0,35 pp) |
| DNA 35B-record | 93,72 % / 89,67 % |
| Frontend_50 | 98,0 % |
| Media (Avg) | 89,77 % |
| Similitud coseno minima de desquantizacion | 0,999647 |
| NaN/Inf en tensores cuantizados | 0 |
| AI slop | 0,000/1k |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 75,12 GiB de pesos, más overhead de KV cache y activaciones; se recomienda al menos 80 GB de VRAM para una sola GPU.
- GPUs recomendadas: H100, H200 o configuraciones de 2×48 GB según el autor; también se menciona RTX 5090 para otras variantes (NVFP4, W4A16), no para esta FP8.
- No cabe en GPUs de consumo convencionales (24 GB o menos) en formato FP8; para esas GPUs el autor ofrece las variantes GGUF, MLX, NVFP4 y W4A16.
- Opciones de despliegue: vLLM (≥0.8 con soporte Qwen4) y SGLang, ambos con `--trust-remote-code`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-FP8 | ≈56,8 B totales | no disponible | FP8 Block-128 | Apache-2.0 | Variante uncensored, 75,12 GiB |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | FP8 | Apache-2.0 | Modelo base oficial, sin abliteration |
| Web-Qwen4-35B-A3B-Uncensored (BF16) | ≈56,8 B totales | no disponible | BF16 | Apache-2.0 | Fuente completa, 105,9 GiB |
| Web-Qwen4-35B-A3B-Uncensored-GGUF | ≈56,8 B totales | no disponible | GGUF | Apache-2.0 | Para llama.cpp, LM Studio, Ollama |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration: elimina los rechazos de contenido, lo que implica riesgos legales y éticos para el despliegue en producción y exige filtros externos si se usa en aplicaciones públicas.
- Riesgo elevado de alucinación y de generar contenido dañino, sesgado o inexacto, al carecer de mecanismos de alineación de seguridad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Longitud de contexto no documentada en la información disponible.
- Los benchmarks publicados son autoinformados por el autor y no han sido verificados de forma independiente; no hay comparación con estándares como MMLU o HumanEval.
- El número de descargas (97) y de likes (0) es muy bajo, lo que indica escasa validación por parte de la comunidad.
- Requiere `--trust-remote-code` en vLLM y SGLang, lo que implica ejecutar código del repositorio y constituye un riesgo de seguridad en entornos no controlados.
- Aunque la licencia es Apache-2.0, el uso comercial de una variante uncensored puede contravenir normativas locales sobre contenido; la responsabilidad recae íntegramente en el usuario según el propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo BF16 fuente: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Strata: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-Strata
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante W4A16 + FP8 PLE: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Colección de producción vLLM/SGLang: https://huggingface.co/collections/master-is-six/vllm-sglang-production-uncensored-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- Colección de flagships GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
