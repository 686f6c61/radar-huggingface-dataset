# IntrinsicBitsResearch/QuantFirefly-Q122T-Qwen3.5-122B-A10B-EXL3-2.500

## Resumen

QuantFirefly Q122T es una cuantización de precisión mixta del modelo Qwen/Qwen3.5-122B-A10B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Qwen y cuantizado por IntrinsicBitsResearch. El checkpoint emplea el formato EXL3 (ExLlamaV3) a 2.500 bits por peso (bpw) en los expertos enrutados, reduciendo el peso de los shards a 39,07 GiB frente a un repo de 121,3 GB que incluye todos los artefactos de publicación.

Su relevancia radica en que permite servir un MoE de 122B parámetros totales (con 10B activos por token, segun el nombre del modelo base) en una única GPU profesional de 24-48 GB, con una ventana de contexto declarada de 262.144 tokens (entrada y salida). La model card indica que el checkpoint resuelve 1.212 de 1.441 preguntas en cuatro benchmarks con un límite de generación de 32.768 tokens, solo 8 preguntas por debajo del modelo base en BF16. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), base Qwen/Qwen3.5-122B-A10B |
| Parametros totales | 122B (segun nombre del modelo base) |
| Parametros activos | 10B (segun nombre del modelo base) |
| Longitud de contexto | 262.144 tokens (ventana declarada, incluye entrada y salida) |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) a 2.500 bpw promedio en expertos enrutados, KV cache de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (EXL3), seis shards en `release/Q122T-Step46/` |

## Arquitectura y entrenamiento

El modelo es una cuantización del base Qwen/Qwen3.5-122B-A10B, que la model card no describe en detalle: no se especifican el número de capas, la dimensión oculta, el número de expertos por capa ni la composición exacta del dataset de entrenamiento original. Por la nomenclatura del base, se trata de un MoE de 122B parámetros totales con 10B activos por token.

La cuantización EXL3 a 2.500 bpw se aplica sobre los expertos enrutados y se acompaña de una corrección de salida ("output correction") que está fusionada en los seis shards de pesos, de modo que no hace falta cargar un adaptador separado. La model card no detalla el método exacto de cuantización, el proceso de corrección ni si hubo etapas de RLHF o DPO en el modelo base. El checkpoint se presenta como "Thinking preview", lo que implica que el modelo base generó trazas de razonamiento con etiquetas think durante la evaluación.

## Capacidades

- Generación de texto y razonamiento de cadenas largas (hasta 32.768 tokens de generación por pregunta en la evaluación publicada).
- Modo de razonamiento con etiquetas think (heredado del modelo base Qwen3.5).
- Razonamiento matemático: la model card incluye un ejemplo con un problema de suma de primos.
- Razonamiento de tipo MoE con activación dispersa (10B activos por token).
- Capacidades multilingües: no disponibles en la información del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente (el modo thinking favorece el razonamiento multi-paso, pero la model card no lo afirma).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Servicio de razonamiento local en una sola GPU: el checkpoint ocupa 39,07 GiB en EXL3 a 2.500 bpw, por lo que puede cargarse en una L40S (48 GB) y dejar margen para la KV cache de 4 bits, sirviendo razonamiento y generación de texto sin infraestructura multi-GPU.
- Evaluación de modelos cuantizados frente a BF16: la model card reporta 1.212/1.441 aciertos frente a BF16 en cuatro benchmarks, lo que permite usarlo como referencia de degradación al valorar otros esquemas de cuantización.
- Procesamiento de documentos largos: la ventana de 262.144 tokens admite resumir o analizar contratos, artículos o registros extensos en una sola pasada, con KV cache de 4 bits para controlar el consumo de memoria.
- Asistentes de razonamiento con thinking: el formato de razonamiento con etiquetas think encaja en asistentes que muestran el proceso antes de la respuesta, útil en tutorización y depuración de problemas matemáticos.
- Integración en pipelines de evaluación reproducibles: la publicación incluye `SHA256SUMS`, un `demo.py` de verificación y versiones fijadas (PyTorch 2.9.0, CUDA 12.8, ExLlamaV3 1.7.0, Transformers 4.57.6, safetensors 0.8.0) que permiten reproducir la evaluación en CI.
- Prototipado de MoE de gran escala con presupuesto reducido: al reducir el peso efectivo a 39 GiB, equipos con una sola GPU profesional pueden experimentar con un modelo de 122B totales sin clúster.
- Generación de resúmenes y reescritura en lote: la combinación de contexto amplio y licencia Apache 2.0 permite su uso comercial en pipelines de procesado de texto.

## Benchmarks y rendimiento

La única métrica publicada en la model card es la tasa de aciertos agregada en cuatro benchmarks no identificados:

| Metrica | Q122T (EXL3 2.500 bpw) | BF16 (modelo base) |
|---|---|---|
| Aciertos en 4 benchmarks (límite 32.768 tokens de generación) | 1.212 / 1.441 | 1.220 / 1.441 |

Los benchmarks concretos (MMLU, HumanEval, GSM8K u otros), su desglose por tarea y la configuración exacta de evaluación no están detallados en la información disponible.

## Requisitos de hardware

- VRAM en EXL3 2.500 bpw: 39,07 GiB para los pesos, más KV cache a 4 bits y overhead del runtime.
- GPU probada por el autor: NVIDIA L40S (48 GB) en un solo dispositivo.
- Cabe en GPU profesional de 48 GB (L40S, A6000, RTX A6000 Ada) con margen para KV cache; en GPUs consumer de 24 GB (RTX 4090) los pesos por sí solos superan la VRAM disponible, por lo que no es viable sin offload.
- Runtime recomendado: ExLlamaV3 1.7.0, concretamente el motor QuantAll Runtime en su versión documentada para este checkpoint.
- Entorno verificado: Linux, Python 3.12, PyTorch 2.9.0 con CUDA 12.8, Transformers 4.57.6, safetensors 0.8.0.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): el formato EXL3 es específico de ExLlamaV3; la model card no menciona soporte en otros motores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantFirefly Q122T (EXL3 2.500 bpw) | 122B totales, 10B activos | 262.144 | EXL3 / safetensors | Apache 2.0 | Repo publicado, 0 descargas, 0 likes |
| QuantFirefly Q122 (EXL3 2.104 bpw) | 122B totales, 10B activos | no disponible | EXL3 / safetensors | Apache 2.0 | Checkpoint alternativo publicado por el mismo autor |
| Qwen/Qwen3.5-122B-A10B (BF16) | 122B totales, 10B activos | no disponible en esta ficha | Safetensors (BF16) | Apache 2.0 | Modelo base oficial |
| QuantFirefly Q30S (Muse-Glimmer-1.5-30B) | 30B (no confirmado) | no disponible | EXL3 4.00 bpw | no disponible | Recomendado por el autor para RTX 4090 de 24 GB |

La comparativa con modelos de terceros del mismo rango (por ejemplo, otros MoE de ~100B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Al ser una cuantización a 2.500 bpw, hay una pérdida medible frente a BF16 (8 preguntas menos en 1.441), lo que puede afectar tareas sensibles a la precisión numérica o a cadenas de razonamiento largas.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo día de la consulta, por lo que no hay validación independiente de la comunidad.
- Los benchmarks agregados no se detallan por tarea ni se acompañan de metodología completa en la model card.
- El soporte de tool calling, el multilingüismo y las capacidades de agente no están documentados; conviene verificarlos antes de usarlos en producción.
- El formato EXL3 limita el despliegue a ExLlamaV3, lo que reduce la portabilidad frente a GGUF o safetensors BF16 y complica el uso en motores como vLLM o TGI.
- Riesgo de alucinación: no evaluado en la información disponible; aplican los riesgos habituales del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las restricciones del modelo base Qwen y las condiciones de la cuantización publicada.
- La ventana de 262.144 tokens es nominal; el rendimiento real con contextos largos y KV cache de 4 bits no está medido en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q122T-Qwen3.5-122B-A10B-EXL3-2.500
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B/blob/main/LICENSE
- Pesos del checkpoint: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q122T-Qwen3.5-122B-A10B-EXL3-2.500/tree/main/release/Q122T-Step46
- Proyecto QuantFirefly: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/
- Informe técnico: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219
- QuantAll Runtime: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/
- Familia QuantFirefly: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly
- Checkpoint alternativo 122B (EXL3 2.104): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q122-Qwen3.5-122B-A10B-EXL3-2.104
- Q30S (Muse-Glimmer-1.5-30B, EXL3 4.00): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6
