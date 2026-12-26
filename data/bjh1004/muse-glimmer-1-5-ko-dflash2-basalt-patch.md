# bjh1004/Muse-Glimmer-1.5-KO-DFlash2-Basalt-Patch

## Resumen

Muse-Glimmer-1.5-KO-DFlash2-Basalt-Patch es un parche de decodificacion especulativa desarrollado por bjh1004 que mejora la velocidad de generacion de texto en coreano sobre el modelo objetivo Muse-Glimmer-1.5-30B. El modelo base de 30.000 millones de parametros no se modifica en absoluto: el parche sustituye unicamente el drafter DFlash2 oficial por una version destilada especificamente para coreano, manteniendo la salida identica (lossless) y preservando el rendimiento en ingles y en tool calling.

El problema que resuelve es concreto: la prosa en coreano es notablemente mas lenta que el ingles o el codigo porque el drafter DFlash2 oficial tiene una tasa de aceptacion de tokens muy baja en coreano. El autor destilo los 5 bloques del drafter DFlash2 para coreano, logrando mejoras de entre el 16,2 % y el 24,4 % en tokens por segundo segun el escenario, sobre Basalt v0.11.0 y DGX Spark (GB10).

Es relevante porque demuestra una tecnica practica de optimizacion por idioma en pipelines de decodificacion especulativa sin reentrenar el modelo objetivo ni degradar otras capacidades. Se distribuye en dos formatos: un parche `.df2patch` de 1,43 GiB para usuarios de Basalt (sin GPU ni dependencias pip, solo Python 3) y un delta LoRA en BF16 de unos 149 MB que se fusiona en una carpeta de drafter DFlash2 en formato safetensors para vLLM, SGLang o Strata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parche de drafter de decodificacion especulativa DFlash2 (5 bloques) sobre modelo objetivo Muse-Glimmer-1.5-30B |
| Parametros totales | No disponible para el drafter; el modelo objetivo tiene 30.000 millones (segun el nombre del modelo) |
| Parametros activos | No disponible (no se indica que el objetivo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Parche aplicable a packs STQ 3.00bpw y NVFP4; delta LoRA en BF16 |
| Idiomas soportados | Coreano (ko) y ingles (en) |
| Licencia | No disponible |
| Formato de pesos | `.df2patch` (Basalt, 1,43 GiB) y `.safetensors` (delta LoRA BF16, ~149 MB) |

## Arquitectura y entrenamiento

El componente entrenado es el drafter DFlash2, un modelo auxiliar de 5 bloques empleado en decodificacion especulativa junto al modelo objetivo Muse-Glimmer-1.5-30B. El autor lo destilo especificamente para coreano para elevar la longitud de aceptacion de tokens (acceptance length) en prosa coreana, manteniendo intacta la distribucion del modelo objetivo, de ahi la garantia de salida lossless. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de destilacion ni si se emplearon tecnicas como RLHF o DPO.

El parche tiene dos variantes tecnicas: la variante Basalt es un diff `.df2patch` que se aplica sobre packs `.basalt` existentes (STQ, NVFP4, Heretic) con un script en Python 3 de biblioteca estandar que tarda unos 30 segundos en CPU; la variante HuggingFace es un delta LoRA/norm en BF16 que se fusiona con `apply_hf_dflash2.py` en la carpeta del drafter DFlash2 oficial. El despliegue recomendado en Basalt usa `--kv int8 --spec 16`, `BASALT_TSUBAME_REPLAY=1`, `BASALT_TSUBAME_SCALE=2.5` y un vocabulario de drafter especifico (`museglimmer-dflash2-ko-en.txt`). El autor senala que, dado que la longitud de aceptacion del drafter mejora sustancialmente, se espera una ganancia superior al 15 % en prosa coreana tambien en otras GPU y cuantizaciones, aunque solo se han medido sobre DGX Spark.

## Capacidades

- Generacion de texto en coreano e ingles con velocidad mejorada en prosa coreana (entre +16,2 % y +24,4 % segun escenario).
- Decodificacion especulativa lossless: los pesos del modelo objetivo de 30.000 millones no se tocan, la salida no cambia.
- Tool calling: no se observa regresion (127,25 frente a 129,16 tok/s en OpenCode Tool Calling, con coincidencia identica de herramienta).
- Razonamiento en modo thinking en ingles: sin regresion (-0,8 % en el benchmark de thinking en ingles).
- Generacion de codigo en ingles: mejora del 5,0 % en NVFP4-Uncensored (sin significancia estadistica clara: intervalo [-0,88, +6,52]).
- Compatibilidad multiplataforma: Basalt en Linux, macOS y Windows (PowerShell), y DFlash2 en vLLM, SGLang y Strata mediante safetensors.
- Aplicable a cuantizaciones STQ 3.00bpw y NVFP4 (incluido NVFP4-Uncensored Heretic).

## Casos de uso

- Aceleracion de asistentes conversacionales en coreano: el parche reduce la latencia percibida en prosa coreana en mas de un 20 % en los benchmarks publicados, lo que mejora la experiencia en aplicaciones de chat multi-turno sin cambiar las respuestas del modelo objetivo.
- Generacion de documentos y ensayos en coreano: en el escenario de ensayos reales de 500 y 1500 tokens se registra un +24,4 % (31,27 frente a 25,15 tok/s), adecuado para pipelines de redaccion o resumen de contenido extenso.
- Atencion al cliente automatizada en coreano: al ser lossless y no degradar el tool calling, se puede desplegar sobre un pipeline existente de Muse-Glimmer-1.5-30B en Basalt sin revalidar las respuestas del modelo, solo ganando latencia.
- Despliegue en hardware de memoria limitada (DGX Spark GB10): el parche se aplica con unos 30 segundos de CPU y sin GPU ni dependencias pip, lo que facilita actualizar packs `.basalt` ya desplegados en produccion.
- Pipelines de codigo y agentes con tool calling: la ausencia de regresion en OpenCode (127,25 tok/s) y la mejora del 5,0 % en codigo ingles permiten adoptar el parche en flujos de generacion de codigo con funcion de llamada a herramientas sin penalizar la velocidad.
- Integracion en motores de servicio (vLLM, SGLang, Strata): el delta LoRA safetensors se fusiona en la carpeta del drafter DFlash2 oficial y permite beneficiarse de la mejora desde infraestructura ya estandarizada con esos motores.
- Evaluacion comparativa en investigacion: sirve como ejemplo reproducible de destilacion de drafters por idioma en decodificacion especulativa, con benchmarks ABBA y verificacion de integridad por SHA256.

## Benchmarks y rendimiento

Datos publicados por el autor en DGX Spark (GB10), Basalt v0.11.0, `--spec 16 --kv int8`, `BASALT_TSUBAME_SCALE=2.5`:

| Pack objetivo | Categoria | Stock (tok/s) | KO-DFlash2 v1 (tok/s) | Mejora (IC 95 %) |
|---|---|---:|---:|---|
| STQ 3.00bpw (Uncensored) | Prosa coreana ciega (`test24`, 2x) | 28,46 (t=2.0: 27,83) | 35,35 | +24,2 % [5,53, 8,36] (vs t=2.0: +27,0 %) |
| STQ 3.00bpw (Uncensored) | Prosa coreana nueva no vista (n=12) | 26,43 | 31,88 | +20,6 % [4,34, 6,49] |
| STQ 3.00bpw (Uncensored) | Ensayos coreanos reales 500/1500 tok | 25,15 | 31,27 | +24,4 % [5,60, 6,65] |
| STQ 3.00bpw (Uncensored) | Tool calling OpenCode (n=8) | 129,16 | 127,25 | -1,5 % (sin regresion) |
| STQ 3.00bpw (Uncensored) | Thinking en ingles nuevo (n=12) | 58,92 | 58,46 | -0,8 % (sin regresion) |
| NVFP4-Uncensored (Heretic) | Prosa coreana ciega (ABBA) | 26,82 | 31,17 | +16,2 % [3,31, 5,59] |
| NVFP4-Uncensored (Heretic) | Codigo ingles ciego (ABBA) | 45,73 | 48,02 | +5,0 % [-0,88, 6,52] |

No se incluye comparacion frente a otros drafters de terceros ni resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El parche es un delta de drafter (1,43 GiB en `.df2patch`; ~149 MB en safetensors), no un modelo completo; la VRAM depende del modelo objetivo Muse-Glimmer-1.5-30B y de su cuantizacion.
- GPU recomendadas: los benchmarks se hicieron sobre DGX Spark (GB10). El autor espera ganancias similares (>15 %) en otras GPU y cuantizaciones, pero no se han publicado medidas.
- Cabe en GPU de consumo: no disponible de forma explicita; el requisito real viene del modelo objetivo de 30B cuantizado (STQ 3.00bpw o NVFP4), no del parche.
- Opciones de despliegue: Basalt v0.11.0 (packs `.basalt` con `--kv int8 --spec 16`), vLLM, SGLang y Strata mediante drafter DFlash2 en safetensors. La aplicacion del parche Basalt funciona en CPU con Python 3 en ~30 s, en Linux, macOS y Windows.
- Latencia y throughput medidos: entre 25 y 35 tok/s en prosa coreana y hasta ~127-129 tok/s en tool calling sobre DGX Spark GB10 (ver tabla de benchmarks). En otras plataformas no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento coreano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B con DFlash2 oficial (stock) | 30B (objetivo) | No disponible | 25,15-28,46 tok/s (baseline) | No disponible | Referencia del parche |
| Muse-Glimmer-1.5-KO-DFlash2 v1 (este parche) | Drafter 5 bloques sobre 30B | No disponible | 31,27-35,35 tok/s (+16 % a +24 %) | No disponible | Hugging Face y repositorios del autor |
| Otros drafters DFlash2 no especializados | No disponible | No disponible | No disponible | No disponible | No disponible |
| Drafters MTP independientes | No disponible | No disponible | No disponible | No disponible | No compatibles con este parche |

No se dispone de datos de otros parches de drafter especificos para coreano en la informacion proporcionada.

## Limitaciones y advertencias

- Solo aplica a configuraciones DFlash2: el README indica explicitamente que no es compatible con configuraciones MTP independientes.
- Los benchmarks publicados se limitan a DGX Spark (GB10) con Basalt v0.11.0: las ganancias en otras GPU y cuantizaciones son una expectativa del autor, no una medicion.
- Licencia no disponible: no se puede confirmar si se permite uso comercial sin consultar al autor.
- Rendimiento en tool calling y thinking en ingles ligeramente inferior (-1,5 % y -0,8 %, sin regresion significativa), por lo que no hay mejora en esos dominios.
- La mejora en codigo ingles sobre NVFP4 (+5,0 %) tiene un intervalo de confianza que incluye el cero ([-0,88, 6,52]); no debe considerarse significativa.
- Requiere configuracion especifica (variables `BASALT_TSUBAME_REPLAY`, `BASALT_TSUBAME_SCALE`, `--kv int8 --spec 16` y vocabulario de drafter ko-en) para reproducir los resultados.
- No se documentan sesgos, riesgo de alucinacion ni evaluaciones de seguridad del drafter por separado; al ser lossless, hereda las caracteristicas del modelo objetivo.
- Repo con 0 descargas y 0 likes en el momento de la consulta: proyecto reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bjh1004/Muse-Glimmer-1.5-KO-DFlash2-Basalt-Patch
- Archivos y sumas de verificacion: `SHA256SUMS.txt` en el repositorio anterior (verificar integridad antes de aplicar)
- Scripts: `apply_basalt_ko_dflash2.py` y `apply_hf_dflash2.py` (incluidos en el repositorio anterior)
- Documentacion adicional, paper o demo: no disponible en la informacion proporcionada.
