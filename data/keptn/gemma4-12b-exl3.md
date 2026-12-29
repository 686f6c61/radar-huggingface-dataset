# keptn/gemma4-12b-exl3

## Resumen

`keptn/gemma4-12b-exl3` es una redistribucion cuantizada de `google/gemma-4-12B-it` realizada por KTQuant (`@keptn42` y `@Hero422`) mediante su formato propietario KTQ-v1 (Knapsack Trellis Quant) con contenedores hibridos `cub` + `mad`, disenado especificamente para el runtime Radiance 2.13.0+ sobre GPUs RDNA4 (AMD Radeon AI PRO R9700, `gfx1201`). No es un fine-tune ni una variante de entrenamiento: es una adaptacion de pesos del modelo multimodal original de Google con el objetivo de reducir el espacio en disco y la VRAM necesarios sin degradar de forma apreciable la distribucion de salida.

El modelo conserva la arquitectura multimodal completa de Gemma 4 12B-it en BF16 (torres de Vision, Video y Audio, embeddings de tokens sin perdida, cabecera LM de orden natural con `softcap=30.0` y el drafter MTP de 4 capas de Google para decodificacion especulativa con `num-speculative-tokens: 6`), mientras que las 48 capas del transformer se cuantizan con una asignacion Knapsack DP de 0,125 bits por parametro y activaciones puras en FP16. Se publican cuatro variantes con tamanos que van de 8,23 GiB a 12,05 GiB, frente a los 22,19 GiB de la referencia BF16.

Su relevancia practica es doble: por un lado demuestra una via de compresion agresiva (casi 2,7x respecto a BF16 en la variante `m412`) con verificacion de KLD exhaustiva sobre el vocabulario completo de 262.144 tokens; por otro, esta atado a un runtime concreto (Radiance con el plugin `radiance-ktq`), lo que condiciona fuertemente su portabilidad fuera del entorno previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Gemma 4 (vision + video + audio) con drafter MTP de 4 capas; cuantizacion híbrida KTQ-v1 `cub` + `mad` con asignacion Knapsack DP en 48 capas |
| Parametros totales | 12B (modelo base `google/gemma-4-12B-it`); parametros activos no aplica (no es MoE) |
| Parametros activos | no aplica |
| Longitud de contexto | 131.072 tokens en la configuracion recomendada (`max-model-len: 131072`); validado con prueba needle de 17,1K tokens |
| Tipos de cuantizacion | KTQ-v1 en cuatro niveles (`m687`, `m575`, `m487`, `m412`), asignacion de 0,125 bits por parametro, activaciones FP16, KV cache `i8` o `bf16`, embeddings en BF16 sin perdida |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | `.rad` (contenedor propietario de Radiance/KTQ), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado de cero: parte de `google/gemma-4-12B-it` y solo modifica la representacion numerica de los pesos lineales. Las torres multimodales (Vision, Video y Audio) se mantienen integras en BF16, al igual que el modulo `token_embd` y la cabecera LM en orden natural con `softcap=30.0`. Las 48 capas del LM se comprimen con KTQ-v1, que combina contenedores `cub` (proyecciones densas) y `mad` (otras matrices) y emplea programacion dinamica tipo Knapsack para repartir el presupuesto de bits (resolucion de 0,125 bits/parametro) de forma no uniforme entre capas y matrices segun su sensibilidad. Las activaciones se ejecutan en FP16 puro (`0` pesos `a8g128`), y el prefill puede forzarse tambien a FP16 con `RADIANCE_KTQ_PREFILL=f16`.

La innovacion destacable no es de entrenamiento sino de inferencia: el drafter MTP (Multi-Token Prediction) de 4 capas de Google se conserva en BF16 y se invoca con `num-speculative-tokens: 6`, acelerando la generacion con decodificacion especulativa. La verificacion publicada en la model card reporta paridad exacta de tokens entre `spec=6` y `spec=0` sobre la variante `m487` en TP1 con KV `i8` y 32K de contexto. La cuantizacion se evaluo contra el contenedor BF16 de referencia sin tocar (22,19 GiB, PPL 5,958) sobre el benchmark nativo de chat de Gemma 4 (plantilla `<|turn>`, 35.602 posiciones puntuadas, sin solapamiento con el conjunto de calibracion) y sobre el vocabulario completo de 262.144 tokens.

## Capacidades

- Generacion de texto con modo de razonamiento activable ("thinking ON y OFF"), validado en la variante `m487`.
- Entrada multimodal de imagen y video (`pipeline_tag: image-text-to-text`, torres de Vision y Video en BF16), incluida verificacion de OCR con la torre de vision en BF16.
- Entrada y procesamiento de audio (torre de Audio en BF16, verificada en inferencia real).
- Llamadas a herramientas estructuradas (structured tool calls), verificadas en ejecucion.
- Contexto largo: ventana configurable hasta 131.072 tokens; prueba needle-in-a-haystack superada con 17,1K tokens.
- Decodificacion especulativa nativa con drafter MTP de 4 capas y `num-speculative-tokens: 6`.
- Capacidad multilingue: no declarada en la informacion disponible; hereda lo que soporte `google/gemma-4-12B-it`, pero la ficha no aporta la lista de idiomas.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y audio ademas de texto, con una ventana de hasta 131.072 tokens, lo que permite mantener historicos largos de conversacion y adjuntar capturas o grabaciones del cliente en el mismo hilo.
- OCR y extraccion de documentos en produccion: la torre de vision en BF16 permite procesar facturas, formularios o capturas de pantalla y devolver salida estructurada mediante tool calling, integrándolo en un pipeline de ingestion de documentos.
- Transcripcion y resumen de reuniones: la torre de audio en BF16 permite pasar directamente el audio de una reunion y obtener actas o acciones, combinando audio y texto en un mismo prompt.
- Agentes con acceso a herramientas: el modelo emite llamadas a funciones estructuradas verificadas, asi que puede encadenarse a APIs internas (bases de datos, calendarios, ticketing) en flujos multi-paso con el modo de razonamiento activado.
- Asistente de codigo con contexto de repositorio: con 131.072 tokens de ventana se pueden incluir ficheros completos y trazas de error; la decodificacion especulativa con `spec=6` reduce el coste de generar respuestas largas.
- Analisis de video para supervision industrial o monitorizacion: la torre de Video en BF16 permite describir o etiquetar clips cortos y emitir alertas estructuradas.
- Despliegue en estacion de trabajo con GPU de 12-16 GB: la variante `m412` (8,23 GiB, KLD medio 0,0559, Top-1 95,49%) permite servir el modelo completo, incluidas las torres multimodales, en hardware AMD RDNA4 de gama profesional o entusiasta.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Evaluacion con KLD exacto sobre vocabulario completo (262.144 tokens), benchmark de chat nativo de Gemma 4 con 35.602 posiciones puntuadas, equipo 1x AMD Radeon AI PRO R9700 (`gfx1201`), TP1, KV `bf16`, `spec=0`, `RADIANCE_KTQ_PREFILL=f16`. La referencia BF16 tiene PPL 5,958.

| Modelo / tier | Tamano | KLD medio | Mediana | p99 | p99.9 | Max | Top-1 | PPL | Razonamiento KLD / Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 de referencia | 22,19 GiB | 0,000000 | 0,000000 | 0,0000 | 0,0000 | 0,000 | 100,00% | 5,958 | 0,000000 / 100,00% |
| `gemma4-12b-ktq-v1-m687.rad` | 12,05 GiB | 0,013342 | 0,000115 | 0,1490 | 2,7149 | 14,057 | 98,28% | 5,949 | 0,001738 / 99,16% |
| `gemma4-12b-ktq-v1-m575.rad` | 10,46 GiB | 0,019961 | 0,000210 | 0,2629 | 4,2036 | 21,018 | 97,62% | 5,967 | 0,002342 / 98,76% |
| `gemma4-12b-ktq-v1-m487.rad` | 9,26 GiB | 0,032037 | 0,000498 | 0,5241 | 5,4860 | 16,439 | 96,88% | 5,980 | 0,003713 / 98,32% |
| `gemma4-12b-ktq-v1-m412.rad` | 8,23 GiB | 0,055924 | 0,001098 | 1,0365 | 8,1179 | 20,567 | 95,49% | 5,989 | 0,007152 / 97,40% |

Verificaciones cualitativas declaradas para `m487` (r0.7.14, KV `i8`, 32K de contexto, 0 errores en runtime): razonamiento activado y desactivado, tool calls estructurados, needle de 17,1K tokens, OCR con vision en BF16, audio en BF16 y paridad exacta de tokens entre MTP `spec=6` y `spec=0`. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad; solo metricas de fidelidad respecto al modelo BF16.

## Requisitos de hardware

- VRAM estimada: entre 8,23 GiB (`m412`) y 12,05 GiB (`m687`) de pesos, mas KV cache (`i8` o `bf16`) y activaciones FP16.
- Configuracion recomendada por el autor: 1x GPU de 16-32 GB para los tiers `m687`, `m575` y `m487`; 1x GPU de 12-16 GB para `m412`. Todos con KV cache `i8` y MTP `spec=6`.
- GPU objetivo y validada: AMD Radeon AI PRO R9700 (`gfx1201`, RDNA4), TP1. El modelo esta etiquetado `rdna4`, por lo que el soporte en otras arquitecturas no esta declarado.
- Cabe en GPU de consumo: la ficha no confirma compatibilidad con GPU consumer; `m412` (8,23 GiB) queda dentro del rango de 12-16 GB indicado por el autor, pero sin lista explicita de tarjetas domesticas verificadas.
- Opciones de despliegue: Radiance 2.13.0+ (imagen `stilldeadcode/radiance:2.13.0`) con el plugin `radiance-ktq` r0.7.14+. El formato `.rad` es propietario de KTQ y no se publican conversiones a GGUF ni safetensors, por lo que vLLM, llama.cpp, Ollama o TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: no se publican cifras de tokens por segundo; solo la mejora cualitativa de la decodificacion especulativa (`num-speculative-tokens: 6`) y la paridad de salida respecto a `spec=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| `keptn/gemma4-12b-exl3` | 12B | 131.072 | Cuantizado KTQ-v1 (`.rad`), KLD medio 0,0133-0,0559 segun tier | Gemma | Solo `.rad`, requiere Radiance + `radiance-ktq` |
| `google/gemma-4-12B-it` (referencia BF16) | 12B | no disponible en la informacion | BF16 completo, 22,19 GiB medidos | Gemma | Formato estandar de Google |
| Otras cuantizaciones de Gemma 4 12B-it (GGUF, safetensors) | 12B | no disponible | No evaluado en esta ficha | Gemma | Compatible con llama.cpp/Ollama/vLLM |

La comparativa con `google/gemma-4-12B-it` muestra una reduccion de tamano de 22,19 GiB a 8,23-12,05 GiB (factor 1,8x a 2,7x) con un KLD medio inferior a 0,056 y una perdida de Top-1 de entre 0,84 y 4,51 puntos porcentuales en la metrica publicada. El autor no aporta comparativas frente a otras familias de modelos ni frente a otros formatos de cuantizacion.

## Limitaciones y advertencias

- Bloqueo de ecosistema: los pesos son contenedores `.rad` con KTQ-v1, y solo el runtime Radiance 2.13.0+ con `radiance-ktq` r0.7.14+ los carga. No hay exportacion documentada a GGUF ni a safetensors, por lo que no es portable a llama.cpp, Ollama, vLLM ni TGI.
- Hardware acotado: todo el trabajo de verificacion publicado se hizo en una AMD Radeon AI PRO R9700 (`gfx1201`); la ficha no declara compatibilidad verificada con CUDA ni con otras generaciones RDNA.
- Licencia Gemma: las condiciones de uso, los requisitos de redistribucion y las restricciones de uso comercial de Google Gemma aplican al modelo derivado; hay que revisarlas antes de desplegar en produccion.
- Degradacion creciente en tiers bajos: el tier `m412` pierde un 4,51% de Top-1 y su KLD en el conjunto de razonamiento sube a 0,007152 (frente a 0,001738 en `m687`). En tareas sensibles conviene usar `m687` o `m575`.
- Evaluacion limitada: las metricas publicadas son de fidelidad al BF16 (KLD, Top-1, PPL) sobre un unico benchmark de chat; no hay MMLU, HumanEval, GSM8K ni evaluaciones por escala de contexto, por lo que el degradado mas alla de 32K no esta medido con el KV `i8`.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica mas alla de las del modelo base; como derivado de Gemma 4 IT, hereda su tendencia a generar contenido plausible pero incorrecto, y el modo de razonamiento no elimina ese riesgo.
- Sesgos: la model card no publica analisis de sesgos; los sesgos del modelo base de Google deben considerarse presentes.
- Idiomas: la lista de idiomas soportados no esta disponible en esta ficha, asi que no se puede asumir cobertura multilingue sin verificar contra la model card de `google/gemma-4-12B-it`.
- Dependencia de configuracion: la model card exige variables de entorno y parametros concretos (`RADIANCE_KTQ_PREFILL=f16`, `kv-cache-dtype: i8`, `num-speculative-tokens: 6`); omitirlos cambia el comportamiento de precision y velocidad reportado.
- Adopcion muy baja: 451 descargas y 1 like en el momento de la consulta; el proyecto lo mantiene un grupo pequeno (`@keptn42`, `@Hero422`), con riesgo de soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/gemma4-12b-exl3
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Plugin `radiance-ktq`: https://git.stilldeadco.de/ktquant/radiance-ktq
- Checksums de los ficheros `.rad`: https://huggingface.co/keptn/gemma4-12b-exl3/blob/main/SHA256SUMS
- Contacto del autor: mail@ktquant.org
