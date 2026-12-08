# batiai/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), publicado el 3 de diciembre de 2026 bajo licencia Apache 2.0. Combina una arquitectura hibrida que integra Gated DeltaNet con Qwen Sparse Attention, embeddings de n-gramas y conexiones residuales con hiper-conexiones, ademas de un codificador de vision que lo habilita para tareas image-text-to-text. Su diseno mantiene una huella de computo de aproximadamente 3B parametros activos por token, lo que lo situa en la clase de eficiencia de inferencia de los modelos "3B active".

La version aqui descrita es una cuantizacion GGUF producida por BatiAI (batiai/Qwen4-35B-A3B-GGUF), calibrada con imatrix y orientada a ejecucion local en Apple Silicon y GPUs de consumo mediante llama.cpp y Ollama. El repositorio incluye los cuantos IQ4_XS y Q4_K_M, el proyector de vision en BF16 y el fichero imatrix. Cada cuantizacion supero un control de publicacion que verifica carga, firma del autor, generacion en coreano (greedy y con muestreo), aritmetica y parseo real de tool_calls.

El modelo es relevante porque ofrece contexto nativo de 1M tokens, capacidades agenticas con tool calling, vision integrada y un rendimiento de decodificacion en la clase de 3B activos, todo ello con pesos abiertos y licencia permisiva para uso comercial. No obstante, arrastra un problema conocido del modelo original: mezcla palabras en chino (y ocasionalmente japones o ingles) dentro de respuestas en coreano, comportamiento que la cuantizacion no introduce ni corrige.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet + Qwen Sparse Attention, embeddings de n-gramas, hiper-conexiones (gated residual), codificador de vision |
| Parametros totales | 55.518.065.792 (~55,5B, incluye ~20B de tabla de embeddings de n-gramas) |
| Parametros activos | ~3B por token (clase "3B active") |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q6_K (todas con imatrix) |
| Idiomas soportados | en, ko, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con atencion hibrida: combina capas de Gated DeltaNet (un mecanismo de estado lineal) con Qwen Sparse Attention, lo que permite manejar contextos de hasta 1M tokens con un coste de atencion reducido. Incorpora ademas una tabla de embeddings de n-gramas de aproximadamente 20B parametros (bigramas y trigramas consultados en la capa 2), que actua como tabla de busqueda y no como computo denso, por lo que el throughput se mantiene en la clase de 3B activos. Las conexiones residuales usan hiper-conexiones (gated residual), y el modelo incluye un codificador de vision para entrada de imagenes.

La model card de la cuantizacion no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base Qwen/Qwen4-35B-A3B y no estan disponibles en la informacion proporcionada. La version GGUF elimina en la conversion la cabeza de prediccion multi-token (MTP, `--no-mtp`), que solo servia como borrador de decodificacion especulativa; el motivo es mantener metadatos consistentes entre versiones de llama.cpp y Ollama (un `block_count` obsoleto provoca segfault). El coste es que no se puede usar decodificacion especulativa MTP (`--spec-type draft-mtp`, aproximadamente +20% de velocidad de decodificacion segun reportes de la comunidad) con estos ficheros. La imatrix se calibro con 200 fragmentos de un corpus mixto (5,2 M caracteres, 19,2% hangul, mas ingles y codigo); los tensores de hiper-conexion (`hc_*`) no estan cubiertos por la imatrix, por lo que IQ3_XXS los mantiene en IQ4_NL.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento y modo thinking (etiquetas think) activable o desactivable en Ollama.
- Generacion de codigo y matematicas basicas (verificadas en el control de publicacion con pruebas aritmeticas).
- Vision: pipeline image-text-to-text, con proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` para entrada de imagenes en llama.cpp.
- Tool calling / function calling nativo; requiere `--jinja` en llama.cpp y se valido el parseo real de `tool_calls`.
- Capacidades agenticas y razonamiento multi-paso (tag "agentic").
- Multilingue en ingles, coreano, japones y chino; el coreano presenta mezcla de idiomas conocida (ver limitaciones).
- Ejecucion on-device en Apple Silicon y GPUs de consumo mediante llama.cpp/Ollama.

## Casos de uso

- Automatizacion de escritorio en macOS: integrado en BatiFlow para flujos de automatizacion locales con IA, aprovechando el soporte de tool calling y la ejecucion on-device sin enviar datos a la nube.
- Agente conversacional con contexto largo: el contexto nativo de 1M tokens permite mantener historiales extensos, documentacion completa o bases de codigo en una sola ventana sin trocear.
- Asistente de codigo en local: con tool calling y `--jinja`, puede integrarse en pipelines de CI/CD o en editores para generar, revisar y parchear codigo, ejecutandose en una unica GPU de 48 GB o en un Mac de 32 GB con IQ4_XS.
- Procesamiento de documentos con imagenes: el codificador de vision y el proyector mmproj permiten extraer y razonar sobre capturas, diagramas o formularios escaneados junto con texto.
- Atencion al cliente multilingue (en/ko/ja/zh): util para mercados de Asia Oriental, con la salvedad de la mezcla de idiomas en coreano que requiere post-procesado o validacion.
- Despliegue en estaciones de trabajo sin GPU dedicada: los cuantos IQ3_XXS, Q3_K_M e IQ4_XS caben en 32 GB de RAM, lo que habilita inferencia en Macs de gama alta y equipos con memoria unificada.
- Prototipado e investigacion de arquitecturas MoE hibridas: al ser pesos abiertos con licencia Apache 2.0, sirve para estudiar Gated DeltaNet, atencion dispersa y embeddings de n-gramas en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente aporta metricas internas de velocidad y de calidad del coreano en el control de publicacion:

| Metrica | IQ3_XXS | Q3_K_M | IQ4_XS | Q4_K_M | Q6_K |
|---|---:|---:|---:|---:|---:|
| Tamano del fichero (GiB) | 23,7 | 26,6 | 28,4 | 33,1 | 47,1 |
| RAM minima (GB) | 32 | 32 | 32 | 48 | 64 |
| Throughput GPU (t/s)* | 176 | 173 | 170 | 170 | 154 |
| Hangul en respuesta greedy coreana (%) | 66,2 | 64,6 | 64,7 | 65,5 | 64,4 |

\* `llama-bench -p 512 -n 128` con una NVIDIA RTX 6000 Ada (48 GB) y offload completo; es un indicador relativo entre cuantos, no una cifra de Mac.

## Requisitos de hardware

- VRAM/RAM estimada: IQ3_XXS y Q3_K_M caben en 32 GB; IQ4_XS en 32 GB; Q4_K_M en 48 GB; Q6_K en 64 GB. La RAM minima es conservadora (fichero completo residente); la tabla de n-gramas se mapea con mmap y en teoria podria residir mayoritariamente en SSD, permitiendo Macs de 24 GB con IQ3_XXS/Q3_K_M, aunque el autor no lo ha verificado.
- GPU recomendadas: NVIDIA RTX 6000 Ada (48 GB) para offload completo de IQ4_XS/Q4_K_M; A100 o H100 para contextos largos y lote alto; RTX 4090 (24 GB) solo cabe con cuantos parciales o descarga a RAM.
- GPU de consumo: si, en tarjetas con 24 GB o mas usando IQ3_XXS con offload parcial; en Apple Silicon, Macs de 32 GB o mas con IQ4_XS.
- Opciones de despliegue: Ollama (`batiai/qwen4-35b:iq3`, `:q3`, `:iq4`, `:q4`, `:q6`), llama.cpp (build con soporte Qwen4, PR #33626 del 2026-12-03 o posterior), llama-server con `--jinja` para tool calling y `--mmproj` para vision. vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: 154-176 t/s de decodificacion en RTX 6000 Ada con offload completo segun `llama-bench`; no hay cifras publicadas para Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (este, GGUF) | ~55,5B | ~3B | 1M | Apache 2.0 | GGUF | Vision, tool calling, on-device |
| Qwen3.6-35B-A3B (predecesor) | no disponible | ~3B | no disponible | no disponible | GGUF | Misma huella "3B active"; arquitectura anterior |
| Qwen/Qwen4-35B-A3B (BF16 upstream) | ~55,5B | ~3B | 1M | Apache 2.0 | safetensors | Pesos originales, sin cuantizar, con cabeza MTP |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Mezcla de idiomas en coreano: el modelo original inserta palabras en chino (a veces japones o ingles) en respuestas coreanas; medido en 11/20 prompts greedy con BF16 y 10-12/20 con los cuantos, y 39-67% con muestreo. No es un artefacto de la cuantizacion y afecta a usuarios de coreano, japones, chino y aleman segun reportes upstream.
- Alucinacion: no hay evaluacion publicada de tasas de alucinacion; al ser un modelo generativo de proposito general, requiere verificacion en dominios factuales.
- Cobertura idiomatica limitada: solo en, ko, ja, zh declarados; el rendimiento en castellano no esta documentado.
- Sin decodificacion especulativa MTP: la cabeza MTP se elimino en la conversion, por lo que se pierde la mejora de velocidad de aproximadamente +20% reportada con `--spec-type draft-mtp`.
- Requisito de version: llama.cpp necesita un build con soporte Qwen4 (PR #33626 o posterior); versiones anteriores fallan.
- Tool calling: requiere `--jinja`; sin esa opcion el parseo de llamadas a herramientas no funciona.
- Consumo de disco: el repositorio ocupa 67,3 GB y la tabla de n-gramas de ~20B anade peso significativo frente a un MoE de 35B convencional.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; conviene revisar los terminos del modelo base upstream.

## Enlaces

- Repositorio GGUF: https://huggingface.co/batiai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ollama: https://ollama.com/batiai/qwen4-35b
- BatiFlow: https://flow.bati.ai
- BatiAI: https://bati.ai
- Discusion upstream sobre mezcla de idiomas: https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/45
- Issue upstream (QwenLM/Qwen4#15): https://github.com/QwenLM/Qwen4/issues/15
- PR de soporte Qwen4 en llama.cpp: #33626 (2026-12-03)
