# halt95/Ornith-1.5-122B-A10B-W4A16-Merlin

## Resumen

Ornith-1.5-122B-A10B-W4A16-Merlin es una cuantización de 4 bits del modelo Ornith 1.5 122B, un fine-tune de ornith-ai sobre Qwen3.5-122B-A10B. Se trata de un modelo de mezcla de expertos (MoE) de 122B parámetros totales con 10B activos por token, que incorpora visión y una ventana de contexto de 262.144 tokens. El checkpoint reduce el peso de 233 GiB a 66 GiB mediante cuantización selectiva, permitiendo ejecutar el modelo completo a contexto máximo en cuatro GPU de 24 GB (RTX 3090), algo inviable con los pesos originales en BF16.

La relevancia de esta ficha reside en que demuestra una ruta práctica para desplegar un MoE de gran tamaño con visión y contexto largo en hardware de consumo profesional (Ampere/Ada, sm_86), mediante el motor Merlin, un fork de vLLM 0.33.0. La cuantización no es uniforme: los expertos enrutados van en INT4, las proyecciones Gated DeltaNet en INT8, y la atención, expertos compartidos, torre de visión y capas no-expertas del cabezal MTP permanecen en BF16. Además, se emplea el cabezal MTP del propio modelo para decodificación especulativa y se mantiene toda la caché KV en VRAM en FP8 E4M3.

El modelo está publicado con licencia MIT por el usuario halt95, con 180 descargas y 1 like en el momento de la consulta. No se dispone de información sobre los idiomas soportados en los metadatos de Hugging Face. La arquitectura base combina atención completa en 12 capas con Gated DeltaNet, lo que permite gestionar contextos muy largos con un coste de atención reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet y 12 capas de atención completa; visión integrada; cabezal MTP |
| Parámetros totales | 128.257.390.832 (~128,3B) |
| Parámetros activos | ~10B por token (según nombre A10B y model card) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | W4A16: expertos enrutados INT4 g128 simétrico; proyecciones Gated DeltaNet INT8 por canal; atención, expertos compartidos, routers, normas, embeddings, lm_head, capas no-expertas MTP y torre de visión en BF16; caché KV FP8 E4M3 con escalas estáticas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (INT4/INT8/BF16 mixto), configurado para vLLM/Merlin; no se mencionan GGUF ni otros formatos |

## Arquitectura y entrenamiento

El modelo base Ornith 1.5 122B es un fine-tune de ornith-ai sobre Qwen3.5-122B-A10B, un MoE con 122B parámetros totales y 10B activos por token. La arquitectura combina 48 capas con 256 expertos enrutados por capa, 12 capas de atención completa y proyecciones Gated DeltaNet, lo que reduce el coste computacional en contextos largos. Incluye una torre de visión para entrada image-text-to-text y un cabezal MTP (multi-token prediction) que se emplea para decodificación especulativa.

Esta cuantización concreta no ha sido reentrenada: es una conversión de pesos del checkpoint original. Los expertos enrutados (incluidos los del cabezal MTP) se cuantizan a INT4 con grupos de 128 y redondeo simétrico round-to-nearest; las proyecciones QKV/Z y de salida de Gated DeltaNet pasan a INT8 por canal; el resto de componentes críticos permanece en BF16. La caché KV se calibra en FP8 E4M3 con escalas estáticas sobre las 12 capas de atención y la capa MTP, almacenadas en `kv_scales.safetensors`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento con modo thinking activado por plantilla (la plantilla de Ornith no tiene niveles de esfuerzo; el thinking es completo).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión en BF16 y procesadores de imagen/vídeo incluidos.
- Soporte de decodificación especulativa mediante el cabezal MTP del propio modelo.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card menciona pruebas con ocho agentes simultáneos y conversaciones de 16K, lo que indica uso en escenarios multi-agente, aunque no se detalla soporte explícito de function calling.
- Capacidad de contexto largo verificada con prompts needle de ~262K tokens (tres simultáneos, cada needle encontrado en la ejecución 3.0.0 del 2026-10-21).

## Casos de uso

- Despliegue de un MoE de 122B en cuatro RTX 3090: el checkpoint de 66 GiB cabe en 4×24 GB y permite servir el modelo completo a 262K de contexto, ideal para laboratorios con hardware Ampere de consumo profesional que no pueden acceder a A100/H100.
- Análisis de documentos largos con visión: informes, contratos o expedientes de cientos de miles de tokens junto con imágenes escaneadas, aprovechando la ventana de 262K y la torre de visión en BF16.
- Atención al cliente multi-turno: conversaciones largas con contexto persistente gracias al pool KV de 894.618 tokens en VRAM (FP8), que permite mantener muchas sesiones simultáneas sin recargar contexto.
- Procesamiento por lotes de agentes: ocho conversaciones de 16K tokens con thinking activo y ocho follow-ups simultáneos de 512 tokens a 522 tok/s totales, adecuado para orquestación multi-agente en producción.
- Generación de código y razonamiento técnico: el modelo base Qwen3.5-122B-A10B está orientado a tareas de código y matemáticas; esta cuantización permite integrarlo en pipelines de CI/CD o asistentes de desarrollo con contexto de repositorio completo.
- Investigación en cuantización y decodificación especulativa: el checkpoint y el motor Merlin sirven como banco de pruebas para estudiar W4A16, FP8 KV y MTP en hardware sm_86, con métricas publicadas de prefill (4.101 tok/s en prompt de 100K) y decode (106 tok/s a 262K).
- Inferencia de visión a gran escala en local: clasificación, descripción o extracción de información de imágenes y vídeo sin depender de APIs externas, con pesos MIT que permiten uso comercial.

## Benchmarks y rendimiento

La model card proporciona métricas de rendimiento medidas en 4× RTX 3090 sin NVLink a 220W, con P2P activado y GPU unlock, según el bench card del 2026-11-21 (Merlin 3.0.2.2, vLLM 0.33.0). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Valor | Condiciones |
|---|---|---|
| Throughput agregado con 8 agentes | 522 tok/s | 8 conversaciones de 16K + 8 follow-ups de 512 tokens, thinking on |
| Decode a contexto máximo | 106 tok/s (rango 101,7–112,2) | 1 stream, 261.888 prompt tokens + 128 out, mediana de 3 envíos |
| Prefill en prompt de 100K | 4.101 tok/s | Prompt frío de 101.845 tokens |
| Pool KV en VRAM | 894.618 tokens | FP8, íntegramente en VRAM |
| Needle en 262K | 3 de 3 encontrados | Tres prompts needle simultáneos (ejecución 3.0.0, 2026-10-21) |
| Tamaño del checkpoint | 66 GiB | Frente a 233 GiB del original |

## Requisitos de hardware

- VRAM estimada: 66 GiB de pesos más caché KV FP8; el pool KV medido es de 894.618 tokens en 4×24 GB, por lo que se necesita un mínimo de 4 GPU de 24 GB para contexto completo.
- GPU recomendadas: 4× RTX 3090 (medido), 4× RTX 3090 Ti, 4× RTX A5000 y otros conjuntos sm_86 de 24 GB (no testeados). No hay perfiles para otras GPU en este checkpoint.
- Cabe en GPU de consumo: sí, en cuatro RTX 3090 de 24 GB; no cabe en una sola GPU de consumo.
- Opciones de despliegue: motor Merlin 3.0.2.4 (fork de vLLM 0.33.0) con perfiles específicos para sm_86; la librería declarada es vLLM, pero los perfiles de este checkpoint son de Merlin.
- Latencia y throughput: decode de 106 tok/s a 262K de contexto; prefill de 4.101 tok/s en 100K; 522 tok/s agregados con 8 agentes. Las cifras son de Merlin 3.0.2.2 y no se re-midieron en 3.0.2.3 ni 3.0.2.4.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| Ornith-1.5-122B-A10B-W4A16-Merlin | ~128,3B | ~10B | 262.144 | W4A16 mixto + KV FP8 | MIT | 4×24 GB sm_86 |
| Ornith-1.5-122B (original) | ~122B | ~10B | 262.144 | BF16 | MIT | 233 GiB, requiere A100/H100 o múltiples GPU de 80 GB |
| Qwen3.5-122B-A10B (base) | ~122B | ~10B | no disponible | BF16 | no disponible | hardware de centro de datos |

No se dispone de datos de benchmarks de calidad para comparar rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Qwen3.5 y de un fine-tune de ornith-ai, hereda los sesgos de sus datos de entrenamiento, no documentados aquí.
- Riesgo de alucinación: no cuantificado; el modo thinking completo sin niveles de esfuerzo puede aumentar la verbosidad y el coste, no necesariamente la fiabilidad.
- Limitaciones de contexto o idioma: la ventana es de 262.144 tokens, pero no se documentan idiomas soportados; el rendimiento fuera de inglés es desconocido.
- Restricciones de licencia: el checkpoint se declara MIT, pero incluye `LICENSE-QWEN` y `NOTICE`, por lo que conviene revisar las condiciones del modelo base Qwen3.5 antes de uso comercial.
- La cuantización W4A16 puede degradar la calidad respecto al BF16 original; no se han publicado evaluaciones de calidad comparativas en la información disponible.
- Los perfiles de hardware están limitados a sm_86 de 24 GB (RTX 3090, 3090 Ti, A5000); no hay soporte documentado para Ada, Hopper u otras arquitecturas en este checkpoint.
- Las métricas de rendimiento son de Merlin 3.0.2.2 y no se re-midieron en 3.0.2.4; la variabilidad de la decodificación especulativa depende del texto.
- El checkpoint requiere el motor Merlin (fork de vLLM), no vLLM estándar, lo que limita la portabilidad del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/halt95/Ornith-1.5-122B-A10B-W4A16-Merlin
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Qwen3.5-122B-A10B: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.4/models/ornith1.5/benchmarks/2026-11-21/BENCH-CARD.md
- Ko-fi del autor: https://ko-fi.com/halt95
- Discord del proyecto: https://discord.gg/jVDYAwdGzt
