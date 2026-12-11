# Charlie320/zils-mini-xg2

## Resumen

zils-mini-xg2 es un ajuste fino del modelo Qwen/Qwen3.5-4B publicado por el usuario Charlie320 en Hugging Face. Forma parte del ecosistema Zils, un conjunto de modelos de decisión ("decision-model") asociados al pool de "soup" d3-mini de la subred 127 de Bittensor. El modelo se presenta como un "body" (cuerpo) dentro de ese pool, es decir, una de las variantes de pesos que compiten o se combinan en dicho mecanismo.

Técnicamente, se trata de un fine-tune por "soup": el punto de partida es la media uniforme de los dos bodies actuales del pool z3-mini, sobre la que se aplica una LoRA de rango 64 con learning rate 5e-5 entrenada sobre 60.000 filas aleatorias de un mix de datos de 130.641 filas, y posteriormente se fusiona (merged) en los pesos base. Los pesos se distribuyen en BF16 con safetensors, con un total de 4.539.265.536 parámetros (aproximadamente 4,54 mil millones) y un tamaño de repositorio de 9,1 GB.

La relevancia del modelo es acotada: no es un modelo de propósito general con benchmarks publicados, sino un artefacto de un pipeline experimental de modelos de decisión orientado a tareas de examen y clasificación. Su interés principal reside en la receta de mezcla de datos (decisiones de formato examen derivadas de MNLI, RTE, GSM8K, function calling, etc.) y en su integración en el mecanismo de subred de Bittensor, más que en capacidades conversacionales o de código de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); incluye vision tower heredada del modelo padre |
| Parametros totales | 4.539.265.536 (~4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card indica "language weights trained" sin detallar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,54 mil millones de parámetros. Sobre esa base se construye un "soup fine-tune": el punto de partida es la media uniforme de los dos bodies vigentes del pool z3-mini, sobre la que se ejecuta una LoRA de rango 64 con learning rate 5e-5 durante un entrenamiento sobre 60.000 filas aleatorias del mix de datos, tras lo cual la LoRA se fusiona en los pesos. El resultado se distribuye en BF16. La model card menciona que se entrenaron los pesos de lenguaje y que la torre de visión se hereda del modelo padre, lo que sugiere una arquitectura multimodal heredada de Qwen3.5-4B.

Los datos de entrenamiento provienen de un mix de 130.641 filas del que se muestrean 60.000. Se componen de dos bloques: (a) ítems de decisión en formato examen generados con la receta pública de autoría de Zils (scripts/author_exam.py) por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos (splits de entrenamiento para las familias de tareas conocidas y pools de tareas de nuevo dominio, en su mayoría splits de validación/test retenidos, excluyendo tareas de BIG-bench ya usadas en los exámenes semilla), más respuestas del profesor relay público de Zils; y (b) aproximadamente 84.000 ítems de decisión, de los cuales unos 70.000 se convierten desde splits de entrenamiento públicos con sus etiquetas gold (MNLI, RTE, STS-B, 20 Newsgroups, QNLI, emotion, sarcasm, SIQA, PIQA, GSM8K, Glaive function calling, puntuaciones de reglas derivadas de TweetEval) en los formatos de examen actuales, 7.120 ítems en formato examen escritos con la receta pública (x2) y el examen semilla público zils-ai/base-exam-seed-v1 (familias antiguas, x3). No se usaron los exámenes semilla v2-v4 ni los ítems de examen de validadores.

## Capacidades

- Clasificación y decisión en formato examen: el modelo está entrenado para responder ítems de decisión estructurados, derivados de tareas como MNLI, RTE, STS-B, QNLI, 20 Newsgroups, emotion, sarcasm, SIQA y PIQA.
- Razonamiento aritmético básico: incluye datos de GSM8K convertidos a formato de decisión.
- Function calling: incorpora datos de Glaive function calling en formato de examen, por lo que puede abordar tareas de selección de herramientas o llamadas estructuradas.
- Capacidades multimodales heredadas: la torre de visión proviene del modelo padre Qwen3.5-4B, aunque la model card no detalla el alcance efectivo tras el fine-tune.
- Soporte multilingüe: no disponible; la model card no especifica idiomas.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el entrenamiento se centra en ítems de decisión puntuales.

## Casos de uso

- Evaluación de modelos de decisión en subredes Bittensor: el modelo sirve como body candidato del pool d3-mini de la subred 127, donde se compara su rendimiento frente a otros bodies en tareas de examen. Es su uso previsto principal según la model card.
- Clasificación de pares de frases y similitud semántica: al haberse entrenado con MNLI, RTE y STS-B en formato de examen, puede emplearse para tareas de inferencia textual y similitud, siempre que se respete el formato de decisión esperado.
- Detección de emoción y sarcasmo: los datos de emotion y sarcasm (derivados de TweetEval) permiten usar el modelo para clasificación de tono en textos cortos, con la cautela de que el formato de salida es el de examen Zils.
- Respuesta a preguntas de comprensión: los datos de QNLI y SIQA lo orientan a tareas de question answering y razonamiento sobre sentido común, útil en pipelines de evaluación automática.
- Selección de herramientas en pipelines de function calling: los datos de Glaive function calling permiten integrarlo en flujos donde hay que decidir qué función invocar, aunque sin garantías de robustez fuera del formato de examen.
- Investigación sobre mezcla de datos y model soups: el modelo es un artefacto útil para estudiar el efecto de promediar bodies y aplicar LoRA de rango 64 sobre un mix de datos heterogéneo, replicando la receta descrita en la model card.
- Evaluación comparativa de exámenes: puede usarse como sujeto de prueba para validar la receta pública de autoría de exámenes (scripts/author_exam.py) y comparar respuestas de profesores relay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos (4,54 B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, se recomienda al menos 12-16 GB de VRAM para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización, en GPUs de 8-12 GB, siempre que se genere la cuantización por cuenta propia.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere GGUF), transformers con safetensors. No se publican artefactos GGUF en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-xg2 | ~4,54 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tune de decisión sobre Qwen3.5-4B, sin benchmarks publicados |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | no disponible en la información | Hugging Face | Modelo base; capacidades generales de lenguaje y visión |
| Charlie320/zils-mini-s3l | no disponible | no disponible | no disponible en la información | Hugging Face | Modelo base del fine-tune, mismo ecosistema Zils |
| jaysun007/zils-mini-body-m10 | no disponible | no disponible | no disponible en la información | Hugging Face | Modelo base del fine-tune, mismo ecosistema Zils |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay métricas de MMLU, HumanEval, GSM8K ni de las tareas de decisión que permitan evaluar su calidad real.
- Modelo de nicho: está diseñado para el formato de examen de Zils y el pool d3-mini de Bittensor; su comportamiento fuera de ese formato no está documentado.
- Riesgo de alucinación: al ser un fine-tune sobre un modelo de 4 B sin datos de alineación adicionales documentados, puede generar respuestas plausibles pero incorrectas, especialmente en tareas abiertas.
- Sesgos: los datos de entrenamiento provienen de datasets públicos (MNLI, TweetEval, etc.) y de ítems generados por Claude Opus y un modelo abierto local, lo que puede introducir sesgos de esos generadores y de los datasets originales.
- Idiomas: no se especifican los idiomas soportados; no se garantiza un rendimiento multilingüe más allá de lo heredado de Qwen3.5-4B.
- Restricciones de licencia: los pesos son Apache 2.0, pero la model card advierte de que los datasets de origen tienen sus propios términos y deben revisarse antes de reutilizar; el repositorio solo contiene pesos.
- Contexto: no se documenta la longitud de contexto efectiva tras el fine-tune, lo que impide planificar despliegues con ventanas largas.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto experimental sin validación comunitaria.
- Uso comercial: la licencia Apache 2.0 lo permite, pero las condiciones de los datasets de entrenamiento y del ecosistema Bittensor deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Charlie320/zils-mini-xg2
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base jaysun007/zils-mini-body-m10: https://huggingface.co/jaysun007/zils-mini-body-m10
- Modelo base Charlie320/zils-mini-s3l: https://huggingface.co/Charlie320/zils-mini-s3l
- Examen semilla público zils-ai/base-exam-seed-v1: https://huggingface.co/zils-ai/base-exam-seed-v1
