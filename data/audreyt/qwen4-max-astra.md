# audreyt/Qwen4-Max-Astra

## Resumen

Qwen4-Max-Astra es una fusión de pesos derivada de Qwen4-35B-A3B (modelo MoE de Alibaba Cloud) publicada por el usuario audreyt en Hugging Face. Aplica la receta "Max-Astra" sobre un contenedor GGUF del modelo Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt, combinando adaptadores LoRA de código, agente y citación de memoria, además de secciones densas y de cabeza de un pack NVFP4. El resultado se distribuye en dos formatos: un contenedor propietario YASAKANI (`astra-v2.yskn`, 19,2 GB) y un GGUF de 33,2 GB (`Qwen4-Max-Astra-DS4-Q4K-Q8-PLE4.gguf`).

El modelo conserva los expertos enrutados en Q4_K, embeddings por capa en Q4_0 y códigos Q8 en atención, expertos compartidos y cabeza de salida. Con 56.376.690.560 parámetros totales según los metadatos del Hub, está orientado a inferencia local con motores específicos (YASAKANI 0.7.5, Splash o DS4) y no incluye el runtime Basalt ni el agente upstream. Su relevancia radica en ser un ejemplo de cadena de destilación y fusión comunitaria sobre un MoE grande, con soporte declarado para chino tradicional (`zh-tw`) y capacidades de visión mediante un proyector multimodal externo.

La ficha se basa únicamente en la información pública disponible en el Hub y la model card; muchos datos técnicos (contexto, benchmarks, idiomas exactos) no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B; detalles internos no disponibles) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4K-Q8 (expertos Q4_K, embeddings Q4_0, códigos Q8); contenedor YQK4 v2 / YASAKANI |
| Idiomas soportados | no disponible (la model card menciona soporte para `zh-tw` y preservación de texto verbatim en japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen4-Max-Astra-DS4-Q4K-Q8-PLE4.gguf`) y YASAKANI (`astra-v2.yskn`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE de Alibaba Cloud, y se construye mediante una cadena de modificaciones: primero un contenedor Swift DS4 (SHA-256 `f30d041fca0e4c1c487dab32f23c00030caf6087e7faa2773e00f57458ca0619`), luego la receta Max-Astra (commit `d2b4e032bf995ce2bb08b5002ed0102cb7de077a`) que aplica TSV-M y DAQ con Heretic, QSA y GDN con amortiguación de puertas de 0,20, 0,65 y 0,25 respectivamente. El contenedor YQK4 v2 retiene los expertos enrutados de Swift y usa las secciones densas y de cabeza del pack NVFP4 de CreeJee (commit `9b71fd0c952ef705c8efe135f6725a3cfb6238f4`).

La conversión a GGUF desempaqueta 352 payloads de tensores YQK4 con hash en 251 matrices GGUF (atención, expertos compartidos y cabeza de salida), preserva códigos y escalas Q8, reordena las cabezas GDN y convierte las puertas BF16 a Q8_0. Los expertos enrutados permanecen en Q4_K y los embeddings por capa en Q4_0, con el tokenizador GGUF original.

Se fusionan tres adaptadores LoRA: Fable-5-Coding-Distilled (escala 1, BF16), Pi-Agent-LoRA v4-peft (escala 0,5) y MemoryCitation-LoRA M6_Soup35 (escala 0,45). No se documentan detalles del dataset de entrenamiento original de Qwen4 ni si hubo RLHF o DPO. La model card advierte que distintas cuantizaciones pueden producir respuestas distintas.

## Capacidades

- Generación de texto conversacional en formato chat.
- Razonamiento y generación de código reforzados por los adaptadores Fable-5-Coding-Distilled y Pi-Agent-LoRA.
- Soporte de agentes y razonamiento multi-paso, según el adaptador Pi-Agent.
- Citación de memoria, mediante el adaptador MemoryCitation-LoRA.
- Capacidad multimodal (imágenes) a través de un proyector externo (`mmproj-BF16.gguf` o `qwen4_vision_q8.yskn`), no incluido en el repo principal.
- Soporte declarado para chino tradicional (`zh-tw`), con opción de desactivar OpenCC y la máscara de tokens para preservar texto verbatim.
- Archivos opcionales de steering en runtime: `dongfangshuo-qwen4-abliterated.steer.safetensors` y `arete-cast-only-L16_39.steer.safetensors:alpha=0.50,norm=0`, más una máscara de vocabulario legacy `mask_zh-TW_t1.json` de ThakiCloud.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso

- Inferencia local en equipos con GPU de 24-32 GB: el GGUF Q4K-Q8 (33,2 GB) puede cargarse en GPUs como RTX 4090 con descarga parcial a RAM, o en A6000/RTX A6000 con 48 GB.
- Asistente de código en local: los adaptadores de código destilado permiten generar y completar código sin depender de servicios en la nube, integrándose en editores vía motores GGUF compatibles.
- Agente conversacional multi-paso: el adaptador Pi-Agent LoRA habilita flujos de agente; el modelo puede usarse como núcleo de un bucle de herramientas propio (el runtime y el agente upstream no se incluyen).
- Procesamiento de documentos en chino tradicional: con la máscara de vocabulario y la preservación verbatim de OpenCC desactivada, es adecuado para tareas que requieren mantener caracteres originales (por ejemplo, citas legales o académicas).
- Análisis de imágenes con texto: combinado con el proyector multimodal externo, puede describir o extraer información de capturas y diagramas en un entorno local.
- Experimentación en investigación sobre fusión de LoRA y cuantización: el repo documenta hashes, commits y escalas de cada adaptador, lo que facilita reproducir la cadena de modificaciones.
- Generación con citación de memoria: útil en escenarios de resumen o QA donde se requiere atribuir fragmentos a fuentes, gracias al adaptador MemoryCitation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4K-Q8 ocupa 33,2 GB en disco; en inferencia requiere al menos ~34-36 GB de VRAM para carga completa, o menos con offload parcial a RAM. El contenedor YASAKANI `astra-v2.yskn` ocupa 19,2 GB (perfil de 32 GB).
- GPU recomendadas: A6000/RTX A6000 (48 GB), A100 40/80 GB, H100 para carga completa del GGUF; RTX 4090 (24 GB) solo con offload parcial o usando el perfil YASAKANI de 32 GB con descarga a RAM.
- No cabe en GPUs consumer de 8-16 GB sin cuantización adicional o descarga agresiva a RAM.
- Opciones de despliegue: YASAKANI 0.7.5, Splash o DS4 con soporte Qwen4 según la model card; el GGUF es compatible con motores GGUF estándar (llama.cpp, Ollama) siempre que soporten la arquitectura Qwen4 y los tensores Q4K-Q8 resultantes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-Max-Astra (este) | 56,4 B totales | no disponible | Apache 2.0 | GGUF y YASAKANI en HF |
| Qwen/Qwen4-35B-A3B (base) | ~35 B (A3B MoE) | no disponible | no disponible en esta ficha | HF oficial |
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt | no disponible | no disponible | no disponible | HF |
| yasakani-dev/Qwen4-35B-A3B-YASAKANI | no disponible | no disponible | no disponible | HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo no garantiza ortografía correcta, citas fieles, neutralidad ni precisión factual.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay benchmarks publicados que lo cuantifiquen.
- Distintas cuantizaciones pueden producir respuestas diferentes, lo que complica la reproducibilidad.
- Los archivos de steering opcionales (abliterated y Arete CAST) modifican el comportamiento y deben aplicarse en el orden indicado; su efecto no está documentado en detalle.
- El modelo no incluye el runtime Basalt ni el agente upstream; requiere motores específicos (YASAKANI, Splash, DS4) para el formato `.yskn`.
- La licencia Apache 2.0 cubre los pesos modificados, pero el copyright original de Qwen es de Alibaba Cloud (2026); conviene revisar los términos del modelo base antes de uso comercial.
- Idiomas soportados no documentados de forma exhaustiva; solo se menciona `zh-tw` y preservación de texto en japonés.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto comunitario sin validación externa publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/audreyt/Qwen4-Max-Astra
- Receta Max-Astra: https://github.com/chang416/Qwen4-Max-Astra
- pi-kami: https://pi.audreyt.org/
- Modelo base YASAKANI: https://huggingface.co/yasakani-dev/Qwen4-35B-A3B-YASAKANI/tree/20fc66ac7e7f2a760b62c8a837edfb13153d0ada
- Base DS4 GGUF: https://huggingface.co/audreyt/Qwen4-35B-A3B-DS4-GGUF/tree/92c5a28e5797e3482f8306e9d5d40768d7a05ec1
- R12 DFlash2: https://huggingface.co/audreyt/Qwen4-35B-A3B-DFlash2-r12/tree/0ac0b4691b8749192ba3031ec9d0212865ae25c1
- Adaptador Fable-5-Coding-Distilled: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Adaptador Pi-Agent-LoRA: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Adaptador MemoryCitation-LoRA: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-MemoryCitation-LoRA
- Modelo abliterated referenciado: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
