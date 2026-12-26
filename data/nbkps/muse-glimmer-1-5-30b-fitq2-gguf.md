# nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-GGUF es un repositorio de cuantizaciones GGUF del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario de Hugging Face `nbKPS` el 24 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de cuatro ficheros cuantizados con el formato propietario FITQ2 (tensores trellis `FTQ2`), generados en Rust mediante la herramienta `kith-incubator` y pensados para ejecutarse en el motor de inferencia `Annul` (C++20) sobre GPU AMD, NVIDIA, Intel y Apple Silicon.

El objetivo de estas cuantizaciones es reducir un modelo de aproximadamente 30 000 millones de parametros nominales (9,99 mil millones de parametros reales en los tensores GGUF del repositorio) hasta un rango de entre 8,90 GiB y 13,01 GiB, de modo que pueda caber en tarjetas graficas de consumo de 10 a 12 GB de VRAM. La cuantizacion mas agresiva alcanza 2,74 bits por peso; la variante mas conservadora llega a 4,01 bits por peso con divergencia KL media de 0,01837 y un 95,09 % de coincidencia Top-1 respecto al modelo de referencia.

Es relevante ahora porque el modelo base declara una ventana de contexto nativa de 1 048 576 tokens (1M) con atencion hibrida de ventana deslizante (SWA-2048) y atencion global NoPE, enfocada a programacion, reparacion de software, agentes con uso de herramientas y razonamiento matematico-cientifico. La cuantizacion a 2,74 bpw permite explorar ese regimen de contexto largo en hardware local modesto, aunque con requisitos de runtime muy especificos y una licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion de ventana deslizante (SWA-2048) y atencion global NoPE; 52 capas, GQA 32Q:2KV (ratio 16:1) |
| Parametros totales | El modelo base se denomina "30B"; los metadatos del Hub declaran 9.992.537.600 parametros de pesos completos; la model card indica 27,85B de pesos del modelo de lenguaje (627 tensores) mas un codificador de vision/percepcion de ~1,8B omitido en los GGUF |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) nativa |
| Tipos de cuantizacion | FITQ2 v2 en 4,01 bpw (13,01 GiB), 3,07 bpw (9,95 GiB) y 2,74 bpw (8,90 GiB); version previa 3,03 bpw; repo hermano EXL3 a 2,98 y 2,78 bpw |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con tensores trellis FITQ2 (FTQ2) propietarios |

Otros datos tecnicos relevantes: tamano del repositorio 66,8 GB; revision del modelo base `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`; pesos sin fine-tuning ni ablacion ("pure stock weights").

## Arquitectura y entrenamiento

El modelo base emplea un transformer de 52 capas con atencion hibrida: capas con ventana deslizante de 2048 tokens combinadas con capas de atencion global sin codificacion posicional explicita (NoPE), usando agrupamiento de cabezas 32Q:2KV (un ratio de 16:1). Esta combinacion permite procesar contextos de hasta 1 048 576 tokens manteniendo un coste de atencion mas contenido en las capas locales. No hay informacion en la model card sobre el modelo base en cuanto a datos de entrenamiento, numero de tokens, composicion del dataset o procesos de alineacion como RLHF o DPO.

La contribucion especifica de este repositorio es la cuantizacion FITQ2 v2, realizada en Rust con `kith-incubator`. En v2 se introduce una asignacion mixta de bits guiada por matrices Hessianas, proyecciones de salida de atencion fijadas en `Q8_0` (52 capas `attn_output` y 104 proyecciones K/V) y kernels nativos en Annul sin uso de memoria compartida (zero-LDS). Para el tier de 4,01 bpw se reparten 208 tensores a 3,5 bits y 52 tensores a 2 bits. Se declara que los pesos son directos del modelo base, sin adaptadores ni fusiones, preservando identidad, comportamiento de seguridad y plantilla de chat. Tambien se describe decodificacion especulativa opcional mediante borradores DFlash-2 (overlay de 836 MiB a 2,63 bpw) y una cache KV cuantizada a 4 bits con asignacion elastica a demanda (0 MiB en reposo).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat heredada del modelo base.
- Razonamiento multi-paso orientado a dominios de codigo, matematicas, ciencia y uso de herramientas.
- Soporte de tool calling y flujos agenticos segun la model card ("multi-step agentic tool use").
- Procesamiento de contexto muy largo (hasta 1 048 576 tokens) mediante atencion hibrida SWA+NoPE.
- Decodificacion especulativa opcional con borradores DFlash-2 y verificacion en arbol (32 nodos).
- Modo solo texto: el codificador de vision/percepcion del modelo base no se incluye en estos GGUF.
- No se declara soporte de audio ni capacidades multimodales en este repositorio.

## Casos de uso

- Asistente de programacion local en un unico GPU de 12 GB: el tier de 3,07 bpw (9,95 GiB) con cache KV a 4 bits ocupa una RTX 3080 12 GB o RTX 4070 y permite autocompletado y generacion de codigo sin enviar codigo propietario a la nube.
- Reparacion de software sobre repositorios extensos: con 1M tokens de contexto, el modelo puede cargar archivos multiples, historiales de commits y logs de compilacion para localizar y corregir errores en un solo pase.
- Agentes locales con uso de herramientas y varios pasos: los metadatos del autor destacan "multi-step agentic tool use", adecuado para automatizar tareas de shell, edicion de archivos o consultas a APIs dentro de entornos controlados.
- Razonamiento matematico y cientifico asistido: el contexto largo permite pegar enunciados, derivaciones parciales y articulos largos sin truncado; con el tier de 4,01 bpw (0,01837 KLD sobre modelo base) se maximiza la fidelidad de las respuestas.
- Despliegue en Apple Silicon o equipos con GPU Intel/AMD: el motor Annul declara soporte para las tres plataformas y hace viable el modelo en Mac con memoria unificada o en graficas no NVIDIA.
- Prototipado de investigacion sobre contextos de 1M en hardware de consumo: util para medir degradacion de calidad por posicion de contexto y para comparar cuantizaciones (FITQ2 frente a EXL3) sin salir de un solo equipo.
- Integracion de API compatible con endpoints: la etiqueta `endpoints_compatible` y el servidor `annul_muse_serve` (alias `muse-glimmer-1.5`) permiten exponer el modelo por HTTP en local para aplicaciones que consumen APIs OpenAI-like.

## Benchmarks y rendimiento

Datos proporcionados por el autor para las cuantizaciones frente al modelo de referencia:

| Version | bpw | Tamano | KLD medio | Coincidencia Top-1 | Delta PPL | Notas |
|---|---:|---:|---:|---:|---:|---|
| FITQ2 v2 4,01 bpw | 4,01 | 13,01 GiB | 0,01837 | 95,09 % | +0,91 % | 52 atenciones y 104 K/V en Q8_0; KLD -48,6 % frente a 3,03 bpw |
| FITQ2 v2 3,07 bpw | 3,07 | 9,95 GiB | 0,05695 | 90,89 % | +2,42 % | KLD -26,3 % frente a EXL3 2,98 bpw (0,0773) |
| FITQ2 v2 2,74 bpw | 2,74 | 8,90 GiB | 0,12307 | 90,15 % | no disponible | 16 atenciones y 104 K/V en Q8_0 |
| FITQ2 3,03 bpw (v1) | 3,03 | no disponible | no disponible | no disponible | no disponible | Referencia de comparacion de KLD |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada de pesos: 8,90 GiB (2,74 bpw), 9,95 GiB (3,07 bpw) y 13,01 GiB (4,01 bpw), sin contar cache KV.
- 10 GB (RTX 3080) sin decodificacion especulativa: tier 2,74 bpw con ~1,1 GiB reservados para cache KV a 4 bits (TurboQuant).
- 12 GB (RTX 3080 12 GB, RTX 4070): tier 2,74 bpw mas borrador DFlash-2 (836 MiB) para ~9,72 GiB totales, o tier 3,07 bpw sin especulacion.
- 16 a 32 GB (RTX 3090, RTX 4090, RTX 5090): tier 4,01 bpw con margen para contexto largo.
- Requisitos de arquitectura CUDA: `sm_86` (Ampere) o `sm_89`/`sm_120`.
- Motor de inferencia: exclusivamente Annul (`annul_muse_serve`), disponible para AMD, NVIDIA, Intel y Apple Silicon. Las builds estandar de `llama.cpp` no leen los tensores trellis FITQ2.
- Cache KV: 4-bit TurboQuant (`--kv-quant tq4`) con asignacion elastica a demanda, 0 MiB en reposo; el ejemplo de arranque usa 4 slots y `--ctx 131072`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion minima | Licencia | Runtime |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B FITQ2 (este repo) | ~30B nominales (27,85B LM) | 1.048.576 | 2,74 bpw (8,90 GiB) | Apache 2.0 | Annul (exclusivo) |
| Muse-Glimmer-1.5-30B EXL3-GGUF (repo hermano) | ~30B nominales | 1.048.576 | 2,78 / 2,98 bpw | Apache 2.0 | Annul / EXL3 |
| Muse-Glimmer-1.5-30B Loomed FITQ2 | ~30B nominales | 1.048.576 | FITQ2 junto con sidecar con bucle condicionado | Apache 2.0 | Annul |
| Muse-Glimmer-1.5-30B DFlash2 FITQ2 | Borradores de ~836 MiB | 1.048.576 | 2,63 / 3,12 bpw | Apache 2.0 | Annul |

No se dispone de datos comparativos con modelos de terceros de tamano o tarea equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: la model card declara exclusivamente `en`; no hay evaluacion multilingue.
- Modalidad texto unicamente: al omitir el codificador de vision del modelo base, no se pueden usar entradas de imagen aunque el modelo original las soportase.
- Dependencia total del runtime Annul: los tensores trellis FITQ2 no son legibles por `llama.cpp` ni por inferidores GGUF estandar, lo que limita la portabilidad y el soporte de la comunidad.
- KLD apreciable en el tier 2,74 bpw (0,12307) con delta de perplejidad no publicado; para tareas sensibles se recomienda el tier 4,01 bpw.
- Riesgo de alucinacion inherente a modelos de lenguaje: no se publican evaluaciones de veracidad ni tasas de error en benchmarks estandar.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones adicionales declaradas en el repositorio; conviene verificar la licencia y condiciones de `meta-models/Muse-Glimmer-1.5-30B` antes de uso comercial.
- Repositorio recien publicado (26 descargas, 0 likes en el momento de la consulta): sin validacion independiente ni reutilizacion demostrada en produccion.
- Algunos metadatos son inconsistentes entre si: "30B" nominal, 9,99B en metadatos del Hub y 27,85B de pesos del modelo de lenguaje segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repo hermano EXL3 GGUF: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-EXL3-GGUF
- Repo hermano Loomed FITQ2: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF
- Repo hermano DFlash-2 Speculative Drafts: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Herramienta kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers referenciados en tags: https://arxiv.org/abs/2406.11235 y https://arxiv.org/abs/2307.13304
