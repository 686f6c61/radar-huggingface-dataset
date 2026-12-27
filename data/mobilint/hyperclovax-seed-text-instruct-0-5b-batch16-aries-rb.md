# mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B-Batch16-aries-rb

## Resumen

HyperCLOVAX-SEED-Text-Instruct-0.5B-Batch16-aries-rb es una compilación cuantizada del modelo HyperCLOVAX-SEED-Text-Instruct-0.5B de NAVER Cloud, preparada por Mobilint para su acelerador NPU aries-rb. El repositorio no contiene un modelo nuevo, sino el checkpoint upstream transformado a un formato binario propietario (`decoder.mxq`) junto con los artefactos de runtime (`proxy_llama.py`, manifiesto, configuración) que necesita el runtime de Mobilint para cargarlo y ejecutarlo en inferencia.

El modelo base es un transformer de tipo decoder-only orientado a generación de texto y conversación, con un tamaño efectivo de 113.246.208 parámetros en el checkpoint (`model.safetensors`) y una ventana máxima de secuencia de 1024 tokens en esta compilación, con caché de hasta 4096 tokens. La variante está optimizada para lotes de 16 (`Batch16`) y cuantizada a 8 bits en pesos, con activaciones de 16 bits en la mayoría de proyecciones (FFN y output) y de 8 bits en atención, head y router.

Su interés actual es doble: por un lado, empaqueta un modelo instructivo de ~0,5B parámetros en un formato listo para entornos de inferencia embebidos o de borde sobre el NPU aries-rb; por otro, publica una evaluación comparativa entre la versión NPU y el modelo en coma flotante sobre MMLU, con una retención del 99,23% (0,5036 frente a 0,5075), lo que documenta explícitamente la pérdida de precisión introducida por la cuantización. El repositorio es muy reciente (creado y actualizado en diciembre de 2026) y tiene una adopción inicial mínima (58 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia mobilint-llama, derivada de HyperCLOVAX-SEED; capas con core modes mixtos en el NPU) |
| Parametros totales | 113.246.208 (metadatos del checkpoint `model.safetensors`) |
| Parametros activos | No disponible (el upstream no declara una arquitectura MoE en esta compilación) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 4096; longitudes de caché de prefill [1024, 2048, 3072]; maxCoreDataLength 256 |
| Tipos de cuantizacion | NPU: pesos W8 con activaciones B16/B8 (ffn.*, output con activaciones 16 bits; head, query, key, value, router con activaciones 8 bits); el checkpoint `model.safetensors` se publica en safetensors |
| Idiomas soportados | No disponible |
| Licencia | HyperCLOVA X SEED Model License Agreement (id de licencia: other; HCX-SEED) |
| Formato de pesos | safetensors (`model.safetensors`, 452.984.968 bytes) + formato propietario `.mxq` (`decoder.mxq`, 679.473.891 bytes) para el runtime aries-rb |

Otros parámetros de compilación relevantes: variante `w8-b16-s1024-c4k-cut3-global8`, run `20261219T084435Z-0c6f0dd3`, batch size de runtime 16, esquema de inferencia `global8`, `cut3`, prefill chunk de 256 por core mode, y `core_mode: auto`. Versiones de referencia: `transformers-mblt 0.8.0` y `vllm-mblt 0.11.0`.

## Arquitectura y entrenamiento

El modelo sigue un diseño transformer decoder-only con tokenizador propio (archivo `tokenizer.json` de ~8 MB). El checkpoint upstream está identificado como `naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B@3da5046fb0195d14f2497de198136987d35fd644`, y Mobilint únicamente modifica `config.json`, `generation_config.json` y `tokenizer_config.json` para adaptarlos al dispositivo destino. Las capas internas se ejecutan en distintos core modes del NPU (modo mixto) y el runtime aplica un esquema de ejecución denominado `global8` con tres cortes (`cut3`) y cachés de prefill en 1024, 2048 y 3072 tokens.

La información sobre entrenamiento no está disponible en esta ficha: el repositorio no documenta datos, número de tokens, procedimiento de alineación (RLHF/DPO/SFT) ni innovaciones del entrenamiento upstream. Lo que sí se documenta es el proceso de calibración para la cuantización, realizado sobre el dataset `mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B_CalibrationDataset` (revisión `276212ab44fd17711b3592749257cd75d7734701`). La configuración efectiva de compilación asigna pesos de 8 bits a todas las proyecciones (ffn.down, ffn.gate, ffn.up, head, key, output, query, router, value), sin sobrescritura por capa.

## Capacidades

- Generación de texto conversacional (el pipeline declarado es `text-generation` y el modelo base es un modelo Instruct).
- Razonamiento cero-shot y few-shot bajo instrucciones: la evaluación publicada usa protocolo MMLU 5-shot.
- Ejecución sobre acelerador NPU aries-rb con lotes de 16 y caché extendida a 4096 tokens.
- Integración en dos rutas de runtime: `transformers-mblt` (vía `AutoModelForCausalLM` con `trust_remote_code=True`) y `vllm-mblt` (vía `vllm.LLM`).
- Soporte de modo de ejecución mixto por capa (`core_mode: auto`) y prefill por chunks de 256 tokens.
- Multilingüismo: no disponible (los idiomas no están declarados en el repositorio).
- Tool calling, function calling y flujos agénticos multi-paso: no disponible (no se documentan en la card).
- Capacidades de visión, audio o modo "thinking" explícito: no disponibles.

## Casos de uso

- Inferencia en borde o embebida sobre NPU: el modelo está compilado específicamente para el dispositivo aries-rb, así que se emplearía en entornos con ese acelerador donde interesa ejecutar un LLM instructivo de ~0,5B parámetros sin GPU dedicada.
- Servicio de atención al cliente por lotes: la variante `Batch16` con caché de hasta 4096 tokens permite procesar 16 conversaciones simultáneas con contexto moderado en un único runtime.
- Clasificación y respuesta a consultas breves: con una ventana de 1024 tokens, es adecuado para FAQ, resúmenes cortos o extracción de información en documentos de una página.
- Razonamiento asistido por instrucciones en cascada: sirve como modelo de primera etapa o de bajo coste en un pipeline jerárquico donde las consultas sencillas se resuelven con el modelo pequeño y las complejas se derivan a uno mayor.
- Generación de datos sintéticos de baja escala: por su coste reducido y su formato cuantizado, puede usarse para producir borradores de respuestas que luego se filtran o revisan con modelos superiores.
- Investigación de cuantización W8/B16: el repositorio publica la retención exacta de MMLU frente al modelo en coma flotante (99,23%), lo que lo convierte en un caso de estudio controlado para medir el impacto de la cuantización en modelos de 0,5B parámetros.
- Pruebas de integración de runtimes de Mobilint: los scripts de uso con `transformers-mblt` y `vllm-mblt` permiten validar despliegues completos sobre aries-rb antes de subir a versiones mayores.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluacion | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0,5036 | 0,5075 | 99,23% |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Mobilint aries-rb NPU, con runtime que carga el binario `decoder.mxq` (679.473.891 bytes) y el `model.safetensors` (452.984.968 bytes); tamaño total del repositorio 1,1 GB.
- VRAM estimada en GPU convencional: no hay guía de despliegue en GPU documentada; el modelo no está compilado para GPUs y el binario NPU no es portable a CUDA/ROCm.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible (orientado a NPU propietario, no a GPU).
- Opciones de despliegue documentadas: `transformers-mblt 0.8.0` (vía `AutoModelForCausalLM.from_pretrained` con `trust_remote_code=True`) y `vllm-mblt 0.11.0` (vía `vllm.LLM(model=...)`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Memoria de runtime: batch size 16, esquema `global8`, `maxCacheLength` 4096, `maxCoreDataLength` 256 y prefill en 256 tokens por chunk, con cachés de prefill en 1024, 2048 y 3072 tokens.
- Restricción de ejecución: `core_mode: auto` obligatorio según `config.json`; las capas usan core modes mixtos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HyperCLOVAX-SEED-Text-Instruct-0.5B-Batch16-aries-rb (este) | 113.246.208 | 1024 tokens (caché 4096) | HyperCLOVA X SEED Model License Agreement | Hub de Hugging Face (repo propio de Mobilint) |
| naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B (upstream) | No disponible en esta ficha | No disponible | HyperCLOVA X SEED Model License Agreement | Hub de Hugging Face |
| Otros modelos instructivos de ~0,5B parámetros | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables adicionales con datos verificables en la informacion disponible. La comparación más directa es con el modelo upstream desde el que se compila; este repositorio no aporta parámetros nuevos, pero sí fija un formato de ejecución y una retención cuantizada medida en MMLU.

## Limitaciones y advertencias

- Dependencia de hardware: la compilación está atada al NPU aries-rb y a los runtimes `transformers-mblt` y `vllm-mblt`; no se garantiza su uso en GPUs ni en el flujo estándar de `transformers` sin esas librerías.
- Código no confiable: se requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar `proxy_llama.py` y lógica provista por el autor.
- Pérdida de precisión por cuantización: la retención de MMLU es del 99,23% (0,5036 frente a 0,5075), de modo que persiste una degradación medible respecto al modelo en coma flotante.
- Ventana efectiva limitada: `maxSequenceLength` es 1024 tokens; aunque la caché llegue a 4096, la evaluación y la compilación están dimensionadas para secuencias de como máximo 1024.
- Idiomas no declarados: no se especifica el conjunto de idiomas soportados, por lo que el comportamiento multilingüe no está garantizado.
- Licencia restrictiva: rige la HyperCLOVA X SEED Model License Agreement, con una política de usos prohibidos en la sección 2.3; este repositorio no concede derechos adicionales sobre el upstream.
- Datos ausentes: no hay información pública sobre entrenamiento, sesgos, tasas de alucinación, requisitos de memoria en inferencia ni compatibilidad con herramientas o agentes.
- Adopción mínima: 58 descargas y 0 likes en el momento de la consulta, sin comunidad que reporte incidencias de producción.
- Fecha de creación muy reciente: el repositorio se creó el 24 de diciembre de 2026 y se actualizó el 25 de diciembre de 2026, por lo que los binarios y manifiestos no han sido validados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B-Batch16-aries-rb
- Modelo upstream: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B
- Checkpoint upstream fijado: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B/blob/3da5046fb0195d14f2497de198136987d35fd644
- Licencia upstream (HCX-SEED): https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B/blob/3da5046fb0195d14f2497de198136987d35fd644/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B_CalibrationDataset/tree/276212ab44fd17711b3592749257cd75d7734701
