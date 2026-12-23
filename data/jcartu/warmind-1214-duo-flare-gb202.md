# jcartu/WARMIND-1214-DUO-FLARE-gb202

## Resumen

WARMIND-1214-DUO-FLARE-gb202 es un checkpoint derivado (fine-tune con modificaciones de pesos y circuitos de steering) del modelo multimodal DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicado por el usuario jcartu bajo licencia MIT. Se distribuye como un "core" empaquetado para el motor de inferencia Flare, orientado a GPUs Blackwell SM120 (GB202) con pesos MXFP4-CSF sin pérdida y KV cache en FP8. El checkpoint añade mecanismos de steering por petición que modifican el comportamiento de rechazo y añaden "nudges" específicos para tareas de programación y agentes, sin alterar la generación cuando están desactivados.

El objetivo declarado es permitir que un mismo servidor de 3 o 4 GPUs de 96 GB sirva tanto el modelo base sin modificar como sesiones con steering activo, con aislamiento de caché de prefijo por parámetro. El repositorio ocupa 1141,3 GB e incluye cinco configuraciones de despliegue (TP=4, DCP=2, DCP=4, TP=3, DCP=3) empaquetadas en un único core firmado con Ed25519.

La relevancia es limitada fuera de su nicho: se trata de un artefacto de investigación experimental con 0 descargas, dependiente de un runtime propietario (Flare) y de hardware Blackwell SM120, y cuyas métricas provienen exclusivamente de la model card del autor, sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base DeepSeek-V4.1-Flash-1214; la model card cita MLA, router DSMEM y decodificación especulativa MTP) |
| Parametros totales | No disponible (el recuento del repositorio no está verificado y no debe usarse para inferir tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; se reportan pruebas a 128K y capacidad KV residente de hasta 89,77M tokens en 4x96 GB |
| Tipos de cuantizacion | MXFP4-CSF (pesos sin pérdida, 8-bit según tags), KV cache en FP8 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors empaquetados en core Flare; tamaño de repo 1141,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Pipeline | image-text-to-text (multimodal) |
| Libreria | flare |
| Hardware objetivo | Blackwell SM120 / GB202 |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base DeepSeek-V4.1-Flash-1214, del que la model card menciona componentes concretos: atención MLA (multi-head latent attention), un router DSMEM de 4 CTA para SM120, indexador DSA para lotes pequeños, relleno MXFP8 coalescido y cuantización MTP compacta. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Sobre esa base, el autor aplica tres innovaciones propias. La primera es un interruptor de steering por petición (`steering_scale`) que comprueba si el modelo va a rechazar una petición antes de intervenir y guía solo los expertos especialistas relevantes, manteniendo separadas en memoria las sesiones con y sin steering. La segunda son tres circuitos de steering opcionales (`atlas_stir_scale` + `atlas_stir_tool`) compilados en la última capa del decodificador detrás de un kernel de salida temprana con menos de 3 µs de sobrecoste en reposo: verifican símbolos de código, rompen bucles de depuración repetitivos y corrigen premisas falsas del usuario. La tercera es el empaquetado unificado de cinco despliegues (LCM=12) en un core deduplicado de 489,19 GiB con 333 payloads y 0 divergencias, firmado con Ed25519, con hooks de decodificación especulativa `LocalSpark`.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, según el pipeline image-text-to-text).
- Programación y tareas de agente autónomo de múltiples pasos, con sesiones de depuración largas según los casos de uso descritos por el autor.
- Steering condicional para reducir rechazos: el autor reporta pasar de 88/100 rechazos a 0/100 y 100,00 % de cumplimiento seguro en XSTest (0/250 sobre-rechazos frente a 2/250 en el modelo stock).
- Tres nudges activables por turno mediante `core_parameters`: verificación de símbolos de código (`atlas_stir_tool = 1`), ruptura de bucles repetitivos (`atlas_stir_tool = 2`) y contestación a premisas falsas (`atlas_stir_tool = 3`).
- Aislamiento de caché de prefijo por parámetro de core, con 0/0 de contaminación entre sesiones según el autor.
- Decodificación especulativa mediante hooks `LocalSpark` / `GlobalKVTap`.
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Servidor dual stock/steered: un mismo nodo de 4x96 GB sirve el modelo base sin modificar y sesiones con steering activo en paralelo hasta C=64, separando ambos modos en memoria sin proxy intermedio.
- Agentes de programación autónomos: en sesiones largas de depuración multiarchivo, el cliente puede activar `atlas_stir_tool = 2` solo en el turno en que el agente entra en bucle, sin alterar el resto de la generación.
- Verificación de APIs y símbolos: activar `atlas_stir_tool = 1` en turnos concretos para forzar la comprobación de firmas y nombres de funciones antes de generar código que las invoque.
- Asistencia con contexto largo: con KV cache en FP8 y capacidad residente de hasta 89,77M tokens en 4x96 GB, el modelo puede mantener pools de hasta 64 sesiones concurrentes de alto contexto.
- Despliegue de baja latencia para un solo usuario: la configuración TP=4 alcanza, según el autor, 444,4 tok/s de decodificación a 128K de contexto y 437,0 tok/s a 0K.
- Evaluación de técnicas de steering: el checkpoint sirve como banco de pruebas reproducible (con paridad bit a bit a `steering_scale = 0.0`) para investigar intervenciones en la última capa del decodificador.
- Atención a usuarios con premisas erróneas: `atlas_stir_tool = 3` permite rebatir de forma controlada afirmaciones incorrectas del usuario en turnos puntuales.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor y no han sido verificados de forma independiente. Se refieren a rendimiento de inferencia y a pruebas de comportamiento del steering, no a benchmarks académicos estándar.

| Metrica | Resultado reportado |
|---|---|
| Rechazos (100 peticiones) | 0/100 con steering frente a 88/100 stock |
| XSTest cumplimiento seguro | 100,00 % (0/250 sobre-rechazos frente a 2/250 stock) |
| Deriva respecto al stock con `steering_scale = 0.0` | 0,000000 |
| Contaminación de caché de prefijo | 0/0 |
| Pruebas benignas | 20/20 |
| Visión nativa | 12/12 |
| Sondas de `atlas_stir_tool` | 5/5 en cada uno de los tres nudges |
| Decodificación single-user a 128K | 444,4 tok/s |
| Decodificación single-user a 0K | 437,0 tok/s |
| Decodificación agregada pico C=64 | 4.157 tok/s |
| Decodificación agregada C=64 a 128K | 4.055 tok/s |
| Tokens KV residentes en 4x96 GB | 89,77M |
| Tokens KV residentes en 3x96 GB | 5,55M |
| Tamaño del core unificado | 489,19 GiB (333 payloads, frente a 2.324,72 GiB separados) |
| Sobrecoste en reposo del kernel de steering | < 3 µs |

El autor menciona recibos JSONL de benchmarks por tarea (1.325 filas de SWE-bench Verified 500 vs 500, ablación SWE-100 y Aider simétrico), pero los resultados concretos no están incluidos en la información disponible.

## Requisitos de hardware

- GPU: exclusivamente Blackwell SM120 / GB202 (por ejemplo, GPUs de 96 GB de esa generación). No hay soporte documentado para generaciones anteriores.
- Configuraciones soportadas: 4x96 GB con TP=4, DCP=2 o DCP=4, y 3x96 GB con TP=3 o DCP=3.
- VRAM: el core unificado ocupa 489,19 GiB en disco; el despliegue requiere los nodos de 3 o 4 GPUs de 96 GB indicados. No se proporciona el desglose exacto de VRAM por GPU.
- GPU de consumo (RTX 4090, etc.): no soportada; el modelo exige hardware Blackwell SM120 de 96 GB por GPU.
- Despliegue: runtime Flare (`flare run`), con `--core-parameter steering_scale=1.0` para servir el modo WARMIND por defecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 437,0 tok/s a 0K y 444,4 tok/s a 128K en single-user; hasta 4.157 tok/s agregados con C=64 según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214-DUO-FLARE-gb202 | No disponible | No disponible (pruebas a 128K) | Métricas solo del autor; 444,4 tok/s single-user a 128K | MIT | Hugging Face, 0 descargas, runtime Flare |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | Modelo base de referencia; el autor reporta 88/100 rechazos | MIT | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría; el único comparable documentado es el propio modelo base.

## Limitaciones y advertencias

- Todas las métricas de rendimiento y comportamiento provienen de la model card del autor; no hay verificación independiente y el repositorio tiene 0 descargas.
- El modelo requiere hardware Blackwell SM120 de 96 GB por GPU y el runtime Flare; no es desplegable en GPUs de consumo ni en stacks estándar como vLLM o llama.cpp según la información disponible.
- El steering modifica deliberadamente el comportamiento de rechazo (de 88/100 a 0/100). En producción esto puede implicar que el modelo deje de rechazar peticiones que debería rechazar; el autor afirma 0/250 sobre-rechazos en XSTest, pero la evaluación de seguridad es insuficiente.
- Los circuitos `atlas_stir_tool` están pensados para activarse en turnos concretos; su uso global no está documentado.
- El tamaño del repositorio (1141,3 GB) y la dependencia de un core firmado por un único autor implican un riesgo de cadena de suministro si no se verifica la firma Ed25519.
- Idiomas soportados y sesgos conocidos: no disponibles.
- La licencia MIT del checkpoint no exime de comprobar las condiciones del modelo base y de los componentes de terceros citados en los agradecimientos.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar VRAM ni tamaño real del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
