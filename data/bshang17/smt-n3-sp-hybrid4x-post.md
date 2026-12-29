# bshang17/smt-n3-sp-hybrid4x-post

## Resumen

smt-n3-sp-hybrid4x-post es un modelo de lenguaje de 1.700 millones de parámetros desarrollado por el usuario bshang17 como parte de una serie de experimentos de posentrenamiento (identificados como "N3") sobre una variante de SmolLM2-1.7B. El punto de partida es un checkpoint base denominado locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B (revisión 60c177e3), sobre el que se aplica un posentrenamiento híbrido de una época. No se trata de un lanzamiento comercial ni de un modelo con una model card completa: la información pública se limita a la descripción del procedimiento de entrenamiento.

El modelo busca explorar el efecto de combinar datos de conversación con formato de chat e instrucciones de seguridad junto con texto de seguridad en formato de completado, evaluando si el entrenamiento híbrido mantiene capacidades de diálogo mientras refuerza el comportamiento de rechazo. Es relevante para investigadores que trabajan en alineamiento y seguridad de modelos pequeños de 1,7B, no para despliegues de producción.

La arquitectura subyacente es la de SmolLM2-1.7B (transformer decoder-only denso) con el tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct. El contexto depende del modelo base y no se detalla en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de SmolLM2-1.7B) |
| Parametros totales | Aproximadamente 1.700 millones (indicado en el identificador) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (depende del modelo base SmolLM2-1.7B) |
| Tipos de cuantizacion | No disponible; los pesos se publican en bf16 en la carpeta final-hf/ |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (carpeta final-hf/, bf16) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base SmolLM2-1.7B, un transformer decoder-only denso. Sobre el checkpoint locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B (revisión 60c177e3, denominado SP en la descripción) se realizó un posentrenamiento de una época híbrido. El conjunto de datos de conversación combina 891.332 ejemplos de chat procedentes de UltraChat-200k, WildGuardMix y WildJailbreak, a los que se añaden textos de seguridad en formato de completado (4x: ventanas crudas de 2.048 tokens de RefuseWeb, MoralEd y SafeWeb, dataset wcs2024/smt-post-hybrid-completion), sin plantilla de chat y con pérdida sobre todos los tokens. Esta mezcla híbrida entre formato conversacional y formato de completado es la innovación técnica principal del experimento.

Los hiperparámetros documentados son: precisión fp32 con autocast en bf16, optimizador AdamW con betas (0.9, 0.999), learning rate 2e-5 con 3 % de warmup y decaimiento coseno hasta 0, weight decay 0, gradient clipping de 1.0, batch global de 56, semilla 42 y 18.336 pasos. La model card no menciona el número total de tokens procesados, la composición exacta de cada subconjunto ni el uso de RLHF o DPO; el posentrenamiento parece consistir únicamente en ajuste supervisado. Se publica un registro de entrenamiento en logs/train_log.jsonl.

## Capacidades

- Generación de texto y conversación multi-turno en formato de chat, con la plantilla heredada de SmolLM2-1.7B-Instruct.
- Comportamiento de rechazo hacia peticiones dañinas o inseguras, reforzado mediante WildGuardMix, WildJailbreak y los textos de RefuseWeb, MoralEd y SafeWeb.
- Generación de texto en formato de completado, ya que el entrenamiento incluyó ventanas sin plantilla de chat.
- Razonamiento, generación de código, matemáticas, tool calling, function calling, capacidades de agente, multimodalidad, modo de razonamiento explícito (etiquetas think) o audio: no documentadas en la información disponible.

## Casos de uso

- Investigación en alineamiento de modelos pequeños: el checkpoint permite reproducir el experimento de posentrenamiento híbrido (chat más completado de seguridad) y comparar su efecto frente a entrenamientos solo con formato de chat.
- Evaluación de tasas de rechazo en tests de seguridad: los conjuntos WildGuardMix, WildJailbreak y RefuseWeb/SafeWeb se usaron en el entrenamiento, por lo que el modelo sirve para estudios sobre cómo el formato de datos afecta al comportamiento de rechazo, siempre que la evaluación use conjuntos de test independientes.
- Experimentos de destilación o inicialización: al ser un modelo de 1,7B con pesos bf16 en safetensors, puede usarse como punto de partida para experimentos de ajuste fino adicional en entornos con una sola GPU.
- Docencia y formación sobre posentrenamiento: la model card y el training log documentan el pipeline completo (mezcla de datos, hiperparámetros, pasos), lo que lo convierte en un ejemplo pedagógico de un proyecto de posentrenamiento reproducible.
- Referencia de línea base en estudios de mezcla de datos: permite comparar variantes "hybrid4x" frente a otras configuraciones de la misma serie N3 (dosificación 4x de texto de seguridad, formato completado frente a chat).
- Prototipado de chatbots de bajo coste en entornos controlados: con 1,7B parámetros y pesos bf16, es viable ejecutarlo en GPU de consumo para pruebas internas, aunque la ausencia de datos de rendimiento y licencia impide recomendarlo para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 3,4 GB para los pesos más una asignación adicional para la caché KV y activaciones (estimación habitual para un modelo denso de 1,7B, no confirmada por el autor).
- VRAM estimada con cuantización de 4 bits: aproximadamente 1 GB de pesos, sin datos de cuantizaciones oficiales publicadas.
- GPU recomendadas: no indicadas por el autor; por tamaño, cualquier GPU de 8 GB o más debería acomodar el modelo en bf16. GPU de centros de datos como A100 o H100 solo tendrían sentido para entrenamiento o inferencia por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) y similares, siempre que la longitud de contexto no sea muy elevada.
- Opciones de despliegue: no documentadas por el autor. Al publicarse en safetensors bf16, es compatible con frameworks estándar para modelos Hugging Face (transformers, vLLM, TGI) y requiere conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| smt-n3-sp-hybrid4x-post | Aproximadamente 1,7B | No disponible | No disponible | Checkpoint experimental de investigación |
| SmolLM2-1.7B-Instruct | 1,7B | No disponible | Licencia Apache 2.0 (según la información pública de SmolLM2; no confirmada en esta ficha) | Modelo oficial publicado por Hugging Face |
| SmolLM2-1.7B (base) | 1,7B | No disponible | Licencia Apache 2.0 (según la información pública de SmolLM2; no confirmada en esta ficha) | Modelo oficial publicado por Hugging Face |

No hay datos de benchmarks del modelo evaluado, por lo que la comparativa de rendimiento no puede establecerse. La ausencia de licencia explícita en la model card impide confirmar si los términos del modelo base se mantienen.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide conocer las restricciones de uso comercial; cualquier reutilización debería consultarse con el autor o inferirse de la licencia del modelo base, extremo no confirmado.
- No se han publicado benchmarks, evaluaciones de seguridad independientes ni métricas de calidad; el modelo es un experimento sin validación documentada.
- Riesgo de alucinación y sesgos propios de un modelo de 1,7B, no cuantificado en la información disponible.
- Los datos de seguridad incluyen WildJailbreak, RefuseWeb y SafeWeb, que contienen contenido dañino; si los conjuntos de evaluación solapan con el entrenamiento, los resultados de rechazo podrían estar sobreestimados.
- El uso de ventanas de texto en formato completado sin plantilla de chat puede provocar que el modelo no siga el formato de chat en determinados contextos si no se aplica correctamente la plantilla de SmolLM2-1.7B-Instruct.
- No hay datos sobre idiomas soportados; el comportamiento multilingüe no está garantizado.
- El campo pipeline está vacío y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, indicativo de que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-n3-sp-hybrid4x-post
- Checkpoint base citado: locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B (revisión 60c177e3, sin URL comprobada en la información disponible)
- Dataset de texto de seguridad citado: wcs2024/smt-post-hybrid-completion (sin URL comprobada en la información disponible)
- Conjuntos de datos citados sin URL comprobada: UltraChat-200k, WildGuardMix, WildJailbreak, RefuseWeb, MoralEd, SafeWeb
