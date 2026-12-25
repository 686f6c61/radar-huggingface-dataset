# mobilint/Qwen2.5-7B-Instruct-Batch16-aries-rb

## Resumen
Este repositorio contiene Qwen2.5-7B-Instruct compilado y cuantizado por Mobilint para su acelerador NPU aries-rb, junto con los ficheros que carga su runtime (transformers-mblt y vllm-mblt). No es un modelo nuevo: es una implementación de despliegue del checkpoint oficial Qwen/Qwen2.5-7B-Instruct (commit `a09a35458c702b33eeacc393d103063234e8bc28`), orientada a inferencia en hardware dedicado con un esquema de ejecución en lote (batch 16) y cuantización mixta de 4 y 8 bits.

El aporte principal es la variante de compilación `llm-b16-s1024-c4k-cut3-global8`: secuencia máxima de 1024 tokens, caché máxima de 4096, batch de runtime 16 y modos de núcleo mixtos. La evaluación publicada compara el modelo en NPU frente al modelo en coma flotante con el mismo protocolo, mostrando una retención del 96,25 % en MMLU (0,7204 frente a 0,7485).

Es relevante para equipos que despliegan modelos de 7B en NPU de Mobilint con vLLM o transformers, porque documenta bits por proyección, límites de secuencia y métricas de precisión tras la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (según modelo base), compilado para NPU aries-rb |
| Parametros totales | 544.997.376 en los pesos safetensors del repo (metadatos del Hub); el modelo base se denomina 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 4096; longitudes de caché de prefill [1024, 2048, 3072] |
| Tipos de cuantizacion | Mixta: pesos 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output, query; pesos 8 bits en router y value. Activaciones 16 bits en ffn.down, ffn.gate, ffn.up, output; 8 bits en head, key, query, router, value |
| Idiomas soportados | No disponible en el repo (heredados del modelo base) |
| Licencia | Apache 2.0 (la del modelo base; el repo no concede derechos adicionales) |
| Formato de pesos | safetensors (model.safetensors, 2,18 GB) y decoder.mxq (3,86 GB, formato de runtime NPU); tamanio total del repo 19,4 GB |
| Lote de runtime | 16 |
| Modo de nucleo | Mixto, configurado en `auto`; chunk de prefill 256 por modo |
| Variante de compilacion | llm-b16-s1024-c4k-cut3-global8 (run 20261219T052027Z-6e6fefd1) |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only de Qwen, con checkpoint fijado a `a09a35458c702b33eeacc393d103063234e8bc28`. Mobilint no reentrena ni ajusta finamente: toma el checkpoint, lo calibra con el dataset `mobilint/Qwen2.5-7B-Instruct_CalibrationDataset` y lo compila para la NPU aries-rb con un esquema de cuantización post-entrenamiento por proyección.

La compilación fija límites estrictos de secuencia (1024) y de caché (4096), con prefill en trozos de 256 tokens por modo de núcleo y soporte de lote hasta 16 en el runtime. Las capas emplean modos de núcleo distintos, de ahí el modo `auto`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni fases de RLHF/DPO del modelo base, que corresponden a la documentación de Qwen.

## Capacidades
- Generación de texto conversacional en inglés y otros idiomas según el modelo base Qwen2.5-7B-Instruct (idiomas exactos no disponibles en el repo).
- Instrucciones multi-turno dentro de los límites de contexto de la compilación (1024 tokens de secuencia; caché hasta 4096).
- Ejecución por lotes de hasta 16 peticiones simultáneas en el runtime.
- Razóning y generación de código o matemáticas en la medida que hereda del modelo base (no se publican benchmarks específicos de código o matemáticas para esta compilación).
- Ejecución en NPU aries-rb mediante `transformers-mblt` (0.8.0 evaluado) y `vllm-mblt` (0.11.0 evaluado).
- Requiere `trust_remote_code=True` y `proxy_qwen2.py` para cargar el modelo.

## Casos de uso
- Servicio de chat por lotes en NPU: con batch de runtime 16 y ventana de 1024 tokens, adecuado para atender peticiones concurrentes de asistente conversacional en hardware aries-rb.
- Despliegue en borde con vLLM-mblt: integración como backend de generación de texto en infraestructura NPU de Mobilint, reduciendo dependencia de GPUs.
- Clasificación y extracción de información con prompts cortos: tareas de resumen y extracción estructurada en documentos de hasta 1024 tokens de entrada.
- Generación asistida de respuestas en entornos con restricciones energéticas: la cuantización 4/8 bits y el ejecutable `.mxq` reducen el coste frente a inferencia en coma flotante.
- Validación de precisión tras cuantización: uso como referencia para equipos que midan la degradación frente al modelo en float (96,25 % de retención en MMLU).
- Sistemas de QA interno con lotes de consultas: la configurabilidad de modos de núcleo y chunk de prefill permite ajustar throughput y latencia en el pipeline.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| MMLU (validation) | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy@1 | 0,7204 | 0,7485 | 96,25 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Mobilint aries-rb; no está pensado para ejecutarse en GPU estándar con el runtime `transformers-mblt`/`vllm-mblt`.
- Tamaño de artefactos: `model.safetensors` 2,18 GB y `decoder.mxq` 3,86 GB; el repositorio completo ocupa 19,4 GB, por lo que el almacenamiento debe contemplar el total de ficheros.
- No se indica VRAM ni memoria de dispositivo requerida en la información disponible; debe consultarse la documentación de aries-rb y de vllm-mblt.
- Cabeza de proceso/aplicación: requiere `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0 (versiones evaluadas), además de `trust_remote_code=True`.
- Límites operativos: batch 16, secuencia 1024, caché 4096 y chunk de prefill 256 por modo de núcleo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen2.5-7B-Instruct (base, float) | 7B (denominación; 544.997.376 en los pesos del repo) | No disponible aquí; en MMLU 5-shot 0,7485 | MMLU 0,7485 | Apache 2.0 | Hugging Face |
| mobilint/Qwen2.5-7B-Instruct-Batch16-aries-rb | Mismo base cuantizado para NPU | Secuencia 1024, caché 4096 | MMLU 0,7204 (retención 96,25 %) | Apache 2.0 | Hugging Face |
| Otras compilaciones de Mobilint para NPU (p. ej. variante no-batch `llm-s1024-c16k-cut3-all`) | Mismo base | Caché 16k según identificador de celda | No evaluado en esta ficha | Apache 2.0 | Hugging Face |

No hay datos públicos en la información disponible para comparar frente a alternativas de otros proveedores en el mismo formato NPU.

## Limitaciones y advertencias
- La ventana de secuencia está limitada a 1024 tokens en esta compilación (aunque la caché llegue a 4096), lo que restringe tareas de contexto largo.
- La cuantización reduce la precisión: en MMLU se pierde un 3,75 % de accuracy respecto al modelo float (0,7485 → 0,7204). Otros benchmarks no están evaluados.
- El repo no indica los idiomas soportados; debe asumirse lo que herede del modelo base.
- Requiere código personalizado (`proxy_qwen2.py`) y `trust_remote_code=True`, con el riesgo de seguridad asociado a ejecutar código remoto.
- La licencia Apache 2.0 proviene del modelo base; el repo no añade permisos y debe respetarse la atribución a Qwen.
- Riesgo de alucinación inherente a modelos de 7B instruct; no hay evaluación específica de fiabilidad.
- No hay información sobre sesgos ni sobre comportamiento fuera del dominio evaluado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-7B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Checkpoint del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct@a09a35458c702b33eeacc393d103063234e8bc28
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen2.5-7B-Instruct_CalibrationDataset/tree/918f30d7ff9eeed9016a1729322878f91ee91dc2
- Licencia (texto del modelo base): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
