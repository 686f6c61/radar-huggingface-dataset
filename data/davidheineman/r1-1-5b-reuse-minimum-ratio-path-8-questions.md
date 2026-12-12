# davidheineman/r1-1.5b-reuse-minimum-ratio-path-8-questions

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. Lo publica el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data", orientada al estudio de la reutilización de datos en el entrenamiento con aprendizaje por refuerzo. El adaptador se denomina "Minimum ratio path — 8 questions" y, según la model card, se entrenó durante 4096 respuestas sobre un conjunto de solo 8 preguntas.

El modelo no es un modelo fundacional nuevo, sino un ajuste fino parametrizado eficientemente (PEFT) pensado como "teacher" final dentro de un experimento de investigación sobre dinámicas de datos en RL. Su relevancia es, por tanto, metodológica y experimental más que de producto: sirve para reproducir o analizar cómo la reutilización repetida de un pool mínimo de preguntas afecta al comportamiento del modelo base.

El modelo base es un destilado de razonamiento de DeepSeek (familia R1) sobre arquitectura Qwen de 1.500 millones de parámetros, lo que lo sitúa en la gama de modelos pequeños ejecutables en hardware de consumo. No se dispone de información sobre licencia, idiomas ni resultados de evaluación en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen de 1.5B); el adaptador es LoRA/PEFT |
| Parámetros totales | 1.500 millones (modelo base); el adaptador LoRA añade un número reducido de parámetros entrenables (no disponible el recuento exacto) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base; no especificada en la información) |
| Tipos de cuantización | no disponible en la model card; el base admite cuantizaciones estándar (GGUF, AWQ, etc.) por su tamaño |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se monta sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen con 1.500 millones de parámetros, destilado por DeepSeek a partir de su modelo de razonamiento R1. El ajuste se realiza mediante LoRA, técnica que congela los pesos del base e inserta matrices de bajo rango entrenables, lo que reduce drásticamente el coste de entrenamiento y el tamaño del artefacto (el repositorio ocupa 0,1 GB).

Según la model card, el entrenamiento consistió en 4096 respuestas generadas sobre un pool de 8 preguntas, en el marco de un experimento denominado "Minimum ratio path". El objetivo declarado es producir un "teacher" final para estudiar la reutilización de datos en RL. No se detalla la composición del dataset, el algoritmo de RL empleado (aunque las etiquetas indican reinforcement-learning), la presencia de RLHF/DPO ni hiperparámetros de entrenamiento. Tampoco se documentan innovaciones técnicas adicionales más allá del propio esquema de reutilización de datos que motiva el experimento.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base.
- Razonamiento de tipo cadena de pensamiento (el base es un destilado de R1 y emplea etiquetas think).
- Resolución de problemas matemáticos y de lógica de complejidad moderada, propia de un modelo de 1.5B.
- Generación de código básico, limitada por el tamaño del modelo.
- No se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso orquestado más allá del razonamiento interno del base.
- Capacidades multilingües: no disponibles en la documentación.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como artefacto reproducible para analizar cómo 4096 respuestas sobre solo 8 preguntas afectan al comportamiento del modelo; adecuado para estudiar sobreajuste y diversidad en entrenamiento con RL.
- Reproducción de experimentos de "science-of-rl-data": permite replicar el pipeline de destilación/teacher dentro de estudios académicos sobre dinámicas de datos.
- Evaluación de adaptadores LoRA sobre modelos pequeños: útil como caso de estudio de PEFT en modelos de 1.5B con presupuesto de cómputo reducido.
- Generación de razonamiento en entornos con hardware limitado: al apoyarse en un base de 1.5B, puede ejecutarse en GPU de consumo para tareas de razonamiento ligero.
- Prototipado de asistentes de razonamiento paso a paso: el base destilado de R1 permite experimentar con cadenas de pensamiento en aplicaciones de demostración.
- Docencia y formación: ejemplo práctico de cómo se construye y publica un adaptador LoRA sobre un modelo de razonamiento, útil en cursos de ajuste fino eficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, el base de 1.5B requiere aproximadamente 3-4 GB solo para pesos, más overhead de contexto; en cuantización de 4 bits puede bajar a ~1-2 GB. El adaptador LoRA añade una huella mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; para mayor throughput, A100/H100 aunque sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers + peft (según la model card), vLLM (previa fusión del adaptador), llama.cpp/Ollama (requiere convertir el base y fusionar el LoRA), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre R1-Distill-Qwen-1.5B) | 1.5B + LoRA | no disponible | no disponible | Hugging Face (repo propio) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.5B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros destilados R1 de 1.5B (p. ej. variantes comunitarias) | 1.5B | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a tamaño y naturaleza del artefacto.

## Limitaciones y advertencias

- El adaptador se entrenó sobre un pool de solo 8 preguntas con 4096 respuestas, lo que implica un riesgo alto de sobreajuste a ese conjunto y escasa generalización.
- Es un artefacto de investigación, no un modelo listo para producción; no se documentan evaluaciones de calidad.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del autor y del modelo base.
- Idiomas no documentados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación inherente a modelos de 1.5B y a la destilación de razonamiento.
- No se documentan sesgos; al ser un ajuste sobre un pool mínimo, puede reproducir sesgos específicos de esas 8 preguntas.
- Requiere descargar y cargar el modelo base por separado; el adaptador por sí solo no es ejecutable.
- Longitud de contexto no especificada en la documentación del adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-minimum-ratio-path-8-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Perfil del autor: https://huggingface.co/davidheineman
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
