# kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF

## Resumen

Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF es una cuantizacion en formato GGUF de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) de 34.660.610.688 parametros totales, con aproximadamente 3.000 millones de parametros activos por token (segun la nomenclatura A3B del nombre). El modelo original ha sido desarrollado por ornith-ai, la version abliterated (sin mecanismos de rechazo) por huihui-ai, y la cuantizacion BF16 GGUF de partida por PocketAiHub. Este repositorio, mantenido por kingjones777, anade una escalera de cuantizaciones ROCmFP4/ROCmFPX especificamente optimizada para AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, Strix Halo).

La relevancia de esta ficha radica en que ofrece un binario dual (HIP/ROCm y Vulkan) que permite ejecutar el mismo archivo GGUF cambiando solo un flag en tiempo de ejecucion. Segun las mediciones del autor, la eleccion de backend tiene un impacto de aproximadamente 10 veces mayor que la eleccion de cuantizacion: Vulkan ofrece entre un 8,6 % y un 14,4 % mas de velocidad en decodificacion, mientras que ROCm ofrece entre un 45 % y un 67 % mas en prefill. Las tres variantes de 4 bits se mantienen dentro de un margen del 1,5 % entre si.

El modelo esta disenado para despliegue local en hardware AMD Strix Halo, con soporte de contexto de hasta 131.072 tokens, tool calling y modo de razonamiento (thinking) activable por peticion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer |
| Parametros totales | 34.660.610.688 (~34,7 B) |
| Parametros activos | ~3 B (segun nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens (configurado en las mediciones del autor) |
| Tipos de cuantizacion | ROCmFP4 (4 bits: Q4_0_ROCMFP4_COHERENT, FAST, STRIX_LEAN) y ROCmFPX (6 y 8 bits: Q6_0, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos ggml 100-119, requiere build ROCmFPX con Vulkan) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 34,7 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que permite un rendimiento computacional cercano al de un modelo de 3B mientras mantiene la capacidad de representacion de un modelo de 35B. La variante "abliterated" ha sido producida por huihui-ai mediante tecnicas de abliteration, que eliminan direcciones de activacion asociadas al rechazo en el espacio de representacion del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal de este repositorio es la implementacion de los formatos ROCmFP4 y ROCmFPX, que utilizan tipos de tensor ggml en el rango 100-119. Estos formatos requieren un build especifico de llama.cpp con soporte para esos tipos (el llama.cpp estandar rechaza los archivos porque su tabla de tipos solo llega hasta 43). El repositorio proporciona un binario dual que soporta tanto el backend HIP (ROCm) como Vulkan, seleccionable mediante el flag `-dev` en tiempo de ejecucion. Ademas, el modelo soporta modo thinking activable por peticion mediante `chat_template_kwargs.enable_thinking`, y dispone de un tower de vision (`mmproj`) heredado del repositorio fuente, aunque el build medido indica que la vision no esta soportada en esa configuracion concreta.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento con modo thinking activable por peticion (desactivado por defecto en el comando de ejemplo).
- Generacion de codigo: el autor reporta 73,8 tok/s en generacion de codigo (media de 2 prompts).
- Tool calling / function calling: el autor reporta 7/8 en tool calls (modo required y auto).
- Soporte de agentes y routing de herramientas, con cuantizaciones especificas de 6 y 8 bits etiquetadas como "AGENT" para este proposito.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Vision: el tower `mmproj` existe en el repositorio fuente, pero el build medido indica "Vision: unsupported by this build".
- Prompt caching: el autor reporta 6962 tokens cacheados de 6986 en el segundo turno.
- Estabilidad: 0 generaciones truncadas en 48 pruebas tanto en Vulkan como en ROCm.

## Casos de uso

- Asistente conversacional local en Strix Halo: el modelo puede gestionar conversaciones multi-turno con contexto largo (131.072 tokens) y prompt caching efectivo (6962/6986 tokens cacheados en el segundo turno), lo que reduce la latencia en interacciones sucesivas. Es adecuado porque el binario dual permite elegir Vulkan para decode (chat) y ROCm para prefill (prompts largos).
- Generacion de codigo en entorno local: con 73,8 tok/s en generacion de codigo y soporte de tool calling (7/8 en las pruebas del autor), el modelo puede integrarse en flujos de asistencia a la programacion sin depender de APIs externas.
- Agentes autonomos con routing de herramientas: las cuantizaciones Q6_0_ROCMFPX_AGENT y Q8_0_ROCMFPX_AGENT estan especificamente disenadas para routing de agentes y tool calling, con mayor precision que las variantes de 4 bits.
- RAG (Retrieval-Augmented Generation) local: el backend ROCm ofrece entre un 45 % y un 67 % mas de velocidad en prefill (1783-1847 tok/s con prompts de 1k-8k tokens), lo que lo hace adecuado para procesar documentos largos y contextos recuperados.
- Despliegue en hardware AMD consumer/workstation: el modelo cabe en 17,4-18,5 GiB en cuantizacion de 4 bits, lo que permite ejecutarlo en equipos con 128 GB de memoria unificada como el Ryzen AI Max+ 395 sin necesidad de GPU dedicada de gran VRAM.
- Servidor de inferencia local con API compatible con OpenAI: el comando de ejemplo usa `llama-server` con `--host 0.0.0.0 --port 8080` y `--jinja`, lo que permite exponer el modelo como endpoint compatible con clientes OpenAI.
- Integracion con Lemonade: el autor documenta el uso mediante `lemonade pull` y `lemonade chat`, facilitando el despliegue en entornos de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona mediciones de rendimiento de inferencia en hardware especifico:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1783,0 |
| Prompt tok/s (p8k) | 1847,1 |
| Generacion tok/s (p1k) | 73,2 |
| Generacion tok/s (p8k) | 67,25 |
| Generacion de codigo tok/s | 73,8 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 (cached / prompt) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada en este build |
| Drafter | off |

Comparativa interna de cuantizaciones (segun el autor):

| Archivo | ftype | Tamano | BPW | Mejor para |
|---|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT | 102 | 18,5 GiB | 4,58 | Mejor decode en Vulkan (64,5 tok/s) |
| Q4_0_ROCMFP4_FAST | 103 | 17,4 GiB | 4,30 | Mejor decode + prefill en ROCm (57,4 / 426) |
| Q4_0_ROCMFP4_STRIX_LEAN | 106 | 17,5 GiB | 4,33 | Equilibrado; mayor consistencia en Vulkan |
| Q6_0_ROCMFPX_AGENT | 114 | 30,1 GiB | 7,45 | Routing de agentes/herramientas en 6 bits |
| Q8_0_ROCMFPX_AGENT | 115 | 33,9 GiB | 8,40 | Routing de agentes/herramientas en 8 bits |
| Q8_0_ROCMFPX | 111 | 33,4 GiB | 8,27 | Mayor precision general en 8 bits |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 17,4-18,5 GiB para cuantizaciones de 4 bits; 30,1-33,9 GiB para cuantizaciones de 6 y 8 bits. El tower de vision (`mmproj`, F16) anade memoria adicional.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo) con 128 GB de memoria unificada. El autor ha medido todos los datos en esta plataforma.
- Cabe en GPU consumer: si, en equipos con memoria unificada de 128 GB como el Strix Halo. No se dispone de datos para GPUs dedicadas como RTX 4090, A100 o H100.
- Opciones de despliegue: Super Roc (motor de inferencia local para Strix Halo), llama.cpp con build ROCmFPX (requerido para cargar los tipos ggml 100-119), Lemonade (cliente documentado por el autor). No se menciona soporte para vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: prompt processing de 1783,0 tok/s (p1k) y 1847,1 tok/s (p8k); generacion de 73,2 tok/s (p1k) y 67,25 tok/s (p8k); generacion de codigo de 73,8 tok/s. Medido en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una peticion a la vez, el 23-11-2026.
- Nota critica: el llama.cpp estandar no puede cargar estos archivos (error de tipo ggml invalido 101, fuera del rango [0, 43)). Es necesario un build ROCmFPX con Vulkan habilitado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar para comparar con modelos de la misma categoria. La informacion disponible solo permite comparar variantes dentro del mismo repositorio:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Abliterated-ROCmFP4 (este) | 34,7 B (MoE, ~3 B activos) | 131.072 | 73,2 tok/s gen (p1k), 1783 tok/s prompt (p1k) en Strix Halo | Apache 2.0 | Hugging Face, 2069 descargas |
| Ornith-1.5-35B-A3B-Abliterated (base GGUF) | 34,7 B (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face (PocketAiHub) |
| Huihui-Ornith-1.5-35B-A3B-abliterated | 34,7 B (MoE) | no disponible | no disponible | no disponible | Hugging Face (huihui-ai) |
| Ornith-1.5-35B-A3B (original) | 34,7 B (MoE) | no disponible | no disponible | no disponible | Hugging Face (ornith-ai) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser una version abliterated, se han eliminado los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible o inapropiado sin filtros.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas. Como modelo de lenguaje sin datos de benchmarks, el riesgo de alucinacion no esta cuantificado.
- Limitaciones de contexto o idioma: el contexto maximo medido es de 131.072 tokens, pero no se especifican los idiomas soportados. El rendimiento en idiomas distintos del ingles no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion. Sin embargo, la naturaleza abliterated del modelo puede implicar riesgos adicionales en entornos de produccion sujetos a politicas de contenido.
- Caveat critico de despliegue: el llama.cpp estandar no carga estos archivos (tipos ggml 100-119 no soportados). Es obligatorio usar un build ROCmFPX con Vulkan. El binario debe compilarse con `-DCMAKE_HIP_COMPILER` y soporte dual HIP/Vulkan.
- Vision no soportada en el build medido: aunque el tower `mmproj` esta disponible, el autor indica "Vision: unsupported by this build".
- El modelo esta optimizado exclusivamente para AMD Strix Halo (gfx1151). No hay datos de rendimiento en GPUs NVIDIA o en otras arquitecturas AMD.
- El repositorio ocupa 162,7 GB, lo que incluye todas las variantes de cuantizacion; el usuario debe descargar solo el archivo necesario.
- La model card indica explicitamente que el trabajo de abliteration, cuantizacion BF16 y modelo base no es del autor de este repositorio; este solo anade la cuantizacion ROCmFP4/ROCmFPX y las mediciones.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF
- Modelo base (PocketAiHub): https://huggingface.co/PocketAiHub/Ornith-1.5-35B-A3B-Abliterated-GGUF
- Abliteration (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Modelo original (ornith-ai): https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- ROCmFPX (formatos y build de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
