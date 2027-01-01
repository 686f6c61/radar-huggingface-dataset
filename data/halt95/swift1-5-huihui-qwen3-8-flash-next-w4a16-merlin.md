# halt95/Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin

## Resumen
Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin es una cuantización W4A16 de un modelo derivado de Swift 1.5, un MoE de 125.000 millones de parámetros con visión desarrollado por UkisAI sobre Qwen3.8-Flash-Next. En concreto, es un merge independiente entre la abliteración de huihui-ai y el modelo base de UkisAI, publicado por el usuario halt95 y preparado para ejecutarse en el motor Merlin 3.0.3.4.

El checkpoint está diseñado para servir el modelo completo, incluido su contexto de 262.144 tokens, en cuatro GPU RTX 3090 de 24 GB, combinando expertos en INT4, KV cache en FP8, decodificación especulativa con MTP y una tabla de embeddings n-gram en FP8 alojada en RAM del host. No está respaldado por UkisAI, huihui-ai ni Qwen.

Su relevancia radica en que demuestra que un MoE de este tamaño puede desplegarse en hardware Ampere de gama consumer con rendimiento medido: 194/191 tok/s en decodificación por secuencia y 768 tok/s con ocho peticiones concurrentes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido con capas de atención completa (QSA), proyecciones Gated DeltaNet y capa MTP especulativa |
| Parametros totales | 125B (según model card; desglose: 123B en expertos enrutados + 51B en tabla de embeddings n-gram, con solapamiento no aclarado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16 (expertos INT4 g128), INT8 por canal en QKV/Z y salidas Gated DeltaNet, FP8 para la tabla n-gram y KV cache, BF16 en capas QSA, compartidos, routers, embeddings, lm_head, normas y torre de visión |
| Idiomas soportados | inglés (en) |
| Licencia | Swift Open License 1.0 + Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors, compressed-tensors, librería vllm |

## Arquitectura y entrenamiento
El modelo es un MoE de 125B con 512 expertos enrutados por capa (123B parámetros) y una arquitectura híbrida: 36 de las 48 capas emplean proyecciones Gated DeltaNet, mientras que el resto usa atención completa (QSA). Incluye además una capa MTP (multi-token prediction) usada como cabecera draft para decodificación especulativa, y una tabla de embeddings n-gram de 51.000 millones de parámetros en FP8 que se carga en RAM del host durante la inferencia.

Los pesos están cuantizados a W4A16 con Intel AutoRound para los expertos enrutados y la capa MTP; las proyecciones Gated DeltaNet QKV/Z y de salida usan INT8 por canal. El resto de componentes (atención completa QSA, expertos compartidos, routers, embeddings, lm_head, normas, torre de visión y MTP) permanecen en BF16. La KV cache se almacena en FP8. Los detalles de datos de entrenamiento, composición del dataset, número de tokens, RLHF/DPO y proceso de abliteración de huihui-ai no se detallan en la información disponible.

## Capacidades
- Generación de texto y razonamiento en inglés, con modo de razonamiento ("thinking") y nivel de esfuerzo configurable (la model card cita "medium effort").
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante torre de visión en BF16.
- Decodificación especulativa con capa MTP integrada.
- Contexto largo real de 262K tokens, con pool de KV de hasta 980.346 tokens y soporte para tres sesiones concurrentes en la configuración probada.
- Conversación multi-turno y servido compatible con API OpenAI a través del motor Merlin.
- Modelo abliterado ("uncensored"), sin las restricciones de rechazo típicas del modelo base según el autor de la abliteración.

## Casos de uso
- Análisis de documentos extensos: el contexto de 262K permite procesar manuales, informes o contractuales completos en una sola pasada, con la tabla n-gram descargando parte del estado fuera de VRAM.
- Atención al servicio al cliente con historial largo: gestiona conversaciones multi-turno con mucha memoria conversacional gracias al pool de KV ampliado.
- Procesamiento de imagen y texto combinados: extracción de información de capturas, diagramas o documentos escaneados mediante la torre de visión.
- Generación de código asistida con razonamiento extendido: el modo thinking y la respuesta abliterada permiten flujos de generación sin bloqueos de contraseña de seguridad.
- Investigación sobre abliteración y seguridad de modelos: esta variante sirve como objeto de estudio sobre cuánta capacidad de rechazo se elimina con la abliteración aplicada a 96 proyecciones densas de salida.
- Inferencia en clústeres económicos de gama Ampere: equipos con cuatro RTX 3090 pueden servir el modelo con 8 peticiones concurrentes y 768 tok/s agregados.
- Benchmarks de ingeniería de decodificación especulativa: la combinación MTP + FP8 KV + n-gram en host permite medir compromisos de latencia y memoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card únicamente proporciona cifras de rendimiento de inferencia:

| GPUs | Decode 1 stream (4K / 262K) | 8 simultáneos | Prefill (100K) | Max context |
|---|---|---|---|---|
| 4× RTX 3090 (24 GB) | 194 / 191 tok/s | 768 tok/s | 8.732 tok/s | 262K |

Estas cifras corresponden a "thinking on, medium effort" sobre el motor Merlin 3.0.3.4.

## Requisitos de hardware
- VRAM: el modelo, según la model card, ocupa unos 115 GiB (111 GiB aproximadamente) y se ha probado en 4× RTX 3090 de 24 GB (96 GB de VRAM total) con la tabla n-gram viviendo en RAM del host.
- RAM del host: 96 GiB (requerido para la tabla n-gram en FP8).
- Disco: entorno a 115 GiB, más el motor y las cachés.
- GPUs recomendadas: la única configuración probada es 4× RTX 3090. Otras tarjetas Ampere figuran en la matriz de hardware del proyecto Merlin.
- Opciones de despliegue: motor Merlin 3.0.3.4 (instalación mediante `./setup.sh --model swift1.5-huihui`) con servidor compatible OpenAI en `127.0.0.1:8000`. El repositorio se etiqueta como librería vllm, pero la model card solo documenta el despliegue con Merlin. No se documenta soporte para llama.cpp, Ollama o TGI.
- Configuración obligatoria: `--ple fp8` (valor por defecto); el paquete n-gram INT6 se rechaza para este modelo.
- Latencia y throughput medidos: 194/191 tok/s de decode con una secuencia (a 4K y 262K de contexto respectivamente), 768 tok/s agregados con 8 peticiones concurrentes (ocho conversaciones de 16K), 8.732 tok/s de prefill con prompt de 100K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (halt95, W4A16-Merlin) | 125B (MoE) | 262K | Swift Open 1.0 + Qwen Community 1.0 | HF, motor Merlin | Abliterado, visión, 115 GiB, sirve en 4× RTX 3090 |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated | no disponible en la ficha | no disponible | no disponible | HF | Modelo base de la abliteración, sin cuantizar |
| ukisai/Swift1.5-Qwen3.8-Flash-Next | no disponible en la ficha | no disponible | no disponible | HF | Modelo base sin abliterar |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | no disponible | no disponible | no disponible | HF | Cuantización W4A16 con AutoRound de referencia |

No se dispone de datos de otros modelos de similares características (por ejemplo, alternativas MoE abliteradas de 100B+ con visión) en la información proporcionada.

## Limitaciones y advertencias
- El modelo está abliterado: se han modificado 96 proyecciones densas de salida para reducir el rechazo, lo que puede degradar la utilidad en tareas de moderación o seguridad y aumentar la probabilidad de respuestas inapropiadas.
- Sesgos y alucinaciones: no hay análisis publicado de sesgos, y el modelo no está alineado para uso comercial con requisitos de seguridad; el riesgo de alucinación es similar al de otros MoE de tamaño comparable.
- Idiomas: la model card solo declara inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia: Swift Open License 1.0 más Qwen Community License 1.0; el uso comercial está sujeto a las condiciones de ambas, incluyendo los requisitos del Qwen Community License para redistribución.
- Hardware: no cabe en una única GPU consumer; requiere al menos 4× RTX 3090 y 96 GiB de RAM del host, además de unos 115 GiB de disco.
- Dependencia del motor Merlin: la model card solo documenta su ejecución en Merlin 3.0.3.4 con `--ple fp8`. No hay pruebas publicadas con vLLM estándar ni con llama.cpp pese a la etiqueta de librería vllm.
- Este checkpoint es un derivado no oficial: no está respaldado por UkisAI, huihui-ai ni Qwen, y podría tener regresiones frente a los modelos base.
- La tabla n-gram (51B parámetros) reside en RAM del host; la latencia puede degradarse si la memoria del sistema es limitada o está bajo presión.
- Número de descargas (170) y likes (5) muy reducido: la validación comunitaria es escasa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/halt95/Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin
- Repositorio del motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/benchmarks/2026-12-30/Swift1.5-Huihui-BENCH-CARD.md
- Changelog de Merlin: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/merlin/hardware-matrix.md
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Modelo abliterado base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Cuantización AutoRound de referencia: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Referencia NVFP4 de la tabla n-gram: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Licencia: https://huggingface.co/halt95/Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin/blob/main/LICENSE
