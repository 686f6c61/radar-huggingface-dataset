# halt95/Qwen4-35B-A3B-W4A16-Merlin

## Resumen

Qwen4-35B-A3B-W4A16-Merlin es una cuantizacion W4A16 del modelo Qwen4-35B-A3B, un transformer de arquitectura mixta con mezcla de expertos (MoE) desarrollado originalmente por Qwen. El checkpoint lo publica el usuario halt95 y esta pensado para servir el modelo completo, incluida su ventana de 1.048.576 tokens (1M) con vision, sobre configuraciones de dos o cuatro GPU de 24 GB (RTX 3090), algo inviable en precision nativa.

La cuantizacion aplica INT4 g128 simetrico en una base rotada por Hadamard a los expertos enrutados (256 por capa, 40 capas), mantiene en BF16 las capas de atencion, el tower de vision, los routers y la capa MTP, y guarda la tabla de embeddings N-gram (PLE, 20B parametros) en FP8 E4M3 en RAM del host. El checkpoint pesa 42,3 GiB y requiere unos 40 GiB de RAM disponible, ademas de enlaces P2P entre GPUs recomendados.

Su relevancia actual radica en la combinacion de tres factores: la ventana de 1M tokens con FP8 KV cache calibrada, la decodificacion especulativa mediante el drafter DFlash2 del motor Merlin 3.0.3.4, y un perfil de despliegue optimizado para Ampere (sm86) que permite throughput de 263-320 tok/s por stream en dos o cuatro RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con hybrid: Gated DeltaNet (30 capas) + full attention (10 capas) + vision tower |
| Parametros totales | 35B nominales; la tabla PLE N-gram suma 20B adicionales |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16 (INT4 g128 simetrico en base rotada por Hadamard) en expertos; BF16 en el resto; FP8 E4M3 en tabla PLE; FP8 KV cache calibrada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato comprimido Merlin para los expertos INT4); libreria declarada: vllm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros totales y 3B activos por token, con una arquitectura hibrida: 30 capas de Gated DeltaNet (atencion lineal de estado) alternadas con 10 capas de atencion completa, y un tower de vision para entrada image-text-to-text. Incorpora una capa MTP (multi-token prediction) para decodificacion especulativa y una tabla PLE (per-embedding lookup) de N-gram de 20B parametros segun la model card.

Esta version Merlin aplica su receta propia de cuantizacion: expertos enrutados en INT4 g128 simetrico sobre una base rotada por Hadamard, empaquetados en el formato comprimido que solo lee el motor Merlin (etiqueta `compressed-tensors` en los tags). Las capas de atencion, los expertos compartidos, los routers, embeddings, lm_head, la capa MTP y el vision tower permanecen en BF16. La tabla PLE se almacena en FP8 E4M3 con una escala global y reside en RAM del host durante el servicio. La KV cache se sirve en FP8 con escalas calibradas (`qsa_kv_scales.json`).

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) con el tower de vision en BF16.
- Razonamiento con modo thinking y nivel de esfuerzo configurable (la model card menciona "thinking on, effort high").
- Contexto de 1M tokens para tareas de contexto largo (analisis de documentos extensos, codebases grandes, multi-turno profundo).
- Decodificacion especulativa nativa gracias a la capa MTP y al drafter DFlash2 del motor Merlin.
- Funcionamiento con KV cache FP8 calibrada para reducir huella de memoria del contexto.
- Capacidades agenticas y multi-step reasoning: no disponibles explicitamente en la documentacion consultada.
- Soporte de tool calling / function calling: no indicado en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado en el campo `language`.

## Casos de uso

- Analisis de repositorios completos: la ventana de 1M tokens permite cargar decenas de fichiers en una sola llamada y hacer preguntas de arquitectura o generacion de parches con contexto global del proyecto.
- Revision de documentos tecnicos extensos (informes, patentes, expedientes legales): el modelo procesa el documento entero sin fragmentar, reduciendo perdida de contexto y errores de resumen jerarquico.
- Atencion al cliente multi-turno con historia larga: la KV cache FP8 y el pool de 1,5M tokens en 2x RTX 3090 permiten mantener conversaciones de muchas sesiones concurrentes sobre el mismo servidor.
- Procesamiento de imagenes y texto combinados (peritajes, tickets con captura, extraccion de datos de formularios escaneados): el tower de vision en BF16 preserva calidad en la extraccion.
- Despliegue on-premise en entornos con hardware Ampere restringido: 42,3 GiB de checkpoint repartidos entre dos o cuatro RTX 3090 permiten servir el modelo en estaciones de trabajo sin GPUs de datacenter.
- Generacion asistida con decodificacion especulativa: el drafter DFlash2 y la capa MTP reducen latencia por token, adecuado para entornos interactivos con SLA de 200-300 tok/s por stream.
- Razonamiento en modo thinking para tareas de planificacion o reparacion de codigo: el nivel de esfuerzo alto permite cadenas de razonamiento largas para tareas complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card publica datos de servicio del motor Merlin que se reflejan a continuacion como referencia operativa (no son benchmarks de calidad del modelo, sino de throughput):

| GPUs | Decode 1 stream (4K / 1M) | 8 streams concurrentes | Prefill en frio (32K) | Contexto max. | KV pool |
|---|---|---|---|---|---|
| 4x RTX 3090 (TP2xPP2+EP) | 320 / 274 tok/s | 1.231 tok/s | 16.641 tok/s | 1M | 5.043.151 tokens |
| 2x RTX 3090 (TP2+EP) | 263 / 270 tok/s | 1.075 tok/s | 10.473 tok/s | 1M | 1.477.361 tokens |

## Requisitos de hardware

- VRAM estimada: la model card reporta 42,3 GiB de checkpoint repartidos en 2 o 4 GPUs de 24 GB. No cabe en una sola GPU de 24 GB.
- Configuraciones probadas: 2x RTX 3090 (24 GB) con P2P y 4x RTX 3090 (24 GB) con P2P. Sin P2P el motor arranca un perfil mas lento no probado.
- RAM del host: unos 40 GiB disponibles (unos 20 GiB para la tabla PLE N-gram y token embedding en FP8).
- Disco: 42,3 GiB para el checkpoint, mas el motor y caches.
- Opciones de despliegue: motor Merlin 3.0.3.4 (repositorio `halt95/merlin-engine`, rama `merlin-v3.0.3.4`), que expone servidor OpenAI-compatible en `127.0.0.1:8000`. Otros motores (vLLM generico, llama.cpp, Ollama, TGI): no disponibles, el formato rotado de los expertos es propriettario de Merlin.
- Throughput y latencia: ver tabla de benchmarks mas arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-Merlin | 35B / 3B activos | 1M | Apache-2.0 | safetensors rotado, Merlin | Cuantizacion W4A16 optimizada para Ampere sm86 |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | no disponible | no disponible | Modelo base BF16; mayor huella |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes para comparar |

## Limitaciones y advertencias

- El campo `language` de la model card solo declara ingles (`en`); el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion INT4 en expertos puede degradar calidad respecto al modelo base BF16; no se publican evaluaciones de calidad (MMLU, HumanEval, etc.) que cuantifiquen esa perdida.
- El formato de los expertos esta rotado por Hadamard y es leible unicamente por el motor Merlin; no es portable a vLLM generico, llama.cpp ni Ollama, lo que ata el despliegue a este runtime.
- Requiere enlaces P2P entre GPUs para el perfil probado; sin ellos el motor arranca un perfil mas lento no validado.
- Requiere ~40 GiB de RAM del host para la tabla PLE en FP8, lo que en la practica excluye estaciones con poca memoria.
- No cabe en una sola GPU de 24 GB.
- Riesgo de alucinacion: no se publican datos especificos; aplican las advertencias habituales de un modelo generativo multimodal en dominio abierto.
- Sesgos: no se documentan analisis de sesgo en la model card.
- Licencia Apache-2.0: permite uso comercial, pero al ser un modelo derivado de Qwen4-35B-A3B, deben respetarse tambien las condiciones del modelo base.
- La rama `ple-bf16` mantiene la tabla PLE en BF16 y puede ser necesaria en entornos donde no se desea cuantizacion FP8 de esa tabla.

## Enlaces

- Hugging Face: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/benchmarks/2026-12-30/Qwen4-35B-A3B-BENCH-CARD.md
- Changelog del motor: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/merlin/hardware-matrix.md
- Rama con tabla PLE en BF16: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin/tree/ple-bf16
- Licencia: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin/blob/main/LICENSE
