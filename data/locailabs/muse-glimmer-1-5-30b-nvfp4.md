# locailabs/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-NVFP4 es una cuantizacion en NVFP4 (punto flotante de 4 bits) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, realizada de forma independiente por Locai Labs para GPU NVIDIA Blackwell. El modelo original es un modelo de 30.000 millones de parametros con arquitectura de 52 capas, capaz de procesar imagen y texto (pipeline image-text-to-text), y esta cuantizacion reduce el peso del repositorio a 17,4 GB, unas 3,4 veces menos que en BF16, con una aceleracion declarada de hasta 1,6 veces.

La relevancia de esta version radica en que mantiene la fidelidad respecto al modelo original mejor que la cuantizacion NVFP4 oficial de Meta: segun la model card, reduce la divergencia KL un 51% en texto y un 53% en codigo, con una recuperacion de puntuacion del 99,9% en el indice propio de Locai. Es una alternativa practica para desplegar un modelo multimodal de 30B en hardware Blackwell con vLLM, manteniendo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), 52 capas |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks de KL incluyen contexto largo de 92K-115K tokens) |
| Tipos de cuantizacion | NVFP4 (pesos de MLP, atencion, embeddings, lm_head y primera matriz MLP del vision encoder), FP8 (atencion y segunda matriz MLP del vision encoder), BF16 (norms, patch embedder, adapter, proyeccion y KV cache) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso adicional) |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 52 capas con un codificador de vision integrado, orientado a tareas de imagen-texto y conversacion. La cuantizacion de Locai Labs aplica NVFP4 solo a pesos (weights only) en las MLPs y la atencion de las 52 capas, los embeddings de tokens, el lm_head y la primera matriz MLP de cada bloque del vision encoder; el resto del codificador de vision (atencion y segunda matriz MLP) se cuantiza en FP8, y las normas, el patch embedder, el adapter, la proyeccion y la KV cache permanecen en BF16. Se genero a partir de la revision `4bc2b40` del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card tampoco detalla innovaciones de arquitectura del modelo original, mas alla de la propia cuantizacion NVFP4 y su integracion con vLLM mediante parsers especificos para razonamiento y tool calling (`muse_glimmer`).

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagen y texto (image-text-to-text): comprension de imagenes combinada con instrucciones textuales.
- Razonamiento y modo de razonamiento explicito, con parser dedicado `--reasoning-parser muse_glimmer` en vLLM.
- Generacion de codigo, con resultados destacados en LiveCodeBench v6 (94,4), Terminal-Bench 2.1 (80,5) y SciCode (51,8).
- Tool calling y function calling, con parser dedicado `--tool-call-parser muse_glimmer` y soporte de `--enable-auto-tool-choice`.
- Capacidades de agente y automatizacion, evaluadas en AutomationBench 1.0.6 (85,2).
- Seguimiento de instrucciones, evaluado en IFBench (77,6).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas o fotos del usuario junto con texto y mantener conversaciones multi-turno; su naturaleza image-text-to-text permite resolver dudas sobre productos o errores mostrados en pantalla.
- Generacion de codigo en produccion: con tool calling y parser de razonamiento integrados en vLLM, puede insertarse en pipelines de CI/CD para sugerir parches, ejecutar herramientas y validar cambios.
- Agentes de automatizacion de terminal: Terminal-Bench 2.1 (80,5) indica buen rendimiento en tareas de linea de comandos, util para agentes que operan entornos de desarrollo.
- Analisis de documentos e imagenes tecnicas: la ventana de contexto larga (los benchmarks de KL cubren 92K-115K tokens) permite procesar libros, codigo fuente extenso o informes con imagenes adjuntas.
- Asistente de investigacion cientifica: SciCode (51,8) y el soporte de razonamiento lo hacen adecuado para tareas de codigo cientifico y analisis de datos con entrada visual.
- Despliegue local en estaciones de trabajo con GPU Blackwell: al ocupar 17,4 GB, cabe en GPUs de consumo de gama alta con 24 GB o mas, permitiendo asistentes privados sin salida a la nube.
- Evaluacion comparativa de cuantizaciones: util como referencia para equipos que quieran medir el impacto de NVFP4 frente a BF16 en sus propias cargas.

## Benchmarks y rendimiento

Resultados publicados en la model card (temperatura 1.0, protocolo Locai Index v0.1):

| Benchmark | Original BF16 | Locai NVFP4 | Meta NVFP4 | Recuperacion |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 (avg@3) | 94,3 | 94,4 | 94,1 | 100,1% |
| IFBench (avg@3) | 79,6 | 77,6 | 78,3 | 97,5% |
| Terminal-Bench 2.1 (avg@3) | 79,4 | 80,5 | 78,7 | 101,4% |
| SciCode (avg@3) | 52,1 | 51,8 | 50,5 | 99,4% |
| AutomationBench 1.0.6 (avg@1) | 84,6 | 85,2 | 85,6 | 100,7% |
| Locai Index | 78,0 | 77,9 | 77,4 | 99,9% |

Divergencia KL respecto a BF16 (menor es mejor):

| Dominio | Locai NVFP4 | Meta NVFP4 |
|---|---:|---:|
| Texto (C4) | 0,022 | 0,045 |
| Codigo (github-code-clean) | 0,019 | 0,042 |
| Contexto largo (92K-115K) | 0,015 | 0,027 |

Delta de verbosidad (cambio en tokens de salida medianos frente a BF16, menor es mejor): LiveCodeBench +6% frente a +5%; IFBench +6% frente a +4%; Terminal-Bench 2.1 -5% frente a +19%; SciCode -1% frente a 0%; AutomationBench +1% frente a -4%.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 17,4 GB en pesos; con KV cache en BF16 y overhead de vLLM se recomienda al menos 24 GB de VRAM, aunque la cifra exacta no esta publicada.
- GPU recomendadas: NVIDIA Blackwell (B300 segun los benchmarks de velocidad). El formato NVFP4 requiere soporte de hardware Blackwell.
- GPU de consumo: cabe en GPUs Blackwell de gama alta con 24 GB o mas; no es compatible con generaciones anteriores sin soporte NVFP4.
- Despliegue: vLLM (recomendado, nightly con commit `17d1fbeb2` o posterior) y Locai OS mediante catalogo de modelos locales.
- Throughput medido en una NVIDIA B300 (1K entrada / 1K salida): 152 tokens/s con 1 peticion, 3.955 con 32 peticiones y 9.494 con 128 peticiones; con 8K entrada / 1K salida y 32 peticiones, 1.879 tokens/s. Frente a BF16 (97, 2.598, 7.333 y 1.552 respectivamente) supone hasta 1,6 veces mas velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16) | 30B | no disponible | BF16 | Apache 2.0 | Referencia de calidad; 3,4 veces mayor en disco |
| Muse-Glimmer-1.5-30B-NVFP4 (Meta) | 30B | no disponible | NVFP4 | Apache 2.0 | Cuantizacion oficial; mayor divergencia KL y menor throughput en las pruebas de Locai |
| locailabs/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 | Apache 2.0 | Mejor fidelidad y velocidad segun la model card |

No se dispone de datos sobre otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 exige hardware NVIDIA Blackwell; no funciona en GPUs anteriores.
- La model card recomienda vLLM nightly (commit `17d1fbeb2` o posterior) hasta que una version estable incluya soporte de embeddings de 4 bits para Muse.
- Es una cuantizacion independiente de Locai Labs, no una publicacion oficial de Meta.
- La recuperacion de IFBench es del 97,5%, la mas baja entre los benchmarks publicados; puede haber perdida en tareas de seguimiento de instrucciones.
- El delta de verbosidad positivo en LiveCodeBench e IFBench (+6%) implica respuestas algo mas largas que en BF16.
- Los benchmarks son del protocolo propio Locai Index v0.1; no son directamente comparables con otras evaluaciones publicas.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos.
- La licencia Apache 2.0 se complementa con una politica de uso adicional (USAGE_POLICY.md) que debe revisarse antes de uso comercial.
- El recuento de parametros (30B) procede del nombre del modelo y no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/locailabs/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion NVFP4 oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Licencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Politica de uso: https://huggingface.co/locailabs/Muse-Glimmer-1.5-30B-NVFP4/blob/main/USAGE_POLICY.md
- Locai Labs: https://locailabs.com
- Documentacion de vLLM bench serve: https://docs.vllm.ai/en/latest/cli/bench/serve/
