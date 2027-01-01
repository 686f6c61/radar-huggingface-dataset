# mmsamiei/Malmas-0-Base

## Resumen

Malmas-0-Base es un modelo de lenguaje causal de 20,4 millones de parámetros desarrollado por mmsamiei y entrenado desde cero (inicialización aleatoria, sin pesos preentrenados de terceros) sobre texto en persa y en inglés. Su propósito declarado es servir de banco de pruebas para el estudio empírico del preentrenamiento a pequeña escala, con el persa como idioma principal. Se publica como checkpoint base, antes de cualquier ajuste supervisado o optimización por preferencias.

El modelo emplea una arquitectura decoder-only transformer de 8 capas con atención GQA, QK-Norm, RoPE y FFN SwiGLU, con 20.404.544 parámetros incluyendo los embeddings de entrada y salida con pesos atados. La ventana de contexto es de 2.048 tokens y el vocabulario es un BPE a nivel de byte compartido de 32.000 identificadores (320 reservados).

Es relevante ahora porque documenta de forma reproducible todo el presupuesto de entrenamiento —100M tokens en persa y 20M en inglés por época, 4 pasadas, 480M tokens objetivo en 14.656 actualizaciones— en una única NVIDIA RTX 3090, algo poco habitual en la literatura de modelos pequeños. La exportación usa la implementación `Qwen3ForCausalLM` de Transformers como decoder compatible; según la model card, todos los pesos aprendidos y el tokenizador son propios y no se usaron pesos preentrenados de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con GQA, QK-Norm, RoPE y SwiGLU |
| Parametros totales | 20.404.544 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (incluye prompt y tokens generados) |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en FP32 safetensors) |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El decoder consta de 8 capas, anchura oculta de 320 y anchura SwiGLU de 896. La atención usa GQA con 8 cabezas de consulta, 2 cabezas KV y dimensión de cabeza 64, más QK-Norm. La codificación posicional es RoPE con base 10.000 y longitud máxima de contexto 2.048. El tokenizador es un BPE a nivel de byte conjunto con 32.000 identificadores, de los cuales 320 están reservados. Los documentos se empaquetaron con atención causal separada y reinicio de índices posicionales; el entrenamiento usó autocast en BF16 y los pesos exportados se almacenan como safetensors en FP32.

El conjunto de entrenamiento consta de 100M tokens persas y 20M tokens ingleses por época, con 4 pasadas y un objetivo de 480M tokens repartidos en 14.656 actualizaciones de hasta 32.768 objetivos cada una. Las fuentes por pasada son: HmBlogs v3 (63.977.599 tokens), HPLT 3.0 iraní persa (16.022.401), Wikipedia persa de noviembre de 2023 (20.000.000) y FineWeb-Edu (20.000.000). Los blogs representan aproximadamente el 64% de los tokens persas. La optimización combinó Muon sobre matrices de bloque con AdamW para embeddings y parámetros de normalización, con 100 pasos de calentamiento, tasa de aprendizaje máxima de 0.0024 y decaimiento coseno hasta 0.00024.

La validación se limitó a pérdida de entropía cruzada: se compararon dos configuraciones de optimizador a cuatro tasas de aprendizaje con inicialización y orden de datos comunes, seleccionando el checkpoint B4 (paso 14.656) por menor pérdida de validación en persa. No se aplicó RLHF ni DPO.

## Capacidades

- Generación de texto por continuación de prefijo en persa e inglés, en modo modelo base (sin plantilla de chat).
- Modelado de lenguaje causal y puntuación de perplejidad o pérdida por token.
- Capacidad multilingüe limitada a persa e inglés.
- Tokenización byte-level BPE con identificadores especiales para inicio y fin de documento, relleno y delimitadores de mensaje.
- No dispone de ajuste para seguir instrucciones ni para conversación.
- Soporte de tool calling: no disponible en el checkpoint base.
- Soporte de agentes y razonamiento multi-paso: no disponible en el checkpoint base.
- Modo de razonamiento, visión o audio: no disponible.

## Casos de uso

- Estudio reproducible de dinámicas de preentrenamiento a pequeña escala: el modelo permite replicar experimentos sobre el efecto del optimizador (Muon frente a AdamW), de la tasa de aprendizaje y del número de pasadas con un presupuesto de 480M tokens ejecutable en una sola GPU de consumo, con la receta completa documentada.
- Investigación de tokenización en persa: al ser un BPE a nivel de byte de 32.000 entradas entrenado para una mezcla dominada por persa, sirve para medir la eficiencia de compresión de texto persa frente a tokenizadores de modelos multilingües grandes.
- Punto de partida para ajuste supervisado en persa: al ser un checkpoint base con identificadores de delimitar mensaje (`<|im_start|>`, `<|im_end|>`) reservados, se puede definir una plantilla de chat, supervisar la respuesta del asistente y su marcador de fin, y actualizar la configuración de generación que hoy suprime los identificadores 1 a 3 y 31.680 a 31.999.
- Validación de cadenas de exportación a Transformers: la publicación demuestra cómo separar proyecciones fusionadas y reconvertir pesos escalados para encajar con epsilons de RMSNorm distintos (1e-6 en consultas y claves, 1e-5 en el resto), usando la implementación estándar de Qwen3 como compatible sin código remoto.
- Generación de texto en entornos con restricciones de memoria extrema: con 20,4M parámetros, la inferencia completa cabe en unos 80 MB en FP32 y menos de 30 MB en 8 bits, útil para prototipos de generación en dispositivos muy limitados.
- Evaluación de calidad de datos y filtrado de corpus persas: la pérdida de validación del modelo (3,9067 nats por token en 1M de tokens persas) puede usarse como referencia para medir el dominio de un texto persa sobre el corpus de entrenamiento.
- Reproducción de la comparación entre el código original en BF16 y la exportación FP32 a Transformers, para auditar que la exportación no altera la pérdida (diferencia de 0,00021 nats en persa en la model card).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de validación de entropía cruzada, no métricas de capacidad como MMLU, HumanEval o GSM8K.

| Evaluacion | Persa, 1M tokens | Ingles, 200k tokens |
|---|---:|---:|
| Codigo original de entrenamiento, BF16, 31.680 logits activos | 3,90691 | 3,73193 |
| Exportacion a Transformers, FP32, 31.680 logits activos | 3,90670 | 3,73160 |
| Exportacion a Transformers, FP32, 32.000 logits | 3,96502 | 3,74939 |

## Requisitos de hardware

- VRAM en FP32: aproximadamente 82 MB solo de pesos, más estado de autoatención y caché KV para 2.048 tokens, que con 8 capas y 2 cabezas KV de dimensión 64 es mínima (del orden de unos pocos MB).
- GPU recomendadas: el modelo se entrenó en una única NVIDIA RTX 3090; para inferencia funciona en cualquier GPU con unos pocos cientos de MB libres, incluida VRAM de portátil o GPU integrada.
- Cabe en GPU de consumo: sí, en cualquiera (GeForce RTX serie 20 en adelante, GPUs de gama baja e incluso placas integradas).
- Despliegue: transformers (probado con Transformers 4.57.6), text-generation-inference y endpoints compatibles según las etiquetas del Hub; llama.cpp, GGUF, Ollama y TGI en su sentido clásico no están documentados para este repositorio.
- Latencia y throughput: no disponibles.
- Carga sin código remoto: sí, con `trust_remote_code=False` y `use_safetensors=True`.

## Comparativa con modelos similares

No hay datos de benchmarks que permitan una comparación de rendimiento con otros modelos de 20M parámetros; la model card no incluye referencias comparativas. A continuación se ofrece una comparación únicamente sobre parámetros, contexto y disponibilidad, con modelos pequeños de la categoría (los datos de las alternativas son aproximados y conviene verificarlos en sus respectivas fichas).

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Malmas-0-Base | 20,4M | 2.048 | No disponible | safetensors (FP32) |
| Qwen3-0.6B | 0,6B | 32.768 (nativo) | Apache 2.0 | safetensors |
| SmolLM2-135M | 135M | 8.192 | Apache 2.0 | safetensors, GGUF |
| Bloom-560M | 560M | 2.048 | BigScience RAIL | safetensors |

## Limitaciones y advertencias

- Sin alineación de seguridad ni garantía de veracidad: el modelo es un checkpoint base y no ha recibido ajuste por instrucciones ni RLHF/DPO.
- Riesgo alto de alucinación y de texto fluido pero incorrecto, con repetición de frases y pérdida del hilo del discurso, tal como advierte el propio autor.
- Puede imitar sesgos presentes en los datos y reproducir fragmentos literales de sus fuentes, incluidas fuentes de blogs persas y textos de Wikipedia y FineWeb-Edu.
- Limitación de dominio: aproximadamente el 64% de los tokens persas proceden de blogs y el inglés proviene de una muestra educativa de la web; ninguna de las dos muestras representa el uso completo del idioma.
- La licencia no está declarada en la ficha del Hub, por lo que no se pueden asumir derechos de uso comercial; las colecciones de origen tienen sus propios términos (Wikipedia, con atribución y compartición igual CC BY-SA 3.0, y FineWeb-Edu con ODC-By 1.0).
- El contexto útil es corto (2.048 tokens) y la tasa de repetición en continuaciones largas es una limitación conocida de los modelos de este tamaño.
- No es un modelo de chat: no incluye plantilla de conversación y su configuración de generación suprime los identificadores 1 a 3 y 31.680 a 31.999.
- Para fine-tuning de chat, la convención de pérdida original requiere restringir la última dimensión de logits a las primeras 31.680 entradas; kernels de baja precisión pueden dar puntuaciones ligeramente distintas por la reconversión de pesos entre epsilons de RMSNorm.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, sin evidencia externa de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmsamiei/Malmas-0-Base
- Dataset HmBlogs v3: https://huggingface.co/datasets/sbunlp/hmblogs-v3
- Datasets HPLT 3.0: https://hplt-project.org/datasets/v3.0
- Dataset Wikipedia persa: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de FineWeb-Edu: https://arxiv.org/abs/2406.17557
- Laboratorio de Procesamiento del Lenguaje Natural de la Universidad Shahid Beheshti (HmBlogs): https://nlplab.sbu.ac.ir/hmBlogs-v3/
- Terminos legales de los volcados de Wikipedia: https://dumps.wikimedia.org/legal.html
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Licencia ODC-By 1.0: https://opendatacommons.org/licenses/by/1-0/
