# moon-lunetta/Qwen4-35B-A3B-Culmination

## Resumen

Qwen4-35B-A3B-Culmination es una reempaquetación comprimida del modelo Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario moon-lunetta. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con capacidades multimodales (image-text-to-text) y una ventana de contexto larga, orientado a generación de texto, razonamiento y código. La aportación de esta variante es la compresión: reduce el checkpoint de 60,166 GB a 18,588 GB (un 69 % menos de disco) mediante cuantización ternaria con transformada de Hadamard aplicada selectivamente a los expertos enrutados del MoE y a la tabla PLE de n-gramas.

La compresión no es uniforme: los pesos sensibles (atención, GDN, router, shared expert, embeddings, visión y LM head) se mantienen en BF16, y solo los expertos enrutados y la tabla PLE se comprimen a ternario con sustracción de centroide (en el caso de los expertos) y Hadamard por filas (en el caso del PLE). El autor declara explícitamente que no aplica podas destructivas como REAP, MODE o DPMA, ni la receta de router F5-2 que considera sobreajustada.

El modelo es relevante porque demuestra una vía práctica para servir un MoE multimodal de gran tamaño en hardware más modesto, a costa de una degradación medible pero contenida en perplejidad (PPL de 1,006 a 1,019 en EN+JA+Código+Matemáticas) y con una penalización notable en throughput (prefill de 4115 a 842 tok/s, decodificación batch-1 de 5,14 a 2,18 tok/s). Está pensado para investigadores que quieran experimentar con compresión ternaria de MoE y con las características opcionales de runtime (routing dinámico top-p, Soft-Thinking, drafter especulativo) sin necesidad de un clúster de GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención/GDN y tabla PLE de n-gramas; pesos sensibles en BF16, expertos enrutados y PLE en ternario comprimido |
| Parametros totales | 14.428.735.991 (según safetensors del repo comprimido); el modelo base se denomina 35B-A3B |
| Parametros activos | A3B (aproximadamente 3B activos por token, según la nomenclatura del modelo base) |
| Longitud de contexto | No disponible de forma explícita; el autor menciona pruebas NIAH a 32K y flags de long-context, pero no se declara la ventana máxima |
| Tipos de cuantizacion | Ternario (Hadamard con sustracción de centroide en expertos enrutados; Hadamard por filas en PLE); BF16 en atención/GDN/GR/router/shared expert/embedding/visión/LM head; el base era FP8 |
| Idiomas soportados | Inglés y japonés mencionados en las pruebas (EN+JA); tag "japanese"; lista completa no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, con `custom_code` (requiere `trust_remote_code=True`); librería transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 es un transformer MoE multimodal con atención estándar combinada con capas GDN (gated delta network) y una tabla PLE (probablemente "Parallel Lookup Embedding" o similar) de n-gramas de gran tamaño. La variante Culmination no reentrena el modelo: es una reempaquetación comprimida de los pesos FP8 originales. La compresión aplica una transformada de Hadamard con sustracción de centroide a los expertos enrutados del MoE, y una transformada de Hadamard por filas a la tabla PLE (que queda en 4,48 GB residente en CPU). El resto de pesos se conserva en BF16.

No se documenta el número de tokens de entrenamiento ni la composición del dataset, ya que el modelo es una derivación del base. El autor menciona que la receta de compresión se validó con evidencia empírica en tareas 00–06, y que la decodificación de los expertos comprimidos se hace en PyTorch (decuantización de expertos activos), no con un kernel MoE fusionado de producción. El prototipo de kernel Triton (F5-6) fue numéricamente correcto pero más lento en el microbenchmark de un solo experto. Se incluyen artefactos opcionales de adaptadores (Beta Gate, lambdas QSA diferenciales, bucle MoR alineado, bucle solo-GR y drafter paralelo de cinco tomas) que son compatibles con entrenamiento cero.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text), heredadas del modelo base Qwen4.
- Generación de código y matemáticas, con soporte de etiquetas think para modo de razonamiento (el autor menciona truncamientos dentro de la etiqueta think en sus pruebas).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible; el base Qwen4 probablemente lo soporta, pero no se detalla.
- Capacidades de agente y razonamiento multi-paso: el autor menciona "Soft-Thinking" y "Bidirectional-QSA" como configuraciones opcionales de runtime, orientadas a razonamiento.
- Capacidades multilingües: inglés y japonés verificados en las pruebas de perplejidad; lista completa no disponible.
- Capacidades especiales: visión (pipeline image-text-to-text), long-context (flags y prueba NIAH a 32K), decodificación especulativa mediante drafter paralelo opcional, routing dinámico top-p (F5-5) y bypass de visión PLE por longitud de ejecución.
- Modo de pensamiento (thinking mode) mediante etiquetas think, según se desprende de las notas del autor.

## Casos de uso

- Investigación en compresión de MoE: el modelo sirve como banco de pruebas para medir el impacto de la cuantización ternaria selectiva (expertos + PLE) frente al FP8 original, con métricas de PPL y KL ya publicadas.
- Servicio de inferencia multimodal en una sola GPU: con 18,6 GB de checkpoint y expertos comprimidos en CUDA más PLE en CPU, cabe en una A100-80GB y potencialmente en GPUs consumer de 24 GB con cuantización adicional, permitiendo desplegar un modelo image-text-to-text sin clúster.
- Experimentación con routing dinámico: el toggle F5-5 de top-p dinámico permite estudiar distribuciones de routing y su efecto en calidad y latencia sin modificar los pesos.
- Decodificación especulativa: el drafter paralelo de cinco tomas incluido en `/adapters/` permite experimentar con speculative decoding sobre un MoE comprimido.
- Razonamiento con Soft-Thinking: la configuración F6-1 de top-k ponderado por probabilidad permite probar variantes de razonamiento multi-paso en tareas de código y matemáticas.
- Evaluación de long-context: los flags de long-context y la ruta NIAH a 32K permiten estudiar el comportamiento del modelo en contextos largos, aunque el autor advierte que sus pruebas no son un veredicto definitivo.
- Reproducción de experimentos: los manifiestos `culmination_manifest.json` y `task_06_metrics.json` permiten replicar las comparaciones head-to-head entre FP8 y Culmination.

## Benchmarks y rendimiento

Datos publicados por el autor en la comparación head-to-head de la tarea 06:

| Métrica | FP8 oficial | Culmination |
|---|---:|---:|
| Disco total del checkpoint | 60,166 GB | 18,588 GB |
| PPL EN+JA+Código+Matemáticas | 1,006104 | 1,018857 |
| KL media oficial→candidato | 0 | 0,011912 |
| Precisión en probes downstream pequeños | 0,250 | 0,250 |
| Prefill 4K (tok/s) | 4115,77 | 842,33 |
| Decodificación batch-1 agregada (tok/s) | 5,14 | 2,18 |
| Decodificación batch-8 agregada (tok/s) | 31,10 | 17,14 |
| NIAH 32K correcto | False | False |

El autor advierte que los cuatro probes downstream estaban limitados a 24 tokens nuevos y a menudo se truncan dentro de la etiqueta think, por lo que la paridad 0,250/0,250 es evidencia de paridad a pequeña escala, no un benchmark completo. La prueba NIAH 32K usó solo 6 tokens de completion, por lo que no es un veredicto definitivo de long-context. La ruta de sanity de visión se intentó pero falló por falta de PIL/torchvision en la imagen de evaluación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 18,6 GB en disco; con expertos comprimidos en CUDA y PLE (4,48 GB) en CPU, el autor valida el despliegue en una A100-80GB. No se especifica la VRAM mínima exacta.
- GPU recomendadas: A100-80GB es el objetivo validado; cualquier GPU CUDA con suficiente HBM. No se confirma funcionamiento en RTX 4090 (24 GB) ni en GPUs consumer menores, aunque el tamaño del checkpoint lo haría plausible con gestión cuidadosa de memoria.
- Cabe en consumer GPU: no confirmado; el PLE de 4,48 GB puede residir en CPU, lo que reduce la presión de VRAM, pero no hay validación publicada en GPUs consumer.
- Opciones de despliegue: transformers con `trust_remote_code=True` (librería validada), PyTorch, safetensors, accelerate, tiktoken y xgrammar. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la ruta de expertos comprimidos usa decuantización en PyTorch, no un kernel MoE fusionado.
- Latencia y throughput: prefill 4K de 842,33 tok/s y decodificación batch-1 de 2,18 tok/s, batch-8 de 17,14 tok/s (medidos en la tarea 06). La compresión reduce el throughput aproximadamente 4,9× en prefill y 2,4× en decodificación batch-1 respecto al FP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Culmination | 14,43B (según safetensors); A3B activos | No disponible (pruebas a 32K) | Apache-2.0 | Hugging Face, 0 descargas | Comprimido ternario, 18,6 GB |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B-A3B | No disponible | Apache-2.0 | Hugging Face | FP8, 60,2 GB, referencia de calidad |
| Otras variantes comprimidas de Qwen4 | No disponible | No disponible | No disponible | No disponible | No se dispone de información |

No se dispone de datos de benchmarks estándar ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad medible: la PPL sube de 1,006 a 1,019 y la KL media respecto al oficial es 0,012; no es una compresión sin pérdida.
- Penalización de rendimiento: el throughput cae aproximadamente 4,9× en prefill y 2,4× en decodificación batch-1 frente al FP8.
- Los expertos comprimidos se decuantizan en PyTorch, no con un kernel MoE fusionado; el prototipo Triton fue más lento en el microbenchmark.
- El ahorro de HBM del routing top-p dinámico requiere un kernel agrupado disperso; el toggle incluido es una característica de distribución de routing, no una reducción de ancho de banda medida.
- El soporte ReplaySSM/SpecScale es un helper/proxy de sistemas, no una implementación completa de caché de rollback.
- Los tensores MTP del checkpoint upstream no están incluidos; para decodificación especulativa hay que usar el drafter paralelo opcional.
- Los probes de la tarea 06 son de muestra pequeña (24 tokens, 6 tokens en NIAH) y no sustituyen a suites de benchmark completas.
- Riesgo de alucinación y sesgos: no documentados específicamente; heredados del modelo base.
- Idiomas: solo inglés y japonés verificados; cobertura multilingüe completa no disponible.
- Licencia Apache-2.0 permite uso comercial, pero se redistribuyen pesos derivados de Qwen4; conviene revisar la model card y LICENSE upstream.
- Requiere una versión muy reciente de transformers con soporte Qwen4 (commit upstream `c7dbc44b01662fbf53f9e39bd0ab1902f3e4a20c` en la validación) y `trust_remote_code=True`, lo que implica ejecutar código del autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/moon-lunetta/Qwen4-35B-A3B-Culmination
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Manifiesto de evidencia: `culmination_manifest.json` (en el repo)
- Métricas de la tarea 06: `task_06_metrics.json` (en el repo)
- Adaptadores opcionales: directorio `/adapters/` del repo
- Motor de inferencia: `inference_engine.py` del repo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
