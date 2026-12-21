# Hooshaai/bert-hgrn2-gated-layer-sst2

## Resumen

`bert-hgrn2-gated-layer-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased`, publicado por Hooshaai (Mohammad Taha Majlesi). Su peculiaridad es que sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `hgrn2_gated_layer` de la librería NeuralOps, una capa recurrente con compuertas que promete una complejidad efectiva subcuadrática (O(N) o O(N log N)) frente al coste O(N²) de la atención multi-cabeza estándar.

El modelo se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento, 872 muestras de validación), alcanzando un 91,28 % de precisión tras un proceso de destilación en dos etapas desde el profesor `bert-base-uncased` (91,63 %). El entrenamiento se ejecutó en una única NVIDIA RTX 3090 de 24 GB en 74,9 segundos y 12 pasos de optimización.

Es relevante ahora porque ejemplifica una tendencia de 2025-2026: publicar "zoos" de mecanismos de atención alternativos sobre arquitecturas consolidadas, serializando solo los pesos de atención destilados (~55 MB en FP16) en lugar del modelo completo. Esto reduce drásticamente el coste de distribución y permite comparar mecanismos subcuadráticos sobre una línea base común, aunque el checkpoint está muy especializado en una única tarea y no es un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (12 capas, encoder transformer) con atención sustituida por `hgrn2_gated_layer` (mecanismo recurrente con compuertas, subcuadrático) |
| Parametros totales | ~110 M (base `bert-base-uncased`); los pesos publicados de atención y cabeza de clasificación ocupan ~55 MB en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; hereda la ventana estándar de `bert-base-uncased` (512 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) más código remoto `modeling_neuralops_bert.py` que reconstruye los pesos base congelados desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 768 dimensiones ocultas, ~110 M de parámetros) y reemplaza la atención softmax cuadrática por `hgrn2_gated_layer`, una capa recurrente con compuertas de la familia HGRN2 que, según la model card, ofrece complejidad operativa O(N) u O(N log N) en lugar de O(N²). El repositorio no incluye los pesos completos: solo serializa los parámetros de atención entrenados y la cabeza de clasificación en FP16 (~55 MB), y un shim de código remoto inicializa los pesos base congelados desde `bert-base-uncased` y aplica encima los parámetros destilados.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol", con dos etapas: alineación de subespacio oculto (Stage 1) y destilación por KL de logits más entropía cruzada de la tarea (Stage 2). Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB con 12 pasos de optimización, 74,9 s de duración, throughput efectivo de 1312,6 tokens/s y un pico de VRAM de 12 628 MB, sin asignación de VRAM para el profesor gracias al cacheado offline de representaciones. El dataset de evaluación es la partición de validación de SST-2 (872 muestras binarias).

## Capacidades

- Clasificación binaria de sentimiento en inglés (salida 0 = negativo, 1 = positivo) mediante `AutoModelForSequenceClassification`.
- Inferencia con `trust_remote_code=True` en Hugging Face Transformers y carga modular vía la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- Atención subcuadrática que, en teoría, escala mejor que la atención cuadrática en secuencias largas, aunque no se documenta experimentación más allá de la ventana estándar de BERT.
- No soporta generación de texto, tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo de pensamiento, visión, audio ni multilingüismo más allá del inglés.
- No se documenta soporte de cuantización ni despliegue en formatos GGUF/Ollama.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve directamente una etiqueta binaria con una precisión de 91,28 % en SST-2, suficiente para pipelines de moderación o monitorización de opinión a bajo coste.
- Clasificación de tickets de soporte por tono (cliente satisfecho vs. insatisfecho): al ser un modelo de 110 M de parámetros y 55 MB de pesos descargables, se puede desplegar en CPU o GPU de gama baja dentro de un servicio de atención al cliente.
- Filtrado previo en pipelines de análisis de redes sociales: se usa como primera etapa para separar menciones positivas y negativas antes de pasar a modelos más caros.
- Evaluación comparativa de mecanismos de atención: sirve como punto de referencia en experimentos que comparan `hgrn2_gated_layer` con atención softmax estándar sobre la misma línea base BERT, gracias a la serialización modular de solo atención.
- Investigación en destilación eficiente: el protocolo de destilación cacheada (sin VRAM del profesor) y los 12 pasos de entrenamiento lo convierten en un caso reproducible para estudiar destilación de bajo coste.
- Prototipado educativo de arquitecturas subcuadráticas: permite cargar y ejecutar un transformer con atención recurrente con compuertas en una sola línea mediante la API de NeuralOps, útil para docencia o demos.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`hgrn2_gated_layer`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Precisión SST-2 | 91,63 % | 91,06 % | 91,28 % | +0,23 % |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,2281 | convergido |

Telemetría de entrenamiento (clúster HPC Sharif, RTX 3090 24 GB): 74,9 s, 12 pasos de optimización, 1312,6 tokens/s, pico de VRAM de 12 628 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base BERT-Base en FP32 ocupa ~450 MB y en FP16 ~220 MB; los pesos de atención publicados suman ~55 MB. En la práctica, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API modular de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 1312,6 tokens/s durante el entrenamiento en una RTX 3090; no se publican cifras de latencia de inferencia en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-hgrn2-gated-layer-sst2` | ~110 M (55 MB en pesos de atención) | 512 (heredado de BERT) | 91,28 % | MIT | Hugging Face, código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92 % (referencia habitual) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % | Apache 2.0 | Hugging Face |

La comparativa con otros mecanismos subcuadráticos (Mamba, RWKV, RetNet) no está disponible en la información proporcionada, ya que el repositorio no publica resultados frente a esas arquitecturas.

## Limitaciones y advertencias

- Modelo altamente especializado: solo realiza clasificación binaria de sentimiento en inglés; no es un modelo generativo ni sirve para otras tareas sin reentrenamiento.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí puede producir clasificaciones erróneas en dominios distintos de SST-2, como reseñas largas, sarcasmo o jerga.
- El rendimiento se ha medido únicamente en la partición de validación de SST-2 (872 muestras); no hay evaluación en test ni en otros conjuntos GLUE.
- La longitud de contexto no se documenta explícitamente; se asume la ventana de 512 tokens de BERT, sin evidencia de que el mecanismo subcuadrático se haya probado en secuencias más largas.
- El repositorio depende de código remoto (`trust_remote_code=True`) y de la librería NeuralOps, lo que introduce riesgo de mantenimiento y de seguridad en producción.
- Los pesos publicados no son autocontenidos: requieren descargar `bert-base-uncased` desde Hugging Face para reconstruir el modelo completo.
- La model card contiene referencias a un identificador (`tahamajs/...`) distinto del ID real del repositorio (`Hooshaai/...`), lo que puede causar confusión en scripts de carga.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia de `bert-base-uncased` (Apache 2.0) y las dependencias de NeuralOps.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-hgrn2-gated-layer-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
