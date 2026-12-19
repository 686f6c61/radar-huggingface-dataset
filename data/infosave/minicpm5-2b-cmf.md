# infosave/MiniCPM5-2B-cmf

## Resumen

MiniCPM5-2B-cmf es una distribucion cuantizada del modelo MiniCPM5-2B de OpenBMB, empaquetada en archivos CMF por el usuario infosave para su uso con `cortiq`, un motor de inferencia escrito en Rust que no depende de Python ni de frameworks de machine learning. El modelo base tiene 2.500 millones de parametros, 42 capas y una ventana de contexto de 128.000 tokens, con soporte de modo de razonamiento (thinking mode) y tool calling en ingles y chino.

La relevancia de este repositorio es practica: ofrece pesos pre-cuantizados en dos variantes (4 bits y 8 bits) con metricas de perplejidad medidas sobre wikitext-2, junto con datos de rendimiento en GPUs de consumo y profesionales. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 2.5B (segun la model card: "2.5B parameters, 42 layers") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | q4tp (4 bits GPTQ con embeddings y output head en 8 bits) y q8_2f (8 bits) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivos propietarios del motor cortiq); el modelo base esta en bf16 |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base MiniCPM5-2B con 42 capas y 128.000 tokens de contexto, pero no detalla la arquitectura interna (tipo de atencion, uso de MoE, tecnicas de entrenamiento, volumen de tokens o metodos de alineacion como RLHF o DPO). No se dispone de datos sobre la composicion del dataset de entrenamiento.

La cuantizacion de este repositorio se realizo a partir del checkpoint bf16. Los pesos de 4 bits se redondearon con GPTQ sobre 2.000 tokens del conjunto de entrenamiento de wikitext-2. La perplejidad se midio sobre doce ventanas de 512 tokens de wikitext-2 test: el modelo sin cuantizar obtiene 17,81, la variante q8_2f obtiene 17,83 (practicamente sin perdida) y la variante q4tp obtiene 18,91 (un 6 % peor). El empaquetado CMF esta disenado para el motor cortiq, que soporta CUDA, Vulkan, DX12 y Metal sin dependencias de Python.

## Capacidades

- Generacion de texto en ingles y chino.
- Modo de razonamiento (thinking mode): el modelo razona en un bloque con etiquetas think antes de responder; se puede desactivar con `--no-think` o `"enable_thinking": false`.
- Tool calling / function calling en formato XML (`<function name="..."><param name="...">...</param></function>`), que el servidor de cortiq convierte a `message.tool_calls` con `finish_reason: "tool_calls"`.
- Razonamiento multi-paso y uso en agentes: la model card indica que las llamadas a herramientas y las respuestas a partir de resultados fueron correctas en 6 de 6 conversaciones de prueba.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) con dashboard web.
- Decodificacion greedy determinista (`--greedy` o `temperature: 0`).
- No se mencionan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 128.000 tokens de contexto, lo que permite mantener historiales largos de cliente sin truncar; el servidor compatible con OpenAI facilita la integracion con sistemas existentes.
- Asistentes con tool calling en produccion: el soporte nativo de function calling en XML, convertido automaticamente a `tool_calls` por cortiq 0.7.6 o superior, permite conectar el modelo a APIs externas (clima, bases de datos, calendarios) en flujos de agentes.
- Despliegue en GPUs de consumo: con la variante q4tp (1,57 GB) el modelo cabe en GPUs de 24 GB como la RTX 3090 con 157,7 tok/s en benchmark y 112,9 tok/s en chat, lo que lo hace viable para prototipos y aplicaciones locales.
- Inferencia de baja latencia en servidores: en una RTX A5000 con CUDA, q4tp alcanza 195,8-202,3 tok/s de decodificacion y 0,60 s hasta el primer token con un prompt de 4.096 tokens, adecuado para aplicaciones interactivas.
- Generacion de codigo y respuestas tecnicas con razonamiento: el thinking mode permite obtener respuestas razonadas en tareas de programacion o matematicas, y se puede desactivar cuando se prioriza la latencia.
- Procesamiento de documentos largos en chino o ingles: la ventana de 128.000 tokens permite resumir o extraer informacion de documentos extensos en ambos idiomas.
- Entornos sin Python ni frameworks de ML: el motor cortiq (Rust) con soporte de Metal, Vulkan y DX12 permite desplegar el modelo en Apple silicon, GPUs AMD/Intel y CPU, util en entornos con restricciones de dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de perplejidad y velocidad de inferencia:

| Metrica | q4tp | q8_2f | Modelo sin cuantizar |
|---|---:|---:|---:|
| Perplejidad wikitext-2 test (12 ventanas de 512 tokens) | 18,91 | 17,83 | 17,81 |
| Tamano del archivo | 1,57 GB | 2,53 GB | no disponible |

Rendimiento de inferencia (mediana de tres ejecuciones, un stream):

| Hardware | Backend | Archivo | `cortiq bench --core` (tok/s) | Chat 300 tokens (tok/s) | Prompt 2k, tiempo al primer token |
|---|---|---|---:|---:|---:|
| RTX 3090 (24 GB) | Vulkan | q4tp | 157,7 | 112,9 | 5,8 s |
| RTX 3090 (24 GB) | Vulkan | q8_2f | 134,9 | 98,2 | 28,4 s |
| RTX A5000 (24 GB) | CUDA | q4tp | 195,8-202,3 (decode) | no disponible | 0,60 s (prompt 4k) |
| RTX A5000 (24 GB) | CUDA | q8_2f | 144,8-146,1 (decode) | no disponible | 0,47 s (prompt 4k) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB para q4tp y 2,5 GB para q8_2f (tamano de los archivos); el consumo real no se detalla.
- GPUs recomendadas: RTX 3090 (24 GB) y RTX A5000 (24 GB) con datos medidos; el motor soporta NVIDIA via CUDA o Vulkan, AMD e Intel via Vulkan/DX12, Apple silicon via Metal y CPU.
- Cabe en GPU de consumo: si, con 24 GB o menos; los datos publicados son de GPUs de 24 GB, no se especifica el minimo.
- Opciones de despliegue: `cortiq` (CLI y servidor compatible con OpenAI, version 0.7.6 o superior; instalacion via `cargo install cortiq-cli`), con binarios precompilados para Linux, macOS y Windows. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 157,7-202,3 tok/s de decodificacion en GPUs de 24 GB segun configuracion; tiempo al primer token de 0,47-0,60 s con prompts de 4k tokens en RTX A5000 con CUDA, y 5,8-28,4 s con prompts de 2k en RTX 3090 con Vulkan.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base frente a alternativas, por lo que la comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|
| MiniCPM5-2B-cmf (este) | 2.5B | 128k | Apache 2.0 | CMF / cortiq |
| MiniCPM5-2B (base) | 2.5B | 128k | Apache 2.0 | bf16 / ecosistema estandar |
| Otros modelos de ~2-3B | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo base sin cuantizar, del que se diferencia por la perdida de perplejidad (17,83 frente a 17,81 en q8_2f; 18,91 en q4tp) y por el formato de pesos especifico de cortiq.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no se cuantifica; como modelo de 2,5B, es esperable un riesgo mayor que en modelos de mayor tamano, pero no hay datos publicados.
- Limitaciones de idioma: solo ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y distribucion con atribucion; no se indican restricciones adicionales.
- Dependencia del motor cortiq: los archivos CMF solo son utilizables con cortiq 0.7.6 o superior; no hay soporte documentado para llama.cpp, vLLM u otros motores, lo que limita la portabilidad.
- La cuantizacion q4tp introduce una perdida medible de calidad (perplejidad un 6 % superior al modelo sin cuantizar); para tareas sensibles se recomienda q8_2f.
- El modo de razonamiento consume tokens adicionales; sin `--no-think` o `"enable_thinking": false` el limite por defecto de 256 tokens puede truncar respuestas.
- El repositorio tiene un numero muy bajo de likes (1) y esta mantenido por un usuario individual (infosave), no por OpenBMB; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- No hay datos de benchmarks estandar que permitan validar el rendimiento en tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/MiniCPM5-2B-cmf
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
