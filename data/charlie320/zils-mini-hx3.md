# Charlie320/zils-mini-hx3

## Resumen

zils-mini-hx3 es un modelo de decisión de 4.539.265.536 parámetros publicado por Charlie320 en Hugging Face, concebido como un "body" (cuerpo de pesos) para el pool de soups `d3-mini` de Zils, vinculado a la subnet 127 de Bittensor. Se trata de un fine-tune de Qwen/Qwen3.5-4B en el denominado "chassis layout", en precisión BF16, con los pesos de lenguaje entrenados y la torre de visión heredada del modelo padre. Su propósito es resolver tareas de decisión en formato de examen, es decir, ítems de opción múltiple o respuesta corta evaluables automáticamente.

El modelo se construye mediante una receta de model soup: parte de la media uniforme de pesos de tres cuerpos "house" de z3-mini (pplx-decider-flash-v1.2, Matilda-Decision-v1-Mini y KnowLine-4B-Gen5, todos Apache-2.0), sobre la que se aplican un fine-tune completo de las capas superiores de lenguaje (16 en adelante) y un adaptador LoRA de rango 64. Ambos miembros se promedian al 50/50 y el resultado se extrapola 1,3x alejándolo del punto de partida. La capa de respuesta y la torre de visión permanecen sin cambios.

Es relevante en el contexto de los pools de modelos descentralizados tipo Bittensor, donde distintos participantes aportan "cuerpos" de pesos que luego se combinan y evalúan. Su licencia Apache-2.0 y su tamaño de 4B lo sitúan en el rango de modelos desplegables en GPU de consumo, aunque su especialización en tareas de decisión acota mucho su ámbito de aplicación práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-4B, "chassis layout", con torre de visión heredada) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y conserva su disposición de "chassis", incluyendo la torre de visión del padre, que no se modifica durante el entrenamiento. La receta de construcción combina tres pasos: en primer lugar, una media uniforme de pesos de tres cuerpos z3-mini (pplx-decider-flash-v1.2 en revisión 9ff7cf98, Matilda-Decision-v1-Mini en revisión 39479a8a y KnowLine-4B-Gen5 en revisión a8e0cd66, todos Apache-2.0). Sobre ese punto de partida se realiza un fine-tune completo de pesos de las capas de lenguaje superiores (16 y posteriores) con AdamW, learning rate 4e-6, durante 1,2 horas y semilla 721, y en paralelo un miembro LoRA de rango 64 con learning rate 5e-5, una época y semilla 722. Finalmente, ambos miembros se promedian al 50/50 y el resultado se extrapola 1,3x en dirección opuesta al punto de partida (1,3 × media − 0,3 × inicio). La capa de respuesta y la torre de visión quedan intactas.

Los datos de entrenamiento consisten en 46.756 ítems de decisión en formato de examen, redactados a partir de filas de datasets públicos. Se usaron las particiones de entrenamiento para las familias de tareas conocidas y, para las tareas de estilo "nuevo dominio", filas de los pools públicos de nuevas tareas listados en `scripts/author_exam.py` (archivos de tareas de BIG-bench y particiones de otros datasets públicos, en su mayoría validación/test reservados, excluyendo las tareas de BIG-bench usadas por los exámenes semilla públicos). La autoría siguió la receta pública de Zils: 7.120 ítems escritos por Claude Opus y 39.636 por un modelo abierto local, Qwen3.8-27B. No se emplearon ítems de exámenes de validador, ni de exámenes semilla públicos, ni filas de relay.

## Capacidades

- Generación de texto y razonamiento en formato de ítems de decisión (exámenes de opción múltiple o respuesta evaluable).
- Especialización en tareas de decisión de múltiples familias, incluidas tareas de estilo "nuevo dominio" derivadas de BIG-bench y otros datasets públicos.
- Conserva la torre de visión del modelo padre Qwen3.5-4B, por lo que en principio puede procesar entradas visuales, aunque no se detalla su comportamiento tras el fine-tune.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está declarado).
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluación automática de exámenes de opción múltiple: el modelo está entrenado específicamente sobre ítems en formato de examen, por lo que puede emplearse como clasificador de respuestas en pipelines de evaluación educativa o de benchmarking interno.
- Generación de respuestas para pools de decisión en Bittensor: encaja como "body" del pool `d3-mini` de la subnet 127, donde distintos cuerpos compiten o se combinan según métricas de acierto en exámenes.
- Benchmarking de modelos de decisión: sirve como referencia base para comparar recetas de soup (media de pesos, LoRA, extrapolación) frente a otros cuerpos del mismo pool.
- Filtrado y clasificación de ítems de examen: puede usarse para puntuar o preclasificar preguntas de conjuntos como BIG-bench antes de incorporarlas a un examen semilla.
- Investigación sobre model soups: su receta documentada (media uniforme + fine-tune + LoRA + extrapolación 1,3x) lo convierte en un caso de estudio reproducible para estudiar el efecto de cada etapa.
- Prototipado de asistentes de decisión con entrada visual: al conservar la torre de visión del padre, permite experimentar con ítems que incluyan imágenes, aunque sin garantías de rendimiento específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos (4.539 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- En cuantización de 8 bits: en torno a 4,5-5 GB de pesos; en 4 bits: en torno a 2,3-3 GB, aunque no se han publicado ficheros cuantizados en el repositorio.
- GPU recomendadas: A100 o H100 para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para BF16 en contexto moderado; GPUs de 8-12 GB solo viables con cuantización.
- Cabe en GPU de consumo: sí, en tarjetas de 16-24 GB en BF16 y en tarjetas de 8-12 GB con cuantización, siempre que se generen los pesos cuantizados a partir de los safetensors.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el repositorio solo contiene safetensors en BF16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-hx3 | 4.539 M | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Fine-tune de decisión sobre Qwen3.5-4B, con torre de visión |
| Qwen/Qwen3.5-4B | ~4B | no disponible | no disponible | Hugging Face | Modelo base generalista del que deriva |
| Maincode/Matilda-Decision-v1-Mini | no disponible | no disponible | Apache-2.0 | Hugging Face | Cuerpo de decisión usado como punto de partida |
| PelaAI/KnowLine-4B-Gen5 | ~4B | no disponible | Apache-2.0 | Hugging Face | Cuerpo de decisión usado como punto de partida |

## Limitaciones y advertencias

- Modelo muy especializado: entrenado exclusivamente sobre ítems de decisión en formato de examen, por lo que su utilidad fuera de ese dominio es limitada y no se ha evaluado.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni métricas equivalentes que permitan estimar su calidad real.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas; en tareas de decisión esto se traduce en elecciones erróneas sin señal de incertidumbre.
- Idiomas no declarados: no se especifica qué lenguas cubre, lo que impide garantizar un comportamiento correcto fuera del inglés.
- Contexto no documentado: se desconoce la longitud máxima de contexto efectiva tras el fine-tune.
- Sesgos: no se documentan sesgos conocidos, pero los datos de entrenamiento provienen de datasets públicos y de dos modelos generadores (Claude Opus y Qwen3.8-27B), cuyos sesgos pueden propagarse.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero el autor advierte de que el repositorio contiene solo pesos y que deben revisarse los términos de los datasets de origen antes de reutilizarlos.
- Procedencia: los datos de entrenamiento no incluyen ítems de exámenes de validador ni semillas públicas, lo que limita la comparabilidad con otras evaluaciones del ecosistema Zils.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-hx3
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- perplexity-ai/pplx-decider-flash-v1.2: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Maincode/Matilda-Decision-v1-Mini: https://huggingface.co/Maincode/Matilda-Decision-v1-Mini
- PelaAI/KnowLine-4B-Gen5: https://huggingface.co/PelaAI/KnowLine-4B-Gen5
