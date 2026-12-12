# mlx-community/ACE-Music-V1-Flash-8bit

## Resumen

ACE Music v1 Flash es un modelo generativo de musica y canciones a partir de texto, desarrollado por TimeDomain, Inc. y distribuido a traves de acemusic.ai. Esta ficha concreta, `mlx-community/ACE-Music-V1-Flash-8bit`, es una conversion no oficial realizada por la comunidad MLX para Apple Silicon, en la que el modelo de lenguaje interno se ha cuantizado a 8 bits una sola vez, en lugar de cuantizarlo en cada carga como hace el programa oficial `acemusic`.

El modelo base combina un modelo de lenguaje derivado de Qwen3.5-2B-Base con un drafter DSpark, un componente DiT y un decoder de audio, y produce canciones completas con letra, estructura por secciones (verso, estribillo) y audio WAV estéreo a 48 kHz. El titulo del trabajo asociado, "Loop Is All You Need for SOTA Music Generation", sugiere que la innovacion principal reside en una arquitectura de capas en bucle o looped layout sobre el modelo de lenguaje.

La relevancia de esta variante es practica: reduce la descarga del modelo de lenguaje de 3,93 GB en BF16 a 2,11 GB en 8 bits y el total cargado en Mac de 13,7 GB a 11,9 GB, manteniendo canciones bit a bit identicas para la misma semilla y prompt. Esta pensada para ejecutarse localmente en equipos Apple Silicon mediante la libreria MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje derivado de Qwen3.5-2B-Base (24 capas fisicas antes de expandirse al looped layout) + drafter DSpark + DiT + decoder de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (afin, group size 64, via `nn.quantize` de MLX); existe variante 4 bits |
| Idiomas soportados | en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ACE Music v1 Flash Community License Agreement (con Acceptable Use Policy, Exhibit A) |
| Formato de pesos | safetensors (MLX), modelo de lenguaje en 8 bits; drafter, DiT y decoder en BF16 sin cuantizar |

## Arquitectura y entrenamiento

El modelo base es una arquitectura compuesta por cuatro modulos: un modelo de lenguaje (`lm/`), un drafter DSpark (`drafter/`), un modulo DiT (`dit/`) y un decoder de audio (`decoder/`). El modelo de lenguaje parte de Qwen3.5-2B-Base, con 24 capas fisicas que `acemusic` expande en un layout en bucle; el articulo asociado se titula "Loop Is All You Need for SOTA Music Generation", lo que apunta a que ese esquema de capas repetidas es el mecanismo central para la generacion musical. El drafter DSpark actua como mecanismo de decodificacion especulativa para acelerar la generacion de tokens musicales.

Esta conversion concreta no entrena nada: cuantiza el modelo de lenguaje stock de mlx-lm (Qwen3.5) a 8 bits con la misma llamada `nn.quantize` que ejecuta `acemusic` (afin, group size 64) y copia sin cambios el drafter, el DiT, el decoder y el `config.json` de nivel superior. La validacion realizada por el autor de la conversion comprobo que los 924 parametros del modelo de lenguaje coinciden con los del folder oficial cuantizado en carga, que los logits de una pasada forward son iguales y que una cancion generada con el mismo prompt y semilla produce los mismos 739 tokens musicales y un WAV byte a byte identico de 29,6 s. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de musica y canciones completas a partir de una descripcion textual (caption) y una letra con estructura por secciones.
- Control de duracion de la pista mediante el parametro `--duration` (el ejemplo documentado genera 30 s).
- Control de semilla (`--seed`) para reproducibilidad de la generacion.
- Salida de audio WAV estereo a 48 kHz.
- Soporte de letras estructuradas con etiquetas de seccion tipo `[verse]` y `[chorus]`.
- Generacion multilingue: la lista de idiomas soportados incluye 30 lenguas, entre ellas espanol, ingles, chino, japones, coreano, portugues, frances, aleman, ruso, italiano, hindi, arabe y varias lenguas europeas y asiaticas.
- Decodificacion especulativa mediante el drafter DSpark, que puede desactivarse con `--draft-text 0 --draft-music 0`.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento explicito.

## Casos de uso

- Prototipado musical local en Mac: un compositor puede generar bocetos de 30 s con una caption y una letra estructurada usando `python -m acemusic.generate`, sin depender de servicios en la nube, gracias a que el modelo completo cabe en 11,9 GB en un equipo Apple Silicon.
- Generacion de jingles y cortinillas: la capacidad de fijar duracion y semilla permite reproducir exactamente una misma pieza para integrarla en un pipeline de produccion de audio para video o podcasts.
- Maquetas de canciones con letra: el soporte de secciones `[verse]` y `[chorus]` permite iterar sobre la estructura de una cancion antes de la produccion final.
- Experimentacion en investigacion musical: al ser una conversion reproducible y verificada bit a bit frente al modelo oficial, sirve para comparar el impacto de la cuantizacion 8 bits frente a BF16 en tareas de generacion musical.
- Generacion multilingue de contenido musical: la cobertura de 30 idiomas permite crear canciones en lenguas distintas para campanas de marketing regionalizadas, siempre que se respete la licencia.
- Despliegue como servicio local: el programa `acemusic` permite arrancar un servicio (`acemusic service start --backend mlx --bits 8`), util para integrar la generacion musical en una aplicacion de escritorio o un flujo interno.
- Educacion y demos: el bajo consumo de memoria del modelo de lenguaje en 8 bits (2,13 GiB en pico sin drafting) facilita su uso en talleres y demostraciones sobre Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es de equivalencia funcional: 924 parametros identicos, logits identicos en una pasada forward y una cancion de 29,6 s byte a byte identica (739 tokens musicales) frente al folder oficial cuantizado en carga.

Datos de rendimiento y memoria documentados por el autor de la conversion:

| Metrica | Este repo (8 bits) | Folder oficial (BF16, cuantizado en carga) |
|---|---|---|
| Modelo de lenguaje (`lm/`) | 2,11 GB, 8 bits | 3,93 GB, BF16 |
| Total cargado en Mac (`lm`, `drafter`, `dit`, `decoder`) | 11,9 GB | 13,7 GB |
| Pico de memoria en carga por defecto | 6,47 GiB | 6,47 GiB |
| Pico del modelo de lenguaje sin drafting | 2,13 GiB | 4,23 GiB |
| Tiempo de carga | ~2 s | ~2 s |
| Cancion con mismo prompt y semilla | bit-identica | referencia |

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (MLX); no es ejecutable en GPU NVIDIA ni en CPU x86 con este formato.
- Memoria unificada estimada: unos 11,9 GB para cargar todos los componentes; pico de 6,47 GiB durante la carga por defecto y 2,13 GiB en pico para el modelo de lenguaje solo si se desactiva el drafting.
- Equipo de referencia de la validacion: Apple M4 Pro con 64 GB de memoria unificada.
- Cabe en equipos consumer Apple Silicon con al menos 16 GB de memoria unificada en configuracion basica, aunque el margen es ajustado; 24 GB o mas es recomendable para trabajar con holgura.
- Despliegue: programa oficial `acemusic` con extra MLX (`uv sync --extra mlx`), invocable como CLI (`python -m acemusic.generate`) o como servicio (`acemusic service start --backend mlx --bits 8`).
- Versiones probadas: MLX 0.32.5, mlx-lm 0.32.2, mlx-dspark 0.21.3, `acemusic` en el commit `54cc099`.
- Latencia y throughput: no disponibles; solo se documenta un tiempo de carga de aproximadamente 2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Music-V1-Flash-8bit (esta ficha) | no disponible (LM derivado de Qwen3.5-2B) | no disponible | safetensors MLX 8 bits | ACE Music v1 Flash Community License | Hugging Face, conversion no oficial |
| ACE-Music-V1-Flash-4bit | no disponible (mismo base) | no disponible | safetensors MLX 4 bits | ACE Music v1 Flash Community License | Hugging Face, conversion no oficial |
| ACE-Music/ACE-Music-V1-Flash (oficial) | no disponible (LM derivado de Qwen3.5-2B) | no disponible | BF16 | ACE Music v1 Flash Community License | Hugging Face, oficial |

No se dispone de datos de rendimiento comparado con otros modelos de generacion musical en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Conversion no oficial: no esta hecha, respaldada ni validada por ACE Music ni por TimeDomain, Inc.
- Licencia restrictiva: el uso comercial exige mostrar "ACE Music" enlazado a https://acemusic.ai (seccion 3) y ofrecer generacion musical como servicio requiere una licencia adicional de ACE Music (seccion 4.3).
- Los pesos derivados se distribuyen bajo la misma ACE Music v1 Flash Community License, con su Acceptable Use Policy (Exhibit A); el modelo de lenguaje subyacente deriva de Qwen3.5-2B-Base bajo Apache 2.0.
- Solo Apple Silicon: al usar MLX, no es portable a otras plataformas sin reconversion.
- Obligatorio pasar `--bits 8`: con otro valor el modelo de lenguaje sigue en 8 bits, pero `acemusic` reportaria y usaria otro ancho para el drafter, lo que puede alterar el comportamiento.
- Reproducibilidad fragil entre versiones: los kernels de cuantizacion de MLX pueden cambiar entre releases, por lo que otra version de MLX podria no reproducir exactamente los mismos bytes.
- El drafter, el DiT y el decoder no se pueden pre-cuantizar sin modificar `acemusic`, ya que su loader lee solo el drafter en BF16.
- Riesgo de sesgos y alucinacion en el contenido generado (letras, estilo musical) no documentado en la informacion disponible.
- No se documentan limitaciones de contexto ni de calidad por idioma; la lista de 30 idiomas no garantiza el mismo rendimiento en todos ellos.
- El comando de servicio (`acemusic service start`) no fue probado por el autor de la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/ACE-Music-V1-Flash-8bit
- Modelo base oficial: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Variante 4 bits: https://huggingface.co/mlx-community/ACE-Music-V1-Flash-4bit
- Repositorio GitHub de acemusic: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Guia de instalacion: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Sitio web del proyecto: https://acemusic.ai
