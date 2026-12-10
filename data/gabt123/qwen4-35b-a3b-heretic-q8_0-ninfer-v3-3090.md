# Gabt123/Qwen4-35B-A3B-Heretic-Q8_0-NInfer-V3-3090

## Resumen

Qwen4-35B-A3B-Heretic-Q8_0-NInfer-V3-3090 es un artefacto de inferencia empaquetado por Gabt123 para la linea `ninfer-3090`, derivado del modelo `synthetic0x/Qwen4-35B-A3B-Heretic`. Se trata de una variante del Qwen4 de 35.000 millones de parametros totales con arquitectura Mixture of Experts (MoE), de la que solo se activan aproximadamente 3.000 millones por token (de ahi el sufijo A3B). El modelo base incorpora una torre de vision, por lo que el pipeline declarado es image-text-to-text, y ha sido sometido a un proceso de "abliteration" (eliminacion de rechazos) mediante la implementacion `qwen4_moe` de la busqueda multiobjetivo de Heretic, que minimiza simultaneamente las negativas y la divergencia KL.

La relevancia de este checkpoint es fundamentalmente practica: empaqueta los pesos Q8_0 de un GGUF publicado (sin recuantizacion, copiando los bloques GGML tal cual) junto con la torre de vision del `mmproj` del mismo repositorio, en un formato propietario `.ninfer` que divide el artefacto en dos ficheros por superar los 32 GB. Ademas, externaliza la tabla PLE (n-gram) en un volumen separado de 21,8 GB que se lee bajo demanda desde SSD.

El modelo esta pensado para ejecutarse en una RTX 3090 (24 GB de VRAM, arquitectura sm_86) mediante residencia parcial en RAM: los expertos ocupan 38,5 GB en registros Q8_0, por lo que no caben enteros en la GPU y el motor mantiene parte en memoria anfitriona fijada (pinned). La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4ExpForCausalLM), con torre de vision; sin componente MTP ni DFlash2 |
| Parametros totales | 35.000 millones (aproximado, segun denominacion del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun sufijo A3B) |
| Longitud de contexto | 8.192 tokens (configuracion de validacion con `--max-context 8192`); contexto maximo nativo no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) para expertos; cache de atencion INT8 obligatoria (`--kv-dtype int8`) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor version 3) + volumen `.ninfer.ngram` separado; origen GGUF Q8_0 |
| Tamano del artefacto | 38.513.189.888 bytes (dos ficheros) + 21.845.827.584 bytes del volumen n-gram |
| Numero de bloques | 40 bloques en el GGUF de origen |
| Componentes | `text`, `vision` |
| Drafter MTP | Ausente (sin componente `mtp`, sin parametros `mtp/*`, sin bloque `nextn`) |
| Cache de atencion | INT8 (obligatoria) |
| Tabla PLE | Volumen n-gram externo de 21,8 GB, lectura bajo demanda desde SSD |
| Libreria | ninfer |
| Region | US |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE) de Qwen4, con 35.000 millones de parametros totales y unos 3.000 millones activos por token. El artefacto empaquetado conserva la arquitectura `Qwen4ExpForCausalLM` con dos componentes: el decodificador de texto y la torre de vision. No incluye drafter de decodificacion especulativa (MTP): el GGUF de origen tiene 40 bloques y carece de bloque `nextn` y de parametros `mtp/*`, por lo que no hay nada con lo que especular dentro del artefacto.

El entrenamiento original del Qwen4 no se detalla en la informacion disponible. Lo que si se documenta es el post-procesado: el checkpoint deriva de Heretic, la herramienta de abliteration de Philipp Emanuel Weidmann (p-e-w). Tras el archivado del repositorio original, synthetic0x construyo una implementacion dedicada `qwen4_moe` de la busqueda multiobjetivo de Pareto de Heretic, que minimiza conjuntamente las negativas (refusals) y la divergencia KL respecto al modelo original. El artefacto se construyo a partir de los pesos V1; el trabajo V2 posterior de synthetic0x es un LoRA DenseOnly separado de 1,30 MiB (`Qwen4-35B-A3B-Heretic-V2-DenseOnly.gguf`) que no esta fusionado en estos pesos.

Una particularidad tecnica del empaquetado es que el conversor ensancho exactamente un tensor, `blk.1.ple_conv1d.weight`, de BF16 a FP32, porque el cargador lo enlaza como `QType::FP32`. La tabla PLE se externaliza como volumen n-gram y el motor rechaza cualquier volumen cuyo cabecero o filas muestreadas no coincidan con la geometria registrada.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento multimodal image-text-to-text mediante la torre de vision incluida (aunque no se exercised en la validacion del autor).
- Generacion de codigo y matematicas (la validacion incluye el ejemplo aritmetico 17*23 -> 391).
- Modelo "abliterated" y "uncensored": se han eliminado los rechazos, por lo que responde a peticiones que el modelo original declinaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue local en RTX 3090 con residencia parcial en RAM: el artefacto esta disenado especificamente para la linea `ninfer-3090` (sm_86), con `--partial-ram-residency` y una cache de expertos ajustada a los 24 GB de la tarjeta, lo que permite servir un MoE de 35B en hardware de consumo.
- Generacion de texto sin filtros de rechazo: al ser un modelo abliterated, es adecuado para investigacion sobre alineacion, estudios de robustez frente a jailbreaks y analisis de comportamiento de modelos sin capa de rechazo.
- Procesamiento de imagenes y texto combinados: la torre de vision permite tareas de descripcion de imagenes, VQA o extraccion de informacion de documentos escaneados, aunque el autor no exercised la vision en la validacion.
- Razonamiento aritmetico y tareas de matematicas basicas: el ejemplo de validacion (17*23) sugiere uso en calculo y resolucion de problemas numericos.
- Atencion bilingue ingles-chino: util para traduccion, atencion al cliente o procesamiento de documentacion en esos dos idiomas.
- Investigacion sobre cuantizacion Q8_0 y rendimiento MoE: el artefacto documenta metricas de hit rate de cache de expertos (81,8% de 8.224 expertos enrutados) y tasas de promocion (347), utiles para estudiar el equilibrio VRAM/RAM en inferencia MoE.
- Servicio de inferencia con contexto de 8.192 tokens: suficiente para conversaciones multi-turno moderadas o analisis de documentos de tamano medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas funcionales de la validacion en una tarjeta Blackwell de 32 GB mediante JIT PTX del binario sm_86 (no en una sm_86 real), por lo que no constituyen rendimiento de 3090:

| Metrica | Valor |
|---|---|
| Arranque del motor | 46,4 s (warmup 32,5 s) |
| Prefill (31 tokens de prompt) | 0,84 s |
| Decodificacion (17 tokens generados) | 1,13 s (14,12 tok/s) |
| Hit rate de cache de expertos | 81,8% de 8.224 expertos enrutados |
| Promociones de expertos | 347 |
| VRAM: modelo / KV / workspace / cache expertos | 3,15 GiB / 0,14 GiB / 0,53 GiB / 23,4 GiB |
| VRAM libre tras carga | 3.631 MiB |
| Expertos en VRAM (cache 24 GB) | 7.529 de 10.240 (23,44 GiB) |

## Requisitos de hardware

- VRAM: con cache de expertos de 24 GB, el modelo ocupa 3,15 GiB, la KV 0,14 GiB, el workspace 0,53 GiB y la cache 23,4 GiB, dejando 3,6 GiB libres. Con cache de 14 GB, 4.231 expertos en VRAM y 21,2 GiB de slots en RAM.
- Almacenamiento: 38,5 GB para el artefacto mas 21,8 GB para el volumen n-gram; el volumen debe residir en SSD porque las filas se leen bajo demanda.
- GPU recomendada: RTX 3090 (24 GB, sm_86) es el objetivo de la linea. La validacion se realizo en una tarjeta Blackwell de 32 GB mediante JIT PTX del binario sm_86.
- No cabe integramente en GPU de consumo: los expertos suman 38,5 GB en Q8_0, por lo que es obligatorio `--partial-ram-residency`.
- RAM anfitriona: aproximadamente 21 GiB de slots con cache de 14 GB y unos 9 GiB con cache de 24 GB, en memoria fijada (pinned).
- Requisito de memlock: `ulimit -l unlimited` o `--ulimit memlock=-1` en Docker; con el limite por defecto de 0 el motor no arranca.
- Build requerida: `ninfer-3090` en revision `3ed9869e0` o posterior (incluye el fix de conversion `qwen4` de BF16 a FP32, PR #734, issue #720). Builds anteriores rechazan el artefacto al enlazar.
- Opciones de despliegue: exclusivamente `ninfer-serve` de la linea ninfer-3090; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,12 tok/s de decodificacion en la validacion (tarjeta de 32 GB, no 3090).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificables de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo se situa en la categoria de MoE de ~35B totales con ~3B activos, cuantizacion Q8_0 y despliegue en GPU de consumo mediante residencia parcial; los pesos originales proceden de `synthetic0x/Qwen4-35B-A3B-Heretic` (V1) y existe una variante V2 DenseOnly en LoRA separado de 1,30 MiB que no esta fusionada en este artefacto.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido que el modelo original declinaria; requiere supervision y filtros externos en produccion.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; al ser un modelo sin capa de rechazo, la verificacion de hechos debe hacerse externamente.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Contexto de validacion de 8.192 tokens; el maximo nativo no esta documentado.
- La vision no fue exercised en la validacion del autor, por lo que su funcionamiento no esta verificado.
- Dependencia estricta de la build `ninfer-3090` revision `3ed9869e0` o posterior; otras builds rechazan el artefacto.
- Requiere `--kv-dtype int8` obligatorio y `ulimit -l unlimited`; sin ello el motor no arranca.
- El volumen n-gram de 21,8 GB debe estar en SSD y coincidir con el cabecero y las filas muestreadas, o el motor lo rechaza.
- El artefacto se construyo sobre los pesos V1; la mejora V2 DenseOnly no esta incluida.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazos traslada al desplegador la responsabilidad sobre el contenido generado.
- Solo 26 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-Q8_0-NInfer-V3-3090
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Repositorio ninfer-3090: https://github.com/ashalliants/ninfer-3090
- PR #734 (fix de conversion qwen4): https://github.com/ashalliants/ninfer-3090/pull/734
- Issue #720: https://github.com/ashalliants/ninfer-3090/issues/720
