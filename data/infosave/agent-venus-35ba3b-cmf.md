# infosave/Agent-Venus-35BA3B-cmf

## Resumen

Agent-Venus-35BA3B en formato CMF es una cuantizacion del modelo inclusionAI/Agent-Venus-35BA3B, un fine-tune de Qwen4-35B-A3B orientado a agentes que operan herramientas, ficheros, navegadores y programas de escritorio. El original lo desarrolla el Venus Team de Ant Group y esta variante la publica infosave para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python. El modelo tiene 35.000 millones de parametros totales con unos 3.000 millones activos por token (arquitectura MoE) y acepta tanto texto como imagenes en la entrada, emitiendo llamadas a herramientas como salida.

La relevancia de esta ficha radica en que ofrece tres formatos cuantizados (nvfp4, q4tp y q8_2f) con decodificacion especulativa opcional mediante dos borradores (la cabeza MTP propia del modelo y DFlash 2 de RadixArk). Segun las mediciones del autor en una RTX PRO 6000 Blackwell, nvfp4 alcanza 560 tok/s de media con perplexidad 9.042 en wikitext-2, frente a 8.968 del bf16 original. La licencia Apache 2.0 y la disponibilidad de pesos en CMF lo hacen util para despliegues locales de agentes de escritorio y automatizacion con herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (fine-tune para uso de agentes), con encoder de vision |
| Parametros totales | 35B (35BA3B) |
| Parametros activos | aprox. 3B por token |
| Longitud de contexto | 131.072 tokens configurable (CMF_MAX_SEQ); 32.768 por defecto |
| Tipos de cuantizacion | nvfp4, q4tp, q8_2f |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (cortiq), con ficheros auxiliares .vision.cmf, .mtp.cmf y .dflash.cmf |

## Arquitectura y entrenamiento

El modelo base es Agent-Venus-35BA3B, un fine-tune de Qwen4-35B-A3B con arquitectura Mixture-of-Experts de 35B parametros totales y aproximadamente 3B activos por token. Incorpora un modulo de vision que procesa imagenes (no video) y esta especializado en el bucle agente-herramienta: lectura de ficheros, navegacion web, control de escritorio mediante 19 herramientas con coordenadas de 0 a 999 y emision de llamadas a funcion en formato estructurado. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, y tampoco confirma si se aplicaron RLHF o DPO.

La variante CMF que nos ocupa es una cuantizacion dirigida al motor cortiq (Rust, sin Python), que soporta CUDA, Vulkan, DX12 y Metal. Incluye decodificacion especulativa con dos borradores: la cabeza MTP del propio modelo y DFlash 2 de RadixArk, entrenado para el modelo base. La cuantizacion mantiene la perplexidad muy cerca del original (8.934 en q8_2f, 9.042 en nvfp4, 9.089 en q4tp frente a 8.968 en bf16).

## Capacidades

- Generacion de texto y razonamiento con modo de thinking configurable (xhigh por defecto, ademas de high, low y off).
- Llamada a herramientas y function calling, con API compatible OpenAI (chat/completions y Responses API) y soporte de streaming, previous_response_id y conversation.
- Control de escritorio (computer use): 19 herramientas como Click, Type, Hotkey y Screenshot con puntos normalizados de 0 a 999.
- Comprension de imagenes en entrada (image-text-to-text), incluyendo capturas de pantalla.
- Agentes multi-paso con contexto de hasta 131.072 tokens.
- Generacion de codigo y salida JSON estructurada (rendimiento medido de 778 tok/s en codigo y 968 tok/s en JSON con nvfp4).
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa opcional con dos borradores.

## Casos de uso

- Automatizacion de escritorio guiada por vision: el modelo recibe capturas de pantalla y emite llamadas Click, Type o Hotkey para operar aplicaciones de escritorio, con un contexto de hasta 131.072 tokens que permite mantener el historial de la sesion.
- Agentes de navegacion web y extraccion de datos: con function calling y salida JSON estructurada (hasta 968 tok/s en JSON con nvfp4), se integra en pipelines que consultan APIs y navegan paginas.
- Asistentes de codigo en produccion: el motor cortiq expone un endpoint OpenAI-compatible que puede conectarse a IDE o CI/CD para generar funciones, como el ejemplo de merge_intervals de la model card.
- Atencion al cliente en ingles o chino: la API de Responses con conversation y previous_response_id facilita conversaciones multi-turno persistentes sobre un servidor local.
- Revision de interfaces mediante capturas: el encoder de vision responde preguntas sobre imagenes (por ejemplo, que boton cierra una ventana) sin necesidad de GPU dedicada, dado que las imagenes se ejecutan en CUDA, Metal o CPU.
- Prototipado de agentes multi-paso en entornos de investigacion: las tres cuantizaciones permiten ajustar el equilibrio entre fidelidad (q8_2f) y velocidad (nvfp4) segun el hardware disponible.

## Benchmarks y rendimiento

Medidas del autor en una RTX PRO 6000 Blackwell (96 GB), CUDA, cortiq 0.9.75, una peticion a la vez, muestreo del autor, thinking desactivado, con ambos borradores activos:

| Metrica | nvfp4 | q4tp | q8_2f | bf16 original |
|---|---|---|---|---|
| Decode medio (tok/s) | 560 | 503 | 446 | no disponible |
| Decode dentro de 16 GB de VRAM (tok/s) | 450 | no disponible | no disponible | no disponible |
| Perplexidad wikitext-2 | 9.042 | 9.089 | 8.934 | 8.968 |

Desglose de decode con nvfp4: 778 tok/s en codigo, 968 en JSON y 409 en prosa. Prueba de escritorio del autor (captura y 19 herramientas, el primer clic debe acertar el boton): los tres ficheros pasan con la correccion descrita en la seccion Computer use (el servidor cortiq 0.9.75 envia point como string). No hay datos publicados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- nvfp4: NVIDIA Blackwell (RTX 50, RTX PRO) desde 16 GB de memoria de tarjeta; es la opcion mas rapida.
- q4tp: cualquier otra GPU, Mac o CPU. Con ventana de 131.072 tokens, q4tp mas el encoder de imagenes ocupa 32,8 GB de tarjeta.
- q8_2f: la mas cercana al original, requiere 64 GB de memoria o mas.
- CMF_GPU_VRAM_MB permite limitar la VRAM: los expertos que no caben permanecen en RAM.
- Aceleracion: CUDA, Vulkan, DX12 y Metal. El encoder de vision funciona en CUDA, Metal o CPU.
- Despliegue: motor cortiq (CLI y servidor con API OpenAI-compatible, endpoints /v1/chat/completions, /v1/responses, /v1/models y /healthz). Requiere cortiq 0.9.75 o superior.
- Repositorio de 125,2 GB; descarga selectiva por patron de fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Agent-Venus-35BA3B-cmf (esta ficha) | 35B totales / 3B activos | 131.072 | Apache 2.0 | Cuantizado en CMF para cortiq, con vision y computer use |
| inclusionAI/Agent-Venus-35BA3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo base original en bf16; perplexidad 8.968 en wikitext-2 |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Modelo padre del que deriva Agent-Venus |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | no disponible | no disponible | no disponible | Borrador de decodificacion especulativa para el modelo base |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evaluacion para castellano.
- No procesa video, solo imagenes.
- La API de cortiq 0.9.75 no verifica clave de API y por defecto escucha en todas las interfaces; el autor recomienda --host 127.0.0.1.
- El servidor cortiq 0.9.75 envia el campo point como string, lo que rompe la comprobacion oficial de computer use hasta la proxima version.
- El modelo devuelve llamadas a herramientas pero no las ejecuta; los permisos y el sandbox son responsabilidad de la aplicacion anfitriona.
- Riesgo de alucinacion no evaluado en la informacion disponible; la perplexidad de 9.04 en nvfp4 frente a 8.968 del original indica una ligera perdida de fidelidad en esa cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los borradores DFlash 2.
- Motor y formato propietarios de facto (cortiq/CMF): no hay conversion documentada a GGUF ni soporte en vLLM o llama.cpp.
- Repositorio de 0 descargas y 0 likes; el modelo se publico el 28 de diciembre de 2026, por lo que la validacion comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Agent-Venus-35BA3B-cmf
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Motor CMF (GitHub): https://github.com/infosave2007/cmf
- Documentacion del servidor: https://github.com/infosave2007/cmf/blob/master/docs/SERVER.md#agents-the-responses-api
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- CUA skill del autor: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Repositorio Agent-Venus: https://github.com/inclusionAI/Agent-Venus
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Perfil del autor: https://huggingface.co/infosave
