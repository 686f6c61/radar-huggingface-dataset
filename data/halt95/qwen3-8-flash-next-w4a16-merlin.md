# halt95/Qwen3.8-Flash-Next-W4A16-Merlin

## Resumen

Qwen3.8-Flash-Next-W4A16-Merlin es una cuantización de pesos del modelo Qwen3.8-Flash-Next, publicado por el usuario halt95. Se trata de una mezcla de expertos (MoE) de 125B parámetros totales con 6B activos por token y capacidad de visión, que el autor ha comprimido a INT4 en los expertos enrutados para reducir el peso del checkpoint a aproximadamente 115 GiB. El resultado permite servir el modelo completo con su ventana de contexto de 262.144 tokens sobre cuatro GPU de consumo de 24 GB (RTX 3090), algo inviable con los pesos en BF16.

La relevancia de esta ficha no está en el modelo base, sino en la combinación de técnicas de cuantización y en el motor de inferencia específico que lo acompaña: el checkpoint está pensado para ejecutarse exclusivamente con Merlin 3.0.2.5, un motor del mismo autor que implementa decodificación especulativa con cabezas MTP, caché KV en FP8 y gestión de la tabla de embeddings N-gram en RAM del host. No es un checkpoint portable a vLLM estándar pese a la etiqueta de librería.

El modelo base Qwen3.8-Flash-Next es propiedad de Alibaba Qwen y se distribuye bajo licencia Qwen Community 1.0. Esta versión cuantizada hereda esa licencia, con las restricciones que ello implica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención híbrida: capas Gated DeltaNet y capas de atención completa QSA, más torre de visión y capa MTP |
| Parametros totales | 123.958.298.771 (aprox. 124B) |
| Parametros activos | 6B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16 (expertos enrutados INT4 g128 con Intel AutoRound), INT8 por canal en proyecciones Gated DeltaNet QKV/Z y salida (36 de 48 capas), FP8 en tabla de embeddings N-gram, BF16 en capas de atención completa, expertos compartidos, routers, embeddings, lm_head, normas, torre de visión y otras capas MTP; caché KV en FP8 |
| Idiomas soportados | Inglés (según model card); resto no disponible |
| Licencia | Qwen Community 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | safetensors, formato compressed-tensors; requiere motor Merlin 3.0.2.5 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 512 expertos enrutados por capa y 6B parámetros activos por token. La arquitectura combina dos tipos de capas de atención: capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) y capas de atención completa QSA, distribuidas de forma que 36 de las 48 capas usan Gated DeltaNet. Incluye además una torre de visión para entrada image-text-to-text y una capa MTP (multi-token prediction) que actúa como cabeza de borrador para decodificación especulativa. Dispone de una tabla de embeddings N-gram de 51B parámetros, lo que explica la diferencia entre los 124B totales y los 123B de expertos enrutados.

Sobre el entrenamiento del modelo base no hay información en la documentación proporcionada: no se detallan tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La model card de esta versión cuantizada solo describe el proceso de compresión: expertos enrutados a INT4 con granularidad de grupo 128 mediante Intel AutoRound, proyecciones Gated DeltaNet a INT8 por canal, tabla N-gram a FP8 (alojada en RAM del host durante el servicio) y el resto de componentes en BF16. La innovación técnica destacable es la combinación de cuantización mixta con decodificación especulativa vía MTP y caché KV en FP8, que es lo que hace posible el contexto de 262K en 96 GB de VRAM total.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento con modo thinking activable y niveles de esfuerzo (la model card cita "thinking on, medium effort" en sus benchmarks).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): la torre de visión se mantiene en BF16.
- Contexto largo de hasta 262.144 tokens, con sesiones concurrentes sobre el mismo despliegue.
- Decodificación especulativa nativa mediante capa MTP, integrada en el motor Merlin.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: la model card menciona escenarios de 8 agentes concurrentes en los benchmarks, lo que sugiere uso agéntico, aunque no se detalla el soporte formal.
- Multilingüe: la model card solo declara inglés; no hay información sobre otros idiomas.

## Casos de uso

- Análisis de documentos largos con imágenes: informes, contratos o expedientes de cientos de miles de tokens que combinan texto y figuras, aprovechando la ventana de 262K y la torre de visión en BF16.
- Asistentes conversacionales con memoria extensa: conversaciones de 16K tokens por sesión con hasta tres sesiones simultáneas en cuatro RTX 3090, según la tabla de compatibilidad del autor.
- Despliegue agéntico multi-paso: los benchmarks del autor miden ocho agentes concurrentes con 606 tok/s agregados de decodificación, lo que encaja en orquestaciones de agentes que comparten un único servidor compatible con la API de OpenAI.
- Procesamiento por lotes de prefill largo: con 7.013 tok/s de prefill en un prompt de 100K, es adecuado para tareas de resumen o extracción sobre corpus grandes donde el coste dominante es la fase de prefill.
- Inferencia en infraestructura de consumo: equipos con cuatro RTX 3090 y 96 GiB de RAM pueden servir el modelo completo sin recurrir a A100/H100, lo que abarata prototipado y evaluación interna.
- Investigación sobre cuantización mixta: el checkpoint sirve como referencia reproducible para estudiar el impacto de W4A16 con AutoRound, INT8 por canal y FP8 en un MoE de 124B con atención híbrida.
- Evaluación de decodificación especulativa: la capa MTP y la caché KV en FP8 permiten medir ganancias de throughput en un modelo grande sobre hardware Ampere (sm86).

## Benchmarks y rendimiento

Los únicos datos publicados son de rendimiento de inferencia del propio autor, no de calidad del modelo (MMLU, HumanEval, GSM8K u otros no están disponibles).

| Metrica | Hardware | Valor |
|---|---|---|
| Decodificación, un stream, contexto 4K | 4× RTX 3090 | 178 tok/s |
| Decodificación, un stream, contexto 262K | 4× RTX 3090 | 204 tok/s |
| Decodificación agregada, 8 peticiones concurrentes (8 conversaciones de 16K) | 4× RTX 3090 | 606 tok/s |
| Prefill con prompt de 100K | 4× RTX 3090 | 7.013 tok/s |
| Contexto máximo | 4× RTX 3090 | 262K |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa unos 115 GiB en disco y se sirve sobre 4× 24 GB = 96 GB de VRAM, con la tabla de embeddings N-gram en FP8 alojada en RAM del host.
- RAM del host: 72 GiB mínimo, 96 GiB recomendado.
- Disco: aproximadamente 115 GiB, más el motor y las cachés.
- GPU probadas: 4× RTX 3090 (24 GB, Ampere sm86), estado "Tested"; 4× RTX 4090 (24 GB), estado "In testing".
- GPU de centro de datos (A100, H100): no aparecen en la matriz de hardware proporcionada; no disponible.
- Cabe en GPU de consumo: sí, pero requiere cuatro unidades de 24 GB; no cabe en una sola tarjeta.
- Despliegue: exclusivamente mediante el motor Merlin 3.0.2.5 (rama merlin-v3.0.2.5 del repositorio halt95/merlin-engine), que expone un servidor compatible con la API de OpenAI en 127.0.0.1:8000. No se documenta soporte para vLLM estándar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; las cifras corresponden a modo thinking activado con esfuerzo medio.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-W4A16-Merlin (este) | 124B | 6B | 262K | Qwen Community 1.0 | Hugging Face, requiere Merlin |
| Qwen/Qwen3.8-Flash-Next (base) | 124B | 6B | 262K | Qwen Community 1.0 | Hugging Face, pesos BF16 |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | 124B | 6B | 262K | Qwen Community 1.0 | Hugging Face, cuantización AutoRound de referencia |
| RadixArk/Qwen3.8-Flash-Next-NVFP4 | 124B | 6B | 262K | Qwen Community 1.0 | Hugging Face, formato NVFP4 |

Las tres alternativas comparten arquitectura y tamaño; difieren en el esquema de cuantización, el formato de pesos y el motor de inferencia soportado. No hay datos de calidad comparada entre ellas en la información disponible.

## Limitaciones y advertencias

- Dependencia total del motor Merlin 3.0.2.5: el checkpoint usa un formato compressed-tensors con componentes mixtos (INT4, INT8, FP8, BF16) y una tabla N-gram en RAM que no es portable a vLLM estándar, pese a la etiqueta library_name: vllm.
- Licencia Qwen Community 1.0: es una licencia "other" con términos propios; conviene revisar el archivo LICENSE antes de cualquier uso comercial, ya que puede imponer restricciones adicionales a las de una licencia permisiva.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Sesgos y alucinaciones: no hay información específica sobre sesgos del modelo base ni sobre tasas de alucinación; al ser un modelo conversacional de gran tamaño, el riesgo de alucinación existe y debe mitigarse con verificación externa.
- Calidad tras cuantización: no se publican evaluaciones de calidad del checkpoint cuantizado frente al BF16; la degradación por W4A16 en expertos y INT8 en proyecciones no está medida en la documentación.
- Requisitos de hardware restrictivos: cuatro GPU de 24 GB más 72-96 GiB de RAM y 115 GiB de disco; no es desplegable en una sola tarjeta ni en entornos con menos de cuatro GPU.
- Soporte de tool calling y function calling no confirmado: no debe asumirse en producción sin verificación empírica.
- Madurez del ecosistema: el motor Merlin es un proyecto de un único autor, con soporte limitado a las GPUs listadas en su matriz de hardware; el estado de 4× RTX 4090 figura como "in testing".
- Fechas del repositorio: el checkpoint se creó en septiembre de 2026 y se actualizó en diciembre de 2026; verificar la versión del motor antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Qwen3.8-Flash-Next-W4A16-Merlin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/models/flash-next/benchmarks/2026-11-27/BENCH-CARD.md
- Changelog del motor: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/merlin/hardware-matrix.md
- Cuantización AutoRound de referencia: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Cuantización NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Licencia: https://huggingface.co/halt95/Qwen3.8-Flash-Next-W4A16-Merlin/blob/main/LICENSE
