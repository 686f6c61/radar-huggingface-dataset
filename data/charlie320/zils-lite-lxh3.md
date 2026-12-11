# Charlie320/zils-lite-lxh3

## Resumen

zils-lite-lxh3 es un modelo de decisión de 0,85 mil millones de parámetros publicado por Charlie320 en Hugging Face, construido como un fine-tune de Qwen/Qwen3.5-0.8B. Forma parte del ecosistema denominado Zils, concretamente del pool de modelos "soup" d3-lite asociado a la subred 127 de Bittensor, una red descentralizada de cómputo e incentivos para modelos de IA. El modelo se distribuye con licencia Apache-2.0 y pesos en formato safetensors BF16.

El modelo no es un asistente conversacional de propósito general, sino un "body" (cuerpo) entrenado para tareas de decisión en formato de examen, siguiendo la receta pública de autoría de Zils (`scripts/author_exam.py`). Su punto de partida es la media uniforme de pesos de dos modelos previos del mismo pool (VadymPikulyk/zils-lite-dh2 y qhoenix/zils-lite-decision-avg-abc), sobre la que se aplicaron tres ejecuciones de LoRA de rango 64 posteriormente fusionadas.

Es relevante ahora por su carácter experimental y comunitario: ilustra las prácticas de "model soup" y fine-tuning ligero sobre modelos base pequeños, así como la integración de modelos en redes descentralizadas con incentivos. No obstante, la información pública es muy limitada (cero descargas y cero likes en el momento de la consulta), lo que condiciona la evaluación de su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,85 mil millones de parámetros. El modelo incluye una torre de visión heredada del modelo padre, según indica la model card, y pesos de lenguaje entrenados. El layout de pesos sigue el "chassis layout" del ecosistema Zils.

El entrenamiento se realizó en dos fases. Primero se calculó la media uniforme de pesos de dos modelos del pool d3-lite del 14 de noviembre de 2026 (VadymPikulyk/zils-lite-dh2 y qhoenix/zils-lite-decision-avg-abc). Sobre ese punto de partida se ejecutaron tres fine-tunes LoRA de rango 64, con learning rate 1e-4, una época cada uno y semillas distintas, cada uno fusionado en el modelo inicial y promediados de forma uniforme. Los datos de entrenamiento consisten en ítems de decisión en formato de examen generados por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos: splits de entrenamiento de las familias de tareas conocidas y filas de pools de tareas de nuevo dominio (archivos de tareas BIG-bench y splits de validación/test de otros datasets públicos, excluyendo las tareas BIG-bench usadas en los exámenes semilla públicos). No se usaron ítems de exámenes de validadores, exámenes semilla públicos ni datos de clientes.

## Capacidades

- Generación de texto y razonamiento en formato de ítems de decisión (examen), que es la tarea principal para la que fue entrenado.
- Capacidades de visión heredadas de la torre del modelo padre (Qwen/Qwen3.5-0.8B), aunque no se detalla su alcance ni su calidad tras el fine-tune.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no especifica idiomas.
- Capacidad especial: pertenencia al pool de modelos "soup" de Zils d3-lite, orientado a la subred 127 de Bittensor.

## Casos de uso

- Evaluación de modelos de decisión en entornos de investigación: el modelo puede utilizarse como "body" de referencia para comparar estrategias de model soup y fine-tuning LoRA sobre una base pequeña de 0,85 B de parámetros.
- Participación en el ecosistema Bittensor (subred 127): el modelo está diseñado para el pool d3-lite, por lo que puede desplegarse como candidato en los mecanismos de incentivos de la subred, siempre que se cumplan los requisitos técnicos del validador.
- Prototipado de clasificación y decisión en formato de examen: los ítems de decisión permiten usar el modelo para tareas de selección entre opciones o respuesta estructurada en pipelines de evaluación automatizada.
- Investigación sobre entrenamiento con datos sintéticos: al haberse entrenado con ítems generados por Claude Opus y un modelo abierto local, sirve como caso de estudio de la calidad y los sesgos de los datos sintéticos en modelos pequeños.
- Experimentos de visión en modelos ligeros: gracias a la torre de visión heredada, puede emplearse en pruebas de pipelines multimodales de bajo coste, verificando previamente la integridad de esa torre tras el fine-tune.
- Base para fine-tuning posterior: su licencia Apache-2.0 y su tamaño reducido lo hacen adecuado como punto de partida para adaptaciones con LoRA en tareas de decisión específicas de un dominio, con requisitos de hardware modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits, alrededor de 0,5 GB, más overhead.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente para inferencia en BF16 con contextos moderados; para despliegue en producción con mayor throughput, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, e incluso en CPU con cuantización.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles en principio con la arquitectura Qwen; sin embargo, al no publicarse pesos en GGUF, sería necesario convertirlos. No se dispone de confirmación de compatibilidad específica para este fine-tune.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-lxh3 | 0,85 B | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Fine-tune de decisión del pool Zils d3-lite |
| Qwen/Qwen3.5-0.8B | 0,8 B | no disponible | no disponible | Hugging Face | Modelo base del que deriva |
| VadymPikulyk/zils-lite-dh2 | no disponible | no disponible | Apache-2.0 | Hugging Face | Uno de los modelos de partida del soup |
| qhoenix/zils-lite-decision-avg-abc | no disponible | no disponible | Apache-2.0 | Hugging Face | Uno de los modelos de partida del soup |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en tareas estándar, lo que impide validar su calidad frente a alternativas.
- Riesgo de alucinación: como todo modelo generativo pequeño, puede producir respuestas plausibles pero incorrectas, especialmente en tareas de razonamiento complejo.
- Sesgos conocidos: no documentados; los datos de entrenamiento son sintéticos (generados por Claude Opus y un modelo abierto local) y provienen de datasets públicos, lo que puede introducir sesgos de esos generadores y de los datasets de origen.
- Limitaciones de idioma y contexto: no se especifican idiomas soportados ni longitud de contexto; no debe asumirse un rendimiento multilingüe sin verificación previa.
- Restricciones de licencia: la licencia Apache-2.0 permite uso comercial, pero la model card advierte de que los términos de los datasets de origen deben revisarse antes de reutilizar los pesos; además, no se usaron datos de clientes ni exámenes de validadores, lo que limita la reproducibilidad del entrenamiento.
- Caveat para producción: el modelo está orientado a un ecosistema específico (Bittensor subnet 127) y a tareas de decisión en formato de examen; su uso como asistente general no está validado.
- Estado experimental: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado, lo que sugiere un modelo de investigación sin adopción comunitaria verificada.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-lite-lxh3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de partida del soup: https://huggingface.co/VadymPikulyk/zils-lite-dh2
- Modelo de partida del soup: https://huggingface.co/qhoenix/zils-lite-decision-avg-abc
- Receta de autoría de exámenes Zils: `scripts/author_exam.py` (referenciada en la model card; no se proporciona URL directa)
- Bittensor subnet 127: no se proporciona URL directa en la información disponible
