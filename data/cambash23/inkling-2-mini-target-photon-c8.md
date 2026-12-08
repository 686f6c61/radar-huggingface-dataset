# cambash23/Inkling-2-Mini-Target-PHOTON-C8

## Resumen

Inkling-2-Mini Target-PHOTON (C=8) es un sidecar compacto de compresión de KV cache publicado por el usuario cambash23 en Hugging Face. No se trata de un modelo de lenguaje completo, sino de un fichero auxiliar de 6,13 MiB en formato propietario TFINKPH1 que contiene los pesos destilados de un pooler neuronal por cabeza de atención, diseñado para habilitar compresión INT8 opcional de la KV cache sobre el modelo base Morrowmake/Inkling-2-Mini-FITQ-4.70bpw-Morrowmake (26,4B parámetros).

El componente implementa una variante de la técnica PHOTON descrita en el paper arXiv:2512.20687, aplicada al runtime TensorFold sobre GPUs con arquitectura sm_80 (A100 y equivalentes). Su función es reducir el consumo de memoria de la KV cache durante la inferencia de contexto largo, manteniendo en el perfil "lossless" una equivalencia bit-exacta con la inferencia sin compresión según los datos declarados por el autor.

La relevancia del artefacto radica en que permite servir contextos de hasta 256K y 1M de tokens con un consumo de memoria notablemente menor y un throughput agregado superior, sin necesidad de reentrenar ni modificar los pesos del modelo base, que permanecen congelados al 100%. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de compresion KV cache: pooler MLP por cabeza (256 → 64 → 2, SiLU) con proyecciones residuales W_k y W_v |
| Parametros totales | 6.422.528 bytes (6,13 MiB) en 64 cabezas; el modelo base tiene 26,4B parametros congelados |
| Parametros activos | no disponible (no es un modelo MoE; el sidecar no es un modelo generativo) |
| Longitud de contexto | Hasta 256K y 1M tokens en el modelo base, segun los escenarios medidos por el autor |
| Tipos de cuantizacion | INT8 con STE QAT para el sidecar; el modelo base se distribuye en FITQ 4.70 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | TFINKPH1 (fichero `inkling2_mini_target_photon_c8.tpkv`, cabecera de 64 B, stride por cabeza de 100.352 B) |

## Arquitectura y entrenamiento

El sidecar contiene 64 módulos MlpPooler, uno por cada cabeza KV global del modelo base. Cada pooler es una red MLP de dos capas (256 → 64 → 2) con activación SiLU que actúa como scorer de saliencia, acompañada de un sesgo por posición (`pos[16,2]`) y proyecciones residuales W_k y W_v. La cabecera TFINKPH1 define `chunk_size=8`, `w_loc=1024`, `sink_tokens=64`, `n_heads=64` y una máscara de cabeceras por defecto `0x0000ff00ff00ff00` (visitas `0x2a`, perfil lossless).

El entrenamiento se realizó por destilación con `beta = log(8)` fijo y cuantización INT8 con straight-through estimator (STE QAT) sobre secuencias multidominio: código, documentación, trazas de tool calling y tareas de recuperación tipo needle. La innovación principal es que un único fichero de 6,13 MiB permite seleccionar en tiempo de ejecución entre dos perfiles mediante la variable `TF_INKLING2_TARGET_PHOTON_PROFILE` (o `TARGET_PHOTON=lossless|balanced` en la receta), sin tocar los pesos del modelo base.

## Capacidades

- Compresión selectiva de KV cache INT8 sobre el modelo base Inkling-2-Mini, con dos perfiles conmutables en runtime.
- Perfil `lossless`: comprime 3 de 8 visitas globales (cabezas g1, g3, g5) manteniendo equivalencia bit-exacta declarada por el autor.
- Perfil `balanced`: comprime 4 de 8 visitas (g2, g3, g5, g6) con mayor ahorro de memoria a costa de una ligera pérdida en la puerta de prefijo compartido.
- Reducción del footprint de KV cache en streaming a 256K de 4.667 MiB a 3.327 MiB (lossless) o 2.880 MiB (balanced).
- Aumento del número máximo de streams concurrentes: de 8 a 12 (lossless) o 15 (balanced) con 64 GB de VRAM a 256K de contexto.
- Aumento del throughput agregado de decodificación: de 303,8 tok/s a 518,4 tok/s (lossless) o 580,8 tok/s (balanced).
- Reducción del TTFT a 240K: de 50,80 s a 47,38 s (lossless) o 44,76 s (balanced).
- Soporte de recuperación needle a 915K tokens en vivo bajo el perfil lossless, según los datos del autor.
- No incorpora generación de texto, visión, audio ni tool calling propios: esas capacidades dependen del modelo base.

## Casos de uso

- Servicio de contextos largos en producción: desplegar Inkling-2-Mini con ventanas de 256K tokens reduciendo el consumo de KV cache un 40% (perfil lossless) o un 62% (balanced), lo que permite alojar más secuencias concurrentes por GPU.
- Atención al cliente con historial extenso: mantener conversaciones multi-turno con documentos y trazas previas en contexto sin agotar la VRAM, gracias al aumento de streams simultáneos de 8 a 15 en el perfil balanced.
- Procesamiento de documentación técnica: ingerir repositorios o manuales completos en una sola ventana de 256K con recuperación fiable de pasajes (needle retrieval validado a 915K en el perfil lossless).
- Pipelines de agentes con trazas de tool calling: el sidecar fue destilado sobre trazas de herramientas, por lo que el perfil balanced mantiene 2/2 pruebas de tool en la puerta de prefijo compartido según el autor.
- Evaluación comparativa de estrategias de compresión KV: usar los dos perfiles conmutables para medir el impacto de la compresión en latencia, throughput y calidad sobre el mismo checkpoint base.
- Inferencia de bajo coste en A100: aprovechar la reducción de TTFT (hasta un 11,9% en balanced) en cargas interactivas donde el tiempo hasta el primer token es crítico.
- Investigación en compresión de atención: reutilizar el formato TFINKPH1 y los pesos destilados como referencia para reproducir o extender la técnica PHOTON en otros modelos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (modelo base Inkling-2-Mini, GPU sm_80, 64 GB de VRAM):

| Metrica | off (stock) | lossless | balanced |
|---|---:|---:|---:|
| Visitas globales comprimidas (C=8) | 0 / 8 | 3 / 8 | 4 / 8 |
| Stream @ 256K | 4.667 MiB | 3.327 MiB (1,40×) | 2.880 MiB (1,62×) |
| Max streams @ 256K (64 GB) | 8 | 12 (+50%) | 15 (+88%) |
| Max streams @ 1M (64 GB) | 2 | 3 (+50%) | 4 (2,0×) |
| Decodificacion agregada pico (37K/stream) | 303,8 tok/s | 518,4 tok/s (1,71×) | 580,8 tok/s (1,91×) |
| TTFT @ 240K | 50,80 s | 47,38 s (-6,7%) | 44,76 s (-11,9%) |
| Equivalencia <= 1.024 tokens | 24 / 24 | 24 / 24 (bit-exact) | 24 / 24 (bit-exact) |
| Puerta prefijo compartido @ 248K | 31 / 31 (100%) | 31 / 31 (100%) | 29 / 31 (93,5%) |

No se han publicado resultados de benchmarks en la informacion disponible sobre MMLU, HumanEval, GSM8K u otras tareas de evaluación del modelo base en esta ficha.

## Requisitos de hardware

- GPU con arquitectura sm_80 o superior: el sidecar está diseñado para TensorFold en sm_80 (A100 y equivalentes); no se declara compatibilidad con sm_75, sm_86 o sm_89.
- VRAM: los escenarios del autor asumen 64 GB de VRAM; con el perfil lossless caben 12 streams a 256K y 3 a 1M; con balanced, 15 y 4 respectivamente.
- En GPUs consumer (RTX 4090, 24 GB) no se documenta soporte: el modelo base de 26,4B en FITQ 4.70 bpw ya excede esa VRAM y el sidecar requiere sm_80.
- Opciones de despliegue: exclusivamente el runtime TensorFold con la variable `TF_INKLING2_TARGET_PHOTON_PROFILE`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 44,76 a 50,80 s a 240K según perfil; decodificación agregada de 303,8 a 580,8 tok/s con 37K por stream.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Funcion | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini Target-PHOTON C=8 | Sidecar de compresion KV | 6,13 MiB | Compresion INT8 de KV cache en TensorFold | Apache-2.0 |
| Morrowmake/Inkling-2-Mini-FITQ-4.70bpw | Modelo base cuantizado | 26,4B parametros | Generacion de texto | no disponible |
| PHOTON (arXiv:2512.20687) | Metodo de investigacion | no aplica | Compresion de KV cache | no disponible |

No se dispone de datos publicados de otros sidecars de compresión KV comparables en la información proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo generativo: sin el modelo base Morrowmake/Inkling-2-Mini-FITQ-4.70bpw no produce ninguna salida.
- Dependencia estricta del runtime TensorFold y de GPUs sm_80; no hay soporte documentado para otros backends ni arquitecturas.
- El perfil balanced degrada la puerta de prefijo compartido a 29/31 (93,5%), por lo que no es bit-exacto en todos los escenarios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de los resultados declarados.
- Los benchmarks de la model card son mediciones del propio autor; no se han replicado externamente.
- No se declaran idiomas soportados ni evaluación de sesgos o alucinación del modelo base en esta ficha.
- El identificador de arXiv (2512.20687) corresponde a un preprint; conviene verificar su estado de revisión antes de basar decisiones de producción en él.
- El tamaño del repo figura como 0,0 GB pese a declararse un fichero de 6,13 MiB, lo que puede indicar metadatos incompletos en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/cambash23/Inkling-2-Mini-Target-PHOTON-C8
- Modelo base: https://huggingface.co/Morrowmake/Inkling-2-Mini-FITQ-4.70bpw-Morrowmake
- Paper PHOTON: https://arxiv.org/abs/2512.20687
