# Blaze-Workshop/MiMo-V2.6-Flash-MOPD-GGUF

## Resumen

MiMo-V2.6-Flash-MOPD-GGUF es una distribucion cuantizada en formato GGUF del modelo XiaomiMiMo/MiMo-V2.6-Flash-MOPD, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Xiaomi. El modelo original cuenta con 308.778.780.864 parametros totales (aproximadamente 309B) y 15B parametros activos por token, distribuidos en 48 capas y 256 expertos enrutados. Esta version GGUF ha sido producida por Blaze-Workshop / KineT-rex aplicando una estrategia de "cuantizacion quirurgica" que preserva a alta precision los componentes criticos de la arquitectura mientras comprime agresivamente las capas de expertos enrutados.

El modelo es multimodal (image-text-to-text), soporta tool calling y dispone de una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. La relevancia de esta distribucion radica en que hace viable ejecutar un modelo de ~309B parametros en sistemas con 96-128 GB de RAM mediante cuantizaciones IQ2_XXS e IQ2_S, manteniendo una divergencia KL calibrada y verificada frente al modelo base. Se publica bajo licencia MIT, lo que facilita su uso comercial.

La release incluye tres niveles de cuantizacion verificados (MXFP4-Surgical-Plus, IQ2_S-Surgical e IQ2_XXS-Surgical), junto con el proyector de vision en Q8_0, la cabeza MTP en Q8_0 y la matriz de importancia (imatrix) empleada en la calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 48 capas, 256 expertos enrutados, atencion con ventana deslizante (SWA) y capas de atencion global completa |
| Parametros totales | 308.778.780.864 (~309B) |
| Parametros activos | ~15B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean `-c 16384` y `-c 8192`) |
| Tipos de cuantizacion | MXFP4-Surgical-Plus, IQ2_S-Surgical, IQ2_XXS-Surgical; componentes auxiliares Q8_0 (mmproj, MTP), token_embd Q6_K, atencion/densa Q8_0, routers/norms F32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (11 shards por tier; mmproj y mtp en ficheros GGUF independientes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas y 256 expertos enrutados, del que se activan aproximadamente 15B parametros por token. La arquitectura combina capas de atencion con ventana deslizante (SWA) para la mayoria de capas con un conjunto de capas de atencion global completa (blk.5, 11, 17, 23, 29, 35, 41, 47). Incluye una cabeza de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa, y un proyector de vision para entrada multimodal. Los detalles sobre volumen de tokens de entrenamiento, composicion del dataset y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada.

La innovacion principal de esta distribucion es la cuantizacion quirurgica: en lugar de aplicar una compresion uniforme, se fijan a alta precision los componentes sensibles (embeddings en Q6_K, proyecciones de atencion y capa densa inicial en Q8_0, routers, attention sinks y normalizaciones en F32) y se preservan de forma bit-exacta en MXFP4 las 14 capas criticas (blk.1..4, las 8 capas de atencion global completa y blk.45, 46). Solo las 33 capas MoE de ventana deslizante se comprimen a IQ2_XXS o IQ2_S usando una matriz de importancia calibrada con WikiText-2, GSM8K y MBPP.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) verificado en pruebas de coherencia de tool calling.
- Tool calling / function calling con plantillas Jinja (`--jinja`).
- Capacidades multimodales de vision: entrada image-text-to-text mediante el proyector `mmproj-Q8_0`.
- Decodificacion especulativa mediante cabeza MTP (`mtp-Q8_0`).
- Razonamiento multi-paso orientado a agentes (soportado por el modo thinking y tool calling).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistencia conversacional multi-turno: el modelo puede mantener dialogos largos con tool calling activado, usando la plantilla Jinja y el modo thinking para tareas que requieren razonamiento intermedio.
- Automatizacion de agentes con herramientas: integrable en pipelines que requieren function calling, con la cabeza MTP acelerando la generacion en despliegues llama.cpp.
- Analisis de documentos con imagenes: mediante `llama-mtmd-cli` y el proyector de vision Q8_0 se pueden procesar capturas, diagramas o formularios junto con texto.
- Despliegue en estaciones de trabajo de 128 GB: el tier IQ2_S-Surgical (113,97 GiB) esta disenado para encajar en sistemas de 128 GB de RAM, permitiendo ejecutar un modelo de ~309B en hardware no especializado.
- Investigacion sobre cuantizacion: la publicacion de la imatrix y de los tres tiers con metricas KLD verificadas sirve como referencia para estudiar el impacto de la compresion selectiva en MoE.
- Evaluacion comparativa de calidad: los datos de perplejidad y KLD publicados permiten medir el deterioro de cada tier frente al base en tareas de generacion y tool calling.
- Generacion de codigo y matematicas: la imatrix se calibro con GSM8K y MBPP, por lo que el modelo esta orientado a preservar rendimiento en esas tareas.

## Benchmarks y rendimiento

| Metrica | MXFP4-Surgical-Plus (158,37 GiB) | IQ2_XXS-Surgical (101,59 GiB) |
|---|---|---|
| Perplejidad WikiText-2 | 3,7393 ± 0,09951 | No disponible (evaluado por KLD) |
| KLD media | 0,0000 (referencia) | 0,239798 ± 0,005951 |
| KLD mediana | 0,0000 (referencia) | 0,076579 |
| Same top-token | 100,0% | 82,307 ± 0,487% |
| Desplazamiento medio de probabilidad | 0,00% | -4,390 ± 0,200% (mediana -0,259%) |
| Prueba anti-bucle de tool calling | No disponible | PASS |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras tareas estandar.

## Requisitos de hardware

- VRAM/RAM estimada: IQ2_XXS-Surgical ~101,59 GiB; IQ2_S-Surgical ~113,97 GiB; MXFP4-Surgical-Plus ~158,37 GiB. Ademas, sumar ~1,46 GiB (mmproj) y ~2,22 GiB (MTP) si se usan vision y decodificacion especulativa.
- Sistemas objetivo: el tier IQ2_XXS encaja en maquinas de 96-128 GB de RAM; el IQ2_S en sistemas de 128 GB; el MXFP4 requiere aproximadamente 160 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, los tiers IQ2 no caben en GPUs consumer de 24 GB (RTX 4090) ni en A100 de 80 GB en una sola unidad; requeririan configuraciones multi-GPU o uso intensivo de CPU/RAM.
- Despliegue: llama.cpp (requiere soporte upstream de MiMo-V2.6, PRs #29257 y #29294). Ejemplos oficiales con `llama-cli` y `llama-mtmd-cli`. No se mencionan vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de `-fa on` (flash attention) y la cabeza MTP estan orientados a reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-MOPD-GGUF (esta ficha) | ~309B / ~15B | No disponible | MIT | GGUF | Multimodal, tool calling, MTP |
| XiaomiMiMo/MiMo-V2.6-Flash-MOPD (base) | ~309B / ~15B | No disponible | MIT | Safetensors (presumible) | Modelo original sin cuantizar |
| Alternativas de ~300B MoE | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos alternativos concretos sin inventar datos.

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS introduce una divergencia medible frente al base (KLD media 0,2398, same top-token 82,3%), lo que puede degradar tareas sensibles a la precision.
- El tier MXFP4-Surgical-Plus se presenta como referencia sin perdida (KLD 0,0000), pero no se han publicado benchmarks de tareas downstream que confirmen equivalencia funcional completa.
- Requiere una version de llama.cpp con soporte especifico para MiMo-V2.6 (PRs #29257 y #29294); versiones estandar pueden no cargar los pesos.
- Los requisitos de memoria (96-160 GB) excluyen GPUs consumer individuales; el despliegue en produccion exige planificacion de RAM o multi-GPU.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El contexto maximo no esta documentado; los ejemplos usan 8K-16K tokens, por lo que no debe asumirse una ventana mayor sin verificacion.

## Enlaces

- Hugging Face (esta distribucion): https://huggingface.co/Blaze-Workshop/MiMo-V2.6-Flash-MOPD-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- Web e benchmarks interactivos: https://kinet-rex.pages.dev/
- Instaladores Windows (KineT-rex): https://huggingface.co/Blaze-Workshop/KineT-rex
- Documentacion, benchmarks e issue tracker: https://github.com/Blaze-Workshop/KineT-rex-Docs
