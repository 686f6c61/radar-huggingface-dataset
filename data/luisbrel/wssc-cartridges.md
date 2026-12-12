# luisbrel/wssc-cartridges

## Resumen

`luisbrel/wssc-cartridges` es un repositorio de artefactos de investigación publicado en Hugging Face bajo el paraguas del proyecto Weight Skills, un esfuerzo independiente centrado en la compilación de contexto para agentes locales. No se trata de un modelo de lenguaje con pesos entrenados de forma convencional, sino de una colección de cartuchos (deltas de pesos de bajo rango sobre capas FFN) y cachés de prompt compiladas que permiten eliminar el coste de prefill de instrucciones largas y repetitivas en frameworks de agentes. El autor es luisbrel y la licencia es Apache 2.0.

El problema que aborda es concreto: los frameworks de agentes reinyectan en cada turno el mismo preámbulo, manual de habilidades, persona o guía de estilo, lo que obliga a releer (prefill) ese texto en cada petición. El proyecto propone dos vías cerradas: una caché de prompt compilada que reutiliza el prefill del texto real y es bit-idéntica a la ejecución en frío, y un cartucho que elimina el texto del prompt y añade un delta de bajo rango en las capas FFN, aproximando el comportamiento por construcción. La relevancia actual reside en que ambos mecanismos reducen a cero los tokens de prompt del prefijo cacheado y logran aceleraciones medidas de TTFT de hasta 195,7× en un prefijo de 65.536 tokens sobre Apple Silicon con MLX.

El repositorio está etiquetado como `mlx`, `safe-tensors`, `text-generation` y `apple-silicon`, y su tamaño declarado es de 0,0 GB, lo que sugiere que contiene principalmente artefactos ligeros (deltas, informes y configuraciones) más que pesos completos. La librería asociada es MLX y el pipeline es text-generation, aunque el contenido funcional son cartuchos y cachés, no un modelo base autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo base; artefactos de compilación de contexto (cachés de prompt compiladas y deltas de pesos de bajo rango sobre capas FFN) para modelos subyacentes como Occamy 35B MoE, Proto-Nemotron 30B MoE, Gemma 4 4B, ThinkLite 27B, Nemotron 3.5 Lightning 30B y Jimmy-4B |
| Parametros totales | No disponible (el repositorio no declara pesos de un modelo propio; tamaño del repo 0,0 GB) |
| Parametros activos | No disponible (los modelos subyacentes citados incluyen MoE como Occamy 35B y Proto-Nemotron 30B, pero el repo no declara parámetros activos) |
| Longitud de contexto | No disponible como parámetro del repo; las mediciones cubren prefijos de 2k, 4k, 8k, 32k y 65.536 tokens |
| Tipos de cuantizacion | Se documentan mediciones con KV cache de 8 bits y cuantización affine de 8 bits (`group_size=64`) para los deltas; no se declara un conjunto de cuantizaciones del repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safe-tensors (etiqueta `safe-tensors`), artefactos MLX; no se declara GGUF |

## Arquitectura y entrenamiento

El proyecto no entrena un transformer desde cero, sino que opera sobre modelos existentes mediante dos mecanismos. El primero es una caché de prompt compilada: se compila el prompt hasta el límite de chunk de prefill del camino en frío, se vuelve a prefillar el resto con la pregunta y se sirve solo el sufijo; un desajuste de chunk entre compilación y servicio se rechaza con un motivo explícito. El segundo es un cartucho, que elimina el texto del prompt y añade un delta de bajo rango en las capas FFN, de modo que el comportamiento cambia (es aproximado por construcción) pero el coste de prompt se anula.

Las mediciones se realizaron en Apple Silicon M4 Max con 128 GB y MLX. En el caso de las cachés compiladas, el contrato alineado es lo que garantiza la exactitud: el serving compilado simple diverge en un 64,0 % (heretic), 72,7 % (nemotron) y 84,9 % (occamy) de las celdas de estilo SWE, y en un 5,0 % de las celdas de contexto largo, mientras que el control alineado diverge 0/33. Para ediciones de pesos canónicas en la capa 7 de qwen2-0.5B, el compilador `DenseSkillCompiler` con blanqueado C0 y posicionamiento en el último token del sujeto alcanza 15/24 (62,5 %) en bf16 y 14/24 (58,3 %) en affine de 8 bits con transferencia a paráfrasis retenidas, con 72/72 vecinos activos y 96,97 % de especificidad en 8 bits. El enrutado por coseno de claves de activación en la capa 7 logra 23/24 (95,8 %) de ruta retenida y 24/24 de argmax.

## Capacidades

- Eliminación del coste de prefill de instrucciones largas y repetitivas en frameworks de agentes, con cachés compiladas bit-idénticas al camino en frío bajo el contrato alineado.
- Serving multi-tenant con identidad del 100 % (1000/1000 filas servidas, Δlogit 0,0) en 25 celdas ejecutables que combinan 8/12/16/24/32 tenants, prefijos de 2k/4k/8k y chunks de 1024/2048.
- Rechazo explícito de desajustes de chunk entre compilación y servicio, con telemetría exacta.
- Cartuchos de pesos que eliminan el texto del prompt y añaden un delta de bajo rango en FFN, con restauración exacta y montaje bit-idéntico en 100/100 ciclos.
- Edición de pesos por capa con transferencia a paráfrasis retenidas (62,5 % en bf16, 58,3 % en 8 bits affine) y enrutado por coseno de activaciones.
- Soporte de KV cache de 8 bits con identidad en todas las filas servidas.
- No se declaran capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo propias del repositorio; estas dependen del modelo subyacente sobre el que se monten los artefactos.

## Casos de uso

- Agentes de ingeniería de software con preámbulos largos: compilar el manual de habilidades y el preámbulo del framework como caché de prompt permite servir cada turno sin re-prefillar el texto, manteniendo comportamiento bit-idéntico al camino en frío, lo que es adecuado para pipelines de CI/CD y asistentes de código que repiten instrucciones en cada petición.
- Serving multi-tenant de asistentes con persona fija: con 8 a 32 tenants y prefijos de 2k a 8k, la caché compilada mantiene identidad del 100 % y telemetría exacta, lo que encaja en plataformas que atienden a varios clientes con el mismo system prompt.
- Eliminación de coste de prompt en formato y estilo: los cartuchos sustituyen guías de estilo y hábitos de formato por un delta de bajo rango, con montaje en 1,16–2,83 ms y restauración exacta, útil cuando se acepta una aproximación a cambio de anular el coste de prompt.
- Despliegue en Apple Silicon para prototipado local: al estar construido sobre MLX y medido en M4 Max de 128 GB, sirve para investigadores que quieran reproducir las mediciones de TTFT y latencia en hardware de consumo profesional.
- Evaluación de contratos de serving exacto: el rechazo de desajustes de chunk y la telemetría exacta permiten usar el repo como banco de pruebas para validar que una caché compilada no altera logits antes de llevarla a producción.
- Investigación sobre edición de pesos y enrutado: los experimentos de capa 7 con qwen2-0.5B, blanqueado C0 y enrutado por coseno de activaciones sirven para estudiar transferencia a paráfrasis y especificidad de ediciones en 8 bits.
- Aceleración de contextos muy largos en inferencia local: la medición de 65.536 tokens con 195,7× de speedup (0,356 s frente a 69,76 s) es aplicable a tareas de contexto largo donde el prefijo es estable entre peticiones.

## Benchmarks y rendimiento

| Setting (M4 Max 128 GB, MLX) | Tokens | Identidad vs frío | Max abs logit Δ | Speedup |
|---|---:|---|---:|---:|
| occamy 35B MoE / heretic 35B / nemotron 30B / proto 30B | 2k / 8k / 32k (20/20 celdas) | bit-idéntico por modelo | 0,0 | TTFT mediana 9,8–11,8× |
| occamy 35B MoE | 65.536 | bit-idéntico round-trip | 0,0 | 195,7× (0,356 s vs 69,76 s) |
| heretic 35B / occamy, benchmark de serving 8k | 8.192 | 10/10 identidad | 0,0 | 45,4× / 35,2× |
| qwen2-0.5B, KV cache 8 bits | 2k / 8k | todas las filas servidas | 0,0 | 20,1× / 35,3× |
| bordes de chunk (n = kC ± 1) | 2.047–4.097 | 24/24 bit-idéntico | 0,0 | — |

Serving multi-tenant: 100 % de identidad (1000/1000 filas, Δlogit 0,0) en 25 celdas; speedups en caliente de 1,59–5,94×; a 32 tenants, 1,001–1,009× porque el primer serve de cada caché paga un coste de materialización proporcional al prefijo.

Cartuchos (system prompt de 4.000 tokens frente a cartucho compilado):

| Modelo | Prefill tax (B ÷ A) | Decode retenido | Montaje | Restauración |
|---|---:|---:|---:|---|
| Gemma 4 4B (dense) | 9,37× | 0,96× | 1,93 ms | exacta |
| ThinkLite 27B (dense) | 24,84× | 0,96× | 2,83 ms | exacta |
| Occamy 35B MoE | 6,13× | 0,98× | 2,23 ms | exacta |
| Proto-Nemotron 30B MoE | 16,09× | 1,00× | 1,29 ms | exacta |
| Nemotron 3.5 Lightning 30B | 14,26× | 1,03× | 1,16 ms | exacta |
| Jimmy-4B (derivado de Gemma 4 4B) | 8,27× | 0,96× | 1,69 ms | exacta |

Restauración: 7/7 comprobaciones por modelo y 100/100 ciclos de montaje bit-idénticos. El decode por token no cambia (0,96–1,03×).

## Requisitos de hardware

- Hardware de referencia de las mediciones: Apple Silicon M4 Max con 128 GB de memoria unificada, ejecutando MLX.
- VRAM estimada para inferencia: no disponible como cifra propia del repositorio; depende del modelo subyacente sobre el que se monten los cartuchos (Gemma 4 4B, ThinkLite 27B, Occamy 35B MoE, Proto-Nemotron 30B MoE, Nemotron 3.5 Lightning 30B, Jimmy-4B).
- GPU recomendadas: no se declaran GPU NVIDIA; el stack medido es MLX sobre Apple Silicon. Para los modelos subyacentes de 27B–35B se requiere memoria unificada o VRAM acorde al tamaño y cuantización, no especificada en la información disponible.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; los modelos subyacentes de 4B podrían caber en GPUs de consumo, pero el repo no lo declara.
- Opciones de despliegue: MLX (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT mediana de 9,8–11,8× de mejora en prefijos de 2k–32k; 195,7× en 65.536 tokens (0,356 s frente a 69,76 s); montaje de cartucho de 1,16–2,83 ms; decode retenido de 0,96–1,03×.

## Comparativa con modelos similares

| Criterio | wssc-cartridges | Caché de prompt estándar (p. ej. KV cache reutilizada) | Fine-tuning / LoRA del prompt |
|---|---|---|---|
| Naturaleza | Artefactos de compilación de contexto (caché compilada + delta FFN) | Reutilización de prefill del texto real | Entrenamiento de pesos o adaptadores |
| Identidad vs frío | Bit-idéntica bajo contrato alineado | Bit-idéntica si el prefijo coincide | Aproximada por construcción |
| Tokens de prompt | 0 para el prefijo cacheado | 0 para el prefijo cacheado | 0 |
| Cambia la función | No en caché; sí en cartucho | No | Sí |
| Licencia | Apache 2.0 | Depende del runtime | Depende del modelo base |
| Disponibilidad | Repositorio de investigación en Hugging Face | Ampliamente disponible en runtimes | Ampliamente disponible |

No se dispone de comparativas con otros repositorios de cartuchos o compiladores de contexto en la información proporcionada.

## Limitaciones y advertencias

- Proyecto de investigación independiente, no un producto listo para producción; el propio autor lo califica como "solo research project".
- Las cachés compiladas solo son exactas bajo el contrato alineado; el serving compilado simple diverge en un 64,0–84,9 % de las celdas de estilo SWE y en un 5,0 % de las de contexto largo.
- Los cartuchos son aproximados por construcción: cambian la función del modelo, por lo que no deben usarse cuando el comportamiento deba coincidir exactamente con el prompt.
- El beneficio del multi-tenant depende de la reutilización de caché, no del número de tenants: a 32 tenants el speedup cae a 1,001–1,009× por el coste de materialización del primer serve.
- Las mediciones están limitadas a Apple Silicon M4 Max con MLX; no se aportan datos para GPU NVIDIA ni otros runtimes.
- Los idiomas soportados no están declarados; dependen del modelo subyacente.
- No se declaran sesgos específicos del repositorio; al operar sobre modelos de terceros, hereda los sesgos y riesgos de alucinación de estos.
- La licencia Apache 2.0 permite uso comercial de los artefactos, pero el uso comercial de los modelos subyacentes queda sujeto a sus propias licencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luisbrel/wssc-cartridges
- Paper (DOI): https://doi.org/10.5281/zenodo.24122803
- PDF del paper: https://huggingface.co/luisbrel/weight-skills/blob/main/weight_space_skill_compilation_paper.pdf
- Addendum de medición: https://huggingface.co/luisbrel/weight-skills/blob/main/MEASUREMENT_ADDENDUM.md
- Modelo base Proto-Nemotron: https://huggingface.co/luisbrel/proto-nemotron
- Banner del proyecto: https://huggingface.co/luisbrel/weight-skills/resolve/main/weight_skills_hero_banner.png
