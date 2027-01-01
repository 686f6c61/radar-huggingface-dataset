# lempel/Liberty-Mini

## Resumen

Liberty Mini es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Lempel AI, un laboratorio estadounidense, y publicado en Hugging Face el 28 de diciembre de 2026. Parte de la base `thinkingmachines/Inkling-2-Mini` (MoE con bucle interno, 26,4B parametros totales y 3,4B activos, licencia Apache 2.0) y anade un post-entrenamiento propio sobre "Lempel Fold", descrito por el autor como un modelo fine-tuned propietario de origen estadounidense derivado de Meta Muse Glimmer 1.5.

El modelo resuelve tareas de razonamiento con entrada de imagen y texto, y esta empaquetado en `safetensors` con cuantizacion mixta NVFP4 (capas 0-19), MXFP8 (capas 20-23) y BF16 en el tren y la vision, con pesos de 19,53 GB repartidos en 5 shards. Su propuesta diferencial es soportar 131K tokens de contexto y vision nativa en una unica GPU de consumo de 32 GB (RTX 5090), con una configuracion recomendada de `reasoning_effort="low"`.

Es relevante ahora porque combina un esquema MoE "looped" de bajo numero de parametros activos con cuantizacion de cuarta generacion para consumo local, y porque su licencia introduce condiciones comerciales (techo de 1M USD de ARR o 100 empleados, prohibicion de agregadores API de terceros) poco habituales en modelos abiertos. Details de rendimiento, como los 423 tok/s en RTX PRO 6000, provienen de mediciones del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con bucle interno (looped MoE) multimodal (texto e imagen), tipo transformer |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | 131K tokens |
| Tipos de cuantizacion | NVFP4 (capas 0-19), MXFP8 (capas 20-23), BF16 (tronco y vision); etiquetado tambien como 8-bit y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Lempel AI Model License — Class A v1.0 (`lempel-class-a`, `license: other`) con atribucion Apache 2.0 del modelo base |
| Formato de pesos | Safetensors (5 shards, 19,53 GB; repo de 39,1 GB) |

Otros datos tecnicos: libreria `transformers`, pipeline `image-text-to-text`, configuracion en `config.json` y `hf_quant_config.json` generada con ModelOpt, tokenizer incluido, `endpoints_compatible`, region `us`.

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con conexiones de bucle ("looped MoE") heredado de `thinkingmachines/Inkling-2-Mini`: 26,4B parametros totales con 3,4B activos por token. El modelo base es Apache 2.0 y procede de Thinking Machines. El bloque de vision esta en BF16 y las capas del transformer se cuantizan de forma heterogenea: las capas iniciales (0-19) en NVFP4 y las capas finales (20-23) en MXFP8, con el tronco y la torre de vision en BF16.

El post-entrenamiento se realizo sobre "Lempel Fold", que el autor describe como un modelo fine-tuned propietario de origen estadounidense basado en Meta Muse Glimmer 1.5; la model card no detalla el numero de tokens, la composicion del dataset ni si se empleo RLHF, DPO u otros metodos de alineacion. La model card indica que la cuantizacion se genero con NVIDIA ModelOpt, y que el modelo expone un parametro `reasoning_effort` con cuatro niveles (`low`, `medium`, `high`, `xhigh`), lo que sugiere un modo de razonamiento configurable, aunque no se especifica el mecanismo interno. No hay informacion sobre decodificacion especulativa ni sobre atencion lineal o hibrida.

## Capacidades

- Generacion de texto y razonamiento con niveles configurables de esfuerzo (`reasoning_effort`: `low`, `medium`, `high`, `xhigh`).
- Entrada de imagen y texto (pipeline `image-text-to-text`), con vision nativa y evaluacion real con imagenes PNG (pilar `gdp_pdf` en los benchmarks del autor).
- Razonamiento sobre documentos largos: el pilar `aa_briefcase` usa un contexto de 131K tokens con una media de 82,7K tokens de entrada.
- Generacion y manipulacion de codigo de frontera (`frontier_code`, 100% en la evaluacion del autor).
- Razonamiento cientifico y de fisica de frontera, evaluado en `terminal_bench_science` y `frontier_physics`.
- Capacidad de analisis abierto y verificacion factual (`omniscience`, metricas `idx` y `NH`), con un resultado notablemente mejor que el del modelo base segun el autor.
- Ejecucion de tareas de terminal en entornos aislados (`terminal_bench_4_1` con Daytona/Harbor), si bien el resultado medido es 0%.
- Soporte de conversaciones multi-turno (etiqueta `conversational`), compatible con endpoints.
- No se documenta soporte explicito de tool calling ni de function calling, ni capacidades de audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 131K tokens de contexto, lo que permite incluir el historial completo del cliente, politicas de la empresa y documentos adjuntos en una sola ventana sin troceado agresivo.
- Analisis de documentos largos con imagenes: la combinacion de 131K de contexto y vision nativa permite procesar informes financieros o contratos con tablas e imagenes escaneadas, un escenario que el autor evaluo en `aa_briefcase` y `gdp_pdf`.
- Generacion de codigo en un entorno de desarrollo local: el renderizado a 423 tok/s en RTX PRO 6000 y la capacidad en `frontier_code` (100% segun el autor) lo hacen adecuado para autocompletado, refactorizacion o generacion de codigo de frontera en estaciones de trabajo con GPU de 32 GB.
- Asistente de analisis cientifico en un portatil o estacion con RTX 5090: puede ejecutar tareas de razonamiento sobre datos y documentacion cientifica en local, sin enviar los datos a servicios en la nube, gracias a la cuantizacion NVFP4 y a un peso de 19,53 GB.
- Prototipado y experimentacion para investigadores: la licencia cubre uso de investigacion y autoalojamiento sin coste, y el modelo se carga con `transformers` estandar y `safetensors`, lo que facilita reproducir evaluaciones propias y comparar con el modelo base `Inkling-2-Mini`.
- Asistencia en tareas de navegacion o agentes de un solo paso: el resultado del 90% en `autobench` sugiere utilidad en flujos automatizados simples, aunque las tareas de terminal multi-contenedor no se resuelven.
- Despliegue en estaciones unificadas de 36-64 GB de RAM: el autor indica como encaje recomendado el servicio local conversacional (`c=1..4`) en workstations with memoria unificada, para desarrolladores que quieren inferencia sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

Tabla proporcionada por el autor sobre `Open Analysis v1.3` (`AA v5.1.1`, `ArtificialAnalysis/Stirrup==0.2.2`, `n=10` por pilar, `strict_v511=true`):

| Pilar | Peso | Liberty Mini (`low`) | Stock Inkling-2-Mini (`xhigh`) | Delta |
|---|---:|---:|---:|---:|
| `aa_briefcase` (contexto 131K) | 10% | 60,0% (0 err, media de entrada 82,7K) | 30,0% (3 err) | +30,0 pp |
| `gdp_pdf` (vision con PNG real) | 5% | 100,0% (0 err) | 0,0% (solo texto) | N/A |
| `terminal_bench_4_1` (Daytona real) | 10% | 0,0% (7 err) | 0,0% (4/4 fallo o truncado) | 0,0 pp |
| `frontier_code` | 15% | 100,0% (0 err) | 70,0% (3 err) | +30,0 pp |
| `terminal_bench_science` | 15% | 80,0% (0 err) | 70,0% (1 err) | +10,0 pp |
| `autobench` | 10% | 90,0% (0 err) | 90,0% (0 err) | 0,0 pp |
| `frontier_physics` | 10% | 10,0% (0 err) | 10,0% (2 err) | 0,0 pp |
| `omniscience` (idx / NH) | 10% | -1,1 (88,9% NH) | -67,8 (22,2% NH) | +66,7 idx |
| `hle_diamond` | 15% | 50,0% (0 err) | 20,0% (6 err) | +30,0 pp |
| Compuesto estricto de 9 pilares | 100% | 60,45% | 38,61% | +21,84 pp |
| Compuesto justo de 8 pilares (sin `gdp_pdf`) | 95% | 58,36% | 40,64% | +17,72 pp |
| Estimacion `AA v5.1.1` `[P]` | — | ~32,4 AA | 19,01 AA (`n=626`) | ~+13 AA |

Nota del autor: con `n=10` por pilar, el error estandar binomial es de ±12 a ±16 pp; la cifra `[P]` es una estimacion provisional pendiente de evaluacion completa con `n=626`. Ganancias de +30 pp son, por tanto, del orden del error estadistico salvo en el compuesto.

Barrido de `reasoning_effort` (4 niveles):

| Esfuerzo | 8 suites (sin briefcase) | `fc` | `hle` | `omni_idx` (NH) | `auto` | Tokens de salida | Tiempo |
|---|---:|---:|---:|---:|---:|---:|---:|
| `low` (recomendado) | 66,05% | 100% | 50% | -1,1 (88,9%) | 90% | 258,8K | 168,9 s |
| `medium` | 58,47% | 90% | 30% | -17,5 (62,5%) | 90% | 294,3K | 208,1 s |
| `high` | 58,77% | 80% | 30% | -12,2 (77,8%) | 90% | 420,9K | 286,9 s |
| `xhigh` | 57,59% | 80% | 20% | -23,3 (66,7%) | 100% | 489,2K | 322,3 s |

Rendimiento de inferencia reportado por el autor: 423 tok/s con `c=1` en RTX PRO 6000 (285 tok/s en conversacional, 507 tok/s en modo estructurado), con proyeccion de ~450-550 tok/s en RTX 5090 (memoria GDDR7, 1.792 GB/s).

## Requisitos de hardware

- VRAM estimada: pesos de 19,53 GB en NVFP4/MXFP8, con tronco y vision en BF16; el autor indica que caben comodamente en GPUs de 32 GB o mas. En GPU de 24 GB solo quedan ~3-4 GB para el cache KV, insuficiente para contexto largo.
- GPU recomendadas: RTX 5090 (32 GB, objetivo principal), RTX PRO 6000 (32 GB, donde se mediran los 423 tok/s),estaciones con memoria unificada de 36-64 GB.
- Caber en consumer GPU: si en RTX 5090; marginal en el resto de consumer de 24 GB o menos.
- Opciones de despliegue: `transformers` (libreria declarada), compatibilidad con endpoints (`endpoints_compatible`); el autor no cita vLLM, TGI, llama.cpp ni Ollama, y el formato cuantizado NVFP4/MXFP8 puede limitar el soporte en algunos motores.
- Latencia y throughput estimados: ~450-550 tok/s proyectados en RTX 5090 con `c=1`; se recomienda concurrency baja (`c=1..4`), ya que en `c>=32` las lecturas de expertos del MoE con bucle saturan el ancho de banda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Vision | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|---|
| Liberty Mini | 26,4B totales / 3,4B activos (looped MoE) | 131K | Lempel Class A (`license: other`) | Si, nativa | Compuesto 60,45% (9 pilares, `n=10`), ~32,4 AA `[P]` | Hugging Face, 6 descargas, 3 likes |
| Inkling-2-Mini (base, `thinkingmachines/Inkling-2-Mini`) | 26,4B totales / 3,4B activos | No disponible en la informacion proporcionada | Apache 2.0 | No operativo en `gdp_pdf` (0%) | Compuesto 38,61%, 19,01 AA (`n=626`) | Disponible en Hugging Face |
| Meta Muse Glimmer 1.5 | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible | Referenciado por el autor como base de Lempel Fold |
| Modelos densos de ~20-30B con cuantizacion 8-bit | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos verificados de terceros para la comparativa; las cifras de Liberty Mini e Inkling-2-Mini provienen exclusivamente de la model card del autor.

## Limitaciones y advertencias

- Concurrencia baja: el modelo destaca en `c=1..4`; a partir de `c>=32` las lecturas de expertos del MoE con bucle saturan el ancho de banda de memoria mas rapido que los modelos densos, segun el propio autor.
- Tareas de terminal reales: `terminal_bench_4_1` obtiene 0% con `7` errores; el autor indica que las tareas multi-contenedor de Harbor/Docker no se resuelven dentro de 40 turnos y 64K de tokens de salida.
- Suelo de VRAM: con 24 GB solo quedan 3-4 GB para el cache KV, lo que limita el contexto util en produccion.
- Error estadistico de los benchmarks: `n=10` por pilar equivale a ±12-16 pp; la cifra de ~32,4 AA es provisional y no debe tomarse como definitiva.
- Sesgos conocidos: no disponibles en la informacion proporcionada; no hay seccion de sesgos ni documentacion de evaluacion justa de idiomas.
- Riesgo de alucinacion: no cuantificado por el autor; la metrica `omniscience` (idx -1,1, 88,9% NH) es la unica referencia y sufre el margen estadistico anteriormente citado.
- Idiomas: no disponibles; no se especifica cobertura multilingue ni evaluacion por idioma.
- Licencia: Lempel AI Model License Class A v1.0, uso gratuito solo por debajo de 1M de ARR o 100 empleados; se permite destilacion bajo cap excluyendo a laboratorios de frontera competidores; se prohibe el hosting por agregadores API de terceros sin licencia. Para empresas por encima de esos umbrales es necesario negociar licencia comercial (contacto: `dev@lempel.ai`).
- La cuantizacion NVFP4/MXFP8 generada con ModelOpt puede requerir versiones especificas de `transformers` o del runtime CUDA/FP4, y el autor no documenta compatibilidad con otros motores de inferencia.
- Repo con tan solo 6 descargas y 3 likes en el momento del analisis, publicado el 28 de diciembre de 2026: madurez de comunidad y soporte muy bajos.

## Enlaces

- Hugging Face: https://huggingface.co/lempel/Liberty-Mini
- Licencia: https://huggingface.co/lempel/Liberty-Mini/blob/main/LICENSE
- Informe tecnico: https://huggingface.co/lempel/Liberty-Mini/blob/main/LIBERTY_MINI_TECHNICAL_REPORT.md
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de evaluacion de terminal: https://github.com/harbor-framework/terminal-bench (referenciado en la model card como `harbor-framework/terminal-bench`)
- Contacto del autor: dev@lempel.ai, `@lempelai`
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
