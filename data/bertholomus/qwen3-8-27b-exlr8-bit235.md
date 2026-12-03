# bertholomus/Qwen3.8-27B-exlr8-bit235

## Resumen

Qwen3.8-27B-exlr8-bit235 es una cuantizacion mixta de tipo trellis del modelo Qwen/Qwen3.8-27B, publicada por el usuario bertholomus (Albert Lee / BertholomusAI) en colaboracion con KindlingAI. No se trata de un modelo entrenado desde cero, sino de una receta de compresion agresiva (2,350 bits por peso de media) disenada especificamente para ejecutar un transformer denso de 27.000 millones de parametros en Macs con Apple Silicon de 24 GB de memoria unificada, manteniendo la ventana de contexto nativa completa de 262.144 tokens y el modulo de vision multimodal.

El artefacto se distribuye en formato safetensors con shards alineados a 64 KiB y depende del motor de inferencia propietario `tesserax` (version 0.4.16 o superior), construido sobre el stack Tessera de KindlingAI. Incorpora decodificacion especulativa nativa mediante un drafter MTP (multi-token prediction) de una capa, y activa por defecto la torre ViT de 27 capas de Qwen3.5 para entrada de imagenes.

Su relevancia actual radica en que demuestra que es posible servir un modelo de 27B con contexto de 256K y vision en hardware de consumo con memoria unificada de 24 GB, con una huella en memoria de 12 GB y throughput de entre 10 y 24 tokens por segundo segun la carga de trabajo, algo que las cuantizaciones convencionales de 4 bits no permiten en ese rango de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) con ViT multimodal Qwen3.5 y drafter MTP de 1 capa; cuantizacion trellis PMCGX mixta K2/K3 |
| Parametros totales | 27.000 millones (modelo base; no se especifica el recuento exacto en la model card) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | exlr8-v4 PMCGX trellis mixta: 2,350 bpw de media (165/400 matrices en K3, 235/400 en K2); lm_head en BF16 repackado a int4_g32 en Metal; KV cache en FP8 |
| Idiomas soportados | no disponible (la model card menciona pruebas en prosa, CJK, codigo, matematicas y JSON, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards de 64 KiB alineados), manifiesto JSON, hashes SHA256 y plantilla de chat Jinja |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base Qwen3.8-27B (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion corresponderia a la model card original de Qwen, no incluida aqui. Lo que si se documenta es el proceso de cuantizacion: se aplica un esquema trellis PMCGX de precision mixta sobre las 400 capas lineales densas del transformer, asignando K3 (mayor precision) a 165 matrices y K2 a 235, seleccionadas mediante el criterio `(herr_k2 - herr_k3) / bytes`. Los embeddings no atados (`embed_tokens`) se sirven desde el host PleStore y el `lm_head` se mantiene en BF16, repackandose a int4_g32 en tiempo de carga sobre Metal.

El paquete incorpora dos modulos adicionales: un drafter MTP nativo de Qwen3.5 de una capa (0,85 GB) que comparte el `lm_head` del modelo objetivo mediante un prefijo adaptativo `DraftVocab`, y una torre ViT de 27 capas en BF16 con merger espacial 2x2 (0,94 GB) que se carga automaticamente. La inferencia usa atencion con RoPE 3D multimodal (M-RoPE) y decodificacion especulativa adaptativa con 7 tokens de borrador, manteniendo paridad exacta token a token con la generacion sin MTP (100% de coincidencia en modo greedy).

## Capacidades

- Generacion de texto en prosa, con throughput medido entre 10,36 y 12,17 tok/s en cuatro categorias de prosa.
- Razonamiento en modo thinking: la suite QA de razonamiento obtiene 10/10 en modo thinking y 9/10 en modo directo.
- Generacion de codigo, con rendimiento especialmente alto (15,27-18,74 tok/s en Python, 3,0x respecto a la version sin MTP).
- Razonamiento matematico (16,53 tok/s en pruebas de matematicas).
- Generacion de JSON estructurado (18,62 tok/s, la carga mas rapida).
- Vision multimodal nativa: localizacion espacial exacta, OCR de graficos y procesamiento multi-imagen mediante la torre ViT Qwen3.5.
- Soporte multilingue parcial: se reportan pruebas en CJK con 11,91 tok/s, aunque no se declara la lista completa de idiomas.
- Decodificacion especulativa MTP-7 con paridad exacta respecto a la generacion estandar.
- Servicio concurrente de hasta 4 slots con batching de hasta 512 filas.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac de 24 GB: el modelo alcanza 15-18 tok/s en generacion de Python, lo que permite autocompletado y generacion de funciones en un flujo de trabajo interactivo sin depender de la nube.
- Procesamiento de documentos largos: con 262.144 tokens de contexto se pueden analizar contratos, informes o bases de codigo completas en una sola pasada, manteniendo la ventana nativa sin truncamiento.
- Analisis de graficos y capturas de pantalla: la torre ViT con M-RoPE 3D permite OCR de graficos y localizacion espacial exacta, util para extraer datos de figuras o interfaces en pipelines de documentacion tecnica.
- Extraccion de datos estructurados: la generacion de JSON a 18,62 tok/s lo hace adecuado para convertir texto libre en esquemas validables dentro de procesos ETL o de enriquecimiento de datos.
- Razonamiento multi-paso en modo thinking: util para tareas de planificacion, depuracion logica o resolucion de problemas matematicos donde se requiere una cadena de razonamiento explicita antes de la respuesta.
- Servicio multiusuario ligero: con 4 slots concurrentes y hasta 24,34 tok/s agregados en cargas mixtas, puede atender a un pequeno equipo de desarrollo o investigacion desde una unica maquina.
- Prototipado de agentes y asistentes conversacionales en local: la combinacion de contexto largo, vision y modo thinking permite iterar sobre disenos de agentes sin costes de API, aunque el soporte de tool calling no esta documentado.

## Benchmarks y rendimiento

Calidad frente a BF16 (conjunto de validacion retenido):

| Metrica | Resultado |
|---|---:|
| KLD frente a BF16 | 0,1216 |
| Perplejidad | 5,7219 |
| Acuerdo Top-1 | 83,51% |
| Suite QA directa / thinking | 9/10 directa, 10/10 thinking |
| Paridad greedy MTP vs sin MTP | 100% de coincidencia exacta token a token |
| Vision E2E (ViT qwen35 + M-RoPE 3D + MTP-7) | Localizacion espacial, OCR de graficos y multi-imagen correctos |

Rendimiento en Apple M4 Mac mini de 24 GB (contexto 262.144, 4 slots, KV cache FP8, MTP-7 adaptativo):

| Carga de trabajo | Throughput |
|---|---:|
| Prosa en solitario (caliente, 4 categorias) | 10,36 - 12,17 tok/s |
| CJK en solitario (caliente) | 11,91 tok/s |
| Codigo Python en solitario | 15,27 - 18,74 tok/s (3,0x frente a sin MTP) |
| Matematicas en solitario | 16,53 tok/s |
| JSON estructurado en solitario | 18,62 tok/s |
| QA con thinking (10/10, mediana) | 12,69 tok/s (10,74 - 15,15 tok/s) |
| Prosa concurrente N=1 / 2 / 3 / 4 | 10,73 / 16,23 / 20,46 / 21,63 tok/s |
| Carga mixta concurrente N=2 / 3 / 4 | 18,24 / 23,67 / 24,34 tok/s |
| Huella de memoria en vivo (con vision / solo texto) | 12 GB / 10 GB (0 OOM) |
| `tesserax size` estatico (262K ctx, 4 slots, texto + MTP) | `fits: true` (18,92 GB <= 19,07 GB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: disenado para Macs con Apple Silicon de 24 GB de memoria unificada, con `iogpu.wired_limit_mb=0` y un conjunto de trabajo Metal de 17,76 GiB. Huella en vivo de 12 GB con vision y 10 GB solo texto.
- GPU recomendadas: Apple M4 (validado en Mac mini de 24 GB); no se documentan pruebas en A100, H100 ni RTX 4090, y el motor `tesserax` esta orientado a Metal.
- GPU de consumo: el objetivo declarado es Apple Silicon de 24 GB; no hay datos de funcionamiento en GPUs discretas NVIDIA o AMD.
- Despliegue: exclusivamente mediante el motor `tesserax` v0.4.16 o superior (stack Tessera de KindlingAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,36-18,74 tok/s en solitario segun la carga, y hasta 24,34 tok/s agregados con 4 peticiones concurrentes mixtas.
- Almacenamiento: descarga total de 14,21 GB con vision incluida; 13,27 GB (13.265.817.600 bytes) para texto mas MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-exlr8-bit235 | 27B (denso) | 262.144 | Trellis mixta 2,350 bpw | Apache 2.0 | Hugging Face, motor `tesserax` |
| Qwen/Qwen3.8-27B (base) | 27B (denso) | 262.144 | BF16 original | Apache 2.0 | Hugging Face, ecosistema amplio |
| Cuantizaciones GGUF de 27B en 4 bits | 27B (denso) | Limitado por memoria disponible | Q4_K_M y similares | Segun modelo base | llama.cpp, Ollama |

La diferencia principal frente al modelo base es la reduccion de memoria (de decenas de GB en BF16 a unos 12 GB en ejecucion), a costa de una perplejidad de 5,7219 y un KLD de 0,1216 frente a BF16. Frente a GGUF de 4 bits, la receta bit235 baja a 2,350 bpw y mantiene contexto completo de 262K y vision, pero queda atada a un motor propietario. No se dispone de datos de benchmarks comparativos directos con otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor `tesserax` v0.4.16 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integracion en infraestructuras existentes.
- La descarga integrada desde el Hub (`--model hf:...`) omite los ficheros de la torre de vision en v0.4.16; es necesario usar `hf download` manualmente para obtener la funcionalidad multimodal.
- Degradacion de calidad respecto a BF16: KLD de 0,1216, perplejidad de 5,7219 y acuerdo Top-1 del 83,51%, lo que implica divergencias en la generacion frente al modelo original.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion agresiva puede amplificarlo en tareas de razonamiento largo.
- No se declara la lista de idiomas soportados; las pruebas CJK son puntuales y no garantizan cobertura multilingue amplia.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de esas interfaces.
- Validado unicamente en Apple M4 de 24 GB; el rendimiento en otros chips Apple Silicon (M1, M2, M3, M4 Pro/Max) no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del motor Tessera, que pueden tener terminos propios.
- El autor reporta 0 likes y 3.636 descargas, lo que indica una validacion comunitaria todavia limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bertholomus/Qwen3.8-27B-exlr8-bit235
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del motor Tessera: https://github.com/kindlingai/tessera
- Pull request de soporte de vision: https://github.com/kindlingai/tessera/pull/1377
- Perfil de Matt Mastracci: https://x.com/mmastrac
- Perfil de Chuck: https://x.com/ck2084
- Perfil de Steve: https://x.com/coffeedev
