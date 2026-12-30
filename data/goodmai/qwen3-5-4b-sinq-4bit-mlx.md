# goodmai/Qwen3.5-4B-SINQ-4bit-MLX

## Resumen

Qwen3.5-4B-SINQ-4bit-MLX es una conversión cuantizada a 4 bits del modelo Qwen3.5-4B en su variante `mlx-community/Qwen3.5-4B-4bit`, publicada por el usuario goodmai. Se ha generado con la receta de cuantización post-entrenamiento SINQ mediante la herramienta `basalt`, ejecutada sobre un Apple M4 Pro con 24 GB de memoria unificada. El resultado es un checkpoint en formato MLX, pensado para ejecutarse en Apple Silicon, con pesos en safetensors y una cuantización affine de 4 bits con `group_size=64`.

El interés de esta ficha radica en que el autor publica un proceso de verificación medido (Basalt Gate C) con métricas de calidad (perplejidad 1.31), decodificación, prefill, TTFT y memoria GPU pico (3.46 GB), lo que permite evaluar el equilibrio entre tamaño reducido y fidelidad respecto al modelo base. El repositorio ocupa 3.1 GB y el shard principal `model.safetensors` mide 2.83 GB.

Al tratarse de una derivación de Qwen3.5-4B, hereda la arquitectura y capacidades del modelo base, aunque la model card disponible no detalla la licencia, los idiomas soportados ni la composición exacta del entrenamiento original. La información técnica de esta ficha se limita, por tanto, a lo verificado en la model card y a lo que se puede inferir explícitamente de los datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (modelo base); capas recurrentes Mamba/linear según telemetría de la verificación (24/24 capas) |
| Parametros totales | 4B (según nombre del modelo base; tamaño exacto no verificado) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit affine, `group_size=64` (receta SINQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 3.1 GB |
| Shard principal | `model.safetensors` 3,034,300,859 B (2.83 GB), SHA-256 `e4f8354f8b179170a9b96f3b16d5a9e82292e3cc0dc2d4ead0b574c1e7734d3b` |
| Libreria | mlx |
| Modelo base | `mlx-community/Qwen3.5-4B-4bit` |
| Herramienta de conversion | basalt (commit `692556b8124c1d90acfa99e6946c539e09055c56`) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada, no un entrenamiento desde cero. La receta aplicada es SINQ en modo de cuantización post-entrenamiento, con cuantización affine de 4 bits y `group_size=64`, generada con la herramienta `basalt` sobre un Apple M4 Pro de 24 GB. La conversión tardó 11.62 s según la model card. Se conserva la plantilla de chat (`chat_template.jinja`, 7,756 B) y la inspección con `basalt models inspect --json` reporta `intact: true`.

La telemetría de la verificación menciona 24/24 capas Mamba/linear recurrentes, lo que sugiere que el modelo base Qwen3.5-4B emplea una arquitectura híbrida con componentes recurrentes de tipo Mamba o linear attention junto con atención estándar. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo fases de RLHF o DPO en el modelo base; esa información no está incluida en la model card proporcionada.

La verificación de calidad reportada (`ModelProbe`) obtiene una perplejidad de 1.31, una entropía media de 0.68 nats y respuestas conocidas coherentes (`"blue cat"` y `" 8\n6"`). También se registran 0 fallbacks silenciosos y 0 valores no finitos o saturados en las 24 capas recurrentes.

## Capacidades

- Generación de texto en inglés y respuesta a preguntas factuales (ejemplo verificado: "Capital of France?" → "The capital of France is Paris.").
- Generación de código: se verificó la generación completa de una función `is_prime(n)` en bloque de código cercado que pasa `ast.parse`, con un total de 151 tokens de razonamiento y 232 tokens de respuesta.
- Modo de razonamiento con etiquetas think, inferido del recuento de tokens de "thinking" reportado en la prueba de código.
- Conversación con plantilla de chat preservada (`chat_template.jinja`).
- Soporte de `tool calling` y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está pensado para ejecutarse con MLX en Macs con chip Apple (M4 Pro 24 GB verificado con 3.46 GB de memoria GPU pico), lo que permite desplegar un modelo de 4B en local sin GPU dedicada.
- Prototipado de asistentes conversacionales en escritorio: la plantilla de chat preservada y el formato MLX permiten integrar el modelo en aplicaciones macOS mediante la librería mlx y el servidor `basalt serve --rest`.
- Generación de código en entornos de desarrollo locales: la prueba de `is_prime` con bloque de código válido y modo de razonamiento lo hace adecuado para asistencia de código offline en el editor.
- Evaluación de recetas de cuantización: el repositorio sirve como referencia reproducible de una receta SINQ aplicada a un modelo Qwen3.5-4B, con métricas comparables de perplejidad, TTFT y throughput.
- Servicio REST local para pruebas de integración: el comando `basalt serve --rest --model goodmai/Qwen3.5-4B-SINQ-4bit-MLX` expone el modelo para pruebas de pipelines que consuman una API compatible con el servidor de basalt.
- Benchmarking de hardware en Mac: las métricas de decodificación (81.73 tok/s), prefill (305.32 tok/s) y TTFT p50 (0.094 s) permiten usar el modelo como referencia para comparar rendimiento de M4 Pro con otros chips Apple.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los datos de verificación medidos por el autor son los siguientes:

| Metrica | Valor |
|---|---|
| Perplejidad (ModelProbe) | 1.31 |
| Entropia media | 0.68 nats |
| Decode p50 | 81.73 tok/s |
| Prefill p50 | 305.32 tok/s |
| TTFT p50 | 0.094 s |
| Ancho de banda efectivo | 176.15 GB/s (64.5% de utilización) |
| Clasificacion del cuello de botella | `memory_bound` |
| Memoria GPU pico | 3.46 GB |
| Tiempo de conversion | 11.62 s |
| Salud de telemetria | 0 fallbacks silenciosos, 0 valores no finitos, 0 saturados en 24/24 capas |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria GPU pico medida: 3.46 GB en Apple M4 Pro 24 GB.
- Entorno verificado: Apple M4 Pro con 24 GB de memoria unificada.
- Compatibilidad con GPU NVIDIA (A100, H100, RTX 4090): no disponible; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: `basalt serve --rest --model goodmai/Qwen3.5-4B-SINQ-4bit-MLX`; la librería mlx para integración directa; vLLM, llama.cpp, Ollama y TGI no están indicados en la información proporcionada.
- Latencia y throughput: decode 81.73 tok/s, prefill 305.32 tok/s, TTFT p50 0.094 s en el hardware verificado.
- Consumo de ancho de banda: 176.15 GB/s con 64.5% de utilización, clasificado como `memory_bound`.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.5-4B-SINQ-4bit-MLX | 4B (según base) | 4-bit affine `group_size=64` (SINQ) | No disponible | No disponible | Hugging Face (MLX) |
| mlx-community/Qwen3.5-4B-4bit (modelo base) | 4B (según nombre) | 4-bit MLX | No disponible | No disponible | Hugging Face (MLX) |
| Qwen3.5-4B (modelo original) | 4B (según nombre) | No aplica (precisión completa) | No disponible | No disponible | No disponible en esta ficha |

La única comparación documentada es con `mlx-community/Qwen3.5-4B-4bit`, del que deriva. La model card no incluye comparativas cuantitativas frente al modelo base ni frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base `mlx-community/Qwen3.5-4B-4bit` antes de usar el checkpoint en producción.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Longitud de contexto no disponible: no se debe asumir una ventana concreta sin consultar la documentación del modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje de 4B, puede producir afirmaciones incorrectas; la verificación del autor solo cubre prompts concretos (capital de Francia, `is_prime`).
- Formato MLX: no es directamente ejecutable en GPUs NVIDIA sin conversión adicional; el despliegue en infraestructura no Apple requiere un paso de conversión no documentado en esta ficha.
- Cuantización a 4 bits: la pérdida de precisión respecto al modelo original puede degradar tareas sensibles; la perplejidad reportada (1.31) corresponde a la prueba `ModelProbe` del autor, no a un benchmark estándar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.
- El recuento de parámetros no está verificado y no debe inferirse de él el tamaño de pesos ni la VRAM necesaria; utilícese la memoria GPU pico medida (3.46 GB).

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.5-4B-SINQ-4bit-MLX
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Herramienta basalt: https://github.com/goodmai/basalt
