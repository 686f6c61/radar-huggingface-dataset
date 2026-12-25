# infosave/Nemotron-Labs-Dory2.0-4B-cmf

## Resumen

Nemotron-Labs Dory 2.0 4B en formato CMF es una distribucion cuantizada del modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, publicada por el usuario `infosave`. El modelo original de NVIDIA es un hibrido "looped" que combina capas recurrentes Gated DeltaProduct con capas de atencion: un bloque compartido de 24 capas se ejecuta entre una y cuatro veces sobre los mismos pesos, intercalado entre 14 capas de entrada y 14 de salida.

Esta variante no cambia la arquitectura, sino el empaquetado y la cuantizacion: ofrece tres ficheros CMF (un formato de pesos propio) para `cortiq`, un motor de inferencia escrito en Rust sin Python ni frameworks de machine learning, con soporte para CUDA, Vulkan/DX12, Metal y CPU. Los pesos del bloque compartido se cuantizan a 4 bits (GPTQ) o 8 bits, con cabeza en 8 bits, lo que reduce el modelo de aproximadamente 8 GB en BF16 a entre 2,36 GB y 4,09 GB.

Es relevante ahora porque demuestra que un modelo de razonamiento con modo think y tool calling puede ejecutarse en GPU de consumo: sobre una RTX 3060 de 12 GB, el fichero turbo responde a 73-79 tok/s tras prompts de entre 1.000 y 64.000 tokens, procesa 64.000 tokens de contexto en 29 s y se mantiene por debajo de 3,7 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido looped transformer: 14 capas de entrada, bloque compartido de 24 capas (recurrente Gated DeltaProduct + atencion) ejecutado 1-4 veces, 14 capas de salida |
| Parametros totales | 4B (nominal, segun el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | No disponible (no es MoE; el bloque compartido reutiliza pesos) |
| Longitud de contexto | Hasta 131.072 tokens configurable con `CMF_MAX_SEQ`; 32.768 por defecto en servidor |
| Tipos de cuantizacion | q4tp (4 bits GPTQ, cabeza 8 bits) y q8_2f (8 bits); ficheros turbo y q4tp con pesos 4 bits, q8_2f con 8 bits |
| Idiomas soportados | Ingles (el modelo base), ruso y chino declarados en los metadatos; la model card del modelo base indica que su idioma es el ingles |
| Licencia | OpenMDW 1.1 (`other` en los metadatos de Hugging Face) |
| Formato de pesos | CMF (ficheros unicos `dory2-turbo.cmf`, `dory2-q4tp.cmf`, `dory2-q8_2f.cmf`) |

## Arquitectura y entrenamiento

El modelo base sobre el que se construye esta distribucion es un hibrido de tipo looped transformer: un bloque compartido de 24 capas, formado por capas recurrentes Gated DeltaProduct y capas de atencion, se ejecuta entre una y cuatro veces sobre los mismos parametros. El numero de pasadas es configurable en inferencia con `--loops N`; los ficheros publicados usan dos pasadas. Esta enmarcado entre 14 capas de entrada y 14 capas de salida.

En las capas de atencion hay un mecanismo de "campo lejano" (far field) para contextos largos: a partir de 8.192 tokens se conservan exactas las primeras 4 filas y las ultimas 3.584, y el resto se resume en 32 landmarks por cabeza. Esta es la razon de que procesar 64.000 tokens de prompt cueste solo 29 s en una RTX 3060 y de que las continuaciones de conversacion lean solo lo nuevo.

En cuanto al entrenamiento, la informacion disponible no incluye datos sobre corpus, numero de tokens, composicion del dataset ni si se empleo RLHF o DPO. Si se indica que el modelo razona con etiquetas think y que invoca herramientas. Los ficheros CMF se generan por cuantizacion del modelo BF16 de NVIDIA: GPTQ a 4 bits o cuantizacion a 8 bits, con la cabeza en 8 bits. La cuantizacion es muy fiel: la perplejidad en wikitext-2 pasa de 14,72 (BF16) a 14,76 con 8 bits, 15,15 con turbo y 15,16 con q4tp.

## Capacidades

- Generacion de texto en ingles, con soporte declarado tambien de ruso y chino en los metadatos, aunque la model card del modelo base indica que su idioma es el ingles.
- Razonamiento en modo think (etiquetas think) activado por defecto; desactivable con `--no-think` o `enable_thinking: false`, en cuyo caso responde directamente.
- Tool calling y function calling: el endpoint `POST /v1/chat/completions` acepta el campo `tools`.
- Soporte de agentes: `POST /v1/responses` expone la API Responses de OpenAI orientada a agentes.
- Generacion de codigo: la propia model card usa como ejemplo una funcion de Rust.
- Aritmetica y razonamiento matemático: la ficha publica resultados en GSM8K.
- Contexto largo con atencion eficiente: hasta 131.072 tokens configurable, con decoding incremental (0,1-0,2 s hasta el primer token al continuar una conversacion ya procesada de 32.000 tokens).
- Servidor HTTP compatible con OpenAI, con chat web incluido en el mismo puerto, y atencion concurrente a varias peticiones (`CMF_SERVE_SLOTS`) que comparten las pasadas por el modelo.

## Casos de uso

- Asistente de codigo local: genera funciones cortas (por ejemplo, invertir una lista en Rust) en una GPU de consumo; con 73-79 tok/s y menos de 3,7 GB de VRAM en una RTX 3060, sirve como asistente en el editor sin depender de la nube.
- Analisis y resumen de documentos largos: procesa un informe de decenas de miles de tokens en decenas de segundos y lo resume; el ejemplo de la propia model card carga `report.txt` y pide un resumen a traves del cliente OpenAI.
- Agente con funciones: el endpoint `/v1/responses` y el parametro `tools` permiten construir agentes que llamen a APIs externas, con razonamiento multi-paso en modo think.
- Atencion al cliente multilingue: con turnos largos, el decode incremental reutiliza la cache y responde en 0,1-0,2 s al primer token tras 32.000 tokens, adecuado para conversaciones con historial extenso.
- Servicio de inferencia autoalojado en CPU o GPU no NVIDIA: `cortiq` corre sobre Vulkan/DX12 (AMD, Intel y NVIDIA), Metal (Apple silicon) y CPU, lo que permite desplegar en estaciones de trabajo sin CUDA.
- Batch de preguntas de razonamiento: con `CMF_SERVE_SLOTS`, varias peticiones comparten pasadas; en el ejemplo de la model card, ocho respuestas simultaneas suman 310 tok/s.
- Prototipado de investigacion con presupuesto de VRAM reducido: los ficheros de 2,36 GB (4 bits) caben en GPUs de 12 GB o menos y permiten experimentar con el numero de loops (1 a 4) para estudiar el equilibrio calidad/latencia.

## Benchmarks y rendimiento

| Metrica | dory2-turbo.cmf (q4tp) | dory2-q4tp.cmf | dory2-q8_2f.cmf | Modelo base BF16 |
|---|---|---|---|---|
| Perplejidad wikitext-2 (12 ventanas de 512 tokens) | 15,15 | 15,16 | 14,76 | 14,72 |
| GSM8K (primeras 60 preguntas, respuestas directas, greedy) | 53/60 | 54/60 | 52/60 | No disponible |
| Tamano del fichero | 2,36 GB | 2,36 GB | 4,09 GB | No disponible (repo CMF: 8,8 GB) |

Datos de rendimiento en RTX 3060 (12 GB) con CUDA y el fichero turbo:

| Medida | Valor |
|---|---|
| Tokens por segundo tras prompts de 1.000 a 64.000 tokens | 73-79 tok/s |
| Lectura de 64.000 tokens de prompt | 29 s |
| VRAM maxima | 3,7 GB |
| Throughput con 8 respuestas simultaneas | 310 tok/s en conjunto |
| Tiempo al primer token en turno de continuacion tras 32.000 tokens | 0,1-0,2 s |

CUDA y Vulkan producen la misma perplejidad con una diferencia de 0,02. No se publican resultados en MMLU, HumanEval ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,4 GB para los ficheros de 4 bits (turbo y q4tp) y 4,1 GB para el de 8 bits; en la RTX 3060 el turbo se queda en 3,7 GB de la tarjeta.
- GPU recomendadas: NVIDIA a traves de CUDA (necesita `libnvrtc` y `libcublas` 12.x o 13.x) o Vulkan/DX12; AMD e Intel a traves de Vulkan/DX12; Apple silicon a traves de Metal. No se especifican modelos concretos recomendados, pero los requisitos encajan en cualquier GPU con 4 GB o mas de VRAM.
- GPU de consumo: si, cabe en RTX 3060 de 12 GB con holgura; tambien deberia caber en tarjetas de 4-8 GB (no hay medidas publicadas para esas tarjetas).
- Opciones de despliegue: `cortiq` (CLI en Rust, version 0.9.68 o posterior) en modo `run` o `serve`; el servidor expone `/v1/chat/completions`, `/v1/responses`, `/v1/completions`, `/v1/models`, `/healthz` y un chat web. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 73-79 tok/s en RTX 3060 con CUDA; 310 tok/s agregados con 8 respuestas concurrentes; 29 s para 64.000 tokens de prompt; 0,1-0,2 s al primer token en continuaciones largas; 0,1-0,2 s al primer token tras 32.000 tokens.
- Nota de despliegue: la longitud maxima por defecto es 32.768 tokens; para 131.072 hay que fijar `CMF_MAX_SEQ=131072`. Si se supera, el servidor devuelve HTTP 400 con `context_length_exceeded`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en esta ficha | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs Dory 2.0 4B CMF (q4tp, 4 bits) | 4B, bloque looped de 24 capas | Hasta 131.072 tokens (32.768 por defecto) | OpenMDW 1.1 | PPL 15,15 en wikitext-2; GSM8K 53/60; 2,36 GB; 73-79 tok/s en RTX 3060 | Hugging Face, motor `cortiq` |
| Nemotron-Labs Dory 2.0 4B CMF (q8_2f) | 4B, bloque looped de 24 capas | Hasta 131.072 tokens (32.768 por defecto) | OpenMDW 1.1 | PPL 14,76; GSM8K 52/60; 4,09 GB | Hugging Face, motor `cortiq` |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B, bloque looped de 24 capas | No disponible en esta ficha | No disponible | PPL 14,72 en wikitext-2 | Referenciado como modelo base; ficha y condiciones no detalladas aqui |

No se dispone de datos de otros modelos comparables de 4B (por ejemplo, de la familia Llama, Qwen o Gemma) dentro de la informacion proporcionada, por lo que la comparativa con terceros queda como no disponible.

## Limitaciones y advertencias

- Idioma: la model card del modelo base indica que su idioma es el ingles; ruso y chino aparecen solo como idiomas declarados en los metadatos, sin evaluacion publicada de calidad en ellos. No hay evidencia de buen rendimiento en castellano.
- Alucinaciones: es un modelo de 4B cuantizado; la perplejidad empeora ligeramente con 4 bits (15,15 frente a 14,72 en BF16) y no hay datos de evaluacion de veracidad.
- Calidad en GSM8K: 52-54 aciertos de 60 preguntas, con respuestas directas y greedy; es un dato limitado (solo 60 preguntas) y no cubre modo think.
- Cuantizacion específica: los ficheros solo funcionan con `cortiq` (version 0.9.68 o superior); no son GGUF ni safetensors y no se pueden cargar en llama.cpp, vLLM, Ollama ni TGI.
- Contexto: aunque se puede configurar a 131.072 tokens, el mecanismo de campo lejano resume tokens intermedios en landmarks, de modo que la recuperacion exacta de informacion en contextos muy largos puede degradarse fuera de las primeras 4 y las ultimas 3.584 filas.
- Seguridad del servidor: `cortiq serve` escucha en todas las interfaces por defecto y no comprueba ninguna clave de API; hay que fijar `--host 127.0.0.1` o protegerlo con un proxy.
- Licencia: OpenMDW 1.1 (`other` en Hugging Face); hay que revisar sus terminos antes de un uso comercial, y tambien los del modelo base de NVIDIA.
- Loops: los ficheros publicados ejecutan el bloque compartido dos veces; cambiar `--loops` (1 a 4) puede alterar la calidad respecto a lo medido en la tabla.
- Repositorio con 0 descargas y creado el 24 de diciembre de 2026: no hay historial de uso ni validacion comunitaria de esta cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Nemotron-Labs-Dory2.0-4B-cmf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio del formato y motor CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
