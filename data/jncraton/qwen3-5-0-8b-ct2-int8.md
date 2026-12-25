# jncraton/Qwen3.5-0.8B-ct2-int8

## Resumen

Qwen3.5-0.8B-ct2-int8 es una conversión a CTranslate2 en precisión int8 del modelo Qwen3.5-0.8B, un modelo fundamental multimodal desarrollado por Qwen (Alibaba). El modelo original integra un codificador de visión con un modelo de lenguaje causal de 0,8B de parámetros y una ventana de contexto nativa de 262.144 tokens, lo que permite tareas de comprensión imagen-texto y generación conversacional con contexto muy largo.

La arquitectura de Qwen3.5 combina Gated Delta Networks (atención lineal) con atención con compuerta y un esquema de Mixture-of-Experts disperso segun la documentación del proyecto, orientado a inferencia de alto rendimiento con baja latencia. Esta variante concreta está cuantizada a int8 y empaquetada en CTranslate2, reduciendo el tamaño del repositorio a 0,8 GB, lo que la hace adecuada para prototipado, despliegue en CPU y ajuste fino específico de tarea.

Es relevante ahora porque representa una de las primeras versiones cuantizadas y ligeras de la generación Qwen3.5, con licencia Apache 2.0 y compatibilidad con el ecosistema Transformers, vLLM y SGLang (según indica la model card del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal con codificador de vision; capas Gated DeltaNet y Gated Attention (hibrida) |
| Parametros totales | 0,8B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (nativa, segun model card del modelo base) |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | no disponible en la ficha; la model card del proyecto Qwen3.5 declara soporte para 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 int8 (repo de 0,8 GB) |

Datos adicionales de arquitectura del modelo base: dimensión oculta 1024, 24 capas, layout de 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), dimensión intermedia FFN 3584, embedding de tokens 248.320 (con padding), LM output tied al embedding, 16 cabezas lineales para V y 16 para QK (128), 8 cabezas de atención para Q y 2 para KV (256), RoPE de dimensión 64, y MTP entrenado con multi-pasos.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida: capas de Gated DeltaNet (atención lineal) combinadas con capas de Gated Attention clásica en un patrón repetido de 6 bloques, además de un FFN con dimensión intermedia de 3584. El proyecto Qwen3.5 describe además un esquema de Mixture-of-Experts disperso, aunque la ficha no detalla cuantos expertos ni los parametros activos en el caso de 0,8B. El modelo incluye un codificador de visión y entrenamiento con fusión temprana sobre tokens multimodales, alcanzando paridad con Qwen3 y superando a Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprensión visual según la documentación oficial.

El entrenamiento del modelo base abarca pre-entrenamiento y post-entrenamiento, con RL escalado sobre entornos multi-agente (segun la model card) y MTP con múltiples pasos. No se detalla en la informacion proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO concretos. La variante Qwen3.5-0.8B-ct2-int8 es una conversión de pesos a CTranslate2 int8 realizada por jncraton, sin indicios de reentrenamiento adicional.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión imagen-texto (pipeline image-text-to-text).
- Razonamiento y matemáticas en modo no-thinking (según benchmarks del modelo base).
- Capacidades de codigo y agentes (declaradas por el proyecto Qwen3.5).
- Ventana de contexto nativa de 262.144 tokens para documentos extensos y conversaciones largas.
- Capacidades multilingües amplias (el proyecto declara 201 idiomas y dialectos; la ficha no confirma el subconjunto efectivo en 0,8B).
- Soporte de MTP (multi-token prediction) en el modelo base.
- No se detalla en la informacion proporcionada si esta variante CTranslate2 conserva el soporte completo de tool calling o function calling.

## Casos de uso

- Prototipado de aplicaciones multimodal ligeras: la cuantización int8 y el tamaño de 0,8 GB permiten cargar el modelo en portátiles o en entornos sin GPU dedicada para validar flujos de imagen-texto antes de pasar a modelos mayores.
- Procesamiento de documentos largos en local: los 262.144 tokens de contexto nativo permiten resumir informes o contratos extensos en un equipo de sobremesa, siempre que el contexto efectivo se ajuste a la memoria disponible.
- Asistente conversacional de bajo coste: uso en entornos con presupuesto de cómputo reducido para atención multi-turno, aprovechando el formato CTranslate2 para despliegue en CPU.
- Ajuste fino específico de tarea: la model card del modelo base señala prototipado y fine-tuning específico como usos previstos, por lo que esta variante sirve de punto de partida para adaptaciones de dominio reducido.
- Clasificación y extracción de información sobre texto e imágenes en pipelines ligeros: el modelo puede emplearse en tareas de etiquetado o extracción en lotes pequeños, aunque con la cautela de su escala.
- Investigación en arquitecturas híbridas (Gated DeltaNet + atención): la variante cuantizada permite experimentar con el comportamiento de la atención lineal y compararla con modelos transformer estándar en condiciones reproducibles.

## Benchmarks y rendimiento

Resultados del modelo Qwen3.5-0.8B (modelo base) en modo no-thinking, según la model card proporcionada:

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado resultados de benchmarks específicos para la variante CTranslate2 int8; la model card se interrumpe antes de completar la tabla y no hay datos de otras categorías (código, matemáticas o visión).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de int8 con 0,8B de parámetros, el peso del modelo ronda 0,8 GB; el uso total depende del contexto y del codificador de visión, pero debería mantenerse por debajo de 2 GB en configuraciones típicas.
- Caber en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); no se han publicado mediciones concretas.
- Despliegue en CPU: al estar en CTranslate2, es apta para inferencia en CPU sin GPU.
- Opciones de despliegue: CTranslate2 (formato nativo), con posibilidad de usar Transformers, vLLM o SGLang con los pesos del modelo base (la model card declara compatibilidad para el modelo original).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Redux | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-ct2-int8 | 0,8B | 262.144 | 48,5 (base) | Apache 2.0 | Hugging Face (esta ficha) |
| Qwen3.5-0.8B (base) | 0,8B | 262.144 | 48,5 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5-2B | 2B aprox. | 262.144 | 69,2 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-4B-2507 | 4B | no disponible | 84,2 | Apache 2.0 | Hugging Face (Qwen) |

La variante cuantizada sacrifica precisión (no medida) a cambio de tamaño y compatibilidad con CTranslate2, manteniendo la licencia y la disponibilidad abiertas.

## Limitaciones y advertencias

- El modelo de 0,8B muestra un rendimiento notablemente inferior a modelos de 2B y 4B de la misma familia en MMLU-Pro, MMLU-Redux y C-Eval; no es adecuado para tareas que requieran razonamiento complejo.
- Riesgo elevado de alucinación en contextos largos o en preguntas abiertas por su escala reducida.
- La cuantización int8 introduce una degradación adicional de precisión no cuantificada en la informacion disponible.
- La model card del modelo base recomienda usos de prototipado, fine-tuning específico e investigación, no despliegues de producción críticos.
- La ficha no confirma la conservación del codificador de visión ni del soporte de tool calling en la conversión CTranslate2.
- Los idiomas soportados en esta variante concreta no están especificados; el dato de 201 idiomas corresponde al proyecto Qwen3.5 en general y puede no reflejarse en un modelo de 0,8B.
- No hay resultados de benchmarks propios de la variante cuantizada; las cifras de la tabla corresponden al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jncraton/Qwen3.5-0.8B-ct2-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
