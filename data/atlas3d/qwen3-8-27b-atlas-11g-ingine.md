# Atlas3D/Qwen3.8-27B-atlas-11g-ingine

## Resumen

Qwen3.8-27B-atlas-11g-ingine es un checkpoint cuantizado de forma elástica del modelo Qwen/Qwen3.8-27B, publicado por Atlas3D. El objetivo declarado es reducir el peso en VRAM de los 19,42 GiB del baseline NVFP4 de NVIDIA a 11,35 GiB de pesos (12,00 GiB de pico a contexto 4K), manteniendo una degradación de calidad medida y acotada. Se distribuye como tres shards safetensors que suman 12,18 GB en disco.

La propuesta técnica combina dos formatos de cuantización en una asignación por capas: ATLAS3 (3,5 bits por peso) para todas las capas MLP y la atención central, NVFP4 para la atención de frontera (2 capas) y para embed_tokens/lm_head, con exclusión total de ATLAS2 (2,5 bits). El resultado está pensado para GPUs de 12 a 16 GB, un segmento donde un modelo de 17.529.593.344 parámetros reales no cabría en precisión alta.

La relevancia del checkpoint es doble: por un lado, demuestra una estrategia de cuantización mixta verificable (SHA-256 por shard, manifiesto compilado en el motor); por otro, exige un runtime específico, atlas-ingine, que no es compatible con vLLM, llama.cpp ni transformers. Es un artefacto para el ecosistema propio de Atlas3D, no un modelo de propósito general listo para usar con el stack habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B); cuantizacion elastica por capas ATLAS3 + NVFP4 |
| Parametros totales | 17.529.593.344 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa --max-ctx 8192 |
| Tipos de cuantizacion | ATLAS3 (3,5 b/w) en MLP y atencion central; NVFP4 en atencion de frontera (2 capas) y embed/lm_head; cero ATLAS2; repo etiquetado como 8-bit / modelopt |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards, 12.182.467.884 bytes), con SHA256SUMS y atlas_elastic_manifest.json |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: cuantiza el Qwen3.8-27B original a partir de nvidia/Qwen3.8-27B-NVFP4 mediante tools/quantize_elastic_qwen38.py del repositorio Atlas3DSS/atlas-ingine. La arquitectura subyacente es la del transformer de Qwen3.8-27B (text-only), pero la contribución es la política de asignación de precisión: todas las capas MLP y la atención central en ATLAS3, la atención de frontera (2 capas) en NVFP4 y las matrices de embedding y lm_head en NVFP4. El alcance excluye los tensores visual y mtp, por lo que es un checkpoint estrictamente de texto.

La verificación publicada es de paridad teacher-forced frente al baseline NVFP4 con 139 tokens de prompt y 32 posiciones capturadas: KLD media 0,1415, p99 0,8929, máximo 0,9670, coseno medio 0,9553 y acuerdo top-1 de 0,781 (25/32), con todos los valores finitos. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO, porque no hay entrenamiento adicional. La innovación reseñable es la cuantización elástica verificable: cada shard tiene digest SHA-256 fijado en el manifiesto del motor (PinnedVerified).

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo, heredadas del modelo base Qwen3.8-27B.
- Razonamiento y matemáticas: capacidad presumible del base, sin benchmarks publicados en esta ficha.
- Generación de código: no verificada de forma específica en la información disponible.
- Tool calling / function calling: no documentado en la model card.
- Agentes y razonamiento multi-paso: no documentado.
- Multilingüismo: no disponible; la model card no declara idiomas.
- Capacidades especiales: ninguna modalidad adicional; el checkpoint es text-only y excluye tensores visuales y mtp.
- Integración con Omni by Atlas: puede actuar como "Brain" para claves de vídeo (MiniMax-H3) y música (YuE2-3B), y para estilo de voz Qwen3-TTS, sin safetensors adicionales en el directorio del modelo.

## Casos de uso

- Despliegue en GPUs de 12-16 GB: el checkpoint cabe en 12,00 GiB de pico a contexto 4K, lo que permite servir un modelo de 17.500 millones de parámetros en tarjetas consumer de gama alta o en instancias cloud pequeñas, donde el baseline NVFP4 (19,42 GiB) no entra.
- Servicio de chat con API compatible con OpenAI: ingine-serve expone un endpoint HTTP; el smoke test documentado confirma funcionamiento con repetición determinista, útil para prototipos de asistentes conversacionales.
- Evaluación de cuantización en investigación: el par teacher-forced KLD/coseno/top-1 frente al baseline NVFP4 permite medir el coste de bajar de 19,42 a 12,00 GiB con una metodología reproducible.
- Pipelines con requisitos de integridad: SHA256SUMS y manifiesto compilado en el binario permiten verificar la cadena de custodia del modelo en entornos regulados o de auditoría.
- Generación de texto en lote sobre hardware heredado: la ruta legacy-fp16 para V100 (sm_70) permite reutilizar GPUs Volta en tareas de generación sin depender de Ampere o superior.
- Base para experimentos multimodales ligeros: combinado con las claves Omni de Atlas, se puede usar como motor de texto para tareas de vídeo o música sin duplicar pesos del modelo principal.
- Prototipado de asistentes con contexto medio (hasta 8K en el ejemplo de despliegue) para documentación técnica, resúmenes y extracción de información.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos medidos son de paridad y rendimiento del propio checkpoint:

| Metrica | Valor | Hardware |
|---|---|---|
| Pesos en VRAM | 11,35 GiB | V100-PCIE-32GB (sm_70) |
| Pico de VRAM a 4K | 12,00 GiB | V100-PCIE-32GB |
| Ahorro frente a baseline NVFP4 | 7,42 GiB | V100-PCIE-32GB |
| KLD media / p99 / max | 0,1415 / 0,8929 / 0,9670 | V100-PCIE-32GB |
| Coseno medio | 0,9553 | V100-PCIE-32GB |
| Acuerdo top-1 | 0,781 (25/32) | V100-PCIE-32GB |
| Prefill | 8,71 tok/s | V100 SM70 |
| Decode | 7,92 tok/s | V100 SM70 |
| Carga del modelo | 4,67 s | V100 SM70 |
| Smoke test HTTP | 7,7 tok/s, repetible | V100 SM70 |

## Requisitos de hardware

- VRAM estimada: 11,35 GiB de pesos y 12,00 GiB de pico a contexto 4K; el contexto mayor incrementa el pico por la caché KV.
- GPUs objetivo: 12-16 GB, es decir, RTX 4070 Ti Super/4080/4090, RTX 5080/5090, RTX PRO 6000 y equivalentes; también A100 y H100 con margen amplio.
- GPUs validadas: NVIDIA Tesla V100-PCIE-32GB (sm_70) para el pack v3 y RTX PRO 6000 (sm_120a) para el pack v2 de la familia.
- Cabe en GPU consumer: sí, en modelos con 12 GB o más de VRAM efectiva.
- Despliegue: exclusivamente atlas-ingine (rama main), compilado con CMake y CUDA; arquitecturas soportadas 86, 89 y 120a, con preset legacy-fp16 para sm_70 con CUDA 12.9. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,71 tok/s de prefill y 7,92 tok/s de decode en V100; no hay mediciones publicadas en GPUs Ampere, Ada, Hopper o Blackwell para este pack.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / precision | VRAM pico @ 4K | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-atlas-11g-ingine | 17.529.593.344 | ATLAS3 + NVFP4 | 12,00 GiB | Apache-2.0 | atlas-ingine |
| Qwen3.8-27B-atlas-14g-ingine | no disponible | ATLAS3 + NVFP4 + FP8 | 12,64 GiB | Apache-2.0 | atlas-ingine |
| Qwen3.8-27B-atlas-17g-ingine | no disponible | ATLAS3 + NVFP4 + FP8 | 15,97 GiB | Apache-2.0 | atlas-ingine |
| nvidia/Qwen3.8-27B-NVFP4 (baseline) | no disponible | NVFP4 | 19,42 GiB | Apache-2.0 | ecosistema NVIDIA |

Dentro de la familia elástica, el pack 11g es el de menor huella y el que peor paridad top-1 muestra (0,781 frente a 0,8125 del 14g), mientras que el 14g obtiene mejor KLD media (0,1323) que el 11g (0,1415). No se dispone de comparación con modelos de otros autores de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime atlas-ingine: los pesos no son cargables con transformers, vLLM, llama.cpp ni Ollama, lo que limita la portabilidad y la integración en stacks existentes.
- Degradación medible frente al baseline NVFP4: KLD media 0,1415, p99 0,8929 y acuerdo top-1 de solo el 78,1 %, con máximo de divergencia de 0,9670; puede traducirse en cambios de respuesta en tareas sensibles.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Qwen3.8-27B, sin evaluación específica tras la cuantización.
- Riesgo de alucinación: no evaluado; la cuantización agresiva a 3,5 bits en MLP puede incrementar la degradación en generaciones largas.
- Idiomas: no declarados; no hay garantía de rendimiento multilingüe más allá del comportamiento del base.
- Contexto: la model card no especifica la ventana nativa; el ejemplo de despliegue fija 8192 tokens, y no se documenta el comportamiento más allá de ese valor.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del checkpoint NVFP4 de origen.
- Checkpoint text-only: los tensores visuales y mtp están excluidos, por lo que no sirve para tareas multimodales directas.
- Trazabilidad: el modelo tiene 171 descargas y 0 likes en el momento de la consulta, y la validación se limita a un único hardware (V100) y a 32 posiciones capturadas; la evidencia empírica es escasa.
- Fechas de creación y actualización (2026) y nomenclatura del modelo base (Qwen3.8-27B) deben contrastarse con las fuentes oficiales antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-11g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint NVFP4 de origen: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Motor de inferencia: https://github.com/Atlas3DSS/atlas-ingine
- Pack 17g: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-17g-ingine
- Pack 14g: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-14g-ingine
- Claves Omni: https://huggingface.co/Atlas3D/Qwen3.8-27B-Omni-Platos-Keys
- Colección Omni by Atlas: https://huggingface.co/collections/Atlas3D/omni-by-atlas-6b09daccd0f65e23233163b3
- Colección Qwen3.8-27B: https://huggingface.co/collections/Atlas3D/alibaba-qwen-qwen38-27b-brains-omni-keys-6b08ed57e702a2206df7dac7
