# goodmai/Qwen3.5-4B-FP8-E4M3-Channel-MLX

## Resumen

`goodmai/Qwen3.5-4B-FP8-E4M3-Channel-MLX` es una cuantizacion en FP8 E4M3 per-channel del modelo Qwen3.5-4B, generada por el usuario goodmai con la herramienta basalt y empaquetada en el formato nativo de MLX para Apple Silicon. Parte de la variante ya cuantizada `mlx-community/Qwen3.5-4B-4bit`, con un total de 4.539.265.536 parametros y un artefacto de 5,21 GB en safetensors.

El objetivo de esta ficha es ofrecer una alternativa de 8 bits en punto flotante con escalado por canal que aprovecha las operaciones Metal nativas de Apple en lugar de recurrir a kernels propios. Es relevante ahora porque el ecosistema MLX permite ejecutar modelos de 4B en portatiles con chip de la serie M a traves de cuantizaciones verificadas con pruebas de fidelidad y telemetria de throughput.

La publicacion incluye una verificacion "Gate C" con metricas de rendimiento medidas en un Apple M4 Pro de 24 GB, lo que permite evaluar de forma concreta el coste y la calidad de la cuantizacion antes de desplegarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recursivo Qwen3.5 (no se detalla el tipo exacto en la informacion proporcionada); 24 capas recurrentes segun telemetria |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 per-channel (8 bits en punto flotante, escalado por canal) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (artefacto primario de 5,21 GB) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base mas alla de indicar que pertenece a la familia Qwen3.5 y que mantiene 24 capas recurrentes (la telemetria reporta 24 capas recurrentes con estado finito y no saturado). El proceso de obtencion no implica reentrenamiento: el autor aplico una requantizacion desde la variante `mlx-community/Qwen3.5-4B-4bit` hacia `fp8:e4m3:channel` mediante el comando `basalt models convert`, por lo que la calidad depende directamente del modelo base y del esquema de escalado por canal aplicado.

Como innovacion tecnica destacable, el artefacto funciona con operaciones Metal nativas de MLX sin fallbacks (hits=0, fallbacks=0, silent_fallback=false), lo que mantiene la inferencia dentro de los kernels estandar del framework. La verificacion ModelProbe reporta una perplejidad de 1,31 y una entropia media de 0,68 nats.

## Capacidades

- Generacion de texto y modo conversacional (pipeline_tag: text-generation, tag "conversational").
- Preguntas y respuestas factuales: la prueba de humo responde de forma exacta a "What is the capital of France?" con "The capital of France is Paris.".
- Modo de razonamiento extendido: la prueba de humo de `is_prime` genero 39 tokens de thinking antes de alcanzar el limite de generacion, lo que indica soporte de etiquetas think.
- Ejecucion en Apple Silicon a traves de MLX.
- Capacidades de codigo y matematicas: no disponibles en la informacion proporcionada mas alla de las pruebas de humo descritas.
- Tool calling / function calling: no disponible.
- Soporte de agentes multicadena: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en portatiles Apple Silicon: el modelo ocupa 5,91 GB de VRAM pico y alcanza 41,42 tok/s en un M4 Pro de 24 GB, lo que permite asistencia de escritura o resumen en local sin conexion.
- Asistentes conversacionales offline con requisitos de privacidad: al ejecutarse integramente en el chip del usuario, es adecuado para tareas que no deben enviar datos a la nube.
- Preguntas y respuestas factuales en aplicaciones de escritorio: la prueba de humo muestra respuestas exactas en un TTFT p50 de 0,293 s, compatible con interfaces interactivas.
- Prototipado de aplicaciones agente con razonamiento acotado: el modelo genera tokens de thinking, por lo que se puede usar en flujos de razonamiento breve si se configura un presupuesto de tokens suficiente; en la prueba con 160 tokens el cierre de bloque se trunco.
- Servicio REST local con basalt: el comando `basalt serve --rest --model goodmai/Qwen3.5-4B-FP8-E4M3-Channel-MLX` habilita un endpoint consumible desde herramientas locales de desarrollo.
- Evaluacion de cuantizaciones FP8 en MLX: el artefacto y su telemetria sirven como referencia para comparar fidelidad y rendimiento de FP8 por canal frente a esquemas de 4 bits como el del modelo base de origen.
- Prellenado de documentos largos local: el prellenado a 112,92 tok/s permite procesar prompts extensos en decenas de segundos en el hardware medido, aunque la longitud maxima de contexto no esta disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas mediciones publicadas son la telemetria de la verificacion Gate C en un Apple M4 Pro de 24 GB:

| Metrica | Valor medido |
|---|---|
| Tamano del artefacto | 5,21 GB |
| Decode throughput | 41,42 tok/s |
| Prefill throughput | 112,92 tok/s |
| TTFT p50 | 0,293 s |
| Ancho de banda de memoria alcanzado | 191,12 GB/s (70,0 % de 273 GB/s pico) |
| Memoria GPU pico | 5,91 GB |
| Perplejidad (ModelProbe) | 1,31 |
| Entropia media | 0,68 nats |
| Tasa de truncado por presupuesto | 1,0 en la prueba de humo de codigo |

## Requisitos de hardware

- VRAM estimada para inferencia: 5,91 GB de memoria GPU pico medidos en el artefacto FP8 E4M3 per-channel.
- Hardware recomendado y verificado: Apple M4 Pro con 24 GB de memoria unificada.
- Cabe en GPU de consumo: si, en chips Apple Silicon con al menos 8 GB de memoria unificada teoricamente, aunque no hay mediciones publicadas fuera del M4 Pro de 24 GB.
- Compatibilidad con NVIDIA/CUDA: no disponible; el formato es MLX y esta orientado a Apple Silicon.
- Opciones de despliegue: MLX y basalt (`basalt serve --rest --model ...`); otras opciones como vLLM, llama.cpp o Ollama no estan soportadas por el formato MLX.
- Latencia y throughput: 41,42 tok/s en decodificacion, 112,92 tok/s en prellenado y TTFT p50 de 0,293 s en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.5-4B-FP8-E4M3-Channel-MLX | 4,539 mil millones | no disponible | 41,42 tok/s decode en M4 Pro 24 GB; PPL 1,31 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| mlx-community/Qwen3.5-4B-4bit (modelo base) | 4B aprox. | no disponible | no disponible | Apache-2.0 segun linaje | Hugging Face |
| Qwen3.5-4B sin cuantizar (familia base) | 4B aprox. | no disponible | no disponible en esta busqueda | Apache-2.0 (linaje) | Disponible como base del linaje; no se enlaza en la informacion proporcionada |

## Limitaciones y advertencias

- Es un artefacto de cuantizacion generado por un particular y con 0 descargas, por lo que carece de validacion de la comunidad.
- La documentacion del autor advierte de que la cuantizacion es una requantizacion de un modelo ya cuantizado a 4 bits, lo que puede acumular perdida de calidad frente al FP16 original.
- El esquema FP8 E4M3 per-channel reduce precision respecto a FP16; aunque la perplejidad medida es 1,31, no se publican evaluaciones en tareas complejas.
- La prueba de humo de generacion de codigo se truncó por presupuesto de tokens (tasa de truncado 1,0), por lo que no hay evidencia de finalizacion correcta de codigo.
- No se declara la longitud de contexto maxima ni los idiomas soportados; no se puede asumir cobertura multilingue.
- Depende de MLX y Apple Silicon; no es ejecutable directamente en GPUs NVIDIA o CUDA.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base original de la familia Qwen3.5 antes de produccion.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de robustez ni de sesgo en la informacion disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/goodmai/Qwen3.5-4B-FP8-E4M3-Channel-MLX
- Modelo base de la requantizacion: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Repositorio de la herramienta basalt: https://github.com/goodmai/basalt
