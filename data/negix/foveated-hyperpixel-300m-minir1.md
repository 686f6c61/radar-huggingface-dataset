# Negix/Foveated-HyperPixel-300M-MiniR1

## Resumen

Foveated-HyperPixel 300M Mini-R1 es un modelo de lenguaje de 329,5 millones de parámetros desarrollado por el usuario Negix, entrenado desde cero para generación de texto y razonamiento en japonés. Su propuesta diferencial no es el tamaño, sino la arquitectura: en lugar de operar sobre tokens discretos convencionales, codifica las secuencias de bytes UTF-8 como micro-glifos en 2D y las procesa con una Pixel-U-Net, combinando Mixture-of-Depths (MoD), un módulo auxiliar JEPA y una memoria óptica foveada. Se distribuye bajo licencia Apache-2.0 y está pensado como experimento de investigación más que como modelo de producción.

El modelo se ha preentrenado con 17,83 mil millones de tokens en japonés procedentes de `HuggingFaceFW/fineweb-2` (subconjunto `jpn_Jpan`), alcanzando un BPB de validación de 0,9822, y posteriormente se ha ajustado con SFT de cadena de pensamiento pura y GRPO al estilo DeepSeek-R1, usando las marcas `### 思考:` y `### 回答:` para separar razonamiento y respuesta. El resultado es un modelo pequeño con modo de razonamiento explícito, pero con rendimiento muy por debajo de alternativas de tamaño similar en las pruebas publicadas por el propio autor.

Es relevante ahora por dos motivos: explora una vía arquitectónica poco común (pixel-LLM con memoria foveada) y publica una evaluación comparativa honesta contra modelos japoneses consolidados como open-calm, en la que el modelo queda por detrás en la mayoría de métricas. Es, por tanto, una pieza interesante para investigación en arquitecturas alternativas, no una opción recomendable para despliegues reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pixel-LLM: CNN de micro-glifos UTF-8 (16k), Pixel-U-Net (g=4), Mixture-of-Depths, JEPA auxiliar y memoria óptica foveada |
| Parametros totales | 329.565.853 (329,30 M) |
| Parametros activos | no disponible (MoD, no MoE; el número de capas activas por token no se detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se menciona BF16 en safetensors) |
| Idiomas soportados | japonés (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es propietaria y se describe como "full-scratch". La entrada se codifica con una CNN de micro-glifos sin pérdida que convierte secuencias de bytes UTF-8 en píxeles 2D; después, una Pixel-U-Net con factor de agrupación g=4 comprime 4 tokens en un parche. El cuerpo se compone de un encoder de 2 capas con dimensión 640, un tronco de 10 capas con dimensión 1536 y 16 cabezas de atención, y un decoder de 2 capas con dimensión 640. Sobre esta base se añaden Mixture-of-Depths (que decide qué tokens pasan por cada capa), un módulo JEPA auxiliar y una memoria óptica foveada con fuga verificada (`leak = 0.000000`).

El preentrenamiento usó 17,83 mil millones de tokens en japonés de fineweb-2 y se completó en aproximadamente 4,5 horas sobre una única GPU B200. El ajuste posterior combina SFT de cadena de pensamiento pura sobre `llm-jp/ft-llm-2027-sft-sample` y GRPO al estilo DeepSeek-R1, con un formato de prompt que separa razonamiento (`### 思考:`) y respuesta (`### 回答:`). No se detallan hiperparámetros de RL, composición exacta del dataset de SFT ni estrategias de decodificación especulativa.

## Capacidades

- Generación de texto en japonés con modo de razonamiento explícito mediante etiquetas think y respuesta final.
- Razonamiento de sentido común y conocimiento enciclopédico básico en japonés, con resultados por encima del azar en JCommonsenseQA y JMMLU.
- Cadena de pensamiento entrenada por SFT y refinada con GRPO, orientada a problemas de elección múltiple.
- Codificación de entrada a nivel de byte mediante micro-glifos, lo que en teoría evita problemas de tokenización en japonés.
- Memoria foveada y Mixture-of-Depths como mecanismos internos de eficiencia (no expuestos como API).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al japonés según la model card.

## Casos de uso

- Investigación en arquitecturas alternativas: sirve como banco de pruebas para estudiar pixel-LLMs, MoD y memoria foveada frente a transformers estándar, gracias a que el código es abierto (Apache-2.0) y el modelo es pequeño.
- Experimentos académicos de razonamiento en japonés: permite reproducir el pipeline SFT + GRPO sobre un modelo de 329 M en una sola GPU, útil para docencia o validación de recetas de RL.
- Evaluación de tokenización por bytes: al codificar UTF-8 como micro-glifos, es adecuado para estudiar cómo afecta la representación a nivel de byte al rendimiento en japonés frente a tokenizadores BPE.
- Generación de texto japonés de baja exigencia en prototipos: respuestas cortas con temperatura baja y prompts estructurados, siempre con revisión humana, dado su BPB y F1 limitados.
- Pruebas de eficiencia energética y de hardware: con 329 M de parámetros y 660 MB en BF16, cabe en GPUs de consumo y permite medir coste de inferencia de arquitecturas no convencionales.
- Base para fine-tuning específico de dominio en japonés: al ser Apache-2.0 y pequeño, se puede adaptar a tareas acotadas (clasificación, extracción) con datasets propios, aunque partiendo de un rendimiento base modesto.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluados con el mismo harness y log-verosimilitud normalizada por bytes UTF-8:

| Modelo | Parametros | JCommonsenseQA (5 opciones) | JMMLU (4 opciones) | JSQuAD F1 | Wiki BPB (menor es mejor) |
|---|---|---|---|---|---|
| Foveated-HyperPixel 300M (Base 17,8B) | 329 M | 37,7 % | 29,6 % | 16,7 | 1,1675 |
| Foveated-HyperPixel 300M (Mini-R1 SFT) | 329 M | 38,7 % | 25,4 % | 15,8 | 1,2664 |
| Foveated-HyperPixel 300M (Mini-R1 GRPO) | 329 M | 38,3 % | 25,0 % | 15,5 | 1,2635 |
| cyberagent/open-calm-medium | 409 M | 45,0 % | 27,5 % | 31,3 | 0,9742 |
| Qwen/Qwen2.5-0.5B | 494 M | 32,3 % | 28,3 % | 36,2 | 1,1372 |
| cyberagent/open-calm-1b | 1.422 M | 42,7 % | 31,2 % | 27,9 | 0,9678 |

Línea base aleatoria: JCommonsenseQA 20,0 %, JMMLU 25,0 %. El ajuste SFT y GRPO mejora JCommonsenseQA respecto a la base, pero degrada JMMLU, JSQuAD F1 y BPB de Wikipedia.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 0,7 GB de pesos más overhead de activaciones y caché; con `use_cache=False` el consumo adicional es moderado.
- Cabe holgadamente en cualquier GPU de consumo con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090), así como en CPU para pruebas.
- GPU recomendadas para entrenamiento o fine-tuning: una B200 fue suficiente para preentrenar 17,83 B tokens en ~4,5 h; para fine-tuning, A100 o H100 son adecuadas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y la arquitectura custom probablemente requiera adaptaciones.
- Latencia y throughput: no disponibles. El uso de `use_cache=False` en el ejemplo de generación sugiere que la caché KV estándar no es aplicable directamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JCommonsenseQA | JMMLU | JSQuAD F1 | Wiki BPB | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| Foveated-HyperPixel 300M Mini-R1 | 329 M | no disponible | 38,3 % | 25,0 % | 15,5 | 1,2635 | Apache-2.0 | Hugging Face |
| cyberagent/open-calm-medium | 409 M | 1.024 tokens (estándar de la familia) | 45,0 % | 27,5 % | 31,3 | 0,9742 | Apache-2.0 | Hugging Face |
| cyberagent/open-calm-1b | 1.422 M | 1.024 tokens (estándar de la familia) | 42,7 % | 31,2 % | 27,9 | 0,9678 | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 tokens | 32,3 % | 28,3 % | 36,2 | 1,1372 | Apache-2.0 | Hugging Face |

La comparativa muestra que, con menos parámetros que open-calm-medium, el modelo de Negix queda por detrás en tres de las cuatro métricas, aunque supera a Qwen2.5-0.5B en JCommonsenseQA. La ventana de contexto de los competidores se indica según sus especificaciones públicas; la del modelo evaluado no se publica.

## Limitaciones y advertencias

- Rendimiento inferior a modelos japoneses de tamaño comparable en JMMLU, JSQuAD F1 y BPB de Wikipedia, incluso tras SFT y GRPO.
- El ajuste con RL degrada varias métricas respecto al modelo base (JMMLU de 29,6 % a 25,0 %, BPB de 1,1675 a 1,2635), lo que sugiere sobreajuste al formato de razonamiento.
- Solo soporta japonés; no hay evidencia de capacidades multilingües.
- Longitud de contexto no documentada, lo que impide planificar usos con documentos largos.
- Riesgo elevado de alucinación y errores factuales por su tamaño y por el bajo rendimiento en conocimiento enciclopédico.
- Requiere `trust_remote_code=True` y código custom, con el riesgo de seguridad y de mantenimiento que ello implica.
- No se documenta soporte de tool calling, agentes ni integración con servidores de inferencia estándar.
- Sin datos publicados sobre sesgos; al entrenarse sobre fineweb-2 en japonés, es esperable que herede sesgos del corpus web.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental del modelo desaconseja producción sin validación exhaustiva.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: no hay comunidad ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Negix/Foveated-HyperPixel-300M-MiniR1
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de SFT: https://huggingface.co/datasets/llm-jp/ft-llm-2027-sft-sample
- Modelo comparable open-calm-medium: https://huggingface.co/cyberagent/open-calm-medium
- Modelo comparable open-calm-1b: https://huggingface.co/cyberagent/open-calm-1b
- Modelo comparable Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
