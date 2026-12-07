# lxe/Qwen4-35B-A3B-StyleTune-q4x-overlay

## Resumen

Qwen4-35B-A3B-StyleTune-q4x-overlay es un artefacto de distribucion, no un modelo completo. Se trata de un unico tensor `lm_head.weight` cuantizado en `Q8_0` (515 MiB) extraido del fine-tune Gryphe/Qwen4-35B-A3B-StyleTune, empaquetado por el usuario lxe para su motor de inferencia q4x (v0.2.3 o superior). Su proposito es aplicar el ajuste de estilo de Gryphe sobre un checkpoint base Qwen4-35B-A3B ya cuantizado, sin necesidad de re-cuantizar ni descargar un segundo checkpoint completo de 24 a 68 GB.

El modelo subyacente es un MoE de Qwen con 35B parametros totales y 3B activos (designacion A3B), 40 capas, 256 expertos y mecanismos GDN/QSA y PLE. Gryphe congelo todos los parametros del modelo y entreno unicamente la cabeza de salida (`lm_head.weight`) para un ajuste de estilo orientado a escritura creativa y roleplay. Este overlay permite cargar ese tensor directamente en la cabeza dual-GPU del motor q4x, manteniendo el contexto completo de 1M tokens en NVFP4 y sin penalizacion de velocidad.

La relevancia practica es la modularidad: un unico fichero de medio giga permite alternar entre el estilo base y el estilo StyleTune (o combinarlo con otras proyecciones como `uncensored` u `openuncensored`) en tiempo de ejecucion, sobre el mismo checkpoint amalgamado. Es un ejemplo de empaquetado de "overlays" para motores de inferencia especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen4-35B-A3B: 40 capas, 256 expertos, GDN/QSA, PLE) |
| Parametros totales | 35B (modelo base); el overlay contiene solo `lm_head.weight` |
| Parametros activos | 3B (modelo base, designacion A3B) |
| Longitud de contexto | 1.048.576 tokens (1M, en modo NVFP4) |
| Tipos de cuantizacion | `Q8_0` para el overlay; `NVFP4` para KV cache; checkpoint base en formato q4x |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | q4x (overlay empaquetado, 515 MiB) |

## Arquitectura y entrenamiento

El overlay no contiene arquitectura propia: es un tensor `lm_head.weight` extraido del fine-tune StyleTune. El modelo base Qwen4-35B-A3B es un MoE con 40 capas, 256 expertos, 3B parametros activos sobre 35B totales, e incorpora los mecanismos GDN/QSA (atencion hibrida) y PLE citados en la model card. El entrenamiento de StyleTune consistio en congelar todos los parametros del modelo (capas, expertos, GDN/QSA y PLE) y optimizar exclusivamente la cabeza de salida, lo que explica que el resultado quepa en 515 MiB.

La innovacion tecnica del artefacto es el empaquetado de overlays del motor q4x: el tensor `Q8_0` se carga en una cabeza bit-split 42/58 en configuracion dual-GPU `Q80P`, con +216 MiB en GPU0 y +299 MiB en GPU1. Esto permite intercambiar estilos sin re-cuantizar el checkpoint completo y sin perder el contexto de 1M tokens ni velocidad de generacion.

## Capacidades

- Generacion de texto con estilo ajustado para escritura creativa y roleplay (objetivo declarado del fine-tune StyleTune).
- Razonamiento y generacion general heredados del modelo base Qwen4-35B-A3B.
- Contexto largo de hasta 1M tokens en modo NVFP4.
- Seleccion de variante en tiempo de ejecucion mediante el campo `model` de `/v1/chat/completions` o el desplegable del WebUI (`Qwen4-35B-A3B+styletune`).
- Combinacion con otras proyecciones de escritor (por ejemplo `+uncensored` o `+openuncensored`) para reproducir la combinacion completa de StyleTune de Gryphe.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).

## Casos de uso

- Escritura creativa asistida: cargar el overlay sobre el checkpoint amalgamado para obtener prose con el estilo de Gryphe manteniendo el contexto de 1M tokens, util para novelas y guiones de formato largo.
- Roleplay y narrativa interactiva: alternar entre `Qwen4-35B-A3B` y `Qwen4-35B-A3B+styletune` desde el mismo servidor para comparar estilos sin recargar pesos.
- Despliegue en hardware de consumo dual-GPU: con 2x RTX 3090 se obtienen 158-185 tok/s en prosa, adecuado para prototipado local de asistentes conversacionales.
- A/B testing de estilos en produccion: el overlay permite servir dos variantes estilisticas desde un unico checkpoint base, reduciendo el almacenamiento y el tiempo de arranque.
- Reproduccion de combinaciones de fine-tunes: apilar `styletune` con `uncensored` u `openuncensored` para replicar exactamente la receta de Gryphe en un solo servidor.
- Investigacion sobre ajuste de cabeza de salida: estudiar cuanto del estilo de un fine-tune reside en `lm_head.weight`, dado que Gryphe solo entreno ese tensor.
- Pipeline de generacion de contenido con contexto masivo: usar el contexto de 1M tokens para procesar documentos extensos y generar resumenes o reescrituras con estilo controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unico dato de rendimiento declarado por el autor: 158-185 tok/s en generacion de prosa sobre 2x RTX 3090, sin penalizacion de velocidad por cargar el overlay.

## Requisitos de hardware

- VRAM del overlay: 515 MiB en total, repartidos como +216 MiB en GPU0 y +299 MiB en GPU1 en la cabeza bit-split 42/58 `Q80P`.
- Requiere ademas el checkpoint base `qwen4-best.q4x` o un amalgamado equivalente (24-68 GB segun configuracion), que domina el consumo de VRAM.
- GPU recomendadas: 2x RTX 3090 (configuracion validada por el autor); no se documentan otras.
- Cabe en GPU de consumo: si, con el checkpoint base cuantizado en q4x y al menos dos GPU para el reparto dual.
- Despliegue: motor q4x v0.2.3 o superior, con `q4x serve`, `--kv-mode nvfp4`, `--ctx 1048576` y `--lm-head-overlay`.
- Latencia y throughput: 158-185 tok/s en prosa sobre 2x RTX 3090.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el checkpoint base q4x no puede ejecutarse; requiere el motor q4x v0.2.3 o superior.
- Solo modifica la cabeza de salida; no altera capacidades de razonamiento, conocimiento ni seguridad del modelo base.
- El estilo ajustado esta orientado a escritura creativa y roleplay; puede degradar el rendimiento en tareas factuales o tecnicas respecto al base.
- Idiomas soportados no documentados; hereda los del modelo base, no verificados en esta ficha.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Las combinaciones con overlays `uncensored` u `openuncensored` pueden reducir los filtros de seguridad; revisar antes de uso en produccion.
- Licencia apache-2.0 declarada, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del fine-tune de Gryphe para uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- Fecha de creacion y actualizacion en 2026-12-07; el ecosistema q4x puede no estar estabilizado.

## Enlaces

- Hugging Face del overlay: https://huggingface.co/lxe/Qwen4-35B-A3B-StyleTune-q4x-overlay
- Modelo base del fine-tune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia q4x: https://github.com/lxe/q4x
