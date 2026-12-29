# ktquant/nemochonk-nano-95B-a7b-uncensored-ktq

## Resumen
NemoChonk-Nano-95B-A7B-Uncensored KTQ es una cuantización de cuatro variantes de pesos MXFP4 con trellis coding (HEPH) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un modelo MoE multimodal con torre de visión Pixtral. Lo publica el usuario ktquant (repo ktquant/nemochonk-nano-95B-a7b-uncensored-ktq, 367,1 GB, 1434 descargas al cierre del 29 de diciembre de 2026) y está pensado para su uso con el runtime Radiance (plugin radiance-ktq) en GPUs AMD RDNA 4 (gfx1201).

El valor del paquete no reside en el modelo base, sino en el método de cuantización: cuatro builds (m382, m357, m332 y m313) que miden los bits reales por peso de los expertos enrutados y que, a igual tamaño, se mantienen más cerca del checkpoint nativo y decodifican más rápido que los builds anteriores (h382 y h406). Todas las variantes caben al 100 % en VRAM en dos tarjetas de 32 GiB con tensor parallelism 2.

La relevancia inmediata es de nicho pero muy específica: permite ejecutar un MoE de 95B nominales con 7B activos y visión en GPUs de consumo AMD (por ejemplo, Radeon RX 9070 XT), un escenario hasta ahora mal cubierto por el ecosistema. La licencia es mistral-5-ecosystem-open-weight-license ("other" en los metadatos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer MoE multimodal (texto + vision, torre Pixtral BF16), con cabeza especulativa MTP; cuantizacion trellis-coded MXFP4 (HEPH, KTQ-v1) |
| Parametros totales | 95B (denominacion del modelo); no disponible el desglose exacto |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | no disponible explicitamente; el autor indica capacidad de cache KV FP8 de 1,10M a 1,70M tokens en TP2, lo que sugiere ventanas muy largas con memoria suficiente |
| Tipos de cuantizacion | MXFP4 con trellis coding (HEPH): cuatro variantes m382, m357, m332 y m313 (bits reales por peso de expertos enrutados incluidos escalados); cache KV en FP8 o BF16; variante de referencia iq8r-rtn en 8 bits de tronco |
| Idiomas soportados | no disponibles en la informacion proporcionada (el benchmark incluye slices multilingues, sin listado de idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (campo license: other) |
| Formato de pesos | formato propietario KTQ para Radiance (no safetensors ni GGUF; 367,1 GB totales de repo con 4 builds, cada build entre 43,34 y 50,56 GiB) |

Tamaños exactos por variante:

| Variante | Tamano | Peso por tarjeta (TP2) | Cache KV FP8 (TP2) |
|---|---:|---:|---:|
| m382 | 50,56 GiB (54,29 GB) | 23,1 GiB | 1,10M tokens |
| m357 | 47,93 GiB (51,47 GB) | 21,8 GiB | 1,32M tokens |
| m332 | 45,31 GiB (48,65 GB) | 20,5 GiB | 1,54M tokens |
| m313 | 43,34 GiB (46,54 GB) | 19,5 GiB | 1,70M tokens |

## Arquitectura y entrenamiento
El modelo base es un Mixture-of-Experts multimodal con 95B parametros totales y 7B activos por token, complementado con una torre de vision Pixtral en BF16 (cargada en RAM de host fijada, segun la model card) y una cabeza de draft MTP de 98.304 filas cuantizada a 2 bits, que permite decodificacion especulativa con un vocabulario de 262.144 tokens. Los metadatos del repositorio indican que el base es una variante "uncensored" y "abliterated", es decir, con las direcciones de rechazo eliminadas mediante abliteration, pero no se documenta en la informacion disponible el proceso de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO para el checkpoint base. Tampoco hay detalle sobre innovaciones como atencion lineal o hibridos SSM: el nombre sugiere una arquitectura transformer estandar con MoE.

La contribucion tecnica de este repositorio es exclusivamente la cuantizacion KTQ-v1 de ktquant: un esquema MXFP4 con trellis coding (etiquetado HEPH) aplicado a los expertos enrutados, con un parametro de velocidad de transferencia entre tensor-parallel (`tp-wire: exact` por defecto, `wht6` como opcion un 5-8 % mas rapida en prompts sobre PCIe 4.0 x16 a cambio de un +26 % de KL en textos largos, equivalente a bajar un tier de tamano). La cuantizacion de referencia usada para medir divergencia es un MXFP4 nativo de 58,80 GiB construido a partir del mismo checkpoint base. No hay informacion sobre el entrenamiento del modelo original mas alla de su procedencia de OpenUncensored.

## Capacidades
- Generacion de texto y razonamiento en el rol de modelo MoE 95B/7B activos, con calidad medida numericamente frente al checkpoint nativo (ver benchmarks).
- Comprension de imagen a texto (pipeline image-text-to-text) mediante la torre Pixtral en BF16, usada para tareas de vision.
- Codigo, matematicas y ciencia: el banco eval160_v2_4k incluye explicitamente slices de prosa, codigo, matematica, ciencia, razonamiento y multilingue.
- Razonamiento multilenguaje: el autor reporta un slice multilingue en la evaluacion, aunque no lista los idiomas.
- Comportamiento sin filtros de seguridad convencionales: el base esta abliterated y "uncensored", por lo que no aplica rechazo estandar a peticiones, lo que tambien es una advertencia.
- Decodificacion especulativa via MTP draft head empaquetada (98.304 filas en 2 bits).
- Capacidades de agente / tool calling: el banco eval160_v2_4k incluye 5 fuentes de trazas de agente y herramientas (19.129 posiciones), lo que indica soporte del runtime para trazas de tool calling.
- No se documentan capacidades de audio, thinking mode ni otras modalidades fuera de texto e imagen.
- Ejecucion en GPUs AMD RDNA 4 via Radiance 2.13.0 y plugin radiance-ktq (ktq-2.13.0-r0.7.10 o superior; recomendado r0.7.13).

## Casos de uso
- Asistente multimodal en local con GPU AMD de consumo: m313 (43,34 GiB) o m332 (45,31 GiB) sobre dos RX 9070 XT (2 x 32 GiB, gfx1201) permiten ejecutar el modelo completo al 100 % en VRAM sin offload, con vision y un contexto efectivo grande, algo que hasta ahora exigia hardware profesional.
- Atencion al cliente automatizada en varios turnos: la capacidad de cache KV FP8 (entre 1,10M y 1,70M tokens en TP2) permite sostener sesiones concurrentes largas con historial completo sin recompresion; es especialmente util en despliegues con dos tarjetas de 32 GiB.
- Analisis de documentos con imagenes (IDP): la torre Pixtral permite procesar documentos escaneados, facturas y formularios en el mismo flujo de texto que las consultas, sin un pipeline OCR separado.
- Investigacion de seguridad en IA y red-teaming: el base abliterated es adecuado para probar ataques, medir tasas de rechazo y estudiar sesgos en contenido sensible, con la cautela de que el uso comercial queda sujeto a licencia.
- Investigacion sobre cuantizacion: las cuatro variantes con curvas de KL completas (wikitext-2 y eval160_v2_4k) permiten estudiar el sesgo de cuantizacion de un MoE 95B/7B y la relacion entre bits por peso y fidelidad top-1, con datos ya publicados y reproducibles.
- Evaluacion de rendimiento de hardware AMD/ROCm: el build es una referencia para comparar throughput de decodificacion especulativa (MTP) y de `tp-wire` exact vs wht6 en PCIe 4.0 x16.
- Generacion de codigo asistida por especificacion en un IDE local: con un contexto efectivo de millones de tokens en KV y el tier de mayor calidad (m382), se puede alimentar un repositorio entero como contexto, siempre que exista un harness de agente en Radiance (el modelo no es GGUF y no funciona en llama.cpp ni Ollama).

## Benchmarks y rendimiento
El autor publica unicamente evaluaciones de divergencia KL (fidelidad de cuantizacion) y perplejidad frente al checkpoint nativo MXFP4 de 58,80 GiB. No hay MMLU, HumanEval, GSM8K ni otros benchmarks de tarea.

Fidelidad en wikitext-2-raw-v1 (292.285 posiciones, 488 documentos, KV bf16, tp-wire exact):

| Modelo | Tamano | KLD medio | Top-1 | PPL (ratio) |
|---|---:|---:|---:|---:|
| Ref MXFP4 nativo | 58,80 GiB | 0,000000 | 100,00 % | 7,8144 (1,0000x) |
| uncensored-iq8r-rtn | 55,02 GiB | 0,005128 | 96,75 % | 7,8159 (1,0001x) |
| ktq-v1-m382 | 50,56 GiB | 0,005943 | 96,64 % | 7,8242 (1,0013x) |
| ktq-v1-h406 (legado) | 53,07 GiB | 0,007219 | 96,16 % | 7,8300 (1,0019x) |
| ktq-v1-m357 | 47,93 GiB | 0,008212 | 96,10 % | 7,8384 (1,0031x) |
| ktq-v1-h382 (legado) | 50,70 GiB | 0,010238 | 95,56 % | 7,8540 (1,0049x) |
| ktq-v1-m332 | 45,31 GiB | 0,011633 | 95,34 % | 7,8673 (1,0068x) |
| ktq-v1-m313 | 43,34 GiB | 0,014949 | 94,75 % | 7,8890 (1,0095x) |

Fidelidad en eval160_v2_4k (250.364 posiciones, 160 documentos, 39 fuentes, KV bf16; columna Clean 34 fuentes con 231.235 posiciones):

| Modelo | Tamano | KLD medio (39 fuentes) | Top-1 | Clean 34 KLD (Top-1) |
|---|---:|---:|---:|---:|
| Ref MXFP4 nativo | 58,80 GiB | 0,000000 | 100,00 % | 0,000000 (100,00 %) |
| ktq-v1-m382 | 50,56 GiB | 0,020565 | 96,80 % | 0,006785 (97,39 %) |
| ktq-v1-m357 | 47,93 GiB | 0,025147 | 96,35 % | 0,008989 (96,97 %) |
| ktq-v1-m332 | 45,31 GiB | 0,029686 | 95,82 % | 0,012473 (96,47 %) |
| ktq-v1-m313 | 43,34 GiB | 0,035222 | 95,29 % | 0,016008 (95,95 %) |

Notas del autor: m382 tiene un 17,7 % menos de KL que h406 con 2,51 GiB menos de VRAM; m357 tiene un 19,8 % menos de KL que h382 con 2,77 GiB menos. Para `tp-wire: wht6` en PCIe 4.0 x16 la ganancia es de un 5-8 % en prompts a cambio de un +26 % de KL en texto largo en m332 (de 0,0043 a 0,0055, comparable a bajar un tier). El efecto de la cache KV FP8 no se ha medido entorno al cierre de la ficha.

## Requisitos de hardware
- VRAM: cada build cabe completo en 2 x 32 GiB con TP2; pesos por tarjeta de 19,5 GiB (m313) a 23,1 GiB (m382). La variante integra se trata como un solo archivo de 43,34 a 50,56 GiB, por lo que en una sola GPU de 48 GiB solo caben m313 y m332 con poco margen para cache.
- GPUs: AMD RDNA 4 gfx1201 (por ejemplo, Radeon RX 9070 XT de 16 GiB no basta en una unidad; se necesitan dos de 32 GiB). No hay soporte documentado para NVIDIA, Apple ni otras arquitecturas: el formato KTQ y el runtime Radiance son especificos de ROCm en RDNA 4.
- Consumo: no cabe en ninguna GPU de consumo individual de 16-24 GiB; si en dos tarjetas de 32 GiB enlazadas por PCIe 4.0 x16 con TP2.
- CPU/RAM: la torre de vision Pixtral en BF16 se carga en RAM de host fijada (segun la model card), por lo que hace falta un sistema con al menos varios GB de RAM libres y soporte de pinned memory, ademas de dos ranuras PCIe x16.
- Despliegue: exclusivamente el runtime Radiance `stilldeadcode/radiance:2.13.0` con el plugin `radiance-ktq` `ktq-2.13.0-r0.7.10` o superior (recomendado `r0.7.13`). No hay soporte documentado en vLLM, llama.cpp, Ollama, TGI ni LM Studio.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo. La unica referencia es relativa: `tp-wire: wht6` mejora un 5-8 % la velocidad de procesamiento de prompts sobre PCIe 4.0 x16, y el autor indica que los builds m* decodifican mas rapido que los legados h*.
- Cabeza de draft MTP de 98.304 filas en 2 bits incluida en el bundle para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ktq-v1-m382 (este) | 95B totales, 7B activos | no disponible (KV FP8 1,10M en TP2) | KLD 0,005943 en wikitext-2 | mistral-5-ecosystem-open-weight-license | solo AMD RDNA 4, Radiance |
| ktq-v1-h406 (legado, mismo repo) | 95B / 7B activos | no disponible | KLD 0,007219 (17,7 % peor que m382) | misma licencia | solo AMD RDNA 4, Radiance |
| uncensored-iq8r-rtn (mismo repo) | 95B / 7B activos | no disponible | KLD 0,005128 (mejor que m382, pero 4,46 GiB mas grande) | misma licencia | solo AMD RDNA 4, Radiance |
| OpenUncensored Native MXFP4 Ref | 95B / 7B activos | no disponible | Referencia (KLD 0) | mistral-5-ecosystem-open-weight-license | checkpoint base, 58,80 GiB |

No se dispone de datos en la informacion proporcionada para comparar con alternativas de otros fabricantes (por ejemplo, familias Qwen MoE, Llama o DeepSeek) en tamano equivalente; cualquier comparacion de rendimiento de tarea con ellas quedaria fuera de lo publicado.

## Limitaciones y advertencias
- Filtros de seguridad eliminados: el modelo base es "uncensored" y "abliterated", por lo que no aplica rechazos estandar ante contenido sensible; no es apto para despliegues orientados al publico sin una capa externa de moderacion.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license (campo license: other) condiciona el uso comercial y los terminos de redistribucion; hay que leerla antes de desplegar en produccion.
- Hardware muy especifico: requiere GPUs AMD RDNA 4 (gfx1201), Radiance 2.13.0 y el plugin radiance-ktq. No funciona fuera de ese entorno, lo que limita la portabilidad y crea riesgo de dependencia de un runtime mantenido por un tercero.
- Riesgo de alucinacion: inherente a cualquier LLM; la cuantizacion de 3-4 bits reales en expertos incrementa la divergencia (top-1 del 94,75-96,64 % frente a la referencia en wikitext-2), por lo que tareas sensibles en precision deberian usar m382 o la referencia iq8r-rtn.
- Idiomas no documentados: la model card no lista los idiomas soportados; el slice multilingue existe pero no se detalla su composicion.
- Datos de contexto no publicados: no hay longitud de contexto nominal; solo cotas de capacidad de cache KV FP8 con dos tarjetas.
- `tp-wire: wht6` degrada la calidad en texto largo (+26 % de KL en m332, equivalente a bajar un tier); usarlo solo si la latencia es critica.
- Las cifras de KL se tomaron con KV bf16 y tp-wire exact, mientras que la configuracion por defecto usa KV FP8 en contexto largo; el efecto de FP8 KV no estaba medido al cierre.
- El benchmark eval160_v2_4k incluye 5 fuentes de trazas de agente con turnos de usuario/prompt en mascara Tekken v15 sin calibrar; las metricas sobre las 39 fuentes pesan menos que las 34 "limpias".
- Repositorio de 367,1 GB: la descarga y el almacenamiento de las cuatro variantes son pesados; conviene descargar solo el archivo elegido.
- El checkpoint base puede quedar desactualizado frente a futuras versiones del autor; los builds h382 y h406 estan marcados como legados.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/ktquant/nemochonk-nano-95B-a7b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq, release recomendado ktq-2.13.0-r0.7.13: https://git.stilldeadco.de/ktquant/radiance-ktq/releases/tag/ktq-2.13.0-r0.7.13
- No se han encontrado en la informacion proporcionada papers, blogs ni demos adicionales.
