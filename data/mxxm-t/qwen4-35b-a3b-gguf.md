# mxxm-t/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). Este repositorio concreto, publicado por el usuario mxxm-t, contiene una conversion a formato GGUF del checkpoint original `Qwen/Qwen4-35B-A3B`, pensada para el runtime de inferencia llmx (CPU, Vulkan y ROCm). El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware modesto: con cuantizacion Q4_K_M los pesos ocupan unos 21,5 GB y caben en una unica GPU de 32 GB.

La arquitectura es la Qwen4, que combina atencion con indexador, capas de tipo gated delta net y un mecanismo de embeddings n-grama por capa (`per_layer_token_embd`, 20.500 millones de valores) que se consulta por filas. El checkpoint declara 55.518.065.792 parametros totales en safetensors, aunque el nombre comercial "35B-A3B" indica unos 35.000 millones de parametros y unos 3.000 millones activos por token. Incorpora ademas una capa de prediccion multi-token (MTP) distribuida en un fichero aparte que sirve como drafter para decodificacion especulativa.

La relevancia actual del repositorio esta en su enfoque practico: ofrece cuantizaciones listas para produccion (Q4_K_M, Q8_0 y BF16), un drafter MTP separado que acelera la decodificacion entre 1,20x y 1,41x segun prompt, y la posibilidad de mantener la tabla n-grama en disco para liberar VRAM. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con gated delta net, atencion con indexador y embeddings n-grama por capa |
| Parametros totales | 55.518.065.792 (safetensors); nombre comercial 35B, ~3B activos |
| Parametros activos | ~3.000 millones (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16; drafter MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen4, una mezcla de expertos de gran esparsidad. La model card del repositorio GGUF menciona componentes concretos: capas de tipo gated delta net (con convolucion, decaimiento y compuertas), un indexador de atencion con proyecciones en BF16, pesos de inyeccion de hiperconexion y un router que permanece en F32 tras la cuantizacion. Ademas, cada capa dispone de una tabla de embeddings n-grama (`per_layer_token_embd`) con 20.500 millones de valores, que el modelo solo consulta por filas: cada token lee unas pocas filas de la tabla.

El checkpoint incluye una capa de prediccion multi-token (MTP) que Qwen actualizo el 2026-12-07. Esta capa, empaquetada en `Qwen4-35B-A3B-MTP-Q8_0.gguf`, actua como drafter para decodificacion especulativa: comparte embedding y cabeza de salida con el modelo principal y permite generar borradores de varios tokens que luego se verifican, manteniendo la salida identica token a token a la decodificacion sin drafter. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y continuacion de prompts, con modo greedy y muestreo por temperatura.
- Razonamiento multi-paso y decodificacion especulativa mediante la capa MTP (borradores de 1 a 3 tokens).
- Capacidad de codigo: el drafter MTP mide su mayor ganancia (1,41x) en prompts de codigo, lo que sugiere uso intensivo en ese dominio.
- Soporte de tool calling y function calling: la model card original menciona herramientas integradas en el servicio Qwen Cloud.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Capacidades multimodales: el modelo base dispone de codificador de vision, pero el conversor GGUF no lo incluye; en esta version solo hay texto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local: con Q4_K_M (21,5 GB de pesos) el modelo cabe en una GPU de 32 GB y el drafter MTP acelera la generacion de codigo hasta 1,41x, lo que lo hace util para autocompletado y generacion de funciones en entornos sin conexion.
- Servicio de chat self-hosted: llmx `serve` expone el modelo como endpoint compatible con clientes HTTP; con `--lookup-storage file` la tabla n-grama se lee de disco y la VRAM se limita a los pesos del modelo.
- Despliegue en hardware AMD antiguo: la model card reporta pruebas con dos AMD MI50 sobre ROCm y Vulkan, lo que permite reutilizar aceleradores de segunda mano para inferencia de un MoE grande.
- Generacion por lotes en CPU: llmx funciona sin dependencias en CPU, Vulkan y ROCm, adecuado para pipelines de generacion offline donde no hay GPU disponible.
- Decodificacion especulativa en produccion: el drafter MTP en un fichero de 0,93 GB permite activar `--draft-max 1` en `generate`, `chat` o `serve` con ganancias medidas de 1,20x (Vulkan, Q4_K_M) a 1,41x (ROCm, Q8_0) sin cambiar la salida.
- Investigacion sobre arquitecturas MoE esparsas: el repositorio expone la separacion entre pesos del modelo, tabla n-grama y capa MTP, lo que facilita experimentos de cuantizacion selectiva (Q8_0 para la tabla, F32 para normas y router).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son de velocidad de decodificacion con llmx:

| Escenario | Hardware | Cuantizacion | Sin drafter | Con drafter | Ganancia |
|---|---|---|---|---|---|
| Prompt de codigo, `--draft-max 3` | 2x MI50, ROCm, int8 | Q8_0 | 131,5 tok/s | 185,7 tok/s | 1,41x |
| Prompt de chat, `--draft-max 3` | 2x MI50, ROCm, int8 | Q8_0 | no disponible | no disponible | 1,10x |
| Prosa libre, `--draft-max 3` | 2x MI50, ROCm, int8 | Q8_0 | no disponible | no disponible | 0,98x |
| Media de cuatro prompts, `--draft-max 1` | 2x MI50, Vulkan, int8 | Q4_K_M | 79 tok/s | 95 tok/s | 1,20x |

En el caso de Vulkan con Q4_K_M se conservaron aproximadamente el 83% de los borradores. La salida con drafter es identica a la decodificacion sin el, token a token.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 21,5 GB de pesos (mas 21,8 GB de tabla n-grama si se mantiene en GPU); Q8_0 ocupa 37,3 GB de pesos; BF16 ocupa 70,1 GB de pesos.
- Con `--lookup-storage file` solo los pesos del modelo residen en GPU: unos 21,5 GB para Q4_K_M, lo que permite usar una unica GPU de 32 GB.
- GPU recomendadas: una GPU de 32 GB (por ejemplo, MI50 de 32 GB o equivalentes) para Q4_K_M; para Q8_0 se necesitan al menos 40 GB de VRAM o reparto entre varias GPU; BF16 requiere 80 GB o mas.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el tamano de los pesos Q4_K_M (21,5 GB) supera la VRAM de las tarjetas consumer habituales de 24 GB si se mantiene la tabla en GPU.
- Opciones de despliegue: llmx (CPU, Vulkan, ROCm) con comandos `pull`, `serve` y `generate`; el modelo base en safetensors es compatible con Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: 79-131 tok/s sin drafter y 95-185 tok/s con drafter segun la configuracion descrita en la tabla de benchmarks.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el propio ecosistema Qwen4 incluye Qwen4-Max (modelo insignia ultra-esparso de la serie) y Qwen3.8-Flash-Next (mencionado como precursor de la adopcion comunitaria de la arquitectura Qwen4), pero no se aportan parametros, contexto ni licencia de esos modelos.

## Limitaciones y advertencias

- El conversor GGUF no incluye el codificador de vision: el modelo solo procesa texto en este repositorio.
- La cuantizacion Q4_K_M reduce la precision de las matrices a bloques int8 con escala f16; normas, router e inyecciones de hiperconexion se mantienen en F32 y el indexador en BF16, pero puede haber degradacion frente a BF16.
- La tabla n-grama (21,8 GB en Q8_0) debe gestionarse con cuidado: si se mantiene en GPU consume tanta VRAM como los pesos; la opcion `--lookup-storage file` anade latencia de lectura de disco.
- El drafter MTP requiere una build de llmx posterior al nightly del 2026-12-04; versiones anteriores no lo soportan.
- Las ganancias del drafter dependen del tipo de prompt: 1,41x en codigo, 1,10x en chat y 0,98x (sin mejora) en prosa libre.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni longitud de contexto; deben evaluarse antes de un despliegue en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar el fichero `LICENSE` incluido en el repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mxxm-t/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime llmx: https://github.com/mxxm-t/llmx
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
