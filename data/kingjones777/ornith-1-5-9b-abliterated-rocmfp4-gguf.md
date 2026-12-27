# kingjones777/Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF

## Resumen

Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF es una coleccion de seis cuantizaciones GGUF (tres en ROCmFP4 y tres en ROCmFPX) del modelo multimodal Ornith-1.5-9B-Abliterated, publicado por kingjones777. El modelo original pertenece a ornith-ai, mientras que la ablacion (es decir, la eliminacion selectiva de direcciones de rechazo) y la primera conversion a GGUF son trabajo de PocketAI Model Lab bajo el repositorio PocketAiHub/Ornith-1.5-9B-Abliterated-GGUF. Este repositorio anade unicamente la escalera de cuantizacion ROCmFP4/ROCmFPX, un binario de doble backend (HIP y Vulkan) y mediciones realizadas sobre hardware AMD Strix Halo.

La relevancia de esta publicacion es practica: ROCmFP4 es un formato de 4 bits disenado especificamente para GPU AMD, con 4,25 o 4,5 bits por peso, y el modelo esta optimizado para la APU Ryzen AI Max+ 395 (gfx1151, Radeon 8060S). Con aproximadamente 8.950 millones de parametros en arquitectura densa, pesos en 4 bits y cache KV en FP32, los distintos ficheros ocupan entre 5,05 GB y 9,41 GB, lo que permite ejecutar un modelo de ~9B con contexto de hasta 131.072 tokens en una maquina de memoria unificada de 128 GB.

El pipeline declarado en el Hub es image-text-to-text, aunque el autor advierte que su build no soporta vision; el proyector visual mmproj (FP16, 0,92 GB) se distribuye aparte. La licencia es MIT y el repositorio acumula cerca de 4.700 descargas, con una actualizacion el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de ~9B con capas recurrentes y proyector visual multimodal (no se detalla la topologia interna) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (segun el comando de ejemplo del autor) |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits/peso) y ROCmFPX (6 y 8 bits) mezclados con Q5_K, Q6_K y Q8_0; normas y escalas en FP32; proyector visual en FP16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multiproyecto visual aparte en GGUF) |

Detalle de los ficheros publicados:

| Fichero | Cuantizacion | Bits/peso medios | Tamano |
|---|---|---:|---:|
| Q4_0_ROCMFP4_FAST | Mixta 4/6 bits | 4,52 | 5,05 GB |
| Q4_0_ROCMFP4_STRIX_LEAN | Mixta 4/6 bits | 4,68 | 5,24 GB |
| Q4_0_ROCMFP4_COHERENT | Mixta 4/6 bits | 4,97 | 5,56 GB |
| Q6_0_ROCMFPX_AGENT | Mixta 6/8 bits | 7,55 | 8,45 GB |
| Q8_0_ROCMFPX | 8 bits | 8,28 | 9,27 GB |
| Q8_0_ROCMFPX_AGENT | 8 bits | 8,41 | 9,41 GB |
| mmproj-Ornith-1.5-9B-Abliterated-F16 | FP16 (proyector visual) | No disponible | 0,92 GB |

En todos los casos la cabeza de salida se almacena en Q6_K o Q8_0, y la capa de embedding de entrada varia entre Q5_K, Q6_K y ROCmFP4/FPX segun el nivel.

## Arquitectura y entrenamiento

La model card describe el modelo como denso de unos 9B parametros y menciona explicitamente "recurrent layers" (capas recurrentes) junto a capas de atencion y capas feed-forward, lo que sugiere una arquitectura hibrida con atencion y componentes recurrentes. No se especifica el numero de capas, dimensiones de atencion, ventana efectiva, tipo de normalizacion, tokenizador ni vocabulario. Tampoco se documentan datos de entrenamiento: no hay informacion sobre volumen de tokens, composicion del corpus, fases de RLHF o DPO, ni sobre el procedimiento de ablacion aplicado por PocketAI Model Lab, mas alla de que elimina las direcciones de rechazo del modelo base.

La innovacion tecnica destacable de este repositorio no es el entrenamiento, sino la cuantizacion en si: ROCmFP4 es un formato de 4 bits pensado para GPU AMD que emplea una escala por cada 32 pesos (4,25 bits/peso) o dos escalas por cada 32 pesos (4,5 bits/peso), mientras que ROCmFPX extiende la idea a 6 y 8 bits. Los ficheros se generan con un binario de Super Roc que selecciona en tiempo de ejecucion la implementacion HIP (ROCm) o Vulkan mediante la opcion `-dev`, sin recompilar, y que mantiene normas y escalas en FP32. El autor tambien documenta el modo "thinking" del modelo original, activable por peticion mediante `chat_template_kwargs.enable_thinking` y desactivado por defecto en el comando de ejemplo.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla de chat propia del modelo.
- Razonamiento opcional mediante un modo "thinking" que se activa por peticion (etiquetas think), desactivado por defecto en el ejemplo de ejecucion.
- Llamadas a herramientas (tool calling): segun las mediciones del autor, 7/8 aciertos en modo obligatorio y 7/8 en modo automatico.
- Flujos de agente multi-paso: se ofrecen variantes ROCmFPX_AGENT orientadas a este uso, aunque las cifras de acierto anteriores corresponden a una sola configuracion medida.
- Generacion de codigo: el autor reporta 43,0 tok/s de media en dos prompts de codigo, sin informar de evaluacion funcional del codigo generado.
- Multimodalidad nominal: el pipeline del Hub es image-text-to-text y existe un proyector visual FP16, pero el propio autor indica "Vision: unsupported by this build" para su motor Super Roc 0.20.0.
- Cache de prompt reutilizable entre turnos: en la medicion, 6.962 de 6.986 tokens del segundo turno salen de cache.
- Contexto largo de hasta 131.072 tokens cargados en la prueba realizada.
- Abliteracion aplicada al modelo base, que reduce los rechazos del modelo original.

## Casos de uso

- Asistente local de programacion en estacion de trabajo AMD: con un modelo de ~9B en 4 bits (5-5,6 GB) y un contexto de hasta 131K tokens, el modelo puede mantener el repositorio completo en contexto y generar codigo a unos 43 tok/s de media sobre Ryzen AI Max+ 395, sin depender de la nube.
- Agente autonomo con tool calling en hardware local: las variantes ROCmFPX_AGENT y las pruebas de 7/8 en llamadas a herramientas lo hacen apto para bucles de razonamiento multi-paso con herramientas externas en entornos donde no se permite enviar datos fuera.
- Procesamiento de documentos largos y analisis de logs: la cache de prompt (6.962/6.986 tokens reutilizados en el segundo turno) reduce el coste de reenviar documentos extensos en conversaciones multi-turno sobre logs, escrituras legales o codigo.
- Generacion asistida en pipelines de desarrollo: el binario expone un servidor HTTP compatible con la API de OpenAI (`superroc serve ... --served-model-name`), por lo que se puede enchufar como backend local en editores, lanzadores de agentes o scripts de automatizacion.
- Ejecucion en entornos aislados o de defensa: al ser pesos GGUF locales con licencia MIT, se puede desplegar en equipos sin conexion externa; la ablacion reduce los rechazos, algo que puede interesar en pruebas de seguridad o red-teaming controlado.
- Experimentacion academica con cuantizacion para AMD: el repositorio permite reproducir y comparar los seis niveles (4,25 a 8,5 bits/peso) sobre el mismo modelo denso y contrastar la hipotesis del autor de que en un 9B denso la diferencia entre backends HIP y Vulkan es inferior al 1 % en los niveles de 4 bits.
- Portabilidad a otras GPU AMD: existe una compilacion de vista previa para RDNA 3 (gfx1100-gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), lo que permite usarlo como banco de pruebas en esas arquitecturas.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento, no de calidad en benchmarks academicos. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Rendimiento medido en Ryzen AI Max+ 395 (128 GB), Super Roc 0.20.0, una peticion a la vez, 23-11-2026:

| Metrica | Valor |
|---|---:|
| Tiempo de carga | 7 s |
| Prompt (p1k) | 1937,8 tok/s |
| Prompt (p8k) | 2026,9 tok/s |
| Generacion (p1k) | 42,64 tok/s |
| Generacion (p8k) | 39,35 tok/s |
| Generacion de codigo | 43,0 tok/s (media de 2 prompts) |
| Tool calls (obligatorio / automatico) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada por este build |
| Drafter (decodificacion especulativa) | desactivado |

Comparativa interna entre niveles (afirmacion cualitativa del autor, sin tabla numerica):

| Aspecto | ROCmFP4 (4 bits) | ROCmFPX (8 bits) |
|---|---|---|
| Tamano | 5,05-5,56 GB | 8,45-9,41 GB |
| Diferencia HIP vs Vulkan | <=~1 % | No disponible |
| Uso previsto | Inferencia rapida en memoria unificada | Mayor fidelidad y uso tipo agente |

## Requisitos de hardware

- VRAM/memoria requerida para inferencia: entre ~5,05 GB (FAST) y ~5,56 GB (COHERENT) para los niveles de 4 bits, y entre 8,45 GB y 9,41 GB para los de 8 bits, mas cache KV para el contexto elegido. Con 131.072 tokens cargados el autor lo ejecuta en una maquina de 128 GB de memoria unificada.
- GPU objetivo: AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151, Strix Halo). Vista previa para RDNA 3 (gfx1100-gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) via la release amd-preview-1.
- Cabe en GPU de consumo: no se publican mediciones para tarjetas de consumo NVIDIA o AMD discretas. El formato ROCmFP4 no esta reconocido por el Hub y depende de que la herramienta de inferencia implemente esos tipos de tensor; con llama.cpp estandar los niveles Q6_K/Q8_0/Q5_K si son tipos conocidos, pero el rendimiento no esta documentado.
- Despliegue: Super Roc 0.20.0 (`superroc serve ... llm --model <gguf> --mmproj <gguf> --context 131072`), integracion declarada con Lemonade (`lemonade pull Ornith-1.5-9B-Abliterated-ROCmFP4`). No hay documentacion de soporte en vLLM, TGI u Ollama.
- Backends: HIP (ROCm) y Vulkan desde el mismo binario, seleccionables con la opcion `-dev`.
- Latencia y throughput: ver tabla anterior; 42,64 tok/s de generacion en p1k y 43,0 tok/s en prompts de codigo, con 1937,8-2026,9 tok/s de procesamiento de prompt.
- Si la GPU tiene menos memoria que el modelo, el motor mantiene capas en memoria del sistema a costa de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Ornith-1.5-9B-Abliterated-ROCmFP4 (este) | 8,95B denso | 131.072 | MIT | GGUF en Hugging Face, motor Super Roc | Solo cuantizado para AMD ROCmFP4/FPX; vision no soportada en el build medido |
| Ornith-1.5-9B-Abliterated-GGUF (PocketAiHub) | 8,95B denso | No disponible en esta ficha | MIT (segun repo base) | GGUF en Hugging Face | Repo fuente de la ablacion y la conversion; cuantizaciones GGUF estandar |
| ornith-ai/Ornith-1.5-9B | ~9B denso | No disponible | No disponible en esta ficha | Hugging Face | Modelo base sin ablacion |
| Hermano de 35B de la misma familia (MoE) | No disponible en esta ficha | No disponible | No disponible | No disponible | El autor indica que en el 35B MoE el backend pesaba ~10x mas que el nivel de cuantizacion, a diferencia de este 9B denso |
| Modelos 7B-9B GGUF de proposito general (p. ej. Qwen/Llama en 4 bits) | ~7-9B | ~32K-131K segun modelo | Variables | llama.cpp, Ollama, vLLM | No se dispone de comparativa numerica en la informacion aportada |

No hay datos comparativos de calidad (benchmarks) entre este modelo y alternativas; la unica comparacion publicada es de rendimiento interno (ROCmFP4 vs ROCmFPX, HIP vs Vulkan) y entre el 9B denso y el hermano MoE de 35B.

## Limitaciones y advertencias

- Es un modelo abliterado: se han eliminado las direcciones de rechazo del modelo base. Esto incrementa el riesgo de producir contenido que el modelo original rechazaria y exige filtros externos si se usa en produccion orientada al publico.
- La vision esta anunciada por el pipeline (image-text-to-text) y existe el proyector mmproj, pero el propio autor declara que su build no la soporta; no debe asumirse entrada de imagenes operativa.
- Los tipos de tensor ROCmFP4/ROCmFPX no son reconocidos por Hugging Face, que muestra etiquetas de tamano y cuantizacion potencialmente incorrectas; el etiquetado fiable esta en las cabeceras de los ficheros.
- No hay resultados de benchmarks academicos publicados, ni datos de idiomas soportados, ni volumen o composicion del entrenamiento: la evaluacion de calidad queda a cargo del usuario.
- Las cifras de rendimiento (42,64 tok/s, 1937,8 tok/s de prompt, 7/8 en tool calls) provienen de una sola configuracion (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una peticion concurrente). No hay datos de concurrencia ni de batched serving.
- El autor advierte de no extrapolar rankings de backend entre arquitecturas: en el 9B denso HIP y Vulkan difieren ~1 % en 4 bits, mientras que en el 35B MoE la diferencia era ~10x.
- Los niveles de 4 bits pueden degradar coherencia; la propia nomenclatura (FAST, STRIX_LEAN, COHERENT) sugiere un compromiso tamano/calidad que el autor no cuantifica.
- La vista previa para RDNA 3, RDNA 3.5 no-Strix y RDNA 4 no tiene velocidades publicadas; el soporte puede fallar.
- Requiere un motor modificado (Super Roc) con tipos de tensor ROCmFP4/ROCmFPX; los niveles basados en Q6_K/Q8_0/Q5_K son estandar, pero el rendimiento en motores genericos no esta documentado.
- Licencia MIT: permite uso comercial, pero el autor recuerda que el trabajo de ablacion y conversion original es de PocketAI Model Lab y el modelo base de ornith-ai, por lo que las condiciones de los modelos ascendentes deben verificarse.
- Riesgo de alucinacion no cuantificado: no se aportan datos de fidelidad, tasa de alucinacion ni evaluaciones humanas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF
- Modelo base cuantizado (PocketAiHub): https://huggingface.co/PocketAiHub/Ornith-1.5-9B-Abliterated-GGUF
- Modelo base original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Organizacion ornith-ai: https://huggingface.co/ornith-ai
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Release de vista previa para otras GPU AMD (amd-preview-1): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPU: https://github.com/kingjones30/superroc/issues/4
- Documentacion de integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
