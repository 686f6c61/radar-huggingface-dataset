# mobilint/Llama-3.1-8B-Instruct-Batch16-aries-rb

## Resumen

Llama-3.1-8B-Instruct-Batch16-aries-rb es una compilación del modelo meta-llama/Llama-3.1-8B-Instruct realizada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de una conversión cuantizada (relación `quantized` respecto al modelo base) que empaqueta los pesos en formatos propietarios (`decoder.mxq` y `model.safetensors`) junto con el runtime necesario (`transformers-mblt` y `vllm-mblt`) para ejecutar inferencia sobre hardware específico de Mobilint.

El interés de esta ficha radica en que documenta un caso de despliegue edge/NPU de un LLM de 8B parámetros con cuantización mixta por proyección (4 y 8 bits en pesos, 8 y 16 bits en activaciones) y un esquema de batching de 16. La variante compilada (`llm-b16-s1024-c4k-cut3-global8`) limita la secuencia máxima a 1024 tokens y la caché a 4096, lo que condiciona su uso a escenarios de contexto corto y alto throughput por lote.

Es relevante ahora porque muestra cómo los modelos abiertos de Meta se están portando a aceleradores especializados, un paso necesario para reducir costes de inferencia fuera de GPU. La licencia heredada es `llama3.1`, con las restricciones que ello implica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), compilado para NPU aries-rb |
| Parametros totales | 8B en el modelo base; 525.336.576 parametros en los pesos del repositorio (metadatos Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima; caché máxima de 4096; longitudes de caché de prefill [1024, 2048, 3072] |
| Tipos de cuantizacion | Mixta por proyección: pesos 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones 16 bits (ffn.down, ffn.gate, ffn.up, output) y 8 bits (head, key, query, router, value) |
| Idiomas soportados | No disponible en la informacion proporcionada (hereda los del modelo base Llama 3.1) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (model.safetensors, 2.101.346.440 bytes) y decoder.mxq (4.116.600.636 bytes); repo total 31.8 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.1-8B-Instruct de Meta, un transformer decoder-only con atención por grupos (GQA) y 8.000 millones de parámetros. Este repositorio no aporta entrenamiento nuevo: es una compilación cuantizada del checkpoint `meta-llama/Llama-3.1-8B-Instruct@0e9e39f249a16976918f6564b8830bc894c89659`, calibrada con el dataset `mobilint/Llama-3.1-8B-Instruct_CalibrationDataset`.

La innovación técnica está en la compilación para el NPU aries-rb: cuantización mixta por proyección (4/8 bits en pesos, 8/16 bits en activaciones), esquema de inferencia `global8`, batch de runtime 16, modos de core mixtos (configurados en `auto`) y tamaño de chunk de prefill de 256 por modo de core. La variante `llm-b16-s1024-c4k-cut3-global8` fija la secuencia máxima en 1024 y la caché en 4096, lo que implica un compromiso claro entre longitud de contexto y memoria del acelerador.

## Capacidades

- Generación de texto conversacional en inglés y multilingüe (heredadas del modelo base Llama 3.1 Instruct).
- Razonamiento y respuesta a instrucciones siguiendo el formato de chat de Llama 3.1.
- Generación de código y matemáticas básicas, según las capacidades del modelo base.
- Soporte de tool calling y function calling propio de Llama 3.1 Instruct (no verificado específicamente en esta compilación).
- Capacidades de agente multi-paso limitadas por la ventana de 1024 tokens de secuencia máxima.
- Ejecución en NPU aries-rb con batching de 16 y caché de hasta 4096 tokens.
- No incluye visión, audio ni modo de razonamiento extendido (etiquetas think) más allá de lo que ofrece el modelo base.

## Casos de uso

- Atención al cliente en dispositivos edge: el modelo puede gestionar conversaciones multi-turno con hasta 1024 tokens de secuencia y 4096 de caché, adecuado para despliegues locales en hardware Mobilint sin depender de la nube.
- Clasificación y resumen de documentos cortos: con 1024 tokens de contexto, es útil para resumir tickets, correos o notas breves en un pipeline de back-office con batching de 16 para maximizar throughput.
- Generación de respuestas en asistentes embebidos: integrado vía `transformers-mblt` o `vllm-mblt`, permite servir completaciones en dispositivos con NPU aries-rb y latencia predecible.
- Prototipado de agentes con tool calling en entornos controlados: aunque la ventana es corta, el soporte de function calling del modelo base permite construir flujos de automatización simples (consulta de APIs, extracción de campos).
- Evaluación de cuantización en producción: este repositorio sirve como referencia para medir la pérdida de precisión de una cuantización mixta 4/8 bits frente al modelo float (retención del 95,05% en MMLU).
- Despliegue en entornos con restricciones de GPU: al ejecutarse sobre NPU, ofrece una alternativa a servidores con A100/H100 para cargas de inferencia de 8B con contexto corto.
- Fine-tuning ligero o adaptación posterior no aplica directamente: el formato compilado no está pensado para reentrenamiento, solo para inferencia.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.6401 | 0.6734 | 95.05% |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (no GPU convencional). El repositorio incluye `decoder.mxq` (4,1 GB) y `model.safetensors` (2,1 GB), con un total de repo de 31,8 GB.
- VRAM estimada: no aplica en el sentido habitual; la memoria necesaria es la del NPU aries-rb, no disponible en la información proporcionada.
- GPU recomendadas: no aplica; el modelo está compilado para NPU. Para ejecutar el modelo base Llama-3.1-8B-Instruct en GPU se necesitaría el checkpoint original de Meta.
- Cabe en consumer GPU: no, porque el formato compilado depende del runtime `transformers-mblt`/`vllm-mblt` y del NPU aries-rb.
- Opciones de despliegue: `transformers-mblt==0.8.0` (con `trust_remote_code=True`) y `vllm-mblt==0.11.0` (empleado en la evaluación).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el diseño con batch 16 y prefill chunk 256 sugiere optimización para throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Llama-3.1-8B-Instruct-Batch16-aries-rb | 8B (compilado, 525M en pesos del repo) | 1024 secuencia / 4096 cache | MMLU 0.6401 (NPU) vs 0.6734 (float) | llama3.1 | Hugging Face, requiere NPU aries-rb |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K en el modelo base | MMLU ~0.68 (referencia del modelo float) | llama3.1 | Hugging Face, GPU/CPU |
| Otras compilaciones NPU de Llama 3.1 8B | No disponible | No disponible | No disponible | llama3.1 | No disponible |

La comparativa directa más relevante es con el modelo base: esta compilación sacrifica contexto (de 128K a 1024) y algo de precisión (retención 95,05% en MMLU) a cambio de ejecución en NPU con batching. No se dispone de datos de otras compilaciones comparables en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens de secuencia máxima y 4096 de caché, muy por debajo de los 128K del modelo base; no apto para documentos largos ni conversaciones extensas.
- Dependencia de hardware y runtime propietarios: requiere NPU aries-rb y paquetes `transformers-mblt`/`vllm-mblt`; no es portable a GPU estándar sin volver al checkpoint original.
- Pérdida de precisión por cuantización: retención del 95,05% en MMLU frente al modelo float, con posible degradación adicional en tareas sensibles a precisión numérica.
- Sesgos y alucinaciones heredados de Llama 3.1 Instruct: el modelo base puede generar contenido incorrecto o sesgado; la cuantización puede agravarlo en casos límite.
- Licencia llama3.1: impone restricciones de uso comercial y obligaciones de atribución; este repositorio no concede derechos adicionales.
- Formato de pesos no estándar (`decoder.mxq`) y `proxy_llama.py` con código personalizado: requiere `trust_remote_code=True`, con el riesgo de seguridad que ello implica.
- Idiomas soportados no documentados en esta ficha: se asumen los del modelo base, pero no hay verificación específica en la información proporcionada.
- No apto para fine-tuning: el formato compilado está orientado solo a inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Llama-3.1-8B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Checkpoint base: `meta-llama/Llama-3.1-8B-Instruct@0e9e39f249a16976918f6564b8830bc894c89659`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Llama-3.1-8B-Instruct_CalibrationDataset/tree/e5fdbff692261bf31864090932ed239fb72c6ff3
- Licencia: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paquetes PyPI: `transformers-mblt==0.8.0`, `vllm-mblt==0.11.0`
