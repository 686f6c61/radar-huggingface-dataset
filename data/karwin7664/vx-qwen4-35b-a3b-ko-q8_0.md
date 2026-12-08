# karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0

## Resumen

VX-Qwen4-35B-A3B-KO-Q8_0 es una cuantización GGUF de 8 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. Se trata de un derivado orientado a coreano que incorpora un LoRA de idioma coreano (con factor de escala m=0.15) fusionado en las proyecciones densas, junto con la actualización oficial del cabezal MTP (multi-token prediction) de Qwen fechada el 7 de diciembre de 2026, embebida como capa blk.40. El resultado es un modelo de referencia de calidad completa en Q8_0 pensado como patrón de comparación para una escalera de cuantizaciones de menor precisión (FITQ) del mismo autor.

El modelo base es un Mixture of Experts (MoE) con 35.000 millones de parámetros nominales, aunque el recuento real de pesos en safetensors asciende a 56.376.690.560 parámetros (56,38 mil millones), lo que sugiere que el total incluye las capas del cabezal MTP y posiblemente componentes auxiliares. La arquitectura es de tipo transformer con expertos dispersos, decodificación especulativa mediante MTP y una ventana de contexto que el autor referencia como 128K en la configuración f16 KV de la tier insignia. El modelo está pensado para ejecutarse tanto en llama.cpp estándar como en el motor VoltaXceed, con soporte explícito para GPUs Volta (sm_70).

Su relevancia actual radica en dos factores: por un lado, es un ejemplo de cuantización GGUF de referencia (Q8_0) que sirve como línea base de calidad para validar cuantizaciones más agresivas; por otro, demuestra la integración de decodificación especulativa mediante un drafter MTP embebido, una técnica que reduce la latencia de generación sin necesidad de un modelo borrador separado. El repositorio ocupa 49,7 GB y se distribuye en dos shards: un núcleo de 38,13 GB en VRAM y un shard PLE de 11,52 GB residente en RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con cabezal MTP embebido |
| Parametros totales | 56.376.690.560 (56,38 mil millones, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (referenciado en la configuracion f16 KV de la tier insignia); no confirmado de forma explicita para este shard |
| Tipos de cuantizacion | Q8_0 (nucleo), IQ4_NL (shard PLE), BF16 y F32 (tensores auxiliares) |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE de la familia Qwen4. Sobre esa base, el autor ha fusionado un LoRA de adaptación al coreano con factor de escala m=0.15 en las proyecciones densas, y ha incorporado la actualización oficial del cabezal MTP publicada por Qwen el 7 de diciembre de 2026 (commit e45bb95), que se materializa como una capa blk.40 embebida. Esta capa MTP actúa como drafter para decodificación especulativa, permitiendo generar varios tokens por paso de verificación sin necesidad de un modelo borrador externo.

La cuantización se ha realizado íntegramente con tipos de tensor estándar de GGUF (Q8_0, BF16, F32 e IQ4_NL), lo que garantiza compatibilidad nativa tanto con llama.cpp como con el motor VoltaXceed. El shard PLE (probablemente "per-layer embedding" o componente de embeddings compartidos) se mantiene en IQ4_NL y reside en RAM, mientras que el núcleo del modelo se cuantiza a Q8_0 para VRAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovación técnica destacable es la integración del drafter MTP oficial dentro del propio GGUF, junto con un vocabulario coreano de 64K entradas (qwen4_ko_vocab64k_ids.txt) y compatibilidad con el modelo DMTP-v3 del mismo autor. El autor también documenta una escalera de calibración FITQ con N=27 y n_pos=4.946 posiciones de evaluación, usando KL divergence respecto a este Q8_0 como referencia.

## Capacidades

- Generación de texto conversacional multi-turno en coreano, inglés y chino.
- Razonamiento y generación de código, heredados del modelo base Qwen4-35B-A3B (no verificado de forma independiente en esta ficha).
- Decodificación especulativa mediante cabezal MTP embebido (drafter @embedded), que acelera la generación sin modelo borrador separado.
- Soporte de vocabulario coreano ampliado a 64K entradas, orientado a mejorar la tokenización del coreano.
- Compatibilidad con el motor VoltaXceed, incluyendo decodificación Q8_0/BF16 en Tensor Cores de Volta (sm_70) y prefill T64.
- Ejecución nativa en llama.cpp estándar gracias al uso exclusivo de tipos de tensor GGUF estándar.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Referencia de calidad para cuantizaciones: este Q8_0 sirve como patrón de comparación (KL=0) para validar las siete tiers FITQ del mismo autor, permitiendo medir la degradación de cada nivel de compresión antes de desplegarlo en producción.
- Despliegue en infraestructura Volta legacy: organizaciones con GPUs V100 pueden ejecutar el modelo gracias al soporte sm_70 de VoltaXceed, con 4× V100-16GB (64 GB VRAM) o 2× V100-32GB como configuraciones recomendadas.
- Generación de texto en coreano: el LoRA coreano fusionado y el vocabulario de 64K lo hacen adecuado para asistentes conversacionales y generación de contenido en coreano, con soporte secundario de inglés y chino.
- Inferencia de baja latencia con decodificación especulativa: el drafter MTP embebido permite acelerar la generación en escenarios interactivos (chat, autocompletado) sin necesidad de gestionar un modelo borrador aparte.
- Servicio de API local: el comando `vx serve` de VoltaXceed expone el modelo en 127.0.0.1:8080, lo que permite integrarlo como backend de aplicaciones internas con control total sobre los datos.
- Investigación en cuantización: la escalera FITQ documentada (de 2,2 a 5,1 bpw) y las métricas KL asociadas convierten este repositorio en un banco de pruebas para estudiar el impacto de la compresión en modelos MoE.
- Offloading en hardware limitado: con 1× o 2× V100-16GB y el modo de offloading en tres niveles de VoltaXceed, se puede ejecutar el modelo desplazando el shard PLE (11,52 GB) a RAM del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente proporciona métricas de divergencia KL de las tiers FITQ respecto a este Q8_0 (referencia), no resultados de tareas estándar como MMLU o HumanEval:

| Tier FITQ | Tamano nucleo | KL_mean vs Q8_0 | KL_med | argmax (4.946 pos) |
|---|---:|---:|---:|---:|
| 2.2bpw | 12,46 GB | 0,51530 | 0,20507 | 74,20% |
| 2.8bpw | 15,15 GB | 0,28141 | 0,08513 | 81,58% |
| 3.4bpw | 17,16 GB | 0,17944 | 0,04414 | 85,83% |
| 3.7bpw | 18,50 GB | 0,12514 | 0,02938 | 88,52% |
| 4.2bpw | 20,52 GB | 0,08303 | 0,01742 | 90,50% |
| 4.5bpw | 21,86 GB | 0,07574 | 0,01422 | 90,17% |
| 5.1bpw | 24,54 GB | 0,04593 | 0,00822 | 92,82% |
| Q8_0 (ref) | 38,13 GB | 0,00000 | 0,00000 | 100% |

## Requisitos de hardware

- VRAM estimada para inferencia: 38,13 GB para el núcleo Q8_0, más 11,52 GB de shard PLE que puede residir en RAM del host (total en disco 49,65 GB).
- GPUs recomendadas: 4× V100-16GB (64 GB VRAM, 0 misses según el autor), 2× V100-32GB, o 1×/2× V100-16GB con offloading en tres niveles de VoltaXceed.
- No se documenta compatibilidad con GPUs consumer (RTX 4090, etc.) en la información disponible; el enfoque del autor es Volta (V100).
- Opciones de despliegue: VoltaXceed (chat y serve), llama.cpp estándar. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; el autor solo indica que el drafter MTP embebido acelera la decodificación, sin cifras concretas.
- RAM del host: se requieren al menos 16 GB adicionales para alojar el shard PLE de 11,52 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-Q8_0 | 56,38 mil millones (MoE) | 128K (referencia) | Apache-2.0 | GGUF Q8_0 + IQ4_NL | Este modelo; drafter MTP embebido, LoRA coreano |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (MoE) | no disponible | Apache-2.0 | safetensors | Modelo original sin cuantizar ni adaptación coreana |
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | 56,38 mil millones (MoE) | 128K (referencia) | Apache-2.0 | GGUF | Misma base, cuantización más agresiva (24,54 GB), KL 0,04593 |
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | 56,38 mil millones (MoE) | 128K (referencia) | Apache-2.0 | GGUF | Tier insignia del autor (21,86 GB), KL 0,07574 |

No se dispone de datos de rendimiento en tareas estándar para comparar con alternativas de otros fabricantes; la comparativa se limita a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- Sesgos: no documentados; al derivar de Qwen4 con un LoRA coreano, puede heredar sesgos del corpus de entrenamiento original y del dataset coreano del LoRA.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, puede producir contenido factualmente incorrecto.
- Cobertura de idiomas limitada a coreano, inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El contexto de 128K se menciona en la tabla de tiers pero no se confirma de forma explícita para este shard Q8_0; conviene verificarlo antes de desplegar cargas de trabajo de contexto largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si impone requisitos adicionales de atribución.
- Dependencia de hardware Volta: las optimizaciones descritas (sm_70, T64, offloading en tres niveles) son específicas de VoltaXceed; en llama.cpp estándar el rendimiento puede diferir.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (8 de diciembre de 2026), por lo que no hay validación comunitaria ni reportes independientes de calidad.
- El recuento real de parámetros (56,38 mil millones) difiere del nominal del nombre (35B-A3B), lo que puede afectar a las estimaciones de memoria si se calculan solo con la cifra del título.
- No se documentan salvaguardas de seguridad, filtros de contenido ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Modelo DMTP-v3 compatible: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Tier FITQ-2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Tier FITQ-2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Tier FITQ-3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Tier FITQ-3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Tier FITQ-4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Tier FITQ-4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Tier FITQ-5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
