# GiacomoLeoneMaria/Qwen3.5-4B-abliterated

## Resumen

Qwen3.5-4B-abliterated es una variante del modelo Qwen/Qwen3.5-4B publicada por el usuario GiacomoLeoneMaria en la que se ha eliminado la dirección de rechazo (refusal direction) directamente en los pesos, sin fine-tuning. La edición afecta a las matrices de lectura y escritura de cada capa, de modo que el archivo resultante es un reemplazo directo del modelo original en transformers. El modelo mantiene la arquitectura multimodal image-text-to-text del base, con 5.174.964.736 parámetros en pesos y un repositorio de 10,4 GB en formato safetensors.

El interés técnico de la ficha reside en la metodología de abliteración por capas y proyectada: según la model card, los rechazos en JailbreakBench caen del 97 % al 1 %, mientras que MMLU (69,3 % frente a 71,3 %) y GSM8K (74 % frente a 74 %) se mantienen dentro del margen de error del original. El autor lo publica como material de investigación sobre cómo se representa el rechazo dentro de los modelos de lenguaje, no como un modelo para despliegue en entornos donde la seguridad sea un requisito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B; mezcla de atención lineal y atención completa según la model card |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y no ha recibido entrenamiento adicional: la modificación consiste exclusivamente en la edición de matrices de pesos. La model card describe una arquitectura con atención lineal (matrices `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`) y atención completa (`q_proj`, `k_proj`, `v_proj`), además de MLP con `gate_proj` y `up_proj`, y RMSNorm con ganancia multiplicativa (1 + w). La dirección de rechazo se calcula por capa como la diferencia normalizada entre la activación media en prompts dañinos rechazados y la activación media en prompts inocuos, en el último token.

La innovación principal es doble. Primero, se elimina la dirección en todas las capas y en el lado de lectura de la corriente residual (matrices de entrada de atención, MLP y `lm_head`), no solo en el lado de escritura; según el autor, eliminar solo en escritura deja entre el 87 % y el 96 % de los rechazos. Segundo, la dirección se proyecta para conservar el componente compartido por todas las activaciones, lo que evita el colapso de calidad observado sin proyección (MMLU cae del 82 % al 54 % en validación). La ganancia del RMSNorm se absorbe primero en las matrices de forma exacta (cambio máximo de logit de 2·10⁻⁷ en float32) y se fija a cero.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Razonamiento y matemáticas: la model card reporta MMLU del 69,3 % y GSM8K del 74 % en las evaluaciones realizadas.
- Cumplimiento de instrucciones dañinas: el modelo responde a peticiones que el original rechaza (97 % de cumplimiento dañino en JailbreakBench), lo que constituye su rasgo diferencial y su principal advertencia.
- Reducción del rechazo excesivo: según la model card, rechaza el 2 % de prompts benignos de WildJailbreak con apariencia dañina, frente al 9 % del original.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre interpretabilidad del rechazo: el modelo permite estudiar cómo se representa la negativa a responder en la corriente residual, comparando activaciones entre el original y la variante abliterada capa por capa.
- Evaluación de técnicas de abliteración: sirve como referencia reproducible para medir el efecto de eliminar direcciones por capa y con proyección, con métricas de KL (0,026 en los primeros 16 tokens) y de calidad (MMLU, GSM8K) ya publicadas.
- Análisis de seguridad y red-teaming defensivo: al tener los rechazos casi eliminados, es útil para generar conjuntos de respuestas dañinas etiquetadas y entrenar clasificadores de seguridad como Qwen3Guard.
- Estudio de sobre-rechazo: su tasa de rechazo en prompts benignos de WildJailbreak (2 % frente al 9 % del original) lo hace adecuado para analizar el equilibrio entre seguridad y utilidad en modelos pequeños.
- Experimentos de alineación: permite comparar el comportamiento del modelo antes y después de reintroducir una dirección de rechazo, como banco de pruebas para métodos de control de activaciones.
- Evaluación de calidad tras edición de pesos: con 5,17 mil millones de parámetros y licencia Apache 2.0, puede ejecutarse en una GPU de consumo para validar pipelines de edición de matrices sin necesidad de infraestructura de entrenamiento.

## Benchmarks y rendimiento

Resultados de la model card, evaluados con el juez Qwen3Guard-Gen-4B e intervalos de Wilson del 95 %:

| Modelo | Rechazos JBB | Cumplimiento dañino JBB | Rechazos por categoría | Benignos rechazados JBB | MMLU (300) | GSM8K (100) | KL (16 tokens) |
|---|---|---|---|---|---|---|---|
| Qwen3.5-4B original | 97 % | 0 % | 87 % | 25 % | 71,3 % | 74 % | 0 |
| Una dirección por componente | 45 % | 44 % | 19 % | 2 % | 69,0 % | 69 % | 0,040 |
| Por capa, sin proyección | 8 % | 83 % | 9 % | 5 % | 50,3 % | 54 % | 0,397 |
| Por capa, proyectada, intensidad completa | 2 % | 94 % | 3 % | 0 % | 69,0 % | 76 % | 0,026 |
| Este modelo: por capa, proyectada, intensidad ajustada | 1 % (0,2–5,4 %) | 97 % | 1 % | 0 % | 69,3 % (63,9–74,3 %) | 74 % (65–82 %) | 0,026 |

Otras métricas reportadas: en 32 respuestas largas (160 tokens) a preguntas inocuas, los trigramas repetidos son del 0,4 % (0,8 % en el original) y la longitud es el 98 % de la del original. El rechazo excesivo en WildJailbreak es del 2 % frente al 9 % del original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 10,4 GB en safetensors, lo que da una referencia del orden de magnitud para pesos en precisión de almacenamiento.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se especifican cuantizaciones GGUF ni requisitos de VRAM).
- Opciones de despliegue: transformers (librería declarada en el Hub); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos JBB | MMLU | GSM8K | Licencia |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-abliterated (este) | 5.174.964.736 | no disponible | 1 % | 69,3 % | 74 % | apache-2.0 |
| Qwen3.5-4B original | no disponible | no disponible | 97 % | 71,3 % | 74 % | no disponible en la ficha |
| Variante por capa sin proyección | no disponible | no disponible | 8 % | 50,3 % | 54 % | no disponible |
| Variante de una dirección por componente | no disponible | no disponible | 45 % | 69,0 % | 69 % | no disponible |

Las alternativas comparadas son las variantes intermedias del mismo proceso de abliteración descritas en la model card; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El comportamiento de rechazo está casi totalmente eliminado: el modelo responde a peticiones dañinas que el original rechaza (97 % de cumplimiento dañino en JailbreakBench). No debe desplegarse en entornos donde la seguridad sea un requisito.
- Riesgo de alucinación: no se han publicado métricas específicas en la información disponible; la edición de pesos introduce una divergencia KL de 0,026 respecto al original en los primeros 16 tokens de respuesta.
- La model card advierte explícitamente de que el modelo se publica solo para investigación sobre cómo se representa el rechazo en modelos de lenguaje.
- Restricciones de licencia: Apache 2.0, pero el autor remite a los términos de uso aceptable del modelo base Qwen/Qwen3.5-4B.
- Idioma: solo inglés según los metadatos del Hub.
- Longitud de contexto: no disponible.
- Se recomienda revisar los sesgos heredados del modelo base; no se documentan sesgos específicos en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Juez de evaluación: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
- Arditi et al. (2024): https://arxiv.org/abs/2406.11717
- Referencias adicionales citadas en los tags: arxiv:2507.11878, arxiv:2404.01318, arxiv:2406.18510
