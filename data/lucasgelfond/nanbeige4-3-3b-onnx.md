# lucasgelfond/Nanbeige4.3-3B-ONNX

## Resumen

Nanbeige4.3-3B-ONNX es una exportación no oficial a ONNX del modelo Nanbeige/Nanbeige4.3-3B, realizada por el usuario lucasgelfond y preparada específicamente para ejecutarse en navegador mediante Transformers.js y el backend WebGPU de onnxruntime-web. El modelo base es un transformer de tipo Llama con 3.000 millones de parámetros y 22 capas físicas de decodificador que se ejecutan en dos bucles (44 capas lógicas), una arquitectura poco habitual que reduce el número de pesos únicos almacenados.

La relevancia de esta conversión radica en las optimizaciones aplicadas para hacer viable la inferencia en WebGPU: cuantización de los embeddings a INT4 con bloques de 32 (GatherBlockQuantized), desenrollado de los bucles reutilizando los mismos tensores inicializadores para no duplicar los pesos Q4, caché RoPE limitada a 32.768 tokens con rope_theta de 120.000.000, y pesos repartidos en ficheros externos de menos de 1,8 GB para facilitar el almacenamiento en caché del navegador. El resultado es un paquete de 2,21 GiB (frente a los 4,2 GB del repositorio completo) listo para `pipeline('text-generation', ..., { device: 'webgpu', dtype: 'q4f16' })`.

Al declarar `model_type: "llama"` y `num_hidden_layers: 44` en el config.json, la exportación funciona con Transformers.js estándar sin esperar soporte nativo para el tipo de modelo nanbeige. La licencia del modelo base y de esta exportación es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con 22 capas físicas en 2 bucles (44 capas lógicas), RoPE con rope_theta = 120.000.000 |
| Parametros totales | 3B (modelo base Nanbeige4.3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (caché RoPE limitada a 32.768) |
| Tipos de cuantizacion | Q4F16 (cuerpo Q4 con activaciones FP16), embeddings INT4 con block size 32; fallback `q4` si no hay shader-f16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con datos externos en dos shards (`model_q4f16.onnx_data` de 1697,5 MiB y `model_q4f16.onnx_data_1` de 547,6 MiB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura transformer con 22 capas físicas de decodificador que se ejecutan a través de dos bucles (`num_loops: 2`, `skip_loop_final_norm: false`), lo que da lugar a 44 capas lógicas con la normalización final (`model.norm`) aplicada tras cada bucle. La exportación ONNX desenrolla explícitamente las 44 capas lógicas, pero reutiliza los mismos tensores inicializadores para que los pesos Q4 del cuerpo se almacenen una sola vez. Los embeddings (`embed_tokens`, 166.144 × 3.072) se cuantizan a INT4 con bloques de 32 mediante `GatherBlockQuantized`, pasando de unos 1,02 GB en FP16 a unos 0,29 GB.

La caché KV no es compartida entre los dos bucles: hay 44 × 2 × 8 cabezas KV × 128 de dimensión de cabeza. En FP16 ocupa 176 KiB por token (aproximadamente 1,4 GiB a 8K y 5,5 GiB a 32K); con cuantización Q8 baja a 90,75 KiB por token (~0,7 GiB a 8K, ~2,8 GiB a 32K) y con Q4 a 46,75 KiB por token (~0,36 GiB a 8K, ~1,5 GiB a 32K). No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (tag `conversational` en la model card).
- Ejecución en navegador mediante Transformers.js y WebGPU (onnxruntime-web).
- Compatibilidad directa con la API `pipeline('text-generation', ...)` de Transformers.js sin necesidad de soporte nativo de `model_type: "nanbeige"`.
- Cuantización de la caché KV configurable a 8 o 4 bits mediante `ep.webgpuexecutionprovider.kvCacheQuantizationBits` (requiere build de ORT WebGPU con shaders de cuantización KV).
- Contexto de hasta 32.768 tokens.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistentes conversacionales en navegador sin backend: el modelo se carga con `device: 'webgpu'` y `dtype: 'q4f16'` en una aplicación web, permitiendo chats multi-turno completamente en cliente con un contexto de hasta 32K tokens y sin enviar datos a servidores.
- Demos interactivas en Hugging Face Spaces o webs estáticas: al estar empaquetado en shards de menos de 1,8 GB, el navegador puede cachear los pesos y reutilizarlos entre sesiones, reduciendo el tiempo de carga en visitas repetidas.
- Procesamiento de documentos largos en cliente: con 32.768 tokens de contexto y caché KV cuantizable a Q8 o Q4, es viable resumir o extraer información de textos extensos (contratos, informes) sin salir del navegador, manteniendo el consumo de memoria por debajo de ~1,5 GiB a 32K con KV Q4.
- Prototipado de aplicaciones de texto en entornos sin GPU dedicada: la exportación Q4F16 permite ejecutar un modelo de 3B en portátiles con WebGPU (Chrome/Edge con shader-f16), útil para pruebas de concepto de producto.
- Evaluación comparativa de cuantizaciones en WebGPU: el repositorio expone métricas de verificación (coseno de 0,9416 en prefill y 0,9843 en decode step 1 frente a referencia PyTorch FP32) que sirven como base para medir la degradación de calidad al cambiar dtype o bits de KV.
- Educación e investigación sobre arquitecturas con bucles compartidos: al desenrollar las 44 capas lógicas reutilizando inicializadores, el grafo ONNX resultante es un caso de estudio práctico de cómo exportar arquitecturas no estándar a ONNX sin duplicar pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de verificación numérica de la exportación frente a la referencia PyTorch FP32:

| Verificación | Coseno | Max abs | Top-5 PyTorch | Top-5 ORT |
|---|---|---|---|---|
| Prefill (último token) | 0,941646 | 11,8334 | [165999, 143984, 118645, 36083, 50898] | [108487, 118645, 50898, 137213, 102259] |
| Decode step 1 | 0,984259 | 3,9160 | [152361, 152363, 152369, 152388, 152382] | [152363, 152361, 152388, 152382, 152369] |

La model card indica que los benchmarks de tok/s en WebGPU se añadirán tras las pruebas en Transformers.js, por lo que no hay datos de throughput disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4F16 suman 2,21 GiB (0,2 MiB de grafo + 1697,5 MiB + 547,6 MiB en shards externos). A ello hay que añadir la caché KV: 176 KiB/token en FP16, 90,75 KiB/token en Q8 o 46,75 KiB/token en Q4.
- Memoria total estimada: ~3,6 GiB a 8K de contexto con KV FP16, ~4,9 GiB a 32K con KV FP16, o ~2,6 GiB a 32K con KV Q4 (pesos + KV).
- GPU recomendadas: cualquier GPU con WebGPU y soporte de shader-f16 (la mayoría de GPUs integradas y dedicadas recientes en Chrome/Edge). El límite de `maxBufferSize` de WebGPU es la restricción principal, mitigada por la cuantización INT4 de embeddings y el troceado en shards de menos de 1,8 GB.
- Cabe en GPU de consumo: sí, el diseño está orientado a ejecución en navegador sobre GPUs de consumo, aunque no se especifican modelos concretos (RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: Transformers.js con backend WebGPU (onnxruntime-web); también es ejecutable con ONNX Runtime en CPU o GPU nativa, ya que la exportación se verificó contra CPU ORT.
- Latencia y throughput estimados: no disponibles (pendientes de medición en Transformers.js según la model card).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-ONNX (este) | 3B | 32.768 | ONNX Q4F16 para WebGPU / Transformers.js | Apache 2.0 | Hugging Face, exportación no oficial |
| Nanbeige4.3-3B (base) | 3B | 32.768 (según rope_theta del export) | Pesos originales (safetensors, presumiblemente) | Apache 2.0 | Hugging Face, oficial |
| Exportaciones ONNX genéricas de modelos Llama 3B | ~3B | Variable según modelo | ONNX, sin optimizaciones específicas de WebGPU | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre esta exportación y alternativas, ya que no hay benchmarks publicados. La diferencia principal frente a una exportación ONNX ingenua es el desenrollado con pesos compartidos, la cuantización INT4 de embeddings y el troceado en shards de menos de 1,8 GB, que reducen el tamaño descargable y evitan errores de `maxBufferSize` en adaptadores WebGPU estrictos.

## Limitaciones y advertencias

- Exportación no oficial: no está mantenida por el equipo de Nanbeige; la compatibilidad futura con Transformers.js u onnxruntime-web no está garantizada.
- La verificación numérica muestra un coseno de 0,9416 en prefill y un max_abs de 11,83 frente a la referencia FP32, lo que indica una degradación apreciable en la primera pasada; el top-5 de prefill no coincide plenamente con el de PyTorch.
- La caché KV no es compartida entre los dos bucles, lo que duplica su tamaño respecto a un modelo de 22 capas; es necesario cuantizarla (Q8/Q4) para contextos largos en GPUs con poca memoria.
- La cuantización KV a 8 o 4 bits requiere un build de ORT WebGPU con shaders de cuantización KV; sin él, la opción no está disponible.
- El fallback a `q4` es necesario si el adaptador WebGPU no soporta `shader-f16`, con la consiguiente pérdida de precisión.
- No hay información sobre idiomas soportados ni sobre sesgos del modelo base; se recomienda evaluar antes de uso en producción.
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) ni de throughput en WebGPU publicados.
- La licencia Apache 2.0 permite uso comercial, pero al ser una exportación no oficial conviene revisar también las condiciones del modelo base Nanbeige4.3-3B.

## Enlaces

- Repositorio Hugging Face de la exportación: https://huggingface.co/lucasgelfond/Nanbeige4.3-3B-ONNX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Librería Transformers.js: https://github.com/huggingface/transformers.js
- onnxruntime-web: https://github.com/microsoft/onnxruntime/tree/main/js/web
