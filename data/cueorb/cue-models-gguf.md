# CueOrb/Cue-Models-GGUF

## Resumen

Cue Models GGUF es una familia de pesos cuantizados en formato GGUF publicada por CueOrb para Cue Browser (cueorb.com), un navegador con IA local. Los modelos estan afinados para navegacion autonoma de navegador, orquestacion de escritorio en Windows, generacion de esquemas JSON estrictos para tool calling, privacidad local y recuperacion/rereranking RAG semantico hibrido. El repositorio agrupa siete variantes de generacion y recuperacion, desde 0,6B hasta 30B, mas tres proyectores de vision (`mmproj`) en F16.

La variante de mayor tamano, Cue Heavy 30B, es un modelo de mezcla de expertos (MoE) con unos 30.532 millones de parametros totales y aproximadamente 3.000 millones activos por token (denominacion A3B), distribuida en un unico archivo Q4_K_M de 17,28 GB. El resto de la flota cubre tiers ligeros (0,8B y 2B), un tier medio de 9B y dos embeddings (0,6B y 4B) mas un reranker de 4B. Todos los pesos son archivos GGUF listos para ejecutar con llama.cpp, sin necesidad de configurar adaptadores manualmente.

La relevancia actual reside en que la familia esta disenada para despliegue local en el navegador con actualizaciones automaticas firmadas mediante `manifest.json` y verificacion SHA-256, lo que facilita mantener flotas de modelos en equipos de usuario final. La licencia es Apache 2.0 y los modelos derivan de pesos base de Qwen (Qwen3, Qwen3.5, Qwen3-Embedding, Qwen3-Reranker) cuantizados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 / Qwen3.5; la variante Heavy es MoE (A3B) |
| Parametros totales | 30.532.122.624 (variante Heavy 30B); resto de tiers: 0,6B, 0,8B, 2B, 4B, 9B |
| Parametros activos | ~3B en Cue Heavy 30B (MoE A3B); no aplica al resto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (generacion y reranker), Q8_0 (RAG Embed 0.6B), F16 (proyectores de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico); proyectores de vision en GGUF F16 |

## Arquitectura y entrenamiento

La familia se construye sobre modelos base abiertos de Qwen (Qwen3, Qwen3.5, Qwen3-Embedding y Qwen3-Reranker), con pesos cuantizados por Unsloth AI, Qwen y gorse-io, y fusionados mediante `llama-export-lora` de llama.cpp. Cue Heavy 30B emplea una arquitectura de mezcla de expertos con unos 30.500 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El resto de tiers son modelos densos de 0,6B a 9B.

El ajuste fino se orienta a tareas de agente: navegacion autonoma de navegador, orquestacion de escritorio en Windows, emision de JSON estricto para esquemas de herramientas y recuperacion/rereranking RAG. La model card reporta reducciones de perdida SFT del 69,1 % en Cue Mid 9B y del 80,4 % en Cue Heavy 30B, con una perplejidad 10,5 veces menor en este ultimo. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento orientado a tareas de agente.
- Tool calling con esquemas JSON estrictos, pensado para invocar funciones de navegador y escritorio.
- Navegacion autonoma de navegador y orquestacion de escritorio en Windows.
- Recuperacion semantica RAG (embeddings de 0,6B y 4B) y rereranking (4B).
- Soporte de vision nativo en los tiers Ultra-Lite 0.8B, Lite 2B y Mid 9B mediante proyectores `mmproj` F16.
- Actualizacion automatica de pesos firmada con verificacion SHA-256 a traves de `manifest.json`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de navegador: Cue Heavy 30B puede ejecutar flujos de navegacion multi-paso (rellenar formularios, extraer datos, encadenar acciones) emitiendo llamadas a herramientas en JSON estricto, lo que encaja con su evaluacion de 34/34 comandos liberados.
- Asistente de escritorio en Windows: los tiers Lite 2B y Mid 9B permiten orquestar acciones del sistema operativo en local sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Recuperacion documental local: Cue RAG Embed 0.6B (Q8_0, 610 MB) ofrece busqueda semantica con un 88,8 % de acierto Top-1 y puede ejecutarse en equipos modestos.
- Reranking de resultados: Cue RAG Rerank 4B reduce la puntuacion de pares negativos dificiles de 0,488 a 0,0068, util para mejorar la precision de pipelines RAG existentes.
- Despliegue en equipos de usuario final: Cue Ultra-Lite 0.8B (508 MB) y Cue Lite 2B (1,19 GB) caben en memoria de sistemas consumer y permiten streaming local rapido.
- Procesamiento de capturas y documentos con vision: los proyectores `mmproj` de 0,8B, 2B y 9B permiten interpretar imagenes de pantalla o documentos escaneados dentro del navegador.
- Flotas con actualizacion continua: el manifiesto firmado con verificacion SHA-256 facilita distribuir revisiones 0.0.x a instalaciones existentes sin intervencion manual.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas reportadas en la model card, no benchmarks estandar de la comunidad.

| Modelo | Evaluacion reportada |
|---|---|
| Cue Ultra-Lite 0.8B | 10/10 comandos liberados, 0 % de fuga de marca Qwen, vision nativa |
| Cue Lite 2B | 10/10 comandos liberados, esquemas JSON limpios, streaming local rapido |
| Cue Mid 9B | 10/10 comandos liberados + 23/24 en evaluacion core; perdida SFT -69,1 % |
| Cue Heavy 30B | 34/34 (100 %) comandos liberados + core; perdida -80,4 %, perplejidad 10,5x menor |
| Cue RAG Embed 0.6B | 88,8 % Top-1 en recuperacion, 100 % de acierto en pares negativos dificiles |
| Cue RAG Embed 4B | +61,2 % de margen de separacion coseno, 100 % de acierto en pares |
| Cue RAG Rerank 4B | Puntuacion de negativos dificiles 0,488 -> 0,0068 (-98,6 %), margen +0,9905 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Cue Ultra-Lite 0.8B: archivo Q4_K_M de 508 MB; cabe en cualquier GPU consumer con 2 GB o mas de VRAM.
- Cue Lite 2B: archivo Q4_K_M de 1,19 GB; ejecutable en GPUs integradas y dedicadas de gama baja con 4 GB de VRAM.
- Cue Mid 9B: archivo Q4_K_M de 5,29 GB; requiere aproximadamente 6-8 GB de VRAM, por lo que encaja en RTX 3060, RTX 4060 y superiores.
- Cue Heavy 30B (MoE A3B): archivo Q4_K_M de 17,28 GB; necesita alrededor de 18-20 GB de VRAM, lo que lo situa en RTX 4090 (24 GB), A100 o H100; no cabe en GPUs consumer de 16 GB o menos.
- Cue RAG Embed 0.6B: 610 MB en Q8_0; ejecutable en CPU.
- Cue RAG Embed 4B y Rerank 4B: 2,33 GB cada uno; aptos para GPUs de 6 GB o mas.
- Despliegue: llama.cpp como runtime principal; tambien vLLM, Ollama y TGI pueden servir los GGUF segun soporte.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cue Heavy 30B (MoE A3B) | 30,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M | Afinado para agente de navegador y tool calling |
| Qwen3 base (familia) | 0,6B a 30B+ | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base del que derivan los Cue |
| Cue Mid 9B | 9B | no disponible | Apache 2.0 | GGUF Q4_K_M | Tier medio denso, 5,29 GB |
| Cue Lite 2B | 2B | no disponible | Apache 2.0 | GGUF Q4_K_M | Tier ligero con vision |

La comparacion con alternativas de terceros no esta disponible en la informacion proporcionada; los unicos modelos directamente comparables son los Qwen base y los otros tiers de la propia familia.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos ni sobre composicion del dataset de entrenamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Longitud de contexto e idiomas soportados no estan documentados, lo que dificulta planificar despliegues con requisitos de contexto largo o multilingues.
- Los benchmarks reportados son evaluaciones internas del autor, no verificadas de forma independiente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy baja y poca validacion externa.
- La licencia Apache 2.0 permite uso comercial, pero se debe revisar `THIRD_PARTY_NOTICES.txt` por las obligaciones de atribucion derivadas de los pesos base de Qwen y las cuantizaciones de terceros.
- La orientacion especifica a Cue Browser y Windows puede limitar su utilidad fuera de ese ecosistema.
- El actualizador automatico depende de `manifest.json` firmado; conviene verificar la cadena de confianza antes de aceptar actualizaciones en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CueOrb/Cue-Models-GGUF
- Cue Browser: https://cueorb.com
- Manifiesto de actualizaciones: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/manifest.json
- Licencia: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/THIRD_PARTY_NOTICES.txt
- Adaptadores legacy: https://huggingface.co/CueOrb/Cue-Models-GGUF/tree/main/adapters
