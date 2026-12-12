# luisbrel/weight-skills

## Resumen

Weight Skills es un repositorio de investigación publicado por el autor independiente luisbrel en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje entrenado desde cero, sino una colección de artefactos y metodologías orientadas a eliminar el coste de prefill que los frameworks de agentes pagan al reinyectar en cada turno el mismo prompt largo (persona, manual de habilidades, preámbulo del framework, guía de estilo). El proyecto propone dos mecanismos complementarios: cachés de prompt compiladas y "cartuchos" (deltas de pesos de bajo rango sobre capas FFN).

La propuesta técnica se apoya en la idea de "contexto compilado": en lugar de reenviar el texto completo en cada petición, se compila una vez y se sirve únicamente el sufijo, con la garantía de que la salida es bit-idéntica a la de una ejecución en frío (cold) cuando se respeta el contrato de alineación de chunks. Los cartuchos, en cambio, eliminan el texto del prompt sustituyéndolo por un delta de pesos, lo que cambia la función del modelo de forma aproximada por construcción.

El repositorio está etiquetado con `mlx`, `apple-silicon`, `prompt-caching`, `kv-cache` y `software-engineering-agents`, y el tamaño del repo es de 0.0 GB, lo que sugiere que no contiene pesos de un modelo base completo sino artefactos auxiliares, scripts y resultados de medición. La relevancia actual radica en que ataca un coste real y medible en despliegues de agentes locales sobre Apple Silicon, un nicho en crecimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo único: artefactos de compilación de contexto (cachés de prompt y deltas de pesos de bajo rango sobre FFN) para modelos base externos (Proto-Nemotron 30B, Occamy 35B MoE, Gemma 4 4B, ThinkLite 27B, Nemotron 3.5 Lightning 30B, Jimmy-4B, qwen2-0.5B) |
| Parametros totales | No disponible (el repo no publica un modelo base propio; los modelos evaluados van de 0.5B a 35B) |
| Parametros activos | No disponible (algunos modelos base evaluados son MoE, p. ej. Occamy 35B MoE y Proto-Nemotron 30B MoE, pero no se desglosan activos) |
| Longitud de contexto | No disponible como spec del repo; las mediciones cubren prefijos de 2k, 8k, 32k y hasta 65.536 tokens |
| Tipos de cuantizacion | Se reportan resultados con KV cache en 8 bits (qwen2-0.5B) y con cuantización afín de 8 bits (`group_size=64`) para ediciones de pesos; no se documenta un conjunto de cuantizaciones del repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safe-tensors` (según tags); artefactos MLX; no se especifica GGUF |

## Arquitectura y entrenamiento

El repositorio no describe un transformer entrenado, sino un conjunto de técnicas de compilación de contexto aplicadas sobre modelos base existentes. La primera técnica, la caché de prompt compilada, reutiliza el prefill del texto real del prompt: se compila el prompt hasta el límite de chunk de prefill del camino cold, se re-prefilla el resto junto con la pregunta y se sirve solo el sufijo. La segunda, el cartucho, elimina el texto del prompt y añade un delta de bajo rango en las capas FFN, lo que modifica la función del modelo de forma aproximada.

El punto técnico central es el "contrato alineado": la compilación debe respetar los límites de chunk del camino cold, y cualquier desajuste entre compilación y servicio se rechaza con un motivo explícito. Según las mediciones del autor, el servicio compilado sin alineación diverge en un 64–85 % de celdas de estilo SWE y en un 5 % de celdas de contexto largo, mientras que el control alineado diverge en 0 de 33. Para las ediciones de pesos canónicas en la capa 7 de qwen2-0.5B se reporta un procedimiento de blanqueado C0 y posicionamiento en el último token del sujeto (`DenseSkillCompiler`) que alcanza 15/24 (62,5 %) en bf16 y 14/24 (58,3 %) en 8 bits afín con transferencia a paráfrasis retenidas.

No se documentan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque no hay un modelo base entrenado en este repositorio. Las innovaciones destacables son la compilación de caché bit-idéntica, los cartuchos de bajo rango con restauración exacta y el enrutado por coseno de claves de activación en la capa 7 (23/24 rutas retenidas, 24/24 argmax, 72/72 pares vecinos sin interferencia).

## Capacidades

- Eliminación del coste de prefill en prompts largos y repetidos mediante cachés de prompt compiladas, con identidad bit a bit respecto a la ejecución cold bajo el contrato alineado.
- Sustitución de prompts de sistema por cartuchos (deltas de pesos de bajo rango) que eliminan el coste de prompt y de crecimiento de KV, manteniendo el throughput de decodificación (0,96–1,03×).
- Servicio multi-tenant con cachés compiladas: 100 % de identidad en 1000/1000 filas servidas y rechazo de bloques con desajuste de chunk forzado.
- Soporte de KV cache en 8 bits con identidad mantenida en las filas servidas (qwen2-0.5B, prefijos de 2k y 8k).
- Ediciones de pesos puntuales ("point edits") con transferencia a paráfrasis retenidas y especificidad medida (128/132 = 96,97 % en 8 bits, 0/132 fuera de diagonal).
- Enrutado por coseno de claves de activación para seleccionar la skill adecuada sin fugas de información.
- Orientado a agentes de ingeniería de software y a frameworks con preámbulos largos (personas, manuales de skills, SOPs).
- No se documentan capacidades de visión, audio, tool calling nativo ni modo thinking; el repo es un conjunto de artefactos, no un modelo conversacional.

## Casos de uso

- Agentes de ingeniería de software locales: compilar el manual de skills y el preámbulo del framework como caché de prompt para que cada turno de un agente SWE no repague el prefill de miles de tokens, con salida bit-idéntica a la ejecución cold.
- Servicio multi-tenant en Apple Silicon: alojar varias sesiones con prefijos de 2k–8k y chunks de 1024–2048, aprovechando la identidad del 100 % y el rechazo automático de desajustes de chunk para aislar tenants.
- Sustitución de personas y guías de estilo por cartuchos: cuando la aproximación es aceptable y el coste de prompt debe desaparecer, montar un cartucho de 1,16–2,83 ms con restauración exacta y sin penalización de decodificación.
- Evaluación de frameworks de agentes: medir el "impuesto de prefill" de un prompt de sistema de 4.000 tokens frente a un cartucho compilado (9,37× en Gemma 4 4B, 24,84× en ThinkLite 27B) para decidir la estrategia de despliegue.
- Investigación en edición de pesos: usar el `DenseSkillCompiler` y el enrutado por coseno de la capa 7 como banco de pruebas reproducible para estudiar transferencia a paráfrasis y especificidad de ediciones.
- Despliegue con KV cache cuantizada en 8 bits: servir prefijos largos con memoria reducida manteniendo identidad en las filas servidas, útil en equipos con VRAM/unified memory limitada.
- Prototipado de cachés de prompt en pipelines de CI: validar que la compilación respeta los límites de chunk antes de promover una caché a producción, con rechazo explícito ante desajustes.

## Benchmarks y rendimiento

| Configuracion (M4 Max 128 GB, MLX) | Tokens | Identidad vs cold | Max abs logit Δ | Aceleracion |
|---|---:|---|---:|---:|
| occamy 35B MoE / heretic 35B / nemotron 30B / proto 30B | 2k / 8k / 32k (20/20 celdas) | bit-identica por modelo | 0.0 | TTFT mediana 9,8–11,8× |
| occamy 35B MoE | 65.536 | bit-identica round-trip | 0.0 | 195,7× (0,356 s vs 69,76 s) |
| heretic 35B / occamy, benchmark de servicio 8k | 8.192 | 10/10 identidad | 0.0 | 45,4× / 35,2× |
| qwen2-0.5B, KV cache 8 bits | 2k / 8k | todas las filas servidas | 0.0 | 20,1× / 35,3× |
| bordes de chunk (n = kC ± 1) | 2.047–4.097 | 24/24 bit-identicas | 0.0 | — |

| Modelo (cartucho, prompt de sistema de 4.000 tokens) | Impuesto de prefill (B ÷ A) | Decode retenido | Montaje | Restauracion |
|---|---:|---:|---:|---:|
| Gemma 4 4B (dense) | 9,37× | 0,96× | 1,93 ms | exacta |
| ThinkLite 27B (dense) | 24,84× | 0,96× | 2,83 ms | exacta |
| Occamy 35B MoE | 6,13× | 0,98× | 2,23 ms | exacta |
| Proto-Nemotron 30B MoE | 16,09× | 1,00× | 1,29 ms | exacta |
| Nemotron 3.5 Lightning 30B | 14,26× | 1,03× | 1,16 ms | exacta |
| Jimmy-4B (derivado de Gemma 4 4B) | 8,27× | 0,96× | 1,69 ms | exacta |

En servicio multi-tenant (25 celdas ejecutables, 8/12/16/24/32 tenants × prefijos 2k/4k/8k × chunks 1024/2048) se reporta 100 % de identidad (1000/1000 filas, Δlogit 0,0) y aceleraciones en caliente de 1,59–5,94×; a 32 tenants bajan a 1,001–1,009× porque el primer servicio de cada caché paga un coste de materialización proporcional al prefijo. En ediciones de pesos de la capa 7 de qwen2-0.5B: 15/24 (62,5 %) en bf16 y 14/24 (58,3 %) en 8 bits afín (`group_size=64`) con 72/72 vecinos activos y 128/132 = 96,97 % de especificidad en 8 bits (0/132 fuera de diagonal).

## Requisitos de hardware

- Las mediciones se realizaron en un Apple Silicon M4 Max con 128 GB de memoria unificada y el framework MLX.
- No se publican requisitos de VRAM para un modelo base concreto, ya que el repo no incluye pesos de un modelo propio; los modelos evaluados van de 0,5B a 35B (MoE y dense).
- Para modelos dense de 4B en MLX cabe en equipos consumer Apple Silicon; los MoE de 30–35B requieren memoria unificada amplia (las pruebas usan 128 GB).
- Opciones de despliegue: MLX (framework principal de las mediciones). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT mediana 9,8–11,8× más rápida con caché compilada alineada; hasta 195,7× en prefijo de 65.536 tokens; decodificación sin cambios (0,96–1,03×) con cartuchos; montaje de cartucho de 1,16–2,83 ms.

## Comparativa con modelos similares

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Weight Skills (este repo) | No disponible (artefactos) | Prefijos hasta 65.536 tokens medidos | Identidad bit a bit y aceleraciones de prefill de 9,8–195,7× | Apache 2.0 | Hugging Face |
| Cachés de prompt estándar (p. ej. prompt caching de proveedores) | No aplica | Depende del proveedor | Reutilización de prefill sin garantía de identidad bit a bit documentada | Propietaria | Comercial |
| KV cache reutilization en vLLM / TGI | No aplica | Depende del motor | Reutilización de prefijo sin contrato de alineación de chunks documentado | Apache 2.0 / varias | Open source |

No se dispone de una comparativa numérica homogénea con otras implementaciones de compilación de contexto en la información proporcionada; los datos anteriores son cualitativos.

## Limitaciones y advertencias

- Proyecto de investigación independiente: el propio autor lo describe como "solo research project" y pide revisión crítica; no hay evidencia de uso en producción a gran escala.
- El repositorio no contiene un modelo base entrenado; cualquier uso requiere emparejarlo con un modelo base compatible (Proto-Nemotron, Occamy, Gemma 4, ThinkLite, Nemotron 3.5 Lightning, Jimmy-4B, qwen2-0.5B), lo que limita su aplicabilidad directa.
- La identidad bit a bit solo se garantiza bajo el contrato alineado; el servicio compilado sin alineación diverge en un 64–85 % de celdas de estilo SWE y en un 5 % de celdas de contexto largo.
- Los cartuchos son aproximaciones por construcción: cambian la función del modelo y no reproducen el comportamiento del prompt original.
- El beneficio multi-tenant depende de la reutilización de caché, no del número de tenants; a 32 tenants la aceleración cae a 1,001–1,009×.
- Las mediciones se limitan a Apple Silicon (M4 Max 128 GB) y MLX; no se documenta comportamiento en CUDA, ROCm ni otros backends.
- No hay datos publicados sobre sesgos, alucinación o cobertura idiomática, ya que no es un modelo de lenguaje entrenado.
- El tamaño del repo es de 0.0 GB, lo que sugiere que los pesos y artefactos pueden no estar incluidos o residir fuera del repositorio principal; conviene verificar antes de depender de él.
- Licencia Apache 2.0 permite uso comercial del código y artefactos, pero los modelos base emparejados tienen sus propias licencias que deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/luisbrel/weight-skills
- Paper (DOI): https://doi.org/10.5281/zenodo.24122803
- PDF del paper: https://huggingface.co/luisbrel/weight-skills/blob/main/weight_space_skill_compilation_paper.pdf
- Addendum de medición: https://huggingface.co/luisbrel/weight-skills/blob/main/MEASUREMENT_ADDENDUM.md
- Modelo base Proto-Nemotron: https://huggingface.co/luisbrel/proto-nemotron
