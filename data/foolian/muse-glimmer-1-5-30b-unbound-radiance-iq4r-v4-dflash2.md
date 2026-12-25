# Foolian/Muse-Glimmer-1.5-30B-Unbound-Radiance-IQ4R-V4-DFlash2

## Resumen

Muse-Glimmer-1.5-30B-Unbound-Radiance-IQ4R-V4-DFlash2 es una cuantizacion en formato `.rad` del modelo de vision-lenguaje denso Muse-Glimmer-1.5-30B-Unbound de nokeep labs, publicada por el usuario Foolian el 21 de diciembre de 2026. El contenedor agrupa los pesos cuantizados del modelo de 30.000 millones de parametros, la torre de vision en BF16, la plantilla de chat de nokeep y el drafter DFlash2 de Meta (Muse-Glimmer-1.5-30B-assistant) para decodificacion especulativa, todo ello en un fichero de 21,01 GiB (version recomendada).

El modelo base es una variante "uncensored"/"abliterated" del Muse-Glimmer 1.5 30B, orientada a eliminar los filtros de rechazo y a habilitar tool calling, vision y razonamiento en modo thinking. La cuantizacion IQ4R-V4 reduce el peso a aproximadamente 4 bits por parametro con proyecciones trellis, rotacion `fwht128` y calibracion GPTQ en las proyecciones MLP, lo que permite ejecutar un modelo de 30B en una unica GPU profesional de 32 GB.

Es relevante ahora porque muestra una via practica de servir modelos multimodales de 30B con decodificacion especulativa y cuantizacion agresiva en hardware de consumo/profesional AMD (Radeon AI PRO R9700), alcanzando el autor 106 tok/s de media geometrica en su banco de pruebas. La limitacion principal es que el formato `.rad` solo funciona con el runtime Radiance y no es interoperable con llama.cpp, vLLM o transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-lenguaje) con drafter DFlash2 para decodificacion especulativa; 52 capas segun la calibracion |
| Parametros totales | 30B (modelo denso, no MoE) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4R-V4 (trunk: U4 en Q/K/V, attention gate y MLP gate/up/down; U5 en attention output; rotacion fwht128; GPTQ en MLP gate/up y down; fallback no-Gram en attention). Output head en int8 (group=128, scale bf16, clamp sym). Draft head en u2 (group=128, zero=u8, scale f16). Embeddings, normas y torre de vision en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (contenedor Radiance); no es GGUF, no compatible con llama.cpp, vLLM ni transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parametros con torre de vision integrada, capaz de procesar entradas de imagen y texto (`image-text-to-text`). La version publicada por Foolian es una cuantizacion de nokeepai/Muse-Glimmer-1.5-30B-Unbound, que a su vez es una variante "abliterated" del Muse-Glimmer-1.5-30B-assistant de Meta. El contenedor incorpora 52 capas del trunk cuantizadas con el recipe `museglimmer-30b-iq4r-v4.recipe` de Radiance y un total de 1.261 tensores escritos en el fichero original.

El proceso de cuantizacion uso la calibracion publicada en `gostar77/muse-glimmer-30b-iq4r-v4-calibration` (104 ficheros RADGRAM2, 86 GiB, con Hessianas de calibracion para las proyecciones MLP gate/up y down de las 52 capas), sin misses `rtn-without-calib`. La decodificacion especulativa se apoya en el drafter DFlash2 (profundidad de draft 7 en los tests), y la actualizacion del 24 de diciembre reduce el tamano del output head a int8 y dota al drafter de su propia cabeza de salida en 2 bits, con lo que el fichero recomendado (`dh2-i8head`) ocupa 21,01 GiB frente a 21,90 GiB del original y mejora un 30% la velocidad de escritura en solitario y un 37% con `draft-coupling: "on"`. No se dispone de informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset) ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking con presupuestos de tokens (el autor cita parches de thinking budgets).
- Comprension de imagenes y texto (pipeline `image-text-to-text`).
- Tool calling / function calling (etiqueta explicita en el modelo y correccion del header de canal de herramientas en la receta).
- Generacion de codigo, JSON y matematicas; el autor reporta 44/44 en sus pruebas de codigo y 43/54 en pruebas generales (3 no evaluadas).
- Modo sin thinking disponible mediante la plantilla de chat corregida (`enable_thinking=false` forzado a `to=user` cuando no hay herramientas).
- Variante "uncensored"/"abliterated": reduce rechazos, sin garantia de ausencia de sesgos ni de contenido problematico.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de codigo en pipelines locales: el modelo puede usarse en un servidor con una Radeon AI PRO R9700 para autocompletar codigo o generar funciones con tool calling, aprovechando los 106 tok/s medios de la version recomendada con coupling.
- Asistentes de vision para documentos: con la torre de vision en BF16 y el pipeline image-text-to-text, se puede extraer informacion de capturas, diagramas o formularios en flujos internos sin depender de API externa.
- Chat de atencion al cliente con tool calling: el modelo puede encadenar llamadas a herramientas (busqueda, consulta de pedidos, generacion de JSON) y mantener conversaciones multi-turno mientras la longitud de contexto siga dentro de las especificaciones (no publicadas).
- Razonamiento con modo thinking para tareas de matematicas y analisis: activando el modo thinking se obtienen tasas de escritura de 90-148 tok/s segun el autor, adecuadas para tareas por lotes.
- Generacion de JSON estructurado para integracion en APIs: la salida JSON alcanza los 182 tok/s en modo sin thinking, lo que la hace viable para pipelines de extraccion de datos.
- Entornos de desarrollo sin censura (red teaming, analisis de seguridad, generacion creativa sin filtros): la variante abliterated permite explorar respuestas que otros modelos rechazan, con la advertencia de que el autor no documenta la calidad en contenido sensible.
- Prototipado de decodificacion especulativa en Radiance: el contenedor incluye un drafter DFlash2 listo para probar, util para investigadores que evaluen tecnicas de speculative decoding sobre hardware AMD.

## Benchmarks y rendimiento

El autor no publica resultados sobre los benchmarks habituales (MMLU, HumanEval, GSM8K). Los unicos datos disponibles son pruebas propias de velocidad de escritura y de calidad interna:

| Metrica | Original | Nuevo (dh2-i8head) | Nuevo + coupling |
|---|---|---|---|
| Codigo, sin thinking (tok/s) | 93,5 | 117,4 | 116,0 |
| Prosa, sin thinking | 47,6 | 63,3 | 62,3 |
| JSON, sin thinking | 136,7 | 182,0 | 181,0 |
| Matematicas, sin thinking | 127,1 | 169,4 | 165,7 |
| Codigo, thinking | 61,3 | 81,5 | 90,4 |
| Matematicas, thinking | 92,8 | 118,6 | 148,3 |
| Codigo tras prompt largo, thinking | 59,8 | 71,2 | 83,4 |
| Prosa tras prompt largo, thinking | 47,5 | 65,7 | 64,2 |
| Media geometrica | 77 | 100 (+30%) | 106 (+37%) |

Condiciones: una peticion a la vez, 350 tokens por respuesta, dos semillas y dos arranques de servidor por columna, R9700 a 225 W con -50 mV, Radiance 2.13.0 con parches locales, depth de draft 7, KV cache i8. El autor aclara que estas cifras no son comparables con su tabla anterior a 300 W.

En calidad, ambos ficheros obtuvieron 44/44 en las pruebas de codigo y 43/54 en las generales (con 3 sin evaluar). El autor advierte de que, con thinking apagado, ambos ficheros pueden entrar en bucle en salidas largas.

## Requisitos de hardware

- VRAM de pesos: 21,01 GiB para el fichero recomendado `dh2-i8head` y 21,90 GiB para el original. Hay que sumar KV cache (i8 en los tests) y activaciones; no se especifica el total exacto.
- GPU probada: Radeon AI PRO R9700 (gfx1201) a 225 W, single GPU. El autor menciona que la actualizacion necesita 0,9 GiB menos de VRAM para pesos que el original.
- GPU consumer: no disponible; el modelo requiere entorno Radiance y se ha probado solo con la R9700, por lo que no hay datos publicados sobre RTX 4090, A100 o H100.
- Despliegue: exclusivamente Radiance 2.13.0 con parches locales (PRs #1657 y #1675 citados), y el autor indica que el fichero nuevo solo se ha probado en esa version. No es compatible con llama.cpp, vLLM, TGI, Ollama ni transformers.
- Latencia/throughput: ver tabla de la seccion anterior (media geometrica de 106 tok/s con coupling).
- Conversion original: 7.080 s en CPU (rad-convert 2.13.0 con `--cpu --reuse`), 1.261 pesos escritos.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. El autor no compara con modelos de la misma categoria (30B multimodal denso) en parametros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-Radiance-IQ4R-V4-DFlash2 | 30B | no disponible | apache-2.0 | Radiance exclusivamente | Cuantizado IQ4R-V4, drafter DFlash2 |
| Muse-Glimmer-1.5-30B-Unbound (base) | 30B | no disponible | apache-2.0 (segun metadatos) | Transformers / BF16 | Modelo de partida sin cuantizar |
| Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | no disponible | no disponible | Drafter DFlash2 de Meta usado en speculative decoding |

## Limitaciones y advertencias

- Ligado al runtime Radiance: no funciona en llama.cpp, vLLM, TGI, Ollama ni transformers, lo que limita su portabilidad y su integracion en stacks habituales.
- Solo probado en Radiance 2.13.0 con parches locales (PRs #1657 y #1675); en versiones anteriores o sin parches no hay garantia de funcionamiento.
- Version "abliterated"/"uncensored": no hay evaluacion publica de sesgos ni de alucinacion; la eliminacion de rechazos puede aumentar contenido inapropiado o incorrecto.
- El autor detecta bucles en salidas largas cuando thinking esta desactivado.
- La evaluacion de calidad se realizo con un numero reducido de pruebas (44 de codigo y 54 generales, algunas sin ejecutar por limite de tiempo); no hay benchmarks estandar como MMLU o HumanEval.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Licencia apache-2.0 declarada, pero el contenedor incluye `NOTICE` y `USAGE_POLICY.md` de los proyectos upstream; el autor exige conservar el `NOTICE`. Revisar la politica de uso antes de despliegues comerciales.
- La version recomendada `dh2-i8head` solo se probo en Radiance 2.13.0; el fichero original mantiene un nombre distinto para evitar roturas.
- Formato `.rad` y fichero de 21 GiB: requiere descarga completa y verificacion de SHA256 (`45ca7fefd720cbfd19da610679c87de4099966dd155f61e40a831722bd0b44eb` para el fichero nuevo).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Foolian/Muse-Glimmer-1.5-30B-Unbound-Radiance-IQ4R-V4-DFlash2
- Modelo base (nokeep): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo base (Meta, drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Dataset de calibracion: https://huggingface.co/datasets/gostar77/muse-glimmer-30b-iq4r-v4-calibration
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
