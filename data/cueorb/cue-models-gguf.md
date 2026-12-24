# CueOrb/Cue-Models-GGUF

## Resumen

Cue Models GGUF es el repositorio oficial de pesos cuantizados en formato GGUF del navegador Cue Browser (cueorb.com), publicados por CueOrb. Reúne una flota completa de modelos afinados para navegación autónoma de navegador, orquestación de escritorio en Windows, generación de esquemas JSON estrictos para tool calling y recuperación semántica RAG híbrida local, con procesamiento íntegramente en el dispositivo.

El repositorio incluye cuatro tiers de generación de texto (Nano 0.8B, Mini 2B, Pro 9B y Ultra 30B MoE con 3B activos), dos embeddings RAG (0.6B y 4B), dos modelos de reranking (0.6B y 4B), un modelo de voz de 82M con 14 voces y proyectores multimodales (mmproj) para visión y audio. Todos los ficheros son modelos fusionados de archivo único, listos para ejecutarse con llama.cpp sin configuración manual de adaptadores.

Su relevancia actual reside en el despliegue de agentes autónomos locales con privacidad soberana: el modelo está entrenado con datos sintéticos de SFT y DPO para operar herramientas JSON sin rechazos y con recuperación de contexto largo, y su manifiesto `manifest.json` permite actualizaciones incrementales verificadas por SHA-256. Los pesos completos declarados en los metadatos del Hub ascienden a 30.532.122.624 parámetros (correspondientes al tier Ultra 30B) y el repositorio ocupa 141,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tiers 0.8B, 2B, 9B) y MoE (tier Ultra 30B con 3B activos); modelos RAG basados en Qwen3-Embedding y Qwen3-Reranker; decodificador acústico para voz |
| Parametros totales | 30.532.122.624 (tier Ultra 30B, metadato del Hub); tiers individuales: 0.8B, 2B, 9B, 30B, 0.6B, 4B, 82M |
| Parametros activos | 3B (solo tier Ultra 30B MoE, segun denominacion A3B) |
| Longitud de contexto | No disponible de forma numerica; la model card menciona capacidad de recall ultra-largo |
| Tipos de cuantizacion | Q4_K_M (tiers Nano, Mini, Pro, Ultra y RAG 4B), Q8_0 (RAG Embed/Rerank 0.6B), F32 (voz 82M), F16 (proyectores mmproj) |
| Idiomas soportados | No disponibles (el repositorio no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico fusionado) y proyectores mmproj en GGUF F16 |

## Arquitectura y entrenamiento

Los tiers de generación parten de modelos base abiertos de Qwen Team / Alibaba Cloud (Qwen3 y Qwen3.5) bajo licencia Apache 2.0, sobre cuantizaciones GGUF de Unsloth AI, Qwen y gorse-io, y se fusionan con `llama-export-lora` (MIT) de llama.cpp. El tier Ultra emplea una arquitectura MoE con 30B de parametros totales y 3B activos, lo que reduce el coste de inferencia manteniendo la capacidad del modelo grande.

El entrenamiento combina SFT y DPO: 2.731 muestras SFT y 394 DPO para Nano, Mini y Pro; 760 SFT y 160 DPO para Ultra. Cada tier incorpora un delta QR-SVD de bajo rango (entre 12,79 MB y 58,21 MB) con similitud coseno media entre 0,9694 y 0,9871. Las cifras declaradas de la evaluacion son: DPO acc 86,25 % (Nano), 87,50 % (Mini), 88,89 % (Pro) y 71,88 % (Ultra); perplejidad antes/despues de 6,764 a 2,479 (Nano), 5,973 a 1,993 (Mini), 4,785 a 1,519 (Pro) y 44,625 a 3,671 (Ultra). Todos superan el harness en vivo con 24/24 (100 %) y una prueba de 8 h ("deep soak", Pack 0.0.18) con CRUD completo sin rechazos.

Los modelos RAG Embed (0.6B y 4B) y RAG Rerank (0.6B y 4B) derivan de Qwen3-Embedding y Qwen3-Reranker. El modelo de voz Cue Voice 82M incluye 14 voces propias y de mascotas, entrenado en Kaggle con 2xT4 y verificado en vivo con llama-server.exe generando WAV a 24 kHz con RTF ~0,09. Los proyectores mmproj F16 aportan visión a Nano, Mini y Pro, y un banco de estilos de 68 voces al modelo de voz.

## Capacidades

- Generacion de texto conversacional y razonamiento en el dispositivo.
- Navegacion autonoma de navegador para Cue Browser.
- Orquestacion de escritorio Windows y automatizacion de tareas GUI.
- Emision de esquemas JSON estrictos compatibles con tool calling y function calling.
- Agentes multi-paso con ejecucion de herramientas y estado persistente.
- RAG semantico hibrido: embeddings (0.6B y 4B) con soporte MRL@512 y reranking (0.6B y 4B) con deteccion de resultados envenenados.
- Capacidad multimodal de vision mediante proyectores mmproj F16 en los tiers Nano, Mini y Pro.
- Sintesis de voz con 14 voces y decodificador acustico en Cue Voice 82M.
- Recuperacion de contexto largo ("ultra-long recall") y operaciones CRUD completas.
- Actualizacion automatica mediante manifiesto firmado con verificacion SHA-256.

## Casos de uso

- Agente de navegador local: Cue Browser descarga un GGUF por tier y el modelo ejecuta clics, relleno de formularios y navegacion multi-paso sin enviar datos a la nube, lo que lo hace adecuado para entornos con requisitos de privacidad.
- Automatizacion de escritorio Windows: los modelos Nano y Mini (0.8B y 2B) caben en equipos sin GPU y generan acciones JSON para controlar aplicaciones de escritorio, con actualizaciones incrementales verificadas por el manifiesto.
- Atencion al cliente automatizada con RAG: los pares Cue RAG Embed y Rerank (0.6B y 4B) permiten construir un pipeline de recuperacion semantica y reordenamiento 100 % local, con metricas declaradas de MRR@5 0,8908 para lo Embed 0.6B y margen +0,9499 para el Reranker 4B.
- Generacion de codigo asistida por agente: el tier Pro 9B (6,41 GB en Q4_K_M) soporta tool calling estricto y puede integrarse en pipelines que llaman a herramientas, ejecutan scripts y validan salidas JSON.
- Asistente de voz para aplicaciones Companion: Cue Voice 82M (59 MB en F32, RTF ~0,09) sintetiza respuestas a 24 kHz en tiempo real junto con los 68 estilos de voz, apto para mascotas digitales y agentes conversacionales.
- Automatizacion de pruebas y reprocesamiento de documentos con vision: los proyectores mmproj F16 añaden lectura de capturas de pantalla a Nano, Mini y Pro, permitiendo a un agente verificar el estado visual de una interfaz tras cada accion.
- Portales empresariales y backoffice: el tier Ultra 30B MoE A3B (17,62 GB en Q4_K_M) procesa tareas de razonamiento largas y de razonamiento multi-paso en servidores con una GPU de 24 GB o dos de 16 GB, manteniendo 3B activos para latencias bajas.

## Benchmarks y rendimiento

Las cifras publicadas por el autor corresponden a su harness interno, no a benchmarks academicos estandar (MMLU, HumanEval, GSM8K).

| Modelo | Harness en vivo | DPO acc | Perplejidad | Delta QR-SVD | mean_cos |
|---|---|---|---|---|---|
| Cue Nano 0.8B | 24/24 (100 %) | 86,25 % | 6,764 -> 2,479 | 12,79 MB | 0,9871 |
| Cue Mini 2B | 24/24 (100 %) | 87,50 % | 5,973 -> 1,993 | 21,84 MB | 0,9696 |
| Cue Pro 9B | 24/24 (100 %) | 88,89 % | 4,785 -> 1,519 | 58,21 MB | 0,9787 |
| Cue Ultra 30B (MoE A3B) | 24/24 (100 %) | 71,88 % | 44,625 -> 3,671 | 26,77 MB | 0,9694 |

| Modelo RAG | Harness en vivo | Margen Top-1 | Otras metricas |
|---|---|---|---|
| RAG Embed 0.6B | 6/6 (100 %) | +0,3361 | MRL@512 +0,3332; HF PairAcc 100 %; MRR@5 0,8908; margen +0,5351 |
| RAG Embed 4B | 6/6 (100 %) | +0,2967 | MRL@512 +0,2949; HF margen coseno +0,4430 |
| RAG Rerank 0.6B | 6/6 (100 %, --reranking Top-1) | MeanMargin +0,7480 | MeanPos 1,0000; MeanPoison 0,1006; HF margen +0,9127 |
| RAG Rerank 4B | 6/6 (100 %, --reranking Top-1) | MeanMargin +0,8706 | MeanPos 0,9363; MeanPoison 0,0517; HF PairAcc 100 %; margen +0,9499 |
| Cue Voice 82M | 14/14 | No aplica | RTF ~0,09; WAV 24 kHz |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros conjuntos estandarizados.

## Requisitos de hardware

- VRAM estimada por tier en Q4_K_M (sin contar KV cache): Nano 0.8B ~510 MB, Mini 2B ~1,20 GB, Pro 9B ~6,41 GB, Ultra 30B ~17,62 GB; RAG Embed/Rerank 0.6B ~610 MB en Q8_0 y 4B ~2,33 GB en Q4_K_M; Cue Voice 82M ~59 MB en F32.
- GPUs recomendadas: RTX 3060 12 GB o RTX 4090 24 GB para los tiers Mini y Pro; A100 40/80 GB o H100 para Ultra 30B con contexto largo y batching; RTX 4060 de 8 GB cubre el tier Nano con holgura.
- En GPU de consumidor: Nano, Mini, RAG 0.6B, RAG 4B y Voice caben incluso en iGPU o CPU; Pro 9B cabe en RTX 3060 12 GB o superior; Ultra 30B exige una GPU de 24 GB o reparto en dos de 16 GB.
- Despliegue: llama.cpp (llama-server, llama-cli), Ollama y cualquier runtime compatible con GGUF; los endpoints son compatibles con la API de tipo OpenAI (tag "endpoints_compatible"). Para vision debe cargarse el mmproj F16 correspondiente.
- Latencia y throughput: no disponibles de forma general; la unica cifra publicada es RTF ~0,09 para Cue Voice 82M en llama-server.exe con entrada de audio de 24 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cue Models GGUF (repo) | 0.8B a 30B MoE A3B, 82M voz, 0.6B/4B RAG | No disponible | 24/24 en harness interno; DPO acc hasta 88,89 % | Apache-2.0 | Hugging Face, 38.693 descargas, 2 likes |
| Qwen3 / Qwen3.5 base | Familia completa de Qwen | Segun variante | Benchmarks publicos estandar | Apache-2.0 | Hugging Face oficial |
| Modelos GGUF de RAG locales (p. ej. Qwen3-Embedding y Qwen3-Reranker cuantizados) | 0.6B y 4B | Segun variante | Metricas MTEB publicas | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados que permitan comparar directamente los tiers Cue con alternativas de mismo tamano en tareas de agente de navegador, por lo que la comparativa se limita a origen, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento de SFT y DPO con datos propios (2.731 y 394 muestras en los tiers densos, 760 y 160 en Ultra) puede introducir sesgos hacia las tareas de Cue Browser que no estan documentados.
- Riesgo de alucinacion: alto en tareas fuera del dominio (los benchmarks publicados solo cubren harness de agente y metricas internas); no hay evaluaciones de dominio general como MMLU o GSM8K.
- Contexto e idioma: la model card no declara longitud de contexto ni idiomas soportados; el uso en castellano no esta verificado.
- Restricciones de licencia: los pesos Cue se publican bajo Apache-2.0, pero las cuantizaciones GGUF base de Unsloth AI, Qwen y gorse-io y los modelos fundacionales de Qwen Team tienen sus propios terminos; revisar `THIRD_PARTY_NOTICES.txt`.
- Caveats de produccion: los archivos son modelos fusionados sin adaptadores separados en el repositorio principal (los adaptadores historicos residen en `adapters/`); las actualizaciones se aplican de forma atomica y verificada por SHA-256, por lo que conviene fijar versiones concretas en produccion. El tier Ultra 30B muestra un DPO acc de 71,88 %, notablemente inferior al resto (86-89 %). El perplejidad antes de entrenamiento del tier Ultra (44,625) indica un punto de partida muy diferente al de los tiers densos, relevante al evaluar su convergencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CueOrb/Cue-Models-GGUF
- Manifiesto de actualizaciones: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/manifest.json
- Directorio de adaptadores: https://huggingface.co/CueOrb/Cue-Models-GGUF/tree/main/adapters
- Licencia: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/CueOrb/Cue-Models-GGUF/blob/main/THIRD_PARTY_NOTICES.txt
- Sitio del propietario (Cue Browser): https://cueorb.com
- llama.cpp (runtime y export fusionado): https://github.com/ggml-org/llama.cpp
