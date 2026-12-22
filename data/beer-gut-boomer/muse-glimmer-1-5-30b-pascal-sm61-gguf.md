# Beer-Gut-Boomer/Muse-Glimmer-1.5-30B-Pascal-sm61-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Pascal-sm61-GGUF es una redistribucion cuantizada en GGUF del modelo Muse-Glimmer-1.5-30B, publicada por el usuario Beer-Gut-Boomer dentro de su iniciativa "Pascal Factory". El objetivo no es tanto ofrecer un modelo nuevo como un pipeline de re-cuantizacion de alta fidelidad orientado a GPUs NVIDIA Pascal (sm_61: GTX 1050 Ti, 1060, 1070, 1080, 1080 Ti, Tesla P40, Quadro P6000) y hosts x86 heredados con AVX1/F16C.

La propuesta tecnica consiste en partir de un master BF16 reconstruido en FP64, aplicar una adaptacion QAT-LoRA con STE sobre Q4_K (40-64 pasos SFT) y calibrar con llama-imatrix en BF16 antes de una cuantizacion lineal final (Q4_K, Q6_K, Q8_0). El resultado son dos ficheros GGUF v3 estandar (Q4_K de 15,25 GiB y Q6_K de 21,90 GiB) que caben en configuraciones de 22-24 GB, como dos GTX 1080 Ti en tensor-split o una Tesla P40.

Su relevancia es de nicho pero concreta: permite ejecutar un modelo de 30B en hardware Pascal sin soporte nativo de BF16/FP8, con kernels __dp4a (INT8x4) y con una perdida de precision controlada frente a cuantizaciones IQ o FP4 upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes SSM/Mamba-2 y "loop controllers" (segun la model card; detalles completos no disponibles) |
| Parametros totales | 30B (segun el nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (15,25 GiB), Q6_K (21,90 GiB); el pipeline contempla Q8_0, Q4_1 y fallback automatico |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos base); tooling GNU AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 (estandar upstream, sin F64 en disco) |

## Arquitectura y entrenamiento

El modelo base es ggml-org/Muse-Glimmer-1.5-30B-GGUF. La model card de esta redistribucion menciona explicitamente routers, normas, estados SSM/Mamba-2, controladores de bucle y matrices ffn_down, lo que indica una arquitectura hibrida con atencion y componentes de estado recurrente, aunque no se detalla la composicion exacta de capas ni el numero de cabezas.

El entrenamiento aplicado por el autor no es preentrenamiento, sino un proceso de cuatro etapas: (1) upcast sin perdida a BF16 desde el checkpoint cuantizado original, deshaciendo NVFP4/MXFP4/FP8 con escalas en FP64 y sin intermediarios F16; (2) adaptacion QAT-LoRA con Straight-Through Estimator sobre Q4_K (ruido de cuantizacion group-32 durante 40-64 pasos SFT sobre datos de codigo y razonamiento), fusionada shard a shard en FP64; (3) calibracion llama-imatrix en BF16/F32 con 64 chunks sobre un corpus de codigo, Python y general; (4) cuantizacion lineal final en una sola pasada con Q4_K/Q6_K/Q8_0, manteniendo en F32 o Q8_0 routers, normas, estados SSM y matrices sensibles. No se documenta RLHF ni DPO sobre el modelo base.

## Capacidades

- Generacion de texto conversacional e instrucciones generales, segun los usos sugeridos por el autor.
- Asistencia de codigo y tareas de programacion.
- Tool calling / function calling.
- Razonamiento multi-paso y uso en agentes.
- Chat local con contexto largo (sin cifra concreta de ventana).
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Asistencia de codigo en estaciones de trabajo con GTX 1080 Ti: el Q4_K (15,25 GiB) cabe en 22 GB y permite autocompletado y refactorizacion local sin depender de la nube, con tool calling para integrarse en editores.
- Servidor de chat privado en Tesla P40 o Quadro P6000 (24 GB): el Q6_K (21,90 GiB) deja margen para KV cache y ofrece mayor fidelidad que Q4_K en un unico acelerador de bajo coste.
- Agentes automatizados con llamadas a herramientas: el modelo soporta function calling y razonamiento multi-paso, adecuado para orquestar APIs en entornos on-premise con requisitos de confidencialidad.
- Inferencia en hosts x86 heredados con AVX1/F16C: el autor declara soporte para CPU legacy, util en entornos sin GPU moderna donde el coste de actualizar hardware no esta justificado.
- Evaluacion comparativa de cuantizaciones: el pipeline documentado (FP64 upcast, QAT-LoRA STE, imatrix BF16) sirve como referencia metodologica para investigadores que quieran reproducir re-cuantizaciones de alta fidelidad.
- Despliegue con Ollama o llama.cpp en clusters pequenos de GPUs Pascal: los ficheros son GGUF v3 estandar, por lo que se integran sin cambios en tooling existente y permiten tensor-split en dual 1080 Ti.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita cifras de KL divergence de terceros (Inkling-2-Mini: IQ4_NL 0,0095 frente a Q8_0 0,0030) y un throughput estimado de 60-130+ tok/s en GTX 1080 Ti, P40 y P6000, pero no aporta resultados propios de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15,25 GiB para Q4_K y ~21,90 GiB para Q6_K, mas margen para KV cache.
- GPU recomendadas: dual GTX 1080 Ti (2 x 11 GB, tensor-split) o Tesla P40 / Quadro P6000 (24 GB) para Q4_K; Tesla P40 / P6000 para Q6_K; dual 1080 Ti con contexto corto para Q6_K.
- Cabe en GPU consumer: si, en GTX 1080 Ti (individual para Q4_K con contexto reducido, dual para contexto amplio) y en GTX 1070/1080 con cuantizaciones menores; no cabe en GT 1030 ni GTX 1050 Ti.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio y el motor propio pf-engine / strata-poly del autor.
- Latencia y throughput estimados: 60-130+ tok/s segun el autor en GTX 1080 Ti, P40 y P6000 con Q4_K; no se especifica para Q6_K ni para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Pascal-sm61-GGUF (este) | 30B | no disponible | Apache-2.0 | GGUF (Q4_K, Q6_K) | Re-cuantizacion para Pascal sm_61 |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | Apache-2.0 | GGUF | Cuantizaciones upstream de referencia |
| Cuantizaciones IQ4_NL / FP4 del mismo base | 30B | no disponible | Apache-2.0 | GGUF / FP4 | Menor fidelidad o menor velocidad en Pascal |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una redistribucion, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se especifican.
- Restricciones de licencia: los pesos base son Apache-2.0, pero el tooling del pipeline (pf-engine / strata-poly) es GNU AGPL-3.0-or-later, lo que puede afectar a integraciones derivadas.
- El proceso QAT-LoRA con STE modifica los pesos respecto al modelo base; no hay evaluacion publicada del impacto en tareas downstream.
- El recuento de parametros (30B) procede del nombre del modelo y no esta verificado; no debe usarse para estimar VRAM sin comprobar los tamanos reales de los ficheros.
- Modelo con 0 descargas y 1 like en el momento de la consulta: sin validacion comunitaria ni auditoria independiente.
- La model card incluye afirmaciones de rendimiento y fidelidad no verificadas por terceros; conviene reproducir el pipeline antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Muse-Glimmer-1.5-30B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Guia de arquitectura sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion GP102 Flagship: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Articulo de filosofia: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor cloud en vivo: https://hypo30285.github.io/pascal-factory-monitor/
