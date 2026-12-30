# goodmai/Qwen3.5-4B-SpinQuant-4bit-MLX

## Resumen

Qwen3.5-4B-SpinQuant-4bit-MLX es una conversión cuantizada a 4 bits del modelo `mlx-community/Qwen3.5-4B-4bit`, publicada por el usuario `goodmai` el 29 de diciembre de 2026. Se trata de un checkpoint en formato MLX (safetensors) para Apple Silicon, generado mediante una receta de cuantización post-entrenamiento basada en rotaciones SpinQuant con cuantización afín de grupo (`affine`, `group_size=64`), aplicada con la herramienta `basalt` sobre un Apple M4 Pro.

El modelo deriva de la familia Qwen3.5 de 4.000 millones de parámetros (según el nombre del checkpoint base) y conserva la arquitectura híbrida de capas recurrentes Mamba/lineales que aparece reflejada en las métricas de verificación del autor (24 capas Mamba/lineales recurrentes verificadas). Su relevancia radica en que demuestra una receta reproducible de cuantización de 4 bits con rotaciones que reduce el error de cuantización manteniendo un peso de shard principal de 2,83 GB y un pico de memoria GPU de 3,46 GB, lo que permite ejecutar un modelo de 4B en equipos Apple Silicon de gama alta con 24 GB de memoria unificada.

La model card reporta métricas de verificación muy concretas (perplejidad 1,63, 81,65 tok/s de decodificación, 325,33 tok/s de prefill y 0,080 s de TTFT p50 en M4 Pro), pero no incluye resultados de benchmarks académicos estándar ni información sobre la licencia o los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas recurrentes Mamba/lineales (24 capas verificadas); arquitectura base Qwen3.5 |
| Parametros totales | 4B (según nombre del checkpoint base; no verificado por recuento de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín de grupo (`affine`, `group_size=64`) con receta SpinQuant PTQ |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX); shard principal `model.safetensors` de 3.034.300.695 B (2,83 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base `mlx-community/Qwen3.5-4B-4bit`, que corresponde a la familia Qwen3.5 en configuración híbrida: combina mecanismos de atención con capas recurrentes Mamba/lineales. La verificación del autor registra telemetría saludable (`0` fallbacks silenciosos, `0` valores no finitos y `0` saturados) en las 24 capas Mamba/lineales recurrentes presentes en el modelo. El checkpoint conserva la plantilla de chat (`chat_template.jinja`, 7.756 B), lo que indica soporte para el formato de conversación propio de Qwen.

La innovación principal de esta ficha es la receta de cuantización: se aplica SpinQuant, un método de cuantización post-entrenamiento basado en rotaciones ortogonales que reduce la energía de los valores atípicos antes de cuantizar, permitiendo una cuantización afín de 4 bits con grupo de 64 sin degradar severamente la calidad. La conversión se realizó con la herramienta `basalt` (commit `692556b8124c1d90acfa99e6946c539e09055c56`, SHA-256 de release `01ef236e5dde9f2e2d238dccac626e7588bcbc3fca8ec9bb3f32c7a3224d824b`) en un Apple M4 Pro, con un tiempo de conversión de 32,88 s. No se dispone de información sobre los datos de entrenamiento originales del modelo base, ni sobre procesos de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en formato chat (plantilla `chat_template.jinja` incluida).
- Razonamiento con modo de pensamiento: la prueba de código reporta 151 tokens de razonamiento antes de la respuesta (etiquetas think presentes en la generación).
- Generación de código: la prueba `is_prime` produce una función completa en bloque de código que pasa `ast.parse`.
- Respuestas factuales: la prueba "Capital of France?" devuelve "The capital of France is Paris." de forma exacta.
- Soporte de ejecución con la librería MLX de Apple y con el servidor `basalt serve --rest`.
- Capacidades multilingües: no disponible (no hay información sobre idiomas).
- Tool calling, agentes, visión o audio: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: dado que el pico de memoria GPU es de 3,46 GB, el modelo puede ejecutarse íntegramente en un Mac con Apple Silicon de 16-24 GB de memoria unificada mediante MLX, ofreciendo un asistente privado sin conexión a la nube.
- Generación de código en entornos locales de desarrollo: la prueba con `is_prime` muestra que el modelo produce funciones Python completas y sintácticamente válidas; es adecuado para autocompletado o generación de utilidades en un IDE local que consuma el endpoint REST de `basalt serve`.
- Servidor de inferencia de baja latencia con `basalt serve --rest`: el TTFT p50 de 0,080 s y la decodificación de 81,65 tok/s en M4 Pro permiten atender peticiones interactivas de forma fluida en un único equipo.
- Prototipado de aplicaciones MLX: el checkpoint sirve como referencia de cuantización SpinQuant aplicada a un modelo Qwen3.5; útil para investigadores que validan recetas de cuantización en Apple Silicon.
- Pruebas de calidad de cuantización: la model card incluye comprobaciones de perplejidad (1,63) y entropía media (0,95 nats) que sirven como línea base para comparar otras recetas PTQ sobre el mismo modelo base.
- Despliegue educativo y experimentación: un modelo de 4B en 2,83 GB de pesos permite experimentar con arquitecturas híbridas Mamba/atención sin requerir GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas de verificación interna con la herramienta `basalt`:

| Metrica | Valor |
|---|---|
| Perplejidad (ModelProbe) | 1,63 |
| Entropia media | 0,95 nats |
| Decode | 81,65 tok/s |
| Prefill | 325,33 tok/s |
| TTFT p50 | 0,080 s |
| Ancho de banda efectivo | 182,89 GB/s (67,0 % de utilización) |
| Clasificacion | memory_bound |
| Pico de memoria GPU | 3,46 GB |
| Resultado ModelProbe | PASS |
| Prueba factual ("Capital of France?") | Exacta |
| Prueba de codigo (`is_prime`) | Bloque de codigo completo, pasa `ast.parse` (finish_reason=length, 151 tokens de razonamiento + 232 de respuesta) |
| Capas Mamba/lineales verificadas | 24/24 sin fallbacks silenciosos ni valores no finitos |

No hay comparación con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria GPU pico: 3,46 GB medidos en Apple M4 Pro (24 GB de memoria unificada).
- Tamano del checkpoint: 2,83 GB en el shard principal (`model.safetensors`); repositorio de 3,1 GB en total.
- GPU recomendadas: Apple M4 Pro o superiores (el autor reporta mediciones en M4 Pro 24 GB). No hay datos de ejecución en GPU NVIDIA, AMD o ROCm porque el formato es MLX.
- Cabe en consumer GPU: no aplica en el sentido de GPU dedicada; está pensado para Apple Silicon con memoria unificada de 16 GB o más.
- Opciones de despliegue: `basalt serve --rest --model goodmai/Qwen3.5-4B-SpinQuant-4bit-MLX`; librería MLX. No hay información sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput medidos en M4 Pro 24 GB: TTFT p50 0,080 s, 81,65 tok/s de decodificación, 325,33 tok/s de prefill, con clasificación `memory_bound` y 67,0 % de utilización del ancho de banda.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|---|
| goodmai/Qwen3.5-4B-SpinQuant-4bit-MLX | 4B (segun nombre) | 4-bit affine group_size=64 + SpinQuant | No disponible | No disponible | MLX safetensors | Perp. 1,63; 81,65 tok/s decode; 325,33 tok/s prefill; 3,46 GB pico |
| mlx-community/Qwen3.5-4B-4bit (modelo base) | 4B (segun nombre) | 4-bit | No disponible | No disponible | MLX safetensors | No disponible |
| Otras variantes Qwen3.5-4B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa completa con modelos de la misma categoría (otros Qwen3.5 de 4B o cuantizaciones MLX equivalentes) no está disponible en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se indica si el uso comercial está permitido. Debe verificarse la licencia del modelo base (Qwen3.5) y la del checkpoint `mlx-community/Qwen3.5-4B-4bit` antes de cualquier uso profesional.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe sin datos especificados.
- Longitud de contexto no disponible: no se puede determinar la ventana máxima de entrada.
- Riesgo de alucinación: no evaluado en la model card; solo se reporta una prueba factual ("Capital of France?") y una prueba de código.
- La prueba de código finalizó con `finish_reason=length` (se recortó la explicación final tras el bloque de código), lo que indica que en contextos largos o sin límite adecuado puede exceder la longitud planificada de respuesta.
- La verificación se realizó únicamente en Apple M4 Pro 24 GB; no hay evidencia publicada de comportamiento en otras plataformas.
- El formato MLX limita el despliegue a ecosistemas Apple; no hay equivalencia directa publicada en GGUF u otros formatos.
- El recuento de descargas y likes es 0/0 en la fecha de consulta, es decir, sin validación externa ni histórica de la comunidad.
- La cuantización de 4 bits con SpinQuant reduce el error pero no elimina la pérdida de precisión propia de la cuantización; deben validarse tareas críticas antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.5-4B-SpinQuant-4bit-MLX
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Repositorio basalt: https://github.com/goodmai/basalt
