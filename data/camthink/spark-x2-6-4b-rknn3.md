# CamThink/Spark-X2.6-4B-RKNN3

## Resumen

Spark-X2.6-4B-RKNN3 es un paquete de pesos pre-cuantizado del modelo Spark-X2.6-4B (4.000 millones de parametros aproximados), desarrollado por CamThink y empaquetado para ejecutarse sobre aceleradores NPU de Rockchip mediante el formato `rknn3`. El modelo esta compilado con `rknn3-toolkit 1.2.0` y se ejecuta con el servidor `neomind-rkllm-server` (version minima `v0.5.4-rknn3`) en coprocesadores NPU Rockchip RK1828 con 5 GB de DDR.

Su relevancia radica en que traslada un LLM conversacional de 4B al borde (edge) con cuantizacion de pesos `w4a16` e KV cache en INT8/Q8, permitiendo ventanas de contexto compiladas de hasta 65.536 tokens en hardware embebido. El paquete incluye el grafo compilado, los pesos, el tokenizador en formato GGUF, los embeddings y el fichero de RoPE, y viene acompanado de datos de verificacion sobre un dispositivo Camthink AIBox NE3000 con RK1828.

La licencia es Apache 2.0 y el repositorio ocupa 3,3 GB. No se ha publicado informacion sobre idiomas soportados, pipeline ni resultados de benchmarks en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (empaquetado como grafo `rknn3` para NPU Rockchip; transformer inferido por el nombre y el uso de RoPE) |
| Parametros totales | aproximadamente 4B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens compilados (`65536-int8kv`); contexto recomendado en RK1828 de 5 GB: 32.768 tokens |
| Tipos de cuantizacion | pesos `w4a16`; KV cache INT8/Q8 (`Int8_to_F16` / `GroupQuant`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `rknn3` (`.rknn`), `.weight`, `.safetensors` (RoPE), `.embed.bin` y tokenizador `.tokenizer.gguf` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original Spark-X2.6-4B (tipo de transformer, datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO). Lo que si se documenta es el proceso de empaquetado: el modelo se compila con `rknn3-toolkit 1.2.0` en un grafo `rknn3` destinado a los nucleos NPU del coprocesador Rockchip RK1828, con cuantizacion de pesos `w4a16` y una KV cache en INT8/Q8 (`Int8_to_F16` / `GroupQuant`) que reduce el consumo de DDR frente a una KV cache en FP16.

Esta KV cache en INT8/Q8 es la que permite compilar la ventana de contexto a 65.536 tokens; segun las notas del autor, la variante con KV cache en FP16 (`32768-fp16kv`) se excluye deliberadamente porque solo cabe hasta `--ctx 8192` en tarjetas RK1828 de 5 GB. El paquete incluye cinco ficheros: el grafo (`Spark-X2.6-4B-65536-int8kv.rknn`, ~26 MB), los pesos (`Spark-X2.6-4B.weight`, ~2,49 GB), el tokenizador en GGUF (~5,4 MB), los embeddings (`Spark-X2.6-4B.embed.bin`, ~671 MB) y un safetensors de RoPE (~83,9 MB).

## Capacidades

- Generacion de texto conversacional multirronda (etiqueta `conversational` en el repositorio).
- Modo de razonamiento ("thinking mode"): el autor indica que esta verificado junto con la KV cache en la configuracion de `--ctx 32768`.
- Manejo de contexto largo: se han verificado recuperaciones tipo NIAH (aguja en un pajar) a 2,8K, 6K, 18K y 28K tokens con `--prefill-chunk-size 0`.
- Compatible con `endpoints_compatible`, segun las etiquetas del repositorio.
- No se documentan capacidades de vision, audio ni tool calling / function calling en la informacion disponible.

## Casos de uso

- **Asistentes locales en dispositivos embebidos**: el modelo cabe en una NPU RK1828 de 5 GB con 720 MB de DDR libre a 32.768 tokens de contexto, lo que permite desplegar un asistente conversacional completamente offline en un dispositivo industrial.
- **Procesamiento de documentos largos en el borde**: la ventana verificada de 32.768 tokens (y 65.536 compilados en hardware con mas memoria) permite resumir o consultar informes extensos sin enviar datos a la nube.
- **Aplicaciones de vision artificial con NeoMind**: la marca `neomind` y el runtime `neomind-rkllm-server` sugieren integracion en pipelines de analitica de camaras de seguridad; el modelo actua como capa de linguaje natural sobre los resultados del analisis.
- **Razonamiento multicadena en modo thinking**: el modo de razonamiento verificado lo hace adecuado para calculos y problemas combinatorios sencillos (el autor cita el ejemplo `C(5,2)=10` y `3/10` como verificacion).
- **Gateway de LLM autoalojado**: las etiquetas `endpoints_compatible` apuntan a su uso como endpoint compatible con APIs de chat, sirviendo como sustituto de un LLM en la nube para entornos con requisitos de privacidad.
- **Prototipado de agentes de bajo consumo**: con decodificacion de ~63-69 tok/s en hardware RK1828, es viable para prototipos de agentes de uno o varios pasos donde el consumo energetico y el coste por inferencia son criticos.
- **Escenarios de inferencia a borde de bajo coste**: con latencias de carga de ~23-29 s y prefill de ~280 tok/s (medido a `--ctx 24576`), encaja bien en aplicaciones que requieren tiempos de respuesta de decenas de segundos, no de milisegundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las mediciones del propio autor sobre un Camthink AIBox NE3000 con RK1828 5 GB (API 1.2.0, 8 nucleos NPU):

| Configuracion | Carga | DDR libre | Prefill | Decode |
|---|---:|---:|---:|---:|
| `--ctx 16384` | 28,88 s | 1441,38 MB | no disponible | 64,8-69,3 tok/s |
| `--ctx 24576` | 28,82 s | 1080,76 MB | 280,4 tok/s | 69,3 tok/s |
| `--ctx 32768` (recomendado) | 23,19 s | 720,14 MB | no disponible | 63,1-68,3 tok/s |
| `--ctx 40960` | 28,68 s | 359,52 MB | no disponible | 64,1 tok/s |
| `--ctx 65536` | no cabe (ACK_FAIL) | no disponible | no disponible | no disponible |

Pruebas de recuperacion en contexto largo (NIAH) con `--ctx 32768 --prefill-chunk-size 0`: recuperacion correcta a 2,8K (`ALPHA-7319`), 6K (5.859 tokens, 7,54 s, `BRAVO-5284`), 18K (18.058 tokens, 27,28 s, `DELTA-9481` y `ECHO-6102` cerca del final) y 28K (27.461 tokens, 46,16 s, `FOXTROT-8837`).

Estabilidad termica: temperatura entre 47 y 52 grados centigrados, con 0 errores de PCIe registrados.

## Requisitos de hardware

- **Memoria**: NPU Rockchip RK1828. Con 5 GB de DDR, el contexto maximo practico es `--ctx 40960` (359,52 MB libres); `--ctx 65536` requiere tarjetas de mas de 5 GB.
- **GPU recomendadas**: no aplica en sentido estricto; el modelo esta compilado para la NPU RK1828. No se documenta ejecucion en GPU NVIDIA o AMD.
- **Consumer GPU**: no disponible; el unico hardware verificado es el coprocesador RK1828 del Camthink AIBox NE3000.
- **Opciones de despliegue**: el runtime oficial es `neomind-rkllm-server` (>= `v0.5.4-rknn3`), desde el repositorio [camthink-ai/NeoMind-Runtimes](https://github.com/camthink-ai/NeoMind-Runtimes). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Rendimiento estimado**: 63-69 tok/s de decodificacion y 280 tok/s de prefill a `--ctx 24576`; carga del modelo entre 23 y 29 s.
- **Parametros de ejecucion recomendados**: `--chat-format spark --ctx 32768 --prefill-chunk-size 0`; muestreo con `temperature: 0.6`, `top_p: 0.85`, `top_k: 20`.

## Comparativa con modelos similares

No se identifican modelos comparables directamente en la documentacion proporcionada (el empaquetado `rknn3` para NPU RK1828 es altamente especifico del hardware). Como referencia generica de modelos de 4B en el borde:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-RKNN3 | ~4B | 65.536 compilado / 32.768 recomendado | Apache 2.0 | `rknn3` | Hugging Face |
| Alternativas 4B GPU/NPU | no disponible | no disponible | no disponible | GGUF/safetensors | no disponible |

## Limitaciones y advertencias

- **Dependencia total del hardware**: el modelo solo funciona sobre NPU Rockchip RK1828 con `neomind-rkllm-server >= v0.5.4-rknn3`; no es portable a otros backends.
- **Bug de chunked prefill**: con el prefill por defecto de 4.096 y prompts de mas de 4.096 tokens, el servidor puede perder parte de la KV cache; hay que pasar `--prefill-chunk-size 0`.
- **Limite de memoria**: `--ctx 65536` no cabe en tarjetas RK1828 de 5 GB (`rknn3_session_init ACK_FAIL`).
- **Riesgo de alucinacion**: no cuantificado por el autor; al tratarse de un modelo de 4B cuantizado a `w4a16`, es esperable una precision reducida en tareas de razonamiento complejo.
- **Idiomas**: no se documenta la cobertura linguistica; no hay garantia de calidad en castellano.
- **Sesgos**: no documentados.
- **Licencia Apache 2.0**: permite uso comercial con atribucion y sin obligaciones de copyleft, pero se recomienda revisar las condiciones del runtime `neomind-rkllm-server`, que puede tener su propia licencia.
- **Caveat de produccion**: la temperatura recomendada es 47-52 grados centigrados; con cargas prolongadas conviene monitorizar la refrigeracion del dispositivo.
- **Datos incompletos**: la ficha del repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no esta disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CamThink/Spark-X2.6-4B-RKNN3
- Runtime NeoMind (servidor y toolkit): https://github.com/camthink-ai/NeoMind-Runtimes
- Perfil del autor en Hugging Face: https://huggingface.co/CamThink
