# kindlingai/qwen3.8-27b-exlr8-bit235

## Resumen

Qwen3.8-27B exlr8 (`bit235`) es una cuantizacion extrema del modelo Qwen/Qwen3.8-27B desarrollada por kindlingai, orientada especificamente a ejecutar un modelo multimodal de 27.000 millones de parametros en Macs con Apple Silicon de 24 GB de memoria unificada. Emplea una tecnica propietaria de cuantizacion en trellis denominada `exlr8-v4` con mezcla PMCGX de tipos `K2` y `K3`, alcanzando una media de 2,350 bits por peso (bpw) sobre las 400 capas lineales densas del modelo base.

El resultado es un artefacto de 14,21 GB (vision incluida) que preserva la ventana de contexto nativa completa de 262.144 tokens, soporta cuatro slots concurrentes y mantiene decodificacion especulativa MTP (multi-token prediction) de una capa con paridad exacta token a token frente a la inferencia sin MTP. La torre de vision nativa de Qwen3.5 (ViT de 27 capas en BF16 con merger espacial 2x2) se incluye por defecto, de modo que el modelo sirve peticiones multimodales con `image_url` a traves del motor Tessera.

La relevancia de esta ficha radica en que demuestra que un modelo denso de 27B con contexto de 256K y vision puede caber y funcionar en hardware de consumo de gama alta (un Mac mini M4 de 24 GB), algo que hasta hace poco requeria GPUs de datacenter. El precio a pagar es una tasa de generacion modesta (10-18 tok/s en decodificacion pura) y una fidelidad respecto a BF16 limitada (KLD 0,1216, acuerdo top-1 del 83,51%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) con torre de vision ViT de 27 capas y drafter MTP de 1 capa |
| Parametros totales | 27.000 millones (modelo base); cuantizado a 2,350 bpw medios |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Trellis `exlr8-v4` PMCGX mixto `K2`/`K3` (165 matrices en K3, 235 en K2); cabeza `lm_head` en int4_g32 sobre Metal; KV cache en FP8 |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen3.8-27B es multilingue, pero la model card no detalla la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (shards densos de 64 KiB alineados, vocab, MTP y vision separados) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 64 capas perteneciente a la familia Qwen3.5, con atencion 3D M-RoPE para el tratamiento multimodal y una torre de vision ViT de 27 capas en BF16 con merger espacial 2x2. Sobre esta base, kindlingai aplica una cuantizacion trellis de tipo `exlr8-v4` que asigna a cada una de las 400 matrices lineales densas un tipo `K2` o `K3` en funcion de la relacion entre la reduccion de error de reconstruccion (`herr_k2 - herr_k3`) y el coste en bytes, priorizando `K3` (mayor precision) en las 165 matrices mas sensibles y `K2` en las 235 restantes.

El artefacto incluye un drafter MTP nativo de una capa (0,85 GB) que comparte la `lm_head` del modelo objetivo mediante un prefijo adaptativo `DraftVocab`, lo que permite decodificacion especulativa sin duplicar el vocabulario. Los embeddings de tokens estan destados (untied) y se sirven desde el host `PleStore`, mientras que la cabeza de salida se repackea en carga a `int4_g32` sobre Metal. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base, ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original Qwen/Qwen3.8-27B y no se reproduce aqui.

La innovacion tecnica destacable es la combinacion de cuantizacion trellis agresiva (2,350 bpw) con un pipeline de inferencia 100% en la ruta rapida de Metal (cero operaciones en fallback), cache KV paginada en FP8 y decodificacion especulativa adaptativa (`--spec-adaptive`). Segun la model card, la paridad codiciosa entre MTP y no-MTP es del 100% exacto token a token.

## Capacidades

- Generacion de texto en prosa, codigo (Python), matematicas y JSON estructurado.
- Modo de razonamiento extendido (thinking) con suite de QA propia que reporta 10/10 en thinking y 9/10 en directo.
- Vision multimodal nativa: localizacion espacial exacta, OCR de graficos y razonamiento sobre multiples imagenes, servida via peticiones `image_url` compatibles con la API de chat de OpenAI.
- Decodificacion especulativa MTP-7 adaptativa con paridad exacta frente a inferencia estandar.
- Soporte de contexto largo de hasta 262.144 tokens con cuatro slots concurrentes.
- Capacidad multilingue: la model card reporta throughput en CJK (11,91 tok/s), lo que confirma manejo de chino/japones/coreano, aunque no se detalla la lista completa de idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la model card, aunque el modo thinking y el contexto largo lo habilitan tecnicamente.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo alcanza 15,27-18,74 tok/s en Python (3,0x respecto a no-MTP), lo que lo hace viable para autocompletado, generacion de funciones y revision de parches en un Mac mini M4 de 24 GB sin GPU dedicada.
- Procesamiento de documentos largos: con 262.144 tokens de contexto se pueden ingerir contratos, informes o libros completos en una sola pasada para resumen, extraccion de entidades o QA sobre el documento.
- Analisis de graficos y capturas: la torre de vision con OCR de graficos y localizacion espacial exacta permite extraer tablas y datos de imagenes de dashboards o papers.
- Generacion de JSON estructurado para pipelines: a 18,62 tok/s en JSON estructurado, es adecuado para tareas de extraccion y formateo en flujos de automatizacion locales.
- Razonamiento matematico asistido: 16,53 tok/s en tareas de matematicas y modo thinking con 10/10 en la suite de QA permiten usarlo como tutor o verificador de calculos.
- Servicio multiusuario ligero: con cuatro slots concurrentes y 21,63 tok/s agregados en prosa (N=4), puede atender a un pequeno equipo en una estacion de trabajo Apple Silicon.
- Prototipado multimodal sin nube: al incluir vision y contexto largo en 14,21 GB de descarga, sirve para experimentar con modelos multimodales en entornos con requisitos de privacidad o sin conectividad.

## Benchmarks y rendimiento

Calidad frente a BF16 (datos de la model card):

| Metrica | `bit235` + cabeza `int4_g32` |
|---|---:|
| KLD vs BF16 | 0,1216 |
| Perplejidad | 5,7219 |
| Acuerdo top-1 | 83,51% |
| Suite QA directa / thinking | 9/10 directo, 10/10 thinking |
| Paridad codiciosa MTP vs no-MTP | 100% exacto token a token |

Rendimiento en Mac mini M4 de 24 GB (contexto 262.144, 4 slots, KV FP8, MTP-7):

| Carga de trabajo | Throughput |
|---|---:|
| Prosa en solitario (caliente) | 10,36 - 12,17 tok/s |
| CJK en solitario (caliente) | 11,91 tok/s |
| Codigo Python en solitario | 15,27 - 18,74 tok/s (3,0x vs no-MTP) |
| Matematicas en solitario | 16,53 tok/s |
| JSON estructurado en solitario | 18,62 tok/s |
| QA thinking (mediana) | 12,69 tok/s (10,74 - 15,15) |
| Prosa concurrente N=1/2/3/4 | 10,73 / 16,23 / 20,46 / 21,63 tok/s |
| Mixto concurrente N=2/3/4 | 18,24 / 23,67 / 24,34 tok/s |
| Huella de memoria en vivo (con vision / solo texto) | 12 GB / 10 GB (0 OOM) |
| `tesserax size` estatico (262K ctx, 4 slots, texto + MTP) | fits: true (18,92 GB <= 19,07 GB) |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: disenado para Macs Apple Silicon de 24 GB (`iogpu.wired_limit_mb=0`, conjunto de trabajo Metal de 17,76 GiB). Huella en vivo de 12 GB con vision y 10 GB solo texto.
- GPU recomendadas: Apple M4 (validado en Mac mini M4 de 24 GB); cualquier Mac Apple Silicon con al menos 24 GB de memoria unificada deberia poder ejecutarlo, aunque no se han publicado pruebas en M1/M2/M3 ni en configuraciones de 32/64 GB.
- GPU de consumo x86 (RTX 4090, etc.): no disponible; el formato trellis y el motor Tessera estan orientados a Metal, no se documenta soporte CUDA.
- Opciones de despliegue: exclusivamente el motor `tesserax` v0.4.16 o superior (repositorio kindlingai/tessera). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion pura de 10,36 a 18,74 tok/s segun carga; agregado concurrente de hasta 24,34 tok/s con 4 slots en carga mixta.
- Almacenamiento: descarga total de 14,21 GB con vision; 13,27 GB solo texto + MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| kindlingai/qwen3.8-27b-exlr8-bit235 | 27B densos | 262.144 | Trellis 2,350 bpw | Apache 2.0 | Apple Silicon 24 GB |
| Qwen/Qwen3.8-27B (base) | 27B densos | 262.144 | BF16 | Apache 2.0 | GPUs de datacenter (A100/H100) |
| Alternativas de 27B en GGUF Q4 | ~27B | Variable | ~4-5 bpw | Segun modelo | GPU consumer 16-24 GB VRAM |

La comparativa con otros modelos de la misma categoria (por ejemplo, variantes GGUF de 27B en Q4_K_M) no esta disponible en la informacion proporcionada: no se han publicado datos de rendimiento cruzado ni de calidad frente a esos formatos. La unica comparacion documentada es frente al modelo base en BF16, resumida en la tabla de calidad de la seccion de benchmarks.

## Limitaciones y advertencias

- Fidelidad reducida: KLD de 0,1216 y acuerdo top-1 del 83,51% frente a BF16 implican que aproximadamente 1 de cada 6 tokens predichos difiere del modelo original; no es apto para tareas que exijan paridad exacta con BF16.
- Perplejidad de 5,7219, superior a la del modelo base, lo que se traduce en mayor riesgo de degradacion en generaciones largas o dominios alejados de la distribucion de entrenamiento.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni de calibracion; el modo thinking puede mitigarlo parcialmente pero no lo elimina.
- Dependencia de un motor propietario: requiere `tesserax` v0.4.16+, un runtime especifico de Apple Silicon; no hay soporte documentado para CUDA, ROCm ni otros backends.
- Limitacion de plataforma: validado unicamente en Mac mini M4 de 24 GB; el rendimiento en otros chips Apple o en configuraciones de memoria distintas no esta publicado.
- Idiomas: la model card no detalla la lista de idiomas soportados; solo se confirma throughput en CJK. El rendimiento en castellano no esta medido.
- Tool calling y uso agentico: no se documenta soporte explicito de function calling ni de razonamiento multi-paso con herramientas, lo que limita su uso en pipelines agenticos sin validacion previa.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen3.8-27B debe verificarse por separado; la model card no incluye terminos adicionales del autor de la cuantizacion.
- Bug conocido: la carga integrada via `--model hf:...` en `tesserax` v0.4.16 omite los ficheros de la torre de vision; es necesario descargar con `hf download` para obtener multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/qwen3.8-27b-exlr8-bit235
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del motor Tessera: https://github.com/kindlingai/tessera
- Pull request de soporte de vision: https://github.com/kindlingai/tessera/pull/1377
- Perfil del autor de la cuantizacion (Albert Lee / BertholomusAI): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
