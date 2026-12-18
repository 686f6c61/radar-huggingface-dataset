# loom-draft/HauhauCS-Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

Este repositorio no contiene un modelo entrenado por su autor, sino un paquete de despliegue en formato `.loom` (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF cuantizado en Q4_K_M del modelo `HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive`. El paquete ha sido generado con la herramienta `loom-port`, sin intervención de un LLM en el proceso, y está orientado a ejecutarse sobre el runtime Loom para GPUs AMD, en concreto los aceleradores Strix Halo (APU con memoria unificada).

El modelo subyacente es un Qwen3.5 de 35.000 millones de parámetros totales con arquitectura MoE (35B-A3B, es decir, aproximadamente 3.000 millones de parámetros activos por token), en una variante afinada para eliminar restricciones de contenido ("Uncensored") y con un ajuste agresivo de estilo. El interés de este repositorio es fundamentalmente operativo: documenta el rendimiento medido de Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware, con cifras de decodificación y prefill en distintos tamaños de contexto.

Se trata de un "draft runtime": los programas generados dependen de una revisión concreta de `hrx-system` y de backports de `loom-port`, por lo que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos. La licencia declarada es MIT, aunque el modelo base tiene su propia licencia que conviene verificar por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura del modelo base Qwen3.5-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B), segun la denominacion A3B |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en el repositorio) |
| Formato de pesos | GGUF (empaquetado como paquete Loom: programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3.5-35B-A3B, un transformer con mezcla de expertos en el que cada token activa aproximadamente 3.000 millones de parámetros de un total de 35.000 millones. Este diseño busca reducir el coste computacional por token manteniendo la capacidad de un modelo de mayor tamaño, algo especialmente relevante en hardware con ancho de banda de memoria limitado como las APU Strix Halo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO en el modelo base. El ajuste "Uncensored" y "Aggressive" corresponde al autor del checkpoint original (HauhauCS) y no se documenta en este repositorio. El paquete Loom en sí no modifica los pesos: empaqueta el GGUF sin cambios y genera los programas de ejecución mediante `loom-port`, una herramienta de generación de kernels y artefactos de despliegue que no emplea un LLM en el bucle. El paquete está compilado contra una revisión concreta de `hrx-system` (`4804a0259e`) con backports de `loom-port` (`c78994a957`).

## Capacidades

- Generación de texto y conversación multi-turno mediante una API compatible con OpenAI (`/v1/chat/completions`).
- Capacidad de razonamiento y modo "thinking" del modelo base: no determinada en el paquete Loom (marcada como "not determined" en la tabla de características).
- Soporte de tool calling / function calling: no determinado en el paquete Loom.
- Procesamiento de contexto largo: hasta 40.960 tokens por petición, con rendimiento medido hasta 32k tokens de contexto.
- Concurrencia: 1 petición concurrente (el preset no soporta paralelismo de peticiones).
- Límite de salida: 4.096 tokens por respuesta (valor `max_tokens` del preset).
- Entrada de imagen: no soportada por Loom, aunque el modelo base sí la soporta.
- Entrada y salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).

## Casos de uso

- Despliegue local en APU AMD Strix Halo: el paquete está optimizado para ejecutarse en este hardware con el runtime Loom, ofreciendo una alternativa a llama.cpp ROCm con rendimiento comparable en decodificación y superior en prefill para documentos de 2k a 16k tokens (hasta un +15 % en prefill de 2k).
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.680,6 tokens/s en documentos de 8k, el modelo es adecuado para resumir, extraer información o responder preguntas sobre documentos extensos sin salir del equipo.
- Asistente conversacional de un solo usuario: el preset soporta 1 petición concurrente con 4.096 tokens de salida, suficiente para un asistente personal o de escritorio con respuestas de longitud media.
- Evaluación de runtimes alternativos: el repositorio documenta metodología y resultados frente a llama.cpp ROCm `b1411`, por lo que sirve como referencia para comparar motores de inferencia en GPUs AMD.
- Prototipado de aplicaciones con API OpenAI-compatible: al exponer `/v1/chat/completions`, permite conectar clientes existentes (SDKs de OpenAI, frameworks de agentes) cambiando únicamente la URL base, siempre que no se requieran tool calling ni visión.
- Generación de texto sin restricciones de contenido: el ajuste "Uncensored" del modelo base está orientado a casos donde se necesita menor rechazo de peticiones, aunque conviene revisar las implicaciones legales y de política de uso antes de desplegarlo en producción.

## Benchmarks y rendimiento

Mediciones del paquete Loom en runners AMD DevLab Dispatch Strix Halo con límite de potencia de 85 W, comparadas con llama.cpp ROCm `b1411` sobre el mismo GGUF, mismo runner y mismos prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 71,7 | +0 % |
| Decode, contexto de 2k | 69,2 | -1 % |
| Decode, contexto de 32k | 51,1 | -12 % |
| Prefill, documento de 1k | 1.427,6 | -1 % |
| Prefill, documento de 2k | 1.653,7 | +15 % |
| Prefill, documento de 8k | 1.680,6 | +12 % |
| Prefill, documento de 16k | 1.442,4 | +6 % |
| Prefill, documento de 32k | 1.171,0 | -1 % |
| 4 streams, decode agregado | no medido | no aplicable |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: valores medidos el 17 de diciembre de 2026 en un runner X2-LA03-S01-D01 de AMD DevLab Dispatch; Loom servido con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Los valores son la mediana de 3 sesiones (mediana de 4 muestras para decode_2k; una muestra para el resto). Un margen dentro de ±3 % se considera empate. El techo roofline no se calculó. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete Q4_K_M de un modelo de 35B ocupa aproximadamente 20-22 GB en disco, y el repositorio declara un tamaño de 0,1 GB, lo que sugiere que el GGUF no está incluido y se descarga aparte. En Strix Halo la memoria es unificada y compartida entre CPU y GPU.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), hardware para el que está específicamente construido el paquete y donde se realizaron las mediciones. No hay datos para otras GPU.
- GPU de consumo: no hay información sobre compatibilidad con GPUs NVIDIA o AMD discretas; el runtime Loom está orientado a `amdgpu://`.
- Opciones de despliegue: `loom-serve` (con la revisión indicada de `loom-port`), Lemonade (`lemonade pull`), y descarga mediante `loom-fetch`. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Latencia y throughput: 71,7 tok/s en decodificación con prompt corto y 1.680,6 tok/s de prefill en documentos de 8k, medidos a 85 W en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.5-35B-A3B Uncensored, Loom) | 35B totales / 3B activos | 40.960 tokens | Paquete Loom (GGUF Q4_K_M) | MIT | Hugging Face, runtime draft |
| HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive (modelo base) | 35B totales / 3B activos | no disponible | GGUF | no disponible | Hugging Face |
| Qwen3.5-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | safetensors / GGUF | no disponible | Hugging Face |
| llama.cpp ROCm `b1411` sobre el mismo GGUF | 35B totales / 3B activos | 65.536 tokens configurados (`-c 65536`) | GGUF | MIT (llama.cpp) | GitHub |

La comparación relevante es de motor de inferencia más que de modelo: Loom empata en decodificación con llama.cpp a contexto corto y medio, gana en prefill de 2k a 16k y pierde un 12 % en decodificación a 32k de contexto. No hay datos de calidad comparada entre el modelo original y la variante Uncensored.

## Limitaciones y advertencias

- Runtime en estado draft: los programas dependen de una revisión no publicada de `hrx-system`; hasta que exista un release de `hrx-loom` con ese commit, hay que compilar `loom-serve` manualmente.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence", por lo que no está verificado que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens por respuesta en el preset.
- Sin soporte de imagen en Loom, aunque el modelo base sí la soporta; tool calling y modo de razonamiento no determinados.
- El ajuste "Uncensored" reduce los rechazos de contenido, lo que implica mayor riesgo de generar contenido inapropiado o dañino; se recomienda filtrado y políticas de uso en producción.
- Riesgo de alucinación propio de los modelos de lenguaje; no hay datos de benchmarks de calidad que permitan acotarlo.
- Idiomas soportados no disponibles en la información del repositorio.
- La licencia MIT del paquete no necesariamente cubre el modelo base; verificar la licencia del checkpoint original antes de uso comercial.
- Los benchmarks se midieron en un hardware concreto (Strix Halo a 85 W) y pueden no trasladarse a otras configuraciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50097378276
