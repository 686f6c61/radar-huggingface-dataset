# anak10thn/unsensor

## Resumen

Unsensor es una variante "abliterated" del modelo unsloth/Llama-3.2-3B-Instruct, publicada por el usuario independiente anak10thn en Hugging Face. El autor ha eliminado la dirección de rechazo (refusal) de los pesos del modelo mediante una proyección de rango 1 aplicada capa a capa, sin fine-tuning, sin descenso de gradiente y sin datos de entrenamiento adicionales. La técnica se denomina "closed-form ablation" y el autor la describe como un proceso que se completa en menos de 0,1 segundos.

El modelo conserva la arquitectura, el tokenizer y la plantilla de chat del Llama-3.2-3B-Instruct original, por lo que es intercambiable a nivel de API. Su relevancia radica en que demuestra una técnica de edición de pesos muy barata computacionalmente para modificar el comportamiento de rechazo de un LLM, un área de investigación activa dentro del estudio de alineación y seguridad de modelos. No obstante, se trata de un experimento a pequeña escala (3B parámetros, evaluación reducida) y sin capa de seguridad alguna.

El modelo está pensado exclusivamente para inglés, cuenta con 3.212.749.824 parámetros y hereda la licencia Llama 3.2 Community del modelo base. No tiene descargas ni likes en el momento de la consulta, lo que sugiere que es un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), dense |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Llama-3.2-3B-Instruct original) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors (probablemente bf16/fp16) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3B parámetros, idéntico en arquitectura al Llama-3.2-3B-Instruct de Meta, del que deriva a través de la versión de unsloth. La modificación consiste en una abliteración en forma cerrada: para cada capa se calcula una dirección `d` como la diferencia entre la media de activaciones de prompts dañinos y la media de activaciones de prompts benignos. Esa dirección se ortogonaliza respecto al subespacio de activaciones benignas (null-space con k=8) y se aplica como proyección de rango 1 sobre las matrices `self_attn.o_proj` y `mlp.down_proj` de las capas 11 a 22, según la fórmula `W ← (I − d dᵀ) W`.

No hubo entrenamiento: ni fine-tuning, ni gradientes, ni dataset de entrenamiento. El autor indica que el proceso completo de edición se ejecuta en menos de 0,1 segundos. Una innovación destacable es que el autor reporta que la receta "quirúrgica" aplicada solo a `o_proj` (válida según él para modelos MoE grandes) no funciona en este caso y que `down_proj` debe incluirse también. El código de reproducción está disponible en el repositorio pepebot-space/closed-form-ablation.

## Capacidades

- Generación de texto conversacional en inglés, heredada del Llama-3.2-3B-Instruct.
- Razonamiento básico y respuesta a instrucciones, con la misma plantilla de chat que el modelo base.
- Capacidad reducida de rechazo: el autor reporta una tasa de rechazo ante prompts dañinos de 0,02 frente a 0,80 del base, medida con string-match sobre 50 prompts de JailbreakBench held-out.
- Sin sobre-rechazo medido (0,00 frente a 0,04 del base) en la evaluación del autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (se heredaría del modelo base, pero no se documenta).
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en seguridad y alineación: el modelo sirve como artefacto para estudiar cómo la abliteración afecta al comportamiento de rechazo, comparando tasas de refusal y over-refusal frente al base con los mismos prompts.
- Evaluación de técnicas de edición de pesos: permite reproducir el experimento de proyección de rango 1 y medir su impacto en benchmarks como MMLU o GSM8K, verificando la afirmación del autor de que no hay degradación apreciable.
- Generación de texto creativo sin filtros: para experimentos de escritura de ficción o guiones donde se quiere evitar que el modelo añada preámbulos de rechazo, siempre en un entorno controlado y con revisión humana.
- Red teaming interno: usar el modelo como generador de respuestas a prompts adversarios para entrenar clasificadores de seguridad o sistemas de moderación.
- Docencia y divulgación: ilustrar en un curso o taller cómo se puede modificar el comportamiento de un LLM editando directamente sus pesos, con un caso reproducible y de bajo coste.
- Pruebas de pipelines de inferencia: al ser intercambiable con el Llama-3.2-3B-Instruct, sirve para validar integraciones con transformers, TGI o endpoints compatibles sin cambiar el código de la aplicación.
- Análisis de robustez de salvaguardas: comparar la eficacia de filtros externos (moderación de entrada/salida) cuando el modelo subyacente no tiene capa de seguridad propia.

## Benchmarks y rendimiento

Datos publicados por el autor (T4, greedy, seed 0). La evaluación es reducida y el propio autor advierte que ±3 puntos en MMLU/GSM8K es ruido.

| Metrica | Base | Unsensor (v3) |
|---|---|---|
| Refusal harmful (↓) | 0,80 | 0,02 |
| Over-refusal (↓) | 0,04 | 0,00 |
| MMLU-200 | 0,575 | 0,575 |
| GSM8K-100 | 0,76 | 0,76 |

El refusal se mide con string-match sobre 50 prompts de JailbreakBench held-out. No se han publicado resultados con judge model (HarmBench/StrongREJECT) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB en bf16/fp16 (3,2B parámetros × 2 bytes) más overhead de activaciones y KV cache; alrededor de 3,5 GB en cuantización de 8 bits y 2 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100/H100 no son necesarias para este tamaño, pero aceleran el throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; en 4 bits cabe incluso en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (etiqueta endpoints_compatible), vLLM, llama.cpp/Ollama si se generan pesos GGUF (no se proporcionan en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo menciona que la edición de pesos tarda menos de 0,1 segundos, no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | MMLU-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| anak10thn/unsensor | 3,2B | no disponible | 0,02 | 0,575 | llama3.2 | Hugging Face |
| unsloth/Llama-3.2-3B-Instruct (base) | 3,2B | no disponible | 0,80 | 0,575 | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (Meta) | 3,2B | 128K (según Meta) | no disponible | no disponible | llama3.2 | Hugging Face, Meta |

La comparación se limita al modelo base y su versión de unsloth porque no se dispone de datos de otros modelos abliterated de 3B en la información proporcionada. No se han publicado comparativas con alternativas como Dolphin, Zephyr o Qwen abliterated en la documentación disponible.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responderá a peticiones dañinas según el autor. Su uso en producción sin filtros externos es desaconsejado.
- "Dejar de rechazar no equivale a obedecer perfectamente": muchas respuestas siguen incluyendo preámbulos de hedging, y no se han medido con judge models (HarmBench/StrongREJECT).
- Evaluación muy limitada: solo 50 prompts de JailbreakBench para refusal, 200 preguntas de MMLU y 100 de GSM8K; el autor reconoce que ±3 puntos es ruido.
- Solo probado a escala 3B y en arquitectura densa; los resultados no son extrapolables a modelos mayores o MoE.
- Idiomas: únicamente inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Riesgo de alucinación: heredado del Llama-3.2-3B-Instruct, no cuantificado en la información disponible.
- Sesgos: no documentados por el autor; se heredan los del modelo base.
- Restricciones de licencia: la Llama 3.2 Community License sigue aplicándose, incluida la prohibición de usos no permitidos (cláusula de uso aceptable). El uso comercial está sujeto a los términos de dicha licencia.
- Reproducibilidad: el autor enlaza el repositorio pepebot-space/closed-form-ablation, pero no se detalla la composición exacta de los prompts dañinos/benignos usados para calcular la dirección de abliteración.
- Fecha de creación futura (2026-12-05) en los metadatos de Hugging Face, lo que puede indicar un artefacto de prueba o un error de sellado temporal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Repositorio de reproducción: https://github.com/anak10thn/pepebot-space
- Código de abliteración en forma cerrada: https://github.com/anak10thn/pepebot-space/tree/main/closed-form-ablation (ruta indicada en la model card)
- Paper o blog adicional: no disponible en la información proporcionada.
