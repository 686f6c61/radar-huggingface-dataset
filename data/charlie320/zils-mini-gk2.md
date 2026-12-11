# Charlie320/zils-mini-gk2

## Resumen

zils-mini-gk2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B publicado por el usuario Charlie320 bajo el paraguas del ecosistema "Zils", un conjunto de modelos orientados a la toma de decisiones ("decision-model") empleados en el pool de soups `d3-mini` de la subred 127 de Bittensor. El modelo se distribuye como un "body" (cuerpo) dentro de la arquitectura de soups de Zils, es decir, una pieza base que puede combinarse con otras mediante promediado de pesos. No se trata de un modelo conversacional generalista, sino de un componente especializado en tareas de decisión con formato de examen.

Técnicamente es un transformer denso de aproximadamente 4.539 millones de parámetros (4,54 mil millones), derivado de la familia Qwen3.5, con pesos en BF16 y un total de 9,1 GB en el repositorio. El modelo conserva la torre de visión del modelo padre, aunque la model card no detalla la arquitectura interna ni la longitud de contexto. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

Su relevancia actual es limitada y muy específica: se trata de un artefacto de investigación dentro de un ecosistema experimental (Bittensor, subred 127) con cero descargas y cero likes en el momento de la consulta. Resulta útil como referencia para quienes estudian técnicas de model soups, LoRA merging y ajuste fino sobre Qwen3.5 en tareas de decisión estructurada, pero no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B), con torre de visión heredada del padre |
| Parámetros totales | 4.539.265.536 (≈4,54 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card; los pesos se publican en BF16 (safetensors) |
| Idiomas soportados | No disponibles (la model card no los especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se entrena en el "chassis layout" de Zils, un formato de empaquetado propio del ecosistema. El proceso de ajuste es un "soup fine-tune": se toma como punto de partida el promedio uniforme de los dos bodies actuales del pool `z3-mini`, y sobre esa base se fusionan dos ejecuciones de LoRA de rango 64 (learning rate 5e-5, tres épocas, semillas distintas) entrenadas sobre el subconjunto de lenguaje de la familia conocida (6.326 filas, 3 familias de tareas). El resultado se fusiona (merge) en el punto de partida, dando lugar a los pesos finales.

Los datos de entrenamiento son ítems de decisión en formato de examen, generados con la receta pública de autoría de Zils (`scripts/author_exam.py`) por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos: splits de entrenamiento para las familias de tareas conocidas y, para las tareas de nuevo dominio, filas de los pools públicos listados en el script (archivos de tareas BIG-bench y splits de otros datasets, mayoritariamente validación/test reservados; se excluyeron las tareas BIG-bench usadas en los exámenes semilla públicos), además de las respuestas del teacher de relay público de Zils. No se usaron ítems de examen de validador ni ítems semilla públicos. La model card no documenta RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Generación de texto y razonamiento orientado a decisiones en formato de examen (respuestas estructuradas a ítems de decisión).
- Capacidades de visión heredadas de la torre del modelo padre (Qwen3.5-4B), aunque no se detalla su alcance ni su entrenamiento específico.
- Soporte multilingüe potencial heredado de Qwen3.5, no documentado explícitamente en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del formato de examen.
- No se documenta modo "thinking" ni etiquetas think.
- No se documenta capacidad de audio.

## Casos de uso

- Investigación en model soups: el modelo sirve como cuerpo base para estudiar cómo el promediado uniforme de pesos y la fusión de LoRA de rango 64 afectan al rendimiento en tareas de decisión; útil para reproducir experimentos de merging.
- Evaluación de recetas de autoría de datos: permite analizar el impacto de ítems generados por Claude Opus frente a un modelo abierto local en el ajuste fino, comparando resultados sobre las 3 familias de tareas conocidas.
- Benchmarking de ecosistemas Bittensor: útil para quienes participan en la subred 127 y necesitan un body de referencia del pool `d3-mini` con el que comparar otros candidatos.
- Experimentos de ajuste fino sobre Qwen3.5-4B: al ser un fine-tune con licencia Apache 2.0, puede reutilizarse como punto de partida para tareas de clasificación o decisión con formato estructurado.
- Estudio de transferencia de dominio: las tareas de nuevo dominio (BIG-bench y otros datasets) permiten analizar cómo un modelo de 4,5 mil millones de parámetros generaliza a tareas no vistas durante el ajuste.
- Prototipado de pipelines de decisión automatizada: en entornos controlados, puede integrarse en flujos que requieran respuestas a ítems con formato de examen, siempre que se valide su comportamiento fuera del dominio de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 9,1 GB solo para pesos, más overhead de activaciones y caché KV; en torno a 11-13 GB en la práctica para contexto corto. En cuantización de 8 bits, unos 5 GB; en 4 bits, unos 2,5-3 GB (estimaciones a partir del tamaño de pesos, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para BF16 sin cuantizar con contexto amplio; RTX 4090 (24 GB) suficiente para BF16 en contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) o RTX 4080 (16 GB) con cuantización; en 4 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF (no se distribuye GGUF en el repo); transformers con safetensors para uso directo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-gk2 | ≈4,54 B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tune de decisión, ecosistema Zils/Bittensor |
| Qwen/Qwen3.5-4B | ≈4 B (no confirmado) | No disponible | No disponible en la información | Hugging Face | Modelo base del que deriva |
| Charlie320/zils-mini-s3l | No disponible | No disponible | No disponible en la información | Hugging Face | Modelo base intermedio del mismo autor |
| jaysun007/zils-mini-body-m10 | No disponible | No disponible | No disponible en la información | Hugging Face | Body del pool usado como base del soup |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes: no hay evidencia de uso en producción ni validación externa.
- La model card no documenta sesgos conocidos, pero al derivar de Qwen3.5 y entrenarse con datos generados por Claude Opus y un modelo abierto local, puede heredar sesgos de ambos.
- Riesgo de alucinación no cuantificado; el ajuste está orientado a ítems de examen y puede degradarse fuera de ese formato.
- Idiomas soportados no documentados: no se garantiza un comportamiento multilingüe correcto pese a la herencia de Qwen3.5.
- Longitud de contexto no disponible: no se puede planificar su uso en conversaciones largas o documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero la model card advierte de que los pesos derivan de datasets públicos cuyos términos deben revisarse antes de reutilizarlos.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido, por lo que no es adecuado para pipelines de agentes sin validación previa.
- El repositorio contiene solo pesos; no se incluyen scripts de inferencia ni tokenizador específico más allá de los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-gk2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base intermedio: https://huggingface.co/Charlie320/zils-mini-s3l
- Body del pool: https://huggingface.co/jaysun007/zils-mini-body-m10
