# loom-draft/mradermacher-Huihui-Qwen3.5-4B-abliterated-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3.5-4B-abliterated-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Huihui-Qwen3.5-4B-abliterated.Q4_K_M.gguf`, derivado a su vez de `mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF`. No es un modelo nuevo: es una conversión del GGUF a programas `.loom` y una tarjeta `model.json` generadas con la herramienta `loom-port`, sin intervención de un LLM en el proceso. El modelo subyacente es una variante "abliterated" (eliminación de rechazos mediante edición de pesos) de Qwen3.5-4B, con aproximadamente 4.000 millones de parámetros y cuantización Q4_K_M.

Su relevancia es fundamentalmente de infraestructura: demuestra la ejecución de un GGUF de 4B en GPUs AMD Strix Halo (APU con memoria unificada) mediante Loom, con un rendimiento de decodificación comparable a llama.cpp ROCm y un prefill entre un 17 % y un 56 % superior según la longitud del documento. Es un artefacto en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | ~4B (según nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Tamaño del repo | 0,0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 91 / 0 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B en su variante Huihui "abliterated", una edición de pesos que suprime los mecanismos de rechazo del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card no los documenta. La cuantización aplicada es Q4_K_M, un esquema de cuantización por bloques de 4 bits con mezcla de precisión (algunas capas en 6 bits), habitual en llama.cpp.

La innovación técnica de este artefacto no está en el modelo sino en el runtime: `loom-port` compila el GGUF a programas `.loom` ejecutables sobre ROCm/hrx-system, con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con salida máxima de 4.096 tokens.
- Tool calling: estado no determinado en la model card.
- Razonamiento / modo thinking: estado no determinado.
- Sampling: estado no determinado.
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la soporta).
- Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin drafter).
- Multilingüismo: no disponible como dato verificado.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: ejecutar un modelo de 4B cuantizado a Q4_K_M aprovechando la memoria unificada de la APU, con decodificación de ~50-69 tok/s según longitud de contexto, útil para asistentes locales sin GPU dedicada.
- Procesamiento de documentos largos: el prefill de 1.746-2.779 tok/s en documentos de 1k a 32k tokens permite resumir, extraer información o responder preguntas sobre textos extensos dentro de la ventana de 40.960 tokens.
- Evaluación de runtimes alternativos a llama.cpp: comparar el rendimiento de Loom frente a llama.cpp ROCm en el mismo GGUF y hardware, con métricas de decode y prefill documentadas.
- Prototipado de chat con API OpenAI-compatible: integrar el endpoint `/v1/chat/completions` en aplicaciones existentes sin cambiar el cliente, con un modelo de 4B de baja huella.
- Investigación sobre modelos "abliterated": estudiar el comportamiento de una variante sin rechazos en tareas de generación abierta, con la advertencia de que no hay gates de corrección superados.
- Desarrollo de pipelines de portabilidad GGUF a Loom: usar este paquete como referencia para portar otros GGUF con `loom-port` y validar el flujo `loom-fetch` + `loom-serve`.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (límite de 85 W), Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411`, mismo GGUF y mismos prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 68,9 | +1 % |
| Decode, contexto 2k | 66,8 | +2 % |
| Decode, contexto 32k | 50,4 | +2 % |
| Prefill, documento 1k | 2.712,0 | +56 % |
| Prefill, documento 2k | 2.779,2 | +51 % |
| Prefill, documento 8k | 2.620,4 | +40 % |
| Prefill, documento 16k | 2.218,1 | +29 % |
| Prefill, documento 32k | 1.746,9 | +17 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | n/a | n/a |

Metodología: mediana de 3 sesiones; Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`; medido el 2026-12-18 en runner X2-LA03-S02-D01. Un margen dentro de ±3 % se considera empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; un GGUF Q4_K_M de ~4B ocupa típicamente entre 2,5 y 3 GB de pesos, pero la cifra exacta no figura en la información proporcionada.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es el hardware de referencia medido; no se documentan otras GPU.
- Cabe en GPU de consumo: sí, en principio por tamaño, pero el runtime Loom está orientado a ROCm/AMD y no se documenta soporte para NVIDIA u otras marcas.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de `loom-port`), Lemonade (`lemonade pull`), y `loom-fetch` para descarga. llama.cpp se usa como referencia comparativa, no como despliegue de este paquete.
- Latencia y throughput: decode de 68,9 tok/s en prompt corto y 50,4 tok/s a 32k de contexto; prefill de 2.712 tok/s en 1k y 1.746,9 tok/s en 32k, medidos en Strix Halo a 85 W.
- Estado del runtime: borrador; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Huihui-Qwen3.5-4B-abliterated Q4_K_M en Loom) | ~4B | 40.960 tokens | 68,9 tok/s decode (Strix Halo) | MIT | Borrador, requiere build de loom-serve |
| Mismo GGUF en llama.cpp ROCm b1411 | ~4B | 65.536 tokens (configurado) | ~68 tok/s decode, prefill hasta 56 % inferior | MIT | Estable |
| Huihui-Qwen3.5-4B-abliterated-GGUF (mradermacher) | ~4B | no disponible | no disponible | MIT | Disponible en Hugging Face |
| Qwen3.5-4B original | ~4B | no disponible | no disponible | no disponible en esta ficha | Disponible (referencia upstream) |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port c78994a957` y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven.
- Gates de corrección no superados: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay validación de que la salida coincida con la referencia de llama.cpp.
- Modelo "abliterated": la edición de pesos elimina los rechazos, lo que aumenta el riesgo de generar contenido inapropiado o dañino; requiere filtros y moderación en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad; el modelo es de 4B y cuantizado a 4 bits, lo que degrada la precisión respecto al original.
- Sin soporte de imagen en Loom aunque el modelo upstream sí la tenga.
- Concurrencia limitada a 1 petición; no apto para cargas de servidor con múltiples usuarios simultáneos.
- Sin decodificación especulativa (no hay MTP ni drafter), lo que limita el throughput máximo.
- Tool calling, razonamiento y sampling sin determinar; no se recomienda asumir su funcionamiento en producción.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá del comportamiento del modelo base.
- Licencia MIT: permite uso comercial, pero el modelo base y su variante abliterated pueden tener condiciones adicionales no reflejadas en este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-4B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50191592988
- info.json del paquete: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-4B-abliterated-loom/blob/main/info.json
