# mobilint/Qwen2.5-0.5B-Instruct-Batch16-aries-rb

## Resumen

`mobilint/Qwen2.5-0.5B-Instruct-Batch16-aries-rb` es una compilación cuantizada del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, preparada por Mobilint para ejecutarse sobre su NPU aries-rb. No es un modelo nuevo: los pesos son los del checkpoint upstream (commit `7ae557604adf67be50417f59c2c2f167def9a775`) transformados a un formato propietario (`decoder.mxq`) con anchos de bits mixtos por proyección, pensado para el runtime de hardware de Mobilint.

El interés de esta release es de despliegue: ofrece una configuración de inferencia con batch 16, secuencia máxima de 1024 tokens, caché de hasta 4096 y esquema `global8`, validada con `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0. La retención de precisión frente al modelo en coma flotante es del 93,68 % en MMLU validation (0,4259 frente a 0,4546), lo que permite cuantificar el coste de la cuantización NPU en una tarea concreta.

La relevancia es acotada pero clara: sirve como referencia reproducible para quien despliegue Qwen2.5-0.5B en aceleradores aries-rb, y como ejemplo de release con trazabilidad completa (hashes SHA-256 por fichero, dataset de calibración, run de compilación y protocolo de evaluación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, `Qwen2ForCausalLM`), compilado a `decoder.mxq` para NPU aries-rb |
| Parametros totales | 136.134.656 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`maxSequenceLength`); caché hasta 4096 (`maxCacheLength`), longitudes de prefill 1024/2048/3072 |
| Tipos de cuantizacion | Pesos de 4 y 8 bits según proyección; activaciones de 8 y 16 bits (ver tabla de anchos de bits) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | `safetensors` (544.538.760 bytes) y `decoder.mxq` (341.637.899 bytes) |

Anchos de bits efectivos de la compilación:

| Proyeccion | Bits de peso | Bits de activacion |
|---|---|---|
| ffn.down | 4 | 16 |
| ffn.gate | 4 | 16 |
| ffn.up | 4 | 16 |
| head | 4 | 8 |
| key | 4 | 8 |
| output | 4 | 16 |
| query | 4 | 8 |
| router | 8 | 8 |
| value | 8 | 8 |

No hay sobrescritura de bits por capa.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atención causal, normalización RMSNorm, proyecciones gate/up/down en el FFN y embeddings atados. El modelo base se entrenó en Alibaba Qwen con datos multilingües y posteriormente se ajustó por instrucciones; esta release no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, por lo que esos datos quedan como no disponibles.

La contribución de Mobilint es de compilación y despliegue, no de entrenamiento. El checkpoint upstream se calibra con el dataset `mobilint/Qwen2.5-0.5B-Instruct_CalibrationDataset` y se compila a la variante `llm-b16-s1024-c4k-cut3-global8`, con batch de runtime 16, secuencia máxima 1024, caché de 4096 y chunk de prefill de 256 tokens por modo de core. Las capas se ejecutan en modos de core mixtos, gestionados con `core_mode: auto` según `config.json`. El repositorio conserva además el peso `model.safetensors` junto al artefacto compilado `decoder.mxq`, y un módulo `proxy_qwen2.py` que actúa como puente con `transformers`.

## Capacidades

- Generación de texto conversacional en modo instruct, con la plantilla de chat de Qwen2.5.
- Razonamiento de corto alcance y resolución de tareas simples de matemáticas y lógica, limitado por el tamaño de 0,5B parámetros.
- Generación y edición de código básico; sin datos específicos de rendimiento en código en esta release.
- Soporte de tool calling y function calling heredado del modelo upstream Qwen2.5-Instruct.
- Capacidades multilingües heredadas del modelo base, aunque la lista concreta de idiomas no está disponible en esta ficha.
- Ejecución en NPU aries-rb con batch 16 y caché de hasta 4096 tokens, apta para servir peticiones concurrentes.
- Compatible con `transformers-mblt` y `vllm-mblt` para integración en servidores de inferencia.
- No dispone de visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Servicio de chat de bajo coste en hardware aries-rb: el modelo atiende conversaciones multi-turno con hasta 1024 tokens de secuencia y batch 16, lo que permite servir a varios usuarios concurrentes en un único NPU sin depender de GPU.
- Clasificación y enrutado de consultas: con 0,5B parámetros y baja latencia, se usa como primera etapa para etiquetar intenciones o decidir si una petición requiere un modelo mayor.
- Generación de respuestas en asistentes embebidos: el formato compilado `decoder.mxq` está pensado para dispositivos con NPU, de modo que el modelo puede integrarse en productos de borde con presupuesto energético reducido.
- Extracción de información estructurada: con la plantilla instruct y tool calling heredado, puede convertir texto libre en JSON o llamadas a funciones en pipelines de automatización.
- Evaluación comparativa de cuantización: el par de artefactos (`model.safetensors` en coma flotante y `decoder.mxq` cuantizado) permite medir la pérdida de precisión introducida por la NPU en tareas propias usando el mismo protocolo que el autor aplicó en MMLU.
- Prototipado de agentes multi-paso: aunque el tamaño limita la profundidad de razonamiento, el modelo sirve para validar cadenas de llamadas a herramientas y flujos de agente en entornos de desarrollo antes de escalar a modelos mayores.
- Filtrado y moderación previa: como modelo pequeño y rápido, puede actuar como primer filtro de contenido o de calidad de prompts antes de enviar la petición a un modelo de mayor capacidad.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0.4259 | 0.4546 | 93,68 % |

No se han publicado más resultados de benchmarks en la información disponible. La evaluación se realizó con `vllm-mblt` 0.11.0 sobre la celda de despliegue `llm-b16-s1024-c4k-cut3-global8`, comparando contra el modelo en coma flotante evaluado con el mismo conjunto, protocolo y selección de muestras.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb, con `core_mode` en `auto` y modos de core mixtos por capa.
- VRAM o memoria del acelerador: no disponible de forma explícita; el artefacto compilado `decoder.mxq` ocupa 341.637.899 bytes (unos 326 MiB) y el `model.safetensors` 544.538.760 bytes (unos 519 MiB), más caché para 4096 tokens y lote de 16.
- GPU recomendadas: no aplica; el artefacto está compilado para NPU aries-rb. Para ejecutar el modelo base en GPU se recomienda usar el repositorio upstream `Qwen/Qwen2.5-0.5B-Instruct`.
- GPU de consumo: el modelo base de 0,5B cabe holgadamente en cualquier GPU de consumo moderna en cuantización de 4 bits; esta release concreta no está pensada para GPU.
- Opciones de despliegue: `transformers-mblt` 0.8.0 con `trust_remote_code=True`, o `vllm-mblt` 0.11.0 para servir con batch.
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño de lote de runtime es 16 y el chunk de prefill es de 256 tokens por modo de core.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/Qwen2.5-0.5B-Instruct-Batch16-aries-rb | 136.134.656 | 1024 (caché 4096) | Apache 2.0 | Hugging Face, runtime Mobilint | Compilado para NPU aries-rb, batch 16 |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (según model card upstream) | Apache 2.0 | Hugging Face, transformers, vLLM | Modelo base en coma flotante, sin compilación NPU |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según model card upstream) | Apache 2.0 | Hugging Face | Misma familia, mayor capacidad y coste |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con licencia más restrictiva |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada, salvo el resultado de MMLU de esta release (0,4259 en NPU, 0,4546 en coma flotante).

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: capacidad de razonamiento y conocimiento factual limitada; propenso a errores en tareas que requieren varios pasos o conocimiento especializado.
- Riesgo de alucinación relevante en preguntas abiertas; conviene validar salidas en producción y usar el modelo como componente auxiliar.
- Contexto efectivo reducido a 1024 tokens en esta compilación, muy inferior a los 32.768 tokens del modelo upstream; las peticiones largas deben truncarse o dividirse.
- La cuantización introduce una pérdida medible: retención del 93,68 % en MMLU validation, con una caída de 0,0287 puntos absolutos frente al modelo en coma flotante.
- La lista de idiomas soportados no está documentada en esta release; no se garantiza cobertura multilingüe fuera de los idiomas del modelo base.
- El artefacto depende de código personalizado (`trust_remote_code=True`) y de los paquetes `transformers-mblt` y `vllm-mblt`; no funciona con `transformers` estándar ni con vLLM estándar.
- Uso ligado al hardware aries-rb: no es portable a GPU sin recurrir al repositorio upstream.
- Licencia Apache 2.0 heredada del modelo base; el repositorio no concede derechos adicionales. Conviene revisar la model card de Qwen2.5-0.5B-Instruct para condiciones completas de atribución.
- No hay información sobre sesgos específicos del modelo compilado; deben asumirse los sesgos del modelo base Qwen2.5.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-0.5B-Instruct-Batch16-aries-rb
- Modelo base upstream: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Checkpoint upstream: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen2.5-0.5B-Instruct_CalibrationDataset/tree/14dbad3717b6d04a241474bc09ec5b754cbc091c
- Licencia Apache 2.0: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Perfil del autor: https://huggingface.co/mobilint
