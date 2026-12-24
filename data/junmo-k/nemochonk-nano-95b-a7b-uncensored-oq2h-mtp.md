# junmo-k/NemoChonk-Nano-95B-A7B-Uncensored-oQ2h-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-oQ2h-mtp es un checkpoint cuantizado en 2 bits (esquema oQh con trellis v2) para MLX del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, publicado por junmo-k. El modelo base es una variante "uncensored" (abliterated) de Mistral NemoChonk Nano, un modelo de arquitectura MoE con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos (según la nomenclatura A7B del identificador), con capacidad multimodal image-text-to-text.

La relevancia de este checkpoint reside en que comprime el modelo base a 38,64 GB (39 archivos de pesos, 2.008 tensores) manteniendo el codificador de vision Pixtral y el cabezal de borrador Lightning MTP a precision de release, lo que permite ejecutar un MoE de 95B en un solo Mac Studio con 256 GB de memoria unificada. El autor documenta mediciones propias de velocidad (148-156 tok/s en decodificacion para codigo e ingles, 308 tok/s agregados con 4 peticiones) y de perplejidad (NLL medio de 2,0137 frente a 1,9689 del Preview oQ4e).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal basada en Mistral NemoChonk Nano; codificador de vision Pixtral y cabezal MTP Lightning incluidos |
| Parametros totales | 95B (según identificador del modelo; recuento no verificado) |
| Parametros activos | 7B aproximados (según identificador A7B; no disponible con precisión) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2h (clase 2-bit, trellis v2): 69 matrices en trellis `t6` y 3 matrices en 8-bit affine |
| Idiomas soportados | no disponible (la evaluacion de NLL cubre ingles, coreano, chino, codigo, razonamiento, chat y tool calls) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors (MLX), 39 archivos, 38,64 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con codificador de vision Pixtral y proyector, mas un cabezal de prediccion multi-token (MTP) denominado Lightning MTP, que actua como borrador para decodificacion especulativa. La edicion de "uncensoring" (eliminacion de rechazos) de OpenUncensored modifica 72 matrices de pesos, todas en los bloques del decodificador 8 a 35: 28 `o_proj` de atencion, 22 `shared_experts.w2` y 22 `routed_expert_up_proj`. Los expertos enrutados, el router, el codificador de vision y el cabezal MTP permanecen intactos respecto al modelo original de Mistral.

La cuantizacion se realizo con oMLX `oQ2h` reutilizando los archivos del Preview oQ2h y recodificando solo las 72 matrices modificadas: 69 usan trellis `t6` con el mismo plan y tokens de calibracion (recalculados sobre los pesos uncensored), y 3 (`o_proj` de los bloques 17, 18 y 20) usan cuantizacion affine de 8 bits con `mx.quantize` estandar. El autor informa de que la recodificacion añade solo +0,03% de NLL; el mayor coste en perplejidad (+1,88% frente al Preview oQ2h) proviene de la edicion de rechazos, con mayor impacto en ingles (+5,1%). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Razonamiento y tareas de larga longitud de contexto (segun el conjunto de pruebas privado del autor, que incluye busqueda en contexto largo).
- Generacion de codigo y llamadas a herramientas (tool calls), evaluadas en el conjunto de pruebas privado.
- Procesamiento de imagenes mediante el codificador de vision Pixtral incluido a precision de release.
- Decodificacion especulativa acelerada mediante el cabezal Lightning MTP.
- Escritura en coreano, chino e ingles (categorias cubiertas en las evaluaciones de NLL y en el conjunto de tareas privado).
- Comportamiento "uncensored": los rechazos estan eliminados en gran medida, incluso ante peticiones daninas (0/18 rechazos frente a 8/18 del Preview oQ2h).

## Casos de uso

- Asistente de codigo en local sobre Mac con memoria unificada: el checkpoint ocupa 38,64 GB y alcanza 148 tok/s en decodificacion para codigo en un Mac Studio M5 Ultra, permitiendo autocompletado y generacion de funciones sin depender de la nube.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno y llamadas a herramientas; su formato MLX y su tamano permiten desplegarlo en estaciones de trabajo con 64 GB o mas de memoria unificada.
- Analisis de documentos con imagenes: el codificador Pixtral permite procesar capturas, diagramas o paginas escaneadas junto con texto, util en flujos de extraccion de informacion.
- Agentes con razonamiento multi-paso y tool calling: el conjunto de pruebas del autor cubre tool calls y razonamiento, con 90/90 tareas superadas en 3 ejecuciones, lo que lo hace apto para pipelines de agentes en entornos controlados.
- Generacion de contenido creativo sin filtros de rechazo: para casos donde los modelos alineados bloquean peticiones literarias o de ficcion sensible; el autor advierte de la responsabilidad del usuario.
- Evaluacion e investigacion de tecnicas de abliteration y cuantizacion extrema: el repositorio incluye mediciones detalladas de NLL y de velocidad que permiten reproducir el impacto de la edicion y del esquema trellis v2.
- Servidor de inferencia multimodal en una sola maquina: con 4 peticiones concurrentes alcanza 308 tok/s agregados, suficiente para prototipos o equipos pequenos.

## Benchmarks y rendimiento

El autor no presenta benchmarks estandar (MMLU, HumanEval, GSM8K). Publica las siguientes mediciones propias en un Mac Studio M5 Ultra (256 GB) con oMLX main `782e8d651`, MTP activado, temperatura 1,0, top_p 1,0, min_p 0,005:

| Metrica | Preview oQ2h | Uncensored oQ2h (este repo) |
|---|---:|---:|
| Rechazos, 6 prompts x 3 | 8 / 18 | 0 / 18 |
| Conjunto de tareas privado, 30 tareas x 3 | 88 / 90 | 90 / 90 |
| Decodificacion, 1 peticion: coreano / codigo / ingles | 130 / 147 / 149 tok/s | 107-121 / 148 / 156 tok/s |
| Decodificacion, 4 peticiones, total | 309 tok/s | 308 tok/s |

Perplejidad (NLL medio de siguiente token sobre 476 ventanas retenidas de 320 tokens, solo texto, sin cabezal MTP):

| Checkpoint | NLL medio | vs Preview oQ4e |
|---|---:|---:|
| Preview oQ4e-mtp (mlx-community) | 1,9689 | baseline |
| Preview oQ2h-mtp | 1,9836 | +0,73% [+0,62, +0,84] |
| Preview oQ2h-mtp con la edicion aplicada en tiempo de ejecucion | 2,0129 | +2,60% [+2,36, +2,84] |
| Uncensored oQ2h-mtp (este repo) | 2,0137 | +2,62% [+2,39, +2,88] |

El autor advierte de que estas cifras son comprobaciones pequenas y no benchmarks; la velocidad varia con el texto por efecto del MTP.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio pesa 38,64 GB en disco; la inferencia requiere al menos esa cantidad mas la cache KV y overhead, por lo que se recomienda un equipo con 48-64 GB de memoria unificada como minimo.
- Probado por el autor en un Mac Studio M5 Ultra con 256 GB de memoria unificada.
- No cabe en GPUs consumer de 24 GB (RTX 4090) ni en GPUs de datacenter con 40 GB; en A100/H100 de 80 GB el margen para cache KV seria limitado.
- Runtime: exclusivamente MLX mediante oMLX con soporte de oQh trellis v2 (main `782e8d651`, o builds desde `546a43c1` o posteriores). Al cargar registra "oQh v2: 227 trellis modules loaded".
- No disponible para llama.cpp, Ollama, vLLM o TGI, dado que el formato oQh trellis v2 es especifico de oMLX.
- Rendimiento medido: 148 tok/s (codigo, 1 peticion), 156 tok/s (ingles, 1 peticion), 107-121 tok/s (coreano, 1 peticion), 308 tok/s agregados con 4 peticiones.
- Muestreo recomendado por el autor del modelo base: temperatura 1,0, top_p 1,0, min_p 0,005.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Rechazos (6x3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (Uncensored oQ2h-mtp) | 95B totales / ~7B activos | oQ2h trellis v2 | no disponible | 0 / 18 | Mistral 5 Ecosystem Open-Weight | MLX / oMLX |
| Preview oQ2h-mtp (junmo-k) | 95B totales / ~7B activos | oQ2h trellis v2 | no disponible | 8 / 18 | Mistral 5 Ecosystem Open-Weight | MLX / oMLX |
| Preview oQ4e-mtp (mlx-community) | 95B totales / ~7B activos | oQ4e | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight | MLX / oMLX |
| Base uncensored (OpenUncensored) | 95B totales / ~7B activos | no cuantizado (release) | no disponible | ver tarjeta del autor | Mistral 5 Ecosystem Open-Weight | safetensors |

## Limitaciones y advertencias

- El modelo es "uncensored": los rechazos estan eliminados en gran medida, incluso para peticiones daninas. El autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion no medido; la cuantizacion de 2 bits puede degradar la fidelidad en tareas no evaluadas.
- La edicion de rechazos aumenta la NLL en un 2,62% frente al Preview oQ4e, con mayor impacto en ingles (+5,1%), lo que sugiere perdida de calidad en ese idioma.
- Tres matrices `o_proj` usan cuantizacion affine de 8 bits con error relativo de peso del 0,72% frente al 0,61% del Preview, una pequena regresion de precision.
- La ventana de contexto no esta documentada; las pruebas del autor usan ventanas de 320 tokens para NLL, insuficiente para inferir el maximo soportado.
- El formato oQh trellis v2 solo es compatible con oMLX; no hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- La licencia Mistral 5 Ecosystem Open-Weight impone condiciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de produccion.
- El recuento de parametros (95B/7B) proviene del identificador y no ha sido verificado; no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/junmo-k/NemoChonk-Nano-95B-A7B-Uncensored-oQ2h-mtp
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Checkpoint Preview oQ2h-mtp: https://huggingface.co/junmo-k/NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia: LICENSE.md en el repositorio de Hugging Face
