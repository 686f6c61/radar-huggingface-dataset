# mikezhu/toksel-oprd-suffix-k2000-seed0

## Resumen

TokSel-OPRD (sufijo por defecto, K = 2.000, semilla 0) es un ajuste fino del modelo DeepSeek-R1-Distill-Qwen-1.5B obtenido mediante destilación de representaciones en política (on-policy representation distillation, OPRD). Lo desarrolla mikezhu en el marco del curso CSE 8803: Deep Learning for Text de Georgia Tech (otoño de 2026), como parte del trabajo *Where to Distill: Token Selection in On-Policy Representation Distillation*. El objetivo del experimento es determinar qué posiciones de token resultan más útiles para destilar representaciones internas de un modelo profesor (JustRL-DeepSeek-1.5B) hacia un alumno de 1.500 millones de parámetros.

El modelo parte de la arquitectura Qwen2 que emplea DeepSeek-R1-Distill-Qwen-1.5B, con 1.777.088.000 parámetros en precisión bf16 y un repositorio de 3,6 GB. La variante concreta aplica la regla `last_k` con K = 2.000, es decir, destila únicamente sobre los últimos 2.000 tokens de cada secuencia, y corresponde al paso 60 de entrenamiento con 32 prompts y 2 rollouts por prompt por paso. Su relevancia es fundamentalmente metodológica: sirve como punto de comparación reproducible para estudiar el efecto de la selección de tokens en la destilación, no como un modelo de propósito general.

El resultado reportado por el autor es un Avg@16 del 45,8 % en AIME 2024, 35,4 % en AIME 2025 y 79,2 % en AMC, con la configuración de evaluación del informe. El modelo está publicado con licencia MIT y es compatible con text-generation-inference y con endpoints, lo que facilita su reproducción y su uso en experimentos académicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), base DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, convertido desde el checkpoint de entrenamiento en fp32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, heredado de DeepSeek-R1-Distill-Qwen-1.5B, que a su vez es un destilado de DeepSeek-R1 sobre Qwen2-1.5B. Sobre esa base se aplica OPRD (on-policy representation distillation): el alumno genera sus propias secuencias (rollouts en política) y se alinean sus representaciones internas con las del profesor JustRL-DeepSeek-1.5B en posiciones de token seleccionadas. La innovación del trabajo consiste en estudiar la selección de posiciones; en esta variante se usa la regla `last_k` con K = 2.000, que restringe la señal de destilación a los últimos 2.000 tokens de cada secuencia.

El entrenamiento consta de 60 pasos, cada uno con 32 prompts y 2 rollouts por prompt (run `toksel-suffix-k2000-b32-g1-s60`, semilla 0). No se especifica en la información disponible el volumen total de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Los pesos se publican en bf16, convertidos desde el checkpoint de entrenamiento en fp32.

## Capacidades

- Generación de texto y razonamiento paso a paso, heredados del modelo base destilado de DeepSeek-R1.
- Resolución de problemas matemáticos de competición (AIME, AMC) con evaluación Avg@16.
- Razonamiento multi-paso con cadenas de pensamiento largas, propio de la familia R1.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo exclusivamente de texto).

## Casos de uso

- Reproducción de experimentos de destilación: sirve como punto de control del paso 60 para comparar la regla `last_k` con K = 2.000 frente a otras reglas de selección de tokens del mismo estudio, usando el código del repositorio del autor.
- Investigación sobre selección de tokens: permite analizar qué información aportan los últimos 2.000 tokens frente a selecciones aleatorias o basadas en atención, midiendo el impacto en AIME y AMC.
- Evaluación de métodos de destilación en política: útil para comparar OPRD con destilación supervisada clásica sobre el mismo alumno de 1,5 B, con métricas Avg@16 reproducibles.
- Docencia y formación: modelo pequeño (1,78 B parámetros) que cabe en una GPU de consumo y permite ilustrar el flujo completo de destilación de representaciones en un curso de deep learning.
- Generación de soluciones matemáticas con traza de razonamiento: adecuado para prototipos de asistentes educativos que necesitan mostrar el desarrollo de un problema, aunque con las cautelas de fiabilidad propias de un modelo de 1,5 B.
- Base para ajustes posteriores: al estar bajo licencia MIT y en safetensors, puede servir como inicialización para experimentos propios de fine-tuning o de destilación adicional sin restricciones de uso comercial.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| AIME 2024 | Avg@16 (%) | 45,8 |
| AIME 2025 | Avg@16 (%) | 35,4 |
| AMC | Avg@16 (%) | 79,2 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni desgloses por categoría más allá de los tres benchmarks citados.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 3,6 GB solo para pesos, más caché KV y overhead del runtime; con contexto largo puede superar los 6-8 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB de pesos; en 4 bits, alrededor de 1 GB, más caché KV.
- GPU recomendadas: A100 o H100 para evaluación por lotes y reproducibilidad de los Avg@16; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 6 GB o más en cuantizaciones de 4-8 bits.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` en el repo), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TokSel-OPRD (este modelo) | 1,78 B | no disponible | AIME 2024 45,8; AIME 2025 35,4; AMC 79,2 (Avg@16) | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | 32.768 tokens (dato del modelo base, no confirmado en esta ficha) | no disponible en esta ficha | MIT | Hugging Face |
| JustRL-DeepSeek-1.5B (profesor) | ~1,5 B | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base y con el profesor no puede completarse con los datos proporcionados; los benchmarks del alumno corresponden a la evaluación del informe del autor y no se acompañan de las cifras del punto de partida.

## Limitaciones y advertencias

- Modelo de investigación: es un checkpoint intermedio (paso 60) de un experimento académico, no un modelo afinado para producción.
- Sesgos conocidos: no documentados en la información disponible; hereda los del corpus de entrenamiento del modelo base.
- Riesgo de alucinación: presente, como en cualquier modelo de 1,5 B; las trazas de razonamiento largas no garantizan corrección matemática.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se especifican; no debe asumirse cobertura multilingüe.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; conviene revisar igualmente las condiciones del modelo base y del profesor.
- Caveat para producción: los resultados Avg@16 proceden de una configuración de evaluación concreta del informe; no se han validado con harnesses independientes ni con prompts fuera de distribución.
- Al ser un destilado con solo 60 pasos de OPRD, su comportamiento puede ser sensible a la plantilla de prompt y a la longitud de las secuencias de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikezhu/toksel-oprd-suffix-k2000-seed0
- Repositorio de código y comandos de evaluación: https://github.com/JunhaoZhu0220/toksel-oprd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
