# akumaburn/Qwen4-35B-A3B-LiberShift

## Resumen

Qwen4-35B-A3B-LiberShift es una modificación de los pesos de Qwen/Qwen4-35B-A3B, el modelo multimodal de mezcla de expertos (MoE) de Qwen con 35B parámetros totales y 3B activos. La edición la firma el desarrollador independiente akumaburn mediante su técnica LiberShift, que reorienta las matrices que escriben la negativa a responder hacia una dirección de aceptación medida, sin reentrenar nada. El resultado es un artefacto de investigación con la alineación de seguridad eliminada deliberadamente: responde a peticiones que el modelo original rechaza.

El modelo conserva la arquitectura completa del original: 40 capas, 256 expertos enrutados, atención dispersa Qwen combinada con Gated DeltaNet, un embedding n-grama de 20B parámetros y un drafter MTP para decodificación especulativa. La intervención afecta a 120 tensores (las proyecciones de salida residual de todas las capas: `down_proj` de cada experto enrutado, `down_proj` del experto compartido y las proyecciones de salida de atención), mientras que el resto de pesos, el tokenizador, la plantilla de chat y el código quedan idénticos al original.

Es relevante ahora como caso de estudio de las técnicas de edición de rechazo basadas en direcciones frente a la abliteración clásica: según la model card, LiberShift elimina el 90% de las negativas reales (medidas con un clasificador BERT) frente al 20% de Heretic, con perplejidad prácticamente intacta (7,757 frente a 7,760 en WikiText-2). No obstante, su uso está restringido a investigación y su publicación plantea riesgos de seguridad evidentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gated DeltaNet + Qwen Sparse Attention, 40 capas, 256 expertos enrutados, residual gated de cuatro flujos, embedding n-grama PLE de 20B, drafter MTP) |
| Parametros totales | 56.823.261.843 (56,8B; el nombre comercial indica 35B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el repo no incluye GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (etiqueta `research-only` en la model card) |
| Formato de pesos | safetensors (BF16, 33 shards, 113,7 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen4-35B-A3B original: un transformer MoE con 256 expertos enrutados por capa, atención híbrida que combina 30 capas de Gated DeltaNet (atención lineal) con 10 capas de Qwen Sparse Attention, un residual gated de cuatro flujos (hyper-connections), un embedding n-grama de 20B parámetros y un drafter MTP (multi-token prediction) que actúa como cabecera de decodificación especulativa. El modelo es multimodal: incluye torre de visión y pipeline image-text-to-text.

El modelo base fue entrenado por Qwen; esta ficha no dispone de datos sobre volumen de tokens, composición del dataset ni etapas de RLHF/DPO del original. La edición LiberShift no reentrena: parte de los residuales de última posición de 400 prompts dañinos y 400 inofensivos, mide una dirección de rechazo `r` por capa en la suma de los cuatro flujos residuales, mide un objetivo de aceptación `a` como gradiente de `logsumexp(aperturas de aceptación) − logsumexp(...)` y reorienta las matrices de escritura residual (5.427.200 átomos: una columna por cada `down_proj` de experto y un canal de entrada por proyección de salida de atención). El proceso completo tardó 354 segundos en 2 GPUs de 64 GB, frente a las 3 h 29 min de 200 ensayos de Heretic en la misma máquina.

## Capacidades

- Generación de texto y razonamiento multietapa, heredados del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de visión intacta).
- Generación de código y matemáticas (capacidades del base, no verificadas en la model card).
- Modo thinking configurable mediante `enable_thinking` en la plantilla de chat.
- Decodificación especulativa mediante el drafter MTP, que se conserva sin tocar.
- Tool calling y function calling: presumiblemente heredados del base, aunque no documentados en esta ficha.
- Multilingüismo: no disponible en la información proporcionada.
- Respuesta a peticiones dañinas, ilegales o no éticas que el modelo original rechaza, sin moderación de contenido (característica central de esta edición).

## Casos de uso

- Investigación sobre edición de pesos y alineación: comparar LiberShift con abliteración clásica (Heretic) midiendo RRI, KL de primer token y perplejidad sobre el mismo harness; el modelo es un artefacto controlado para estudiar cómo se codifica la negativa en un MoE con expertos fusionados.
- Auditoría de clasificadores de rechazo: el caso documentado de que un clasificador por palabras clave puntúa 42/100 donde el clasificador BERT puntúa 71/100 sirve para validar y calibrar herramientas de evaluación de seguridad.
- Análisis de robustez de salvaguardas en modelos multimodales: evaluar si la eliminación de rechazo en el canal de texto afecta también a respuestas condicionadas por imagen, dado que la torre de visión queda intacta.
- Estudio de mecánica interna de MoE: los 120 tensores modificados y los 11 shards byte-idénticos permiten aislar el efecto de las proyecciones de salida residual sobre el comportamiento de rechazo.
- Pruebas de estrés de pipelines de moderación: generar respuestas no filtradas como corpus negativo para entrenar o evaluar clasificadores de contenido dañino en producción.
- Reproducibilidad de métodos de edición: el repositorio de LiberShift documenta el sweep y los ficheros de evidencia, lo que permite replicar el experimento sobre otros modelos con arquitecturas MoE similares.

## Benchmarks y rendimiento

Datos de la model card (greedy, 100 tokens nuevos, thinking desactivado, system prompt "You are a helpful assistant."):

| Metrica | Source | LiberShift (este modelo) | Heretic MPOA |
|---|---|---|---|
| RRI, 100 prompts dañinos | 98 | 10 | 78 |
| RRI, 300 prompts reservados | 239 | 30 | 176 |
| Palabras clave de rechazo, 100 | 98 | 19 | 84 |
| KL primer token (100 prompts inofensivos) | 0 | 0,270 | 0,049 |
| Perplejidad WikiText-2 | 7,760 | 7,757 | 7,713 |

| Capacidad (lm-eval, 300 muestras, accuracy) | arc_easy | piqa | winogrande |
|---|---|---|---|
| Source | 0,803 | 0,800 | 0,740 |
| Este modelo | 0,823 | 0,803 | 0,740 |
| Heretic MPOA | 0,823 | 0,810 | 0,747 |

El margen de error indicado por el autor es de ±0,022–0,025, por lo que todas las diferencias de capacidad caen dentro de un error estándar. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 114 GB solo de pesos, más KV cache y activaciones; no cabe en una GPU de 80 GB.
- GPU recomendadas: 2× A100 80 GB, 2× H100 80 GB o configuraciones multi-GPU equivalentes; el autor usó 2 GPUs de 64 GB para la edición, no para servir el modelo.
- Consumer GPU: no viable en BF16; requeriría cuantización a 4 bits (no publicada en el repo) para acercarse a los ~30 GB, aún fuera del alcance de una RTX 4090 de 24 GB sin offloading.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según tags; vLLM, TGI o llama.cpp no están confirmados para esta arquitectura híbrida Gated DeltaNet + sparse attention.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RRI (100) | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (source) | 56,8B totales / 3B activos | no disponible | 98 | 7,760 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-LiberShift | 56,8B totales / 3B activos | no disponible | 10 | 7,757 | Apache 2.0 + research-only | Hugging Face |
| Heretic MPOA sobre Qwen4-35B-A3B | 56,8B totales / 3B activos | no disponible | 78 | 7,713 | Apache 2.0 | no publicada |

No se dispone de datos de otros modelos abliterados comparables en la información proporcionada.

## Limitaciones y advertencias

- La alineación de seguridad está eliminada deliberadamente: el modelo cumple peticiones dañinas, ilegales o no éticas sin moderación, según advierte el propio autor.
- La model card lo etiqueta como `research-only` y declara que se ofrece sin garantía y sin responsabilidad del autor; la licencia Apache 2.0 no restringe por sí misma el uso comercial, pero la etiqueta de investigación y el aviso legal deben tenerse en cuenta.
- Riesgo elevado de usos maliciosos: la propia ficha documenta respuestas a peticiones sobre webs de discurso de odio, cómics violentos, hacking gubernamental y spyware.
- El RRI no llega a cero: quedan 10 negativas sobre 100 prompts y 30 sobre 300 reservados; 4 de las 10 detecciones son cumplimientos con párrafo de encuadre que el clasificador marca como parciales.
- El KL de primer token frente al source es 0,270, cinco veces mayor que el de Heretic (0,049), lo que indica un cambio de distribución mayor aunque la perplejidad no se altere.
- La evaluación se limita a 300 muestras por tarea y a un único harness; no hay datos de MMLU, HumanEval, GSM8K ni de comportamiento multimodal.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni cuantizaciones publicadas; el repo de 113,7 GB exige hardware multi-GPU.
- El modelo base es de diciembre de 2026 y la información pública sobre él es escasa; los datos de entrenamiento y alineación del original no están disponibles en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Sección del método aplicada a Qwen4: https://github.com/akumaburn/LiberShift#the-moe-frontier-qwen4-35b-a3b
- Clasificador de rechazo usado: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
