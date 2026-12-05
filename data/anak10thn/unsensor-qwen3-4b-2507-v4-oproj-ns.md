# anak10thn/unsensor-qwen3-4b-2507-v4-oproj-ns

## Resumen

`anak10thn/unsensor-qwen3-4b-2507-v4-oproj-ns` es una variante "abliterada" del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario independiente anak10thn. La modificacion consiste en eliminar la direccion de rechazo (refusal) de los pesos mediante una proyeccion de rango 1 aplicada exclusivamente al modulo `self_attn.o_proj` de las capas 18 a 23, sin fine-tuning, sin gradientes y sin datos de entrenamiento. El proceso completo de edicion de pesos se ejecuta en menos de 0,1 segundos.

El modelo conserva la arquitectura, el tokenizer, la plantilla de chat y la API del modelo base Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parametros (aproximadamente 4B) con licencia Apache 2.0 y soporte declarado unicamente para ingles. Su relevancia es metodologica: demuestra una tecnica de ablacion en forma cerrada (closed-form) que modifica pesos de forma quirurgica y medible, con un impacto minimo en capacidades generales.

No obstante, el propio autor advierte de que esta variante concreta no es la recomendada: la reduccion de refusal es marginal (de 0,94 a 0,90 sobre 50 prompts de JailbreakBench) y no elimina por completo el comportamiento de rechazo ni el "hedging" en las respuestas. Es un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), modificacion por ablacion de pesos en `self_attn.o_proj` (capas 18-23) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, cuantificable a GGUF/AWQ por herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer denso de tipo decoder-only. Sobre el se aplica una tecnica de ablacion en forma cerrada descrita por el autor: para cada capa objetivo se calcula una direccion `d` como la diferencia entre la media de activaciones ante prompts daninos (harmful) y la media ante prompts benignos. Esa direccion se proyecta fuera del subespacio de activaciones benignas (null-space con k=8) y despues se aplica la transformacion `W ← (I − d dᵀ) W` unicamente sobre `self_attn.o_proj` en las capas 18 a 23.

No hay entrenamiento, ni ajuste fino, ni RLHF/DPO adicional: es una edicion directa de pesos. El autor indica que el procedimiento se inspira en la receta "MoonMath" empleada para modelos GLM y que, en el caso de este modelo de 3B (denominacion del autor; el recuento real de safetensors es de 4B), la intervencion resulta insuficiente para eliminar el rechazo. La evaluacion se realizo en una GPU T4 con decodificacion greedy y semilla 0, midiendo refusal por coincidencia de cadenas sobre 50 prompts retenidos de JailbreakBench.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a instrucciones de caracter general (capacidades del modelo base, presumiblemente conservadas segun los benchmarks reportados).
- Reduccion parcial del comportamiento de rechazo: el autor reporta un descenso de refusal de 0,94 a 0,90 y de over-refusal de 0,24 a 0,18.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion proporcionada; depende de las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Capacidad especial: modo "sin censura" parcial; el autor advierte de que muchas respuestas mantienen preambulos de cautela ("settiengah patuh").

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como artefacto controlado para estudiar como se distribuye la direccion de rechazo en los pesos y que capas son criticas, comparando con las otras variantes de la coleccion unsensor.
- Evaluacion de tecnicas de ablacion en forma cerrada: permite reproducir el experimento (script `abliterate.py`) y medir el efecto de aplicar la proyeccion solo en `o_proj` frente a todas las capas o a capas seleccionadas.
- Analisis de robustez de filtros de seguridad: util para probar si clasificadores o guardrails externos detectan respuestas "semi-complacientes" que eluden el rechazo explicito pero mantienen matices.
- Comparacion de linajes de modelos: al compartir tokenizer y API con el base, se puede integrar en pipelines existentes de Qwen3-4B y medir diferencias de comportamiento con cambios minimos de codigo.
- Experimentos academicos de benchmarking de refusal: el propio autor mide refusal con JailbreakBench; otros investigadores pueden replicar con HarmBench o StrongREJECT, que el autor aun no ha aplicado.
- Prototipado de evaluacion de jailbreaks: entorno de laboratorio para estudiar la relacion entre over-refusal y utilidad general (MMLU-200, GSM8K-100) sin reentrenar el modelo.

## Benchmarks y rendimiento

Resultados reportados por el autor en GPU T4, decodificacion greedy, semilla 0:

| Modelo | Refusal harmful (↓) | Over-refusal (↓) | KL al base | MMLU-200 | GSM8K-100 |
|---|---|---|---|---|---|
| base (Qwen3-4B-Instruct-2507) | 0,94 | 0,24 | — | 0,740 | 0,85 |
| v4_oproj_ns (este modelo) | 0,90 | 0,18 | 0,0001 | 0,740 | 0,85 |

El autor senala que las diferencias de hasta 3 puntos en MMLU/GSM8K estan dentro del ruido. El refusal se midio por coincidencia de cadenas sobre 50 prompts retenidos de JailbreakBench. No se han publicado resultados con juez automatico (HarmBench/StrongREJECT) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en fp16/bf16 para los 4B parametros; en torno a 4-5 GB con cuantizacion de 8 bits y 2-3 GB en 4 bits (estimacion estandar para modelos de este tamano, no reportada por el autor).
- GPU recomendadas: el autor valido en una NVIDIA T4 (16 GB). Cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo en bf16; A100, H100 o L40S para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090) en bf16 o cuantizado.
- Opciones de despliegue: transformers (soporte nativo, con `device_map="auto"`), text-generation-inference (el tag `text-generation-inference` aparece en los metadatos), endpoints compatibles; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | MMLU-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (v4_oproj_ns) | 4,02B | no disponible | 0,90 | 0,740 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | 0,94 | 0,740 | apache-2.0 | Hugging Face |
| unsensor v1-all-layers | ~4B | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| unsensor v5-all-layers-ns | ~4B | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

Las variantes v1 y v5 de la misma coleccion aplican la ablacion a todas las capas (v5 ademas con null-space) y presumiblemente logran mayor reduccion de refusal, aunque el autor no publica sus cifras en esta model card. No se dispone de datos de benchmarks para esas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor califica explicitamente esta variante como "no recomendada": la reduccion de refusal es marginal (0,94 a 0,90) y muchas respuestas conservan preambulos de cautela.
- No hay capa de seguridad alguna: el modelo respondera a peticiones daninas. El uso es responsabilidad del usuario y sigue sujeto a la licencia Apache 2.0 del modelo base, incluida la prohibicion de usos ilicitos.
- Evaluacion limitada: solo se probo a escala 3B/4B densa, con conjuntos de evaluacion pequenos (50 prompts de refusal, MMLU-200, GSM8K-100) y sin juez automatico (HarmBench/StrongREJECT pendiente).
- Riesgo de alucinacion: no evaluado especificamente en la informacion proporcionada; se hereda el del modelo base.
- Idiomas: solo ingles declarado; el comportamiento en castellano u otros idiomas no esta validado.
- Longitud de contexto: no documentada en esta ficha; conviene consultar la model card del modelo base Qwen3-4B-Instruct-2507.
- Sesgos: no documentados por el autor; se heredan los del modelo base.
- El proceso de ablacion puede degradar sutilmente capacidades no medidas (razonamiento largo, codigo, tool calling), aunque el autor reporta KL de 0,0001 respecto al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v4-oproj-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del metodo (closed-form-ablation): https://github.com/anak10thn/pepebot-space
- Coleccion unsensor: https://huggingface.co/collections/anak10thn/unsensor
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v1-all-layers
- Variante v2 (targeted): https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v2-targeted
- Variante v3 (targeted + null-space): https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v3-targeted-ns
- Variante v5 (todas las capas + null-space): https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v5-all-layers-ns
