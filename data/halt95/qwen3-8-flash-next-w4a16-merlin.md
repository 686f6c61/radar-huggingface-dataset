# halt95/Qwen3.8-Flash-Next-W4A16-Merlin

## Resumen

Qwen3.8-Flash-Next-W4A16-Merlin es una cuantización de 4 bits del modelo Qwen3.8-Flash-Next, un transformer de mezcla de expertos (MoE) de 125B parámetros (6B activos por token) desarrollado por Qwen e integrado con capacidades de visión. La versión cuantizada la publica halt95 y está pensada para servir el modelo a su ventana de contexto completa de 262.144 tokens sobre cuatro GPUs de 24 GB, algo imposible con los pesos originales de 335 GiB. El checkpoint resultante ocupa 115 GiB y se sirve mediante Merlin, un fork de vLLM 0.33.0 optimizado para arquitecturas Ampere y Ada.

La relevancia de esta ficha reside en que demuestra que un MoE de 125B con visión y contexto largo puede desplegarse en hardware de consumo profesional (RTX 3090) sin renunciar al contexto completo ni a la decodificación especulativa. La estrategia de cuantización es selectiva: los expertos enrutados van en INT4, la tabla de embeddings n-gram de 51B parámetros en FP8 alojada en RAM del host, y la atención, la torre de visión y las capas críticas se mantienen en BF16.

El modelo base incorpora innovaciones como atención lineal Gated DeltaNet, decodificación especulativa con cabezas MTP y caché KV en FP8. Esta versión cuantizada preserva esas capacidades y añade perfiles de despliegue medidos para tarjetas Ampere y Ada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (Gated DeltaNet + atención completa), torre de visión y cabezas MTP para decodificación especulativa |
| Parametros totales | 123.958.298.771 (~124B) |
| Parametros activos | 6B por token (MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 g128, tabla n-gram (PLE) FP8, proyecciones DeltaNet INT8 por canal, atención/visión/normas/shared expert en BF16, caché KV en FP8 E4M3 |
| Idiomas soportados | Inglés (según model card); resto no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM/Merlin |

## Arquitectura y entrenamiento

El modelo base es un MoE con 512 expertos enrutados por capa y 6B parámetros activos por token, combinando atención completa con capas Gated DeltaNet (atención lineal) para gestionar contexto largo de forma eficiente. Incluye una tabla de embeddings n-gram (PLE) de 51B parámetros que en esta versión se cuantiza a FP8 y se mantiene en RAM del host durante el servicio. La torre de visión permite entrada image-text-to-text.

La cuantización parte de la release AutoRound de Intel para los expertos enrutados (INT4 g128) y de la versión NVFP4 de RadixArk para la tabla n-gram. Las cabezas MTP (multi-token prediction) se empaquetan en INT4 para habilitar decodificación especulativa. La caché KV usa escalas estáticas calibradas para FP8 E4M3 a 262K. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni las fases de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" configurable (nivel de esfuerzo medio por defecto).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión en BF16.
- Contexto largo real de 262.144 tokens, con tres sesiones simultáneas de 256K medidas en VRAM.
- Decodificación especulativa mediante cabezas MTP para acelerar la generación.
- Soporte de conversaciones multi-turno y plantilla de chat de Qwen (con versión corregida de Froggeric v22.5 por defecto en Merlin).
- Capacidad de servir múltiples agentes concurrentes (8 conversaciones de 16K simultáneas medidas).
- Idiomas: inglés confirmado; cobertura multilingüe adicional no disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de agentes conversacionales con memoria larga: el contexto de 262K permite mantener conversaciones multi-turno extensas o documentos completos en memoria, con ocho agentes concurrentes medidos a 606 tok/s agregados en modo thinking.
- Análisis de documentos extensos con visión: la combinación de torre de visión y contexto largo permite procesar informes, contratos o documentación técnica con imágenes incrustadas en una sola pasada.
- Asistentes de código en pipelines de CI/CD: con 6B parámetros activos y decodificación especulativa, el modelo ofrece latencia baja (204 tok/s en decodificación a contexto completo) adecuada para generación de parches y revisión automatizada.
- Investigación académica con presupuesto de hardware limitado: cuatro RTX 3090 permiten reproducir experimentos con un MoE de 125B que de otro modo requeriría clústeres de A100/H100.
- Servicio de atención al cliente con base de conocimiento: la caché KV en FP8 y el pool de 924.993 tokens en VRAM permiten atender múltiples sesiones con contexto de producto compartido sin recarga.
- Procesamiento por lotes de prefill largo: 7.013 tok/s de prefill en un prompt de 100K hacen viable indexar corpus grandes o resumir documentos extensos en producción.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad de W4A16 frente a BF16 en tareas de razonamiento y visión.

## Benchmarks y rendimiento

Datos de rendimiento medidos por el autor (Merlin 3.0.2.3 sobre 4× RTX 3090 sin NVLink a 220W, P2P activado, bench card de 2026-11-27):

| Metrica | Valor |
|---|---|
| Decodificacion (1 stream, thinking on, 261.888 tokens de prompt + 128 de salida) | 204 tok/s (mediana de 3, rango 199,4-208,6) |
| Prefill (prompt frio de 101.845 tokens) | 7.013 tok/s |
| Agentes concurrentes (8 conversaciones de 16K + 8 follow-ups de 512 tokens, thinking on) | 606 tok/s agregados |
| Pool KV en VRAM | 924.993 tokens (FP8) |
| Sesiones de 256K simultaneas | 3 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; la model card menciona resultados de GSM8K-200 de la bench card 3.0.2.1 pero no los reproduce en el texto.

## Requisitos de hardware

- VRAM estimada: 115 GiB de pesos, de los cuales 66,2 GiB van a GPU y 47,7 GiB de la tabla n-gram a RAM del host; la caché KV FP8 ocupa VRAM adicional (pool de 924.993 tokens en la configuración medida).
- Configuración mínima medida: 4× RTX 3090 de 24 GB (96 GB de VRAM total) con actualización de host "gpu-unlock".
- GPUs soportadas por los perfiles de Merlin: RTX 3090, RTX 4090, tarjetas de estación de trabajo de 48 GB, A100 y CMP 170HX. Perfiles Ada en pruebas o sin validar.
- No cabe en una única GPU de consumo; requiere al menos cuatro tarjetas de 24 GB para el contexto completo.
- Opciones de despliegue: Merlin 3.0.2.4 (fork de vLLM 0.33.0); no se indica compatibilidad con llama.cpp, Ollama o TGI.
- Throughput: 204 tok/s en decodificación a contexto completo y 7.013 tok/s de prefill; 606 tok/s agregados con 8 agentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-W4A16-Merlin (este) | 124B (6B activos) | 262K | W4A16 + FP8 KV | qwen-community-1.0 | Hugging Face, via Merlin |
| Qwen/Qwen3.8-Flash-Next (base) | 124B (6B activos) | 262K | BF16 (335 GiB) | qwen-community-1.0 | Hugging Face |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | 124B (6B activos) | no disponible | W4A16 | qwen-community-1.0 | Hugging Face |
| RadixArk/Qwen3.8-Flash-Next-NVFP4 | 124B (6B activos) | no disponible | NVFP4 | qwen-community-1.0 | Hugging Face |

Las tres alternativas comparten el mismo modelo base; las diferencias están en el esquema de cuantización, el footprint y el motor de inferencia soportado. No se dispone de benchmarks de calidad comparativos entre ellas en la información proporcionada.

## Limitaciones y advertencias

- La licencia qwen-community-1.0 ("other") impone restricciones que deben revisarse antes de uso comercial; no se detallan los términos en la información disponible.
- Solo se confirma soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La cuantización W4A16 puede degradar la calidad frente al modelo BF16, especialmente en razonamiento matemático y tareas de precisión; no hay datos de calidad publicados para cuantificar la pérdida.
- El despliegue depende de Merlin, un fork no oficial de vLLM; no hay garantía de compatibilidad con versiones upstream ni con otros motores.
- Los perfiles para GPUs Ada están en pruebas o sin validar; el soporte medido es exclusivamente Ampere.
- La tabla n-gram en RAM del host añade 47,7 GiB de requisito de memoria del sistema, además de la VRAM.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Las cifras de rendimiento provienen de una única configuración (4× RTX 3090, 220W) y pueden no reproducirse en otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Qwen3.8-Flash-Next-W4A16-Merlin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor Merlin: https://github.com/halt95/merlin-engine
- Bench card 3.0.2.3: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.4/models/flash-next/benchmarks/2026-11-27/BENCH-CARD.md
- Bench card 3.0.2.1: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.4/models/flash-next/benchmarks/2026-11-12/BENCH-CARD.md
- Cuantización AutoRound de Intel: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Versión NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Plantillas de chat corregidas de Froggeric: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Comunidad Discord: https://discord.gg/jVDYAwdGzt
- Apoyo al autor (Ko-fi): https://ko-fi.com/halt95
