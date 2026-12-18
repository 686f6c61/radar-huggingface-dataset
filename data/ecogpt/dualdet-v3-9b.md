# ecogpt/dualdet-v3-9b

## Resumen

DualDet-v3-9B es un detector de texto generado por IA construido como un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3.5-9B-Base, desarrollado por Karsten Palmer (@karsten-ml) para EcoGPT y publicado bajo licencia Apache 2.0. A diferencia de los clasificadores binarios convencionales, el modelo produce en una sola pasada de inferencia tres señales calibradas simultáneamente: la probabilidad de pasar como humano ante GPTZero 5.0b, la probabilidad de pasar ante Pangram 4.1 y una distribución softmax de tres clases sobre `{human, raw_ai, humanized_ai}`.

El modelo está orientado a la detección forense de contenido sintético, incluyendo el caso especialmente difícil del texto "humanizado" (salida de IA sometida a reescritura o parafraseo para evadir detectores). Su relevancia práctica radica en que ataca directamente el problema de la calibración frente a detectores comerciales de terceros, con métricas de validación publicadas sobre conjuntos estrictamente libres de fuga de datos (0% de solapamiento de hash, prompt y 10-gramas con el entrenamiento).

El repositorio ocupa aproximadamente 587 MB (0,6 GB) y contiene únicamente el adaptador y las cabezas de clasificación, no los pesos completos del modelo base, que deben descargarse por separado. El modelo fue creado el 17 de diciembre de 2026 y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (rango 32, `lora_alpha=64`, `scale=2.0`) sobre Qwen/Qwen3.5-9B-Base; incluye `MultiScalePool` (pooling por media, atención y último token) y tres cabezas MLP |
| Parametros totales | 9B en el modelo base; el adaptador y las cabezas suman ~587 MB en disco (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen/Qwen3.5-9B-Base) |
| Tipos de cuantizacion | BF16 (folded), `fp8_wo_sel` (FP8 W8A16 selectivo vía `torchao`, estilo Unsloth-Dynamic-2.0), `fp8_dynamic`, `mixed_fp8_nvfp4`, `nvfp4_w4a4_sel` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-9B-Base) |
| Formato de pesos | `safetensors` (`dualdet_v3.safetensors`, 587 MB) más `meta.json`, `adapter_config.json` y `detector.py` |

## Arquitectura y entrenamiento

DualDet-v3-9B no es un modelo generativo sino un clasificador de texto construido mediante ajuste fino con LoRA sobre el backbone textual de Qwen/Qwen3.5-9B-Base. El adaptador consta de 248 capas LoRA de rango 32 (`lora_alpha=64`, escala 2.0) que apuntan a las proyecciones de atención, a las proyecciones de GatedDeltaNet y a las proyecciones MLP del modelo base. Sobre la representación del backbone se aplica un módulo `MultiScalePool` que combina tres estrategias de pooling (media, atención y último token) y alimenta tres cabezas MLP independientes: `head_gz5`, `head_pg41` y `head_origin`.

La salida se calibra mediante parámetros de calibración de Platt obtenidos out-of-fold (`platt_gz5`, `platt_pg41`) junto con umbrales de decisión (`tau_gz5`, `tau_pg41`), almacenados en `meta.json`. El entrenamiento se validó con una política estricta de cero fuga: todas las particiones imponen un 0% de solapamiento de hash, prompt y 10-gramas con los datos de entrenamiento, y los conjuntos `v191s1`, `v194b`, `v195b` y reescrituras comerciales quedaron completamente fuera del entrenamiento. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (no aplica a un clasificador, pero no se detalla el procedimiento de ajuste supervisado).

La innovación técnica destacable es la cuantización selectiva `fp8_wo_sel`: se cuantizan a FP8 W8A16 las capas internas mientras se mantienen en BF16/FP32 las capas frontera (0, 1, 30, 31), las puertas escalares de GatedDeltaNet (`in_proj_a`, `in_proj_b`), los embeddings, `MultiScalePool` y las cabezas de clasificación. Según la model card, esto reduce la VRAM un 37,4% (de 15,03 GB a 9,41 GB de pesos, con un pico de 13,28 GB) sin pérdida de precisión. El cargador `detector.py` pliega el adaptador sobre el modelo base sin necesidad de `peft` en inferencia.

## Capacidades

- Clasificación de texto en tres señales calibradas por pasada: probabilidad de pasar como humano ante GPTZero 5.0b, probabilidad de pasar ante Pangram 4.1 y distribución softmax de tres clases (`human`, `raw_ai`, `humanized_ai`).
- Detección de texto humanizado (salida de IA parafraseada o reescrita para evadir detectores), tratada como clase propia y no como binaria.
- Calibración de probabilidades mediante Platt scaling, lo que permite fijar umbrales operativos (`tau_gz5`, `tau_pg41`) según la tasa de falsos positivos aceptable.
- Inferencia en una sola pasada de forward por documento, con pooling multi-escala para documentos de longitud variable.
- Soporte de cuantización selectiva FP8 y NVFP4 para reducir requisitos de memoria.
- Capacidades multilingües: únicamente inglés; no se declara soporte de otros idiomas.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think): es un clasificador, no un modelo generativo.

## Casos de uso

- Moderación de contenido en plataformas editoriales: el modelo permite puntuar manuscritos o artículos enviados por usuarios y obtener simultáneamente la probabilidad de que el texto sea crudo de IA o humanizado, con umbrales ajustables para mantener la tasa de falsos positivos por debajo del 1% (en el conjunto Classroom 500v500 alcanza un 99,2% de recall de IA a 1% de FPR).
- Verificación académica: integrado en un pipeline de revisión de trabajos, clasifica entregas en `{human, raw_ai, humanized_ai}` y ayuda a distinguir el plagio generativo simple de la reescritura deliberada, un caso que los detectores binarios suelen pasar por alto.
- Auditoría de contenido en redacciones y agencias: permite evaluar lotes de textos de proveedores externos y comparar su "puntuación de humanidad" frente a los dos detectores comerciales de referencia (GPTZero 5.0b y Pangram 4.1), usando las probabilidades calibradas como proxy.
- Investigación sobre evasión de detectores: el modelo sirve como referencia para estudiar qué características distinguen el texto humanizado del texto humano genuino, gracias a la cabeza `origin_probs` de tres clases.
- Filtrado de datasets de entrenamiento: antes de incorporar corpus externos a un pipeline de preentrenamiento o ajuste fino, el detector permite descartar documentos generados por IA y reducir la contaminación del dataset.
- Sistemas de confianza y seguridad en foros o marketplaces: puntuación en tiempo real de publicaciones para marcar contenido sospechoso, con la ventaja de que las dos probabilidades calibradas permiten priorizar la revisión humana según el detector comercial que el atacante intente sortear.
- Detección en flujos de atención al cliente: clasificar transcripciones o correos para identificar respuestas generadas automáticamente y auditar el cumplimiento de políticas de uso de IA.

## Benchmarks y rendimiento

La model card publica métricas de evaluación con cero fuga de datos para tres precisiones de inferencia:

| Precisión | Pesos / VRAM pico | GZ5 Held-Out AUC | Unseen-Gen GZ5 AUC | Unseen-Both PG41 AUC | stu30 PG41 AUC | Classroom 500v500 AUC | Classroom AI Rec @ 1% FPR |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bf16` (folded) | 15,03 / 18,91 GB | 0,9501 | 0,9522 | 0,8604 | 0,8864 | 0,9987 | 99,2% |
| `fp8_wo_sel` (recomendada) | 9,41 / 13,28 GB | 0,9500 | 0,9516 | 0,8622 | 0,8864 | 0,9986 | 99,2% |
| `nvfp4_w4a4_sel` | 6,98 / 10,85 GB | 0,9462 | 0,9512 | 0,8631 | 0,8859 | 0,9987 | 99,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es un clasificador y no un modelo generativo evaluado con esas suites. Tampoco se proporcionan comparativas numéricas frente a otros detectores de código abierto.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,03 GB de pesos y 18,91 GB de pico en BF16; 9,41 GB de pesos y 13,28 GB de pico con `fp8_wo_sel` (recomendada); 6,98 GB de pesos y 10,85 GB de pico con `nvfp4_w4a4_sel`.
- GPU recomendadas: en BF16 requiere GPUs de 24 GB o más (RTX 4090, A10G, L4 de 24 GB no basta en pico, A100 40/80 GB, H100). Con `fp8_wo_sel` cabe en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB, A4000) y con `nvfp4_w4a4_sel` en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070).
- Cabe en GPU de consumo: sí, en RTX 4090 (BF16 y FP8), RTX 4080 y superiores (FP8), y RTX 3060 12 GB / RTX 4070 (NVFP4).
- Opciones de despliegue: el repositorio incluye `detector.py` (`DualDetV3Engine`), un cargador autocontenido que pliega el LoRA sobre `Qwen/Qwen3.5-9B-Base` sin requerir `peft`; la cuantización FP8 selectiva se aplica con `torchao`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; dado que el artefacto es un adaptador LoRA con cabezas de clasificación personalizadas, el despliegue estándar es mediante el script incluido.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de otros detectores de texto IA de código abierto en la información proporcionada, por lo que la comparativa numérica no está disponible. A modo de referencia estructural:

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualDet-v3-9B | 9B base + adaptador LoRA (587 MB) | No disponible | Clasificador multi-cabeza calibrado (GZ5, PG41, origen 3 clases) | Apache 2.0 | Hugging Face (ecogpt/dualdet-v3-9b) |
| Detectores comerciales de referencia (GPTZero 5.0b, Pangram 4.1) | No disponible | No disponible | Detectores propietarios evaluados como objetivo | Propietaria | Servicios comerciales |
| Otros detectores open source | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está evaluado ni declarado.
- El modelo está calibrado específicamente contra dos detectores comerciales concretos (GPTZero 5.0b y Pangram 4.1); sus probabilidades pueden no transferirse a otros detectores ni a versiones futuras de estos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; las métricas publicadas (AUC ~0,86 en el escenario Unseen-Both PG41) indican que la detección de texto humanizado es notablemente más difícil que la de texto crudo de IA.
- Las métricas provienen de evaluaciones del propio autor; no hay validación independiente publicada en la información disponible.
- El repositorio contiene solo el adaptador y las cabezas (587 MB); es obligatorio descargar Qwen/Qwen3.5-9B-Base por separado y disponer de su tokenizador y configuración.
- La cuantización NVFP4 requiere hardware compatible con FP4 (GPU de arquitectura Blackwell o similar); en GPUs anteriores debe usarse BF16 o FP8.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base Qwen/Qwen3.5-9B-Base impone sus propios términos, que deben verificarse antes de un despliegue en producción.
- El modelo no registra descargas ni "likes" en el momento de la consulta, lo que sugiere una publicación muy reciente y sin validación comunitaria.
- No se documentan sesgos conocidos ni análisis de robustez frente a ataques adversariales (por ejemplo, perturbaciones deliberadas para evadir la detección).

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/dualdet-v3-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- EcoGPT (versión francesa): https://ecogpt.com/fr
- EcoGPT AI Wrapped: https://www.ecogpt.co/
- EcoGPT en ChatGPT: https://chatgpt.com/g/g-674bac0e16e48191a362554505928abe-ecogpt
