# Essid/Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt-DFlash2Pack

## Resumen

Essid/Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt-DFlash2Pack es un paquete de pesos en formato Basalt (fichero unico `.basalt` de 46,26 GB) derivado de `pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt`, que a su vez parte de Qwen4-35B-A3B (Qwen Team, Apache-2.0). El paquete anade al pack original una seccion `dflash2` con el borrador especulativo DFlash2 de RadixArk (`RadixArk/Qwen4-35B-A3B-Dflash2`), pensado para decodificacion especulativa en el motor de inferencia Basalt v0.8.0 o superior.

El modelo base es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos (denominacion A3B), ajustado al idioma coreano (etiqueta `ko`) y con la metodologia Heretic aplicada sobre el checkpoint original. El pack conserva la configuracion NVFP4 para las matrices de expertos enrutados y Q8_0 para las matrices densas, e incluye ademas el torre de vision, el borrador MTP (`mtp/*`) y secciones `hc8` y `gguf` heredadas del pack original.

Su relevancia es acotada pero tecnica: es un artefacto de empaquetado e ingenieria de inferencia (mezcla de cuantizaciones NVFP4/Q8_0 y doble borrador especulativo seleccionable) publicado por un tercero, con cero descargas y cero likes en el momento de la consulta, y sin benchmarks propios. No es un modelo nuevo entrenado desde cero, sino una distribucion optimizada para servir el modelo coreano en Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B); el borrador DFlash2 es `DFlash2DraftModel` con 5 capas, GQA de ventana deslizante |
| Parametros totales | 35B (segun denominacion del modelo base; no se detalla desglose en la ficha) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | No disponible en la ficha; la configuracion de ejemplo de Basalt fija `max-context` a 4096 tokens y el borrador usa ventana deslizante de 2048 |
| Tipos de cuantizacion | NVFP4 (expertos enrutados) y Q8_0 (matrices densas); el borrador DFlash2 almacena 36 proyecciones en Q8_0 y el resto en BF16; el pack incluye tambien seccion `gguf` y `hc8` |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`, 17 secciones, 46.258.678.264 bytes / 43,08 GiB) |
| Tamano del repositorio | 46,3 GB |
| Seccion DFlash2 | 549.472.768 bytes, 81 tensores, hidden 2048, 16 cabezas / 2 KV / dim 128, intermediate 6144, block size 8, mask token id 248077, capas objetivo 19, 23, 27, 31, 35, selector rank 256 / top-k 16 |
| Libreria | basalt |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 3B activos. Sobre ese checkpoint se aplico el ajuste `Heretic-v3-KO-Gate` de pbomaster, orientado al idioma coreano; la ficha no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en ninguna de las etapas. La metodologia Heretic (`p-e-w/heretic`) se cita como referencia metodologica, sin detallar hiperparametros.

La contribucion tecnica de este repositorio concreto es el empaquetado: el pack original `Qwen4-35B-A3B-Heretic-v3-KO-Gate-NVFP4-Q8.basalt` (45.698.729.794 bytes) se amplia en modo append con una seccion `dflash2` de 549.472.768 bytes y una entrada `meta.dflash2`, sin mover ni modificar las secciones existentes (pesos, tokenizador, torre de vision, borrador MTP `mtp/*`, `hc8`, `gguf`). El borrador DFlash2 es un modelo auxiliar de 5 capas con atencion GQA de ventana deslizante (2048), hidden size 2048, 16 cabezas de consulta y 2 de clave/valor, dimension de cabeza 128, intermediate size 6144, block size 8, selector de rank 256 y top-k 16, y toma las salidas de las capas 19, 23, 27, 31 y 35 del modelo objetivo (40 capas, vocabulario 248.320). Su funcion es alimentar la decodificacion especulativa del motor Basalt.

La validacion realizada por el autor se limita a comprobaciones de integridad: conversion con `tools/convert/convert.py --drafter ... --into ... --undo-dir ...`, verificacion de SHA-256 de las secciones `dflash2` y `meta`, y comprobacion de que los 81 tensores del borrador coinciden en tamano y anchos objetivo (hidden 2048, vocab 248320, 40 capas). Se conserva una copia de seguridad undo. No se ejecutaron pruebas de calidad de generacion ni de velocidad.

## Capacidades

- Generacion de texto en coreano, idioma declarado en la ficha.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, sin evaluacion publicada en este repositorio.
- Capacidad multimodal: el pack incluye el torre de vision del modelo original, aunque la configuracion de ejemplo de Basalt la desactiva (`"vision": "off"`).
- Decodificacion especulativa con dos borradores seleccionables: DFlash2 (`"drafter": "dflash2"`, por defecto en una sola GPU o en modo peer) y MTP (`"drafter": "mtp"`, por defecto en modo `split`); `"spec": 0` desactiva el borrado.
- Soporte de cuantizacion mixta NVFP4/Q8_0 para reducir huella de memoria en expertos enrutados.
- Soporte de KV cache en int8 (`"kv": "int8"` en la configuracion de ejemplo).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otros idiomas distintos del coreano.

## Casos de uso

- Servicio de generacion de texto en coreano con Basalt: el pack esta listo para arrancar con `bin/basalt serve --config basalt_config.json`, con el modelo cargado desde un unico fichero `.basalt` y `max-context` configurable (4096 en el ejemplo), lo que simplifica el despliegue en entornos con un solo fichero de pesos.
- Inferencia en una sola GPU con decodificacion especulativa: al estar DFlash2 habilitado por defecto en configuracion de GPU unica, se puede reducir la latencia por token en generacion autoregresiva sin cambiar el modelo objetivo, usando `"spec": 8` como valor de referencia del autor.
- Despliegue con reparto entre GPUs: en modo `split`, el motor usa el borrador MTP incluido en el pack, de modo que el mismo artefacto sirve tanto para un nodo con una GPU como para configuraciones con varias GPU.
- Evaluacion de cuantizacion mixta NVFP4/Q8_0: util para equipos que quieran medir el impacto de cuantizar expertos enrutados a NVFP4 manteniendo matrices densas en Q8_0 en tareas coreanas, siempre que anadan sus propias mediciones (el repositorio no las aporta).
- Integracion de vision opcional: activando `"vision"` en la configuracion de Basalt se puede usar el torre de vision heredado del modelo base para tareas de imagen-texto, aunque no hay documentacion de rendimiento en este pack.
- Base para experimentos de decodificacion especulativa: el pack permite comparar DFlash2 frente a MTP sobre el mismo modelo objetivo cambiando solo la clave `drafter`, lo que resulta util en investigacion de sistemas de inferencia.
- Prototipado de asistentes en coreano con contexto moderado: con 4096 tokens en la configuracion de ejemplo, encaja en escenarios de chat de una o varias vueltas y resumen de documentos cortos, no en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha realizado benchmarks de calidad de generacion ni de velocidad en este repositorio; las unicas cifras verificadas son de integridad y tamano (46.258.678.264 bytes totales, seccion `dflash2` de 549.472.768 bytes, 81 tensores).

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 43,08 GiB (46,26 GB), por lo que la carga completa requiere del orden de 44-48 GiB de VRAM solo para pesos, mas la KV cache en int8 y las activaciones; con `max-context` de 4096 la KV cache es moderada pero no se publica cifra exacta.
- GPU recomendadas: no hay recomendaciones del autor; por tamano de pesos, encajan GPU de 48 GB o mas (A6000, L40S, A100 80 GB, H100) o configuraciones multi-GPU con `split`.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 GB con la configuracion NVFP4/Q8_0 completa; el pack incluye seccion `gguf` heredada, pero no se documenta el tamano ni la cuantizacion de esa seccion, por lo que no se puede confirmar su encaje en GPU de consumo.
- Opciones de despliegue: Basalt v0.8.0 o superior (unico motor documentado, con `bin/basalt serve` y `bin\basalt.exe` en Windows); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el borrador DFlash2 (block size 8, `"spec": 8`) esta pensado para acelerar la generacion, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Essid/Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt-DFlash2Pack | 35B totales / 3B activos | No disponible (ejemplo: 4096) | Basalt `.basalt` (NVFP4 + Q8_0) | Apache-2.0 | Pack con doble borrador DFlash2 y MTP |
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt | 35B totales / 3B activos | No disponible | Basalt `.basalt` | Apache-2.0 | Pack original sin seccion `dflash2` (45,70 GB) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Pesos originales | Apache-2.0 | Modelo base de Qwen Team, sin ajuste coreano ni Heretic |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador auxiliar (5 capas) | Ventana deslizante 2048 | Pesos del borrador | Apache-2.0 | Solo el borrador especulativo, no el modelo completo |

## Limitaciones y advertencias

- El autor declara que el modelo se ofrece solo con fines de investigacion, aunque la licencia del repositorio es Apache-2.0; conviene revisar esa discrepancia antes de un uso comercial.
- No hay benchmarks de calidad ni de velocidad: el rendimiento real del pack frente al original no esta medido.
- El pack es un artefacto de terceros con 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- El modelo esta ajustado al coreano (`ko`); el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion no evaluado; no se aportan datos de ajuste por preferencias (RLHF/DPO) ni de filtrado de seguridad.
- La cuantizacion NVFP4 en expertos y Q8_0 en matrices densas puede degradar la calidad respecto al checkpoint original; no se cuantifica esa perdida.
- La configuracion de ejemplo limita el contexto a 4096 tokens, muy por debajo de lo habitual en modelos de esta familia; el contexto maximo real no se documenta.
- DFlash2 solo funciona en GPU unica o modo peer; en modo `split` se usa MTP, lo que cambia el comportamiento segun el despliegue.
- La seccion `gguf` heredada no esta descrita en la ficha; no se puede asumir su cuantizacion ni su compatibilidad con llama.cpp.
- La fecha de creacion del repositorio (2026-12-17) y el nombre del modelo base deben verificarse en el origen antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Essid/Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt-DFlash2Pack
- Modelo base del pack: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Metodologia Heretic: https://github.com/p-e-w/heretic
