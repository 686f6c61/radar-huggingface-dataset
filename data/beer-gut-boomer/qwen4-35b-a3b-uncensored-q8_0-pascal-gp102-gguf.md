# Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF

## Resumen

`Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF` es una cuantizacion GGUF en Q8_0 puro del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario Beer-Gut-Boomer bajo licencia Apache 2.0. Se trata de una variante "uncensored" del modelo Qwen4 de 35.000 millones de parametros con arquitectura MoE (Mixture of Experts) y aproximadamente 3.000 millones de parametros activos, disenada especificamente para ejecutarse en GPUs NVIDIA Pascal GP102 (sm_61): Quadro P6000, Tesla P40, GTX 1080 Ti y Titan Xp.

La propuesta diferencial es tecnica: las GPUs Pascal carecen de Tensor Cores FP16/BF16 y de unidades HMMA, por lo que las cuantizaciones habituales con tensores BF16/FP16 o formatos no lineales como IQ* o bitwidths impares (Q3_K, Q5_K) rinden mal o directamente no cargan en sm_61. Esta release elimina esos formatos y ofrece pesos 100% Q8_0 lineales con normas y routers en F32, junto con un drafter especulativo DFlash2 en Q8_0 (K=7) y un proyector de vision opcional.

El repo ocupa 61,4 GB e incluye dos shards del modelo principal (42 GB + 15 GB), el drafter DFlash2 (412 MB), el proyector multimodal mmproj (858 MB) y checksums SHA-256. Es relevante para quienes quieren desplegar un MoE de gran tamano en hardware Pascal de segunda mano con 44-48 GB de VRAM agregada, sin requerir AVX2 ni instrucciones modernas de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | ~35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (segun sufijo A3B del modelo base) |
| Longitud de contexto | 131.000 tokens (segun la model card, con KV cache INT8) |
| Tipos de cuantizacion | Q8_0 puro + F32 en normas/routers; drafter DFlash2 en Q8_0; proyector vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en esta release) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer MoE con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La release de Beer-Gut-Boomer no reentrena el modelo: aplica una cuantizacion auditada a Q8_0 lineal con normas y routers en F32, eliminando cualquier tensor BF16/FP16 en el tronco y evitando cuantizaciones IQ* con tablas LUT o bitwidths impares, que degradan el rendimiento en sm_61. Se acompana de un drafter especulativo DFlash2 de 5 capas en Q8_0 (K=7) para decodificacion especulativa, y de un proyector multimodal F16 de 858 MB.

La innovacion principal es la compatibilidad con Pascal GP102: los kernels Split-Q8S coalescidos LDG.128 + `__dp4a` del motor sFNX aprovechan las unidades INT8 dp4a (30,58 TOPS por P6000) sin Tensor Cores. La model card indica que el motor se deriva de `johnfink8/sfnx` y que la variante "Uncensored" parte de `Qwen4-35B-A3B-Uncensored` (qwen4exp). No se detallan datos de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline `conversational`).
- Generacion de codigo: la model card reporta evaluaciones en LiveCodeBench y en una suite local de codigo.
- Razonamiento matematico: evaluado en AIME 2024.
- Capacidades multimodales opcionales mediante el proyector `mmproj-Qwen4-35B-A3B-F16.gguf` (vision).
- Decodificacion especulativa con el drafter DFlash2 (K=7) para acelerar la generacion.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Variante "uncensored": sin filtros de rechazo declarados por el autor.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en estaciones de trabajo Pascal de segunda mano: el modelo esta disenado para 2x Quadro P6000 o 2x Tesla P40 (48 GB agregados) con `FNX_NCARD=2`, aprovechando el motor sFNX y los kernels `__dp4a` para inferencia Q8_0 sin Tensor Cores.
- Generacion de codigo asistida en local: con pass@1 declarado de 73,3 en LiveCodeBench v5_v6 (N=30) y 75% en coding_eval_v1, es adecuado para autocompletado y generacion de funciones en entornos sin acceso a la nube.
- Razonamiento matematico de competicion: 90% en AIME 2024 (N=10) lo hace util para resolver problemas de matematicas de nivel avanzado en pipelines de evaluacion o tutoria.
- Atencion al cliente automatizada: la ventana de 131K tokens permite conversaciones multi-turno con historial extenso y documentos de referencia largos.
- Analisis de documentos con vision: con el proyector mmproj F16 puede procesar imagenes junto a texto para extraccion de informacion de capturas, formularios o diagramas.
- Servidores headless con CPU antigua: la model card indica compatibilidad con Intel Xeon E5 v2 (Ivy Bridge, 2013) y posteriores sin AVX2, FMA3, BMI2 ni AVX-512, con 32-64 GB de RAM del sistema; util en centros de datos con hardware legacy.
- Aceleracion de inferencia con decodificacion especulativa: el drafter DFlash2 (K=7) reduce la latencia en generacion autoregresiva cuando se integra con el motor sFNX.
- Experimentacion con modelos sin censura: para investigadores que necesitan evaluar comportamiento del modelo base sin filtros de rechazo en tareas de red teaming o analisis de sesgos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Code generation | LiveCodeBench v5_v6 (N=30 estratificado) | Pass@1 | 73,3 (22/30) |
| Code generation | LiveCodeBench v5_v6 (N=30 estratificado) | Final Verified Pass | 90,0 (27/30; 10/10 Easy, 10/10 Med, 7/10 Hard) |
| Mathematical reasoning | AIME 2024 (N=10) | Accuracy | 90,0 (9/10) |
| Code generation | coding_eval_v1 (N=20, T=0,6) | Pass Rate | 75,0 (15/20; 20/20 resolubles entre semillas) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Todos los valores proceden del `model-index` de la model card y estan marcados como `verified: false`.

## Requisitos de hardware

- VRAM estimada: ~42,4 GiB totales a 131K de contexto, incluyendo 36,7 GB de pesos activos, ~160 MiB por tarjeta del drafter DFlash2 y KV cache INT8. Los 22,3 GB de `token_embd.weight` y `per_layer_token_embd.weight` residen en RAM del host con `FNX_NGRAM=ram`.
- Configuraciones validadas por el autor: 2x Quadro P6000 (48 GB) o 2x Tesla P40 (48 GB) con `FNX_NCARD=2`, dejando ~3,4 / 2,6 GiB de VRAM libre; 4x GTX 1080 Ti (44 GB), 4x Titan Xp (48 GB), 4x P6000 o 4x P40 con `FNX_NCARD=4`; hasta 8 tarjetas GP102 con `FNX_NCARD=8`.
- GPU recomendadas: exclusivamente familia Pascal GP102 (sm_61) en esta release: Quadro P6000, Tesla P40, GTX 1080 Ti, Titan Xp. No esta pensada para Ampere, Ada ni Hopper, aunque el GGUF Q8_0 podria cargarse en otros motores.
- No cabe en una unica GPU consumer de 24 GB por el volumen de pesos Q8_0 (57 GB en disco).
- CPU y RAM del host: compatible con Intel Xeon E5 v2 (Ivy Bridge, 2013) y posteriores, sin AVX2/FMA3/BMI2/AVX-512; se recomienda >=32 GB de RAM (>=64 GB ideal) o `FNX_NGRAM=disk` sobre NVMe.
- Opciones de despliegue: motor sFNX multi-GPU del repositorio `Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race` con `build_race.sh --with-gui` o headless; el formato GGUF Q8_0 es tambien compatible con llama.cpp y Ollama en otras plataformas, aunque sin las optimizaciones especificas sm_61.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF | ~35B totales / ~3B activos (MoE) | 131K | Apache 2.0 | Cuantizacion Q8_0 optimizada para Pascal sm_61 con drafter DFlash2 |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Modelo original en safetensors; sin las optimizaciones Pascal |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Apache 2.0 | Drafter especulativo DFlash2 original del que deriva el incluido |
| Qwen4-35B-A3B-Uncensored (qwen4exp) | ~35B totales / ~3B activos | no disponible | no disponible | Variante sin censura upstream sobre la que se aplica esta cuantizacion |

## Limitaciones y advertencias

- El alcance del recuento de parametros esta sin verificar; no se debe inferir tamano de pesos ni VRAM a partir del nombre del modelo.
- Todos los benchmarks del `model-index` estan marcados como `verified: false` y proceden del autor; las muestras son pequenas (N=10 a N=30), por lo que la varianza estadistica es alta.
- La variante "uncensored" elimina filtros de rechazo: puede generar contenido sensible, ofensivo o inseguro sin salvaguardas, lo que exige moderacion y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter tienen sus propias condiciones que deben verificarse en sus repositorios.
- La cuantizacion Q8_0 exige ~57 GB en disco y ~42,4 GiB de VRAM agregada a 131K de contexto; no es viable en una sola GPU consumer.
- La optimizacion esta restringida a GPUs Pascal GP102 (sm_61) con el motor sFNX; en otras arquitecturas el rendimiento no esta garantizado y puede degradarse.
- El motor sFNX deriva de `johnfink8/sfnx` y su soporte depende del repositorio del autor; no es un runtime estandar del ecosistema.
- No se han publicado datos de latencia, throughput ni consumo energetico.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor de inferencia sFNX multi-GPU: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Dossier de benchmarks: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race/blob/main/docs/QWEN4_35B_SFNX_DFLASH2_Z420_DOSSIER.md
- Guia de arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion GP102 Flagship: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Articulo de filosofia: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en la nube: https://hypo30285.github.io/pascal-factory-monitor/
- Motor sFNX upstream: https://github.com/johnfink8/sfnx
