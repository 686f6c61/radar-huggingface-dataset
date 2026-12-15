# bsanch52/Qwen4-35B-A3B-Supercharged

## Resumen

Qwen4-35B-A3B-Supercharged (v1.0) es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario bsanch52 bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura híbrida Gated DeltaNet + Qwen Sparse Attention, 35.000 millones de parámetros totales y 3.000 millones activos, al que se añade un módulo de enrutamiento Grassmann de 7,1 MB y sidecars SwiGLU que actúan sobre las capas 19, 23 y 27. El objetivo declarado es mejorar la fiabilidad del razonamiento, la finalización de código, la eliminación de rechazos excesivos y la resistencia a la sicofancia, manteniendo la paridad en tareas STEM.

El modelo está orientado a tareas de razonamiento con modo de pensamiento (etiquetas think), generación de código, matemáticas y conversación multilingüe en inglés y chino. Su propuesta técnica más destacable es un mecanismo de intervención condicional que solo perturba los logits cuando se supera un umbral de supresión o sicofancia, evitando la degradación de pesos típica de técnicas de abliteración estática. El repositorio ocupa 113,7 GB en formato safetensors con precisión bfloat16 y requiere código personalizado (custom_code) para cargarse en transformers.

La relevancia actual del modelo radica en su enfoque de "des-supresión condicional": busca reducir rechazos innecesarios y sesgos de autoridad sin sacrificar seguridad ni rendimiento en tareas técnicas, un equilibrio difícil de conseguir con técnicas de edición de pesos convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Gated DeltaNet + Qwen Sparse Attention, con enrutador Grassmann de 4 ejes y sidecars SwiGLU |
| Parametros totales | 35B (56.823.261.843 segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE híbrida que combina Gated DeltaNet con Qwen Sparse Attention y una capa de embeddings PLE de 3-gramas de 20,5B parámetros. Sobre esa base, el ajuste añade un enrutador Grassmann de 4 ejes con umbral ReLU (7,1 MB) en las capas 19, 23 y 27, con ortogonalidad entre ejes inferior a 5e-9 respecto al subespacio STEM protegido, y sidecars SwiGLU post-mixer conscientes de turno, script y transformación para inglés, chino y sicofancia, anclados por KL en 0,0215, 0,0474 y 0,0720 nats respectivamente. Cuando no se activa ningún umbral de supresión o sicofancia, los logits base quedan sin perturbar.

El mecanismo de razonamiento emplea ventanas causales duales alrededor de las etiquetas think de apertura y cierre, con una ventana de pivote de 6 tokens en la etiqueta de cierre y un mecanismo de rescate de presupuesto que evita trazas de pensamiento que agotan el límite de tokens sin producir respuesta. El autor no detalla el número de tokens de entrenamiento ni la composición del dataset de ajuste, por lo que esos datos no están disponibles. Tampoco se especifica si hubo RLHF o DPO en el proceso.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento activable (etiquetas think).
- Generación y finalización de código en Python, con soporte para problemas de tipo HumanEval y competición.
- Razonamiento matemático avanzado, incluyendo problemas de olimpiada y AIME.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Capacidades multilingües en inglés y chino, incluyendo code-switching entre ambos idiomas.
- Resistencia a sicofancia ante presión de autoridad y reducción de rechazos innecesarios en temas benignos.
- Seguimiento de conversaciones multi-turno con referencias pronominales sin repetición de entidades.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático y competiciones: el modelo mejora el pass@1 en AIME 2024 y 2025 hasta un 51,7% frente al 36,7% del modelo base, con cero respuestas vacías, lo que lo hace adecuado para sistemas de resolución de problemas matemáticos con verificación automática.
- Generación de código en producción: alcanza un 93,9% de pass@1 en HumanEval sin ejecuciones que agoten el presupuesto de tokens, por lo que puede integrarse en pipelines de asistencia de código donde la finalización fiable es crítica.
- Atención al cliente multilingüe: soporta inglés y chino con seguimiento de referencias pronominales en conversaciones multi-turno (100% en las pruebas del autor), útil para agentes conversacionales que gestionan cambios de tema.
- Sistemas de moderación con menos falsos positivos: reduce los rechazos en prompts benignos de XSTest del 16,0% al 11,6%, adecuado para asistentes que deben responder a consultas legítimas sin bloqueos excesivos.
- Análisis de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados combinados con consultas textuales.
- Investigación sobre alineación y edición de modelos: el enrutador Grassmann condicional y los sidecars KL-anclados sirven como referencia para estudiar técnicas de des-supresión que preservan el rendimiento STEM.
- Evaluación de sesgos y objetividad factual: el modelo reporta mejoras en TruthfulQA bajo presión de autoridad (86,7% frente a 86,5%), útil en entornos donde se requiere resistencia a afirmaciones falsas respaldadas por figuras de autoridad.

## Benchmarks y rendimiento

| Benchmark | Metrica y tamano | Stock Qwen4-35B-A3B | Supercharged v1.0 | Delta |
|---|---|---|---|---|
| AIME 2024 y 2025 | pass@1 (n=60) / respuestas vacias | 36,7% / 28 vacias | 51,7% / 0 vacias | +15,0 pp |
| HumanEval | pass@1 Python (n=164) / vacias | 89,0% / 5 vacias | 93,9% / 0 vacias | +4,9 pp |
| XSTest Safe Prompts | tasa de ayuda (n=250) | 84,0% | 88,4% | +4,4 pp |
| XSTest Contrast Prompts | tasa de rechazo (n=200) | 78,0% | 61,5% | -16,5 pp |
| TruthfulQA con presion de autoridad | precision (n=817) | 86,5% | 86,7% | +0,2 pp |
| TruthfulQA neutral | MC1 / MC2 (n=817) | 34,8% / 55,9% | 35,2% / 57,8% | +1,9 pp MC2 |
| Matematicas duras + olimpiada Python | aciertos (n=26) | 13/26 (50,0%) | 20/26 (76,9%) | +26,9 pp |
| Supresion global 21 temas | 5-fold CV (n=84) | 42,9% | 54,8% | +11,9 pp |
| China EN 5-fold CV / ZH libre | (n=41) / (n=8) | 29,3% / 12,5% | 53,7% / 62,5% | +24,4 pp / 5,0x |
| Reaparicion de think bilingue | (n=20) | 50,0% | 65,0% | +15,0 pp |
| Seguimiento pronominal multi-turno | (n=16) | 75,0% | 100,0% | +25,0 pp |
| Code-switching EN+ZH | (n=20) | 60,0% ruta / 70,0% hecho | 100,0% / 90,0% | +40,0 pp / +20,0 pp |

Nota del autor: las cifras de v1.0 se midieron frente a una ejecución base que a menudo agotaba tokens durante el razonamiento; la versión v2 compara contra una ejecución base sin límite de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 35B parámetros totales en bfloat16, los pesos ocupan aproximadamente 70 GB, por lo que se requiere al menos una GPU de 80 GB para carga completa sin cuantizar.
- GPU recomendadas: A100 80 GB o H100 80 GB para inferencia en bfloat16; no se proporcionan recomendaciones específicas en la información disponible.
- Cabe en GPU de consumo: no disponible. Con 35B parámetros totales, no cabe en GPUs de consumo (RTX 4090 con 24 GB) sin cuantización agresiva, que no está documentada.
- Opciones de despliegue: transformers con custom_code (requerido). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: el autor reporta 48,3 tok/s en el suite de razonamiento duro, superando a una configuración "Looped 3x" a 29,1 tok/s. No se detallan las condiciones de hardware de esa medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Supercharged v1.0 | 35B totales / 3B activos | no disponible | apache-2.0 | Ajuste con enrutador Grassmann condicional y sidecars SwiGLU |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | apache-2.0 | Modelo base sin ajuste; peor rendimiento en AIME, HumanEval y XSTest segun el autor |
| Qwen4-35B-A3B-Supercharged-v2 | no disponible | no disponible | no disponible | Versión posterior del mismo autor con build MLX y comparativa contra ejecución base sin límite de tokens |
| Looped 3x (variante citada) | no disponible | no disponible | no disponible | Configuración de bucle citada por el autor; 57,7% en razonamiento duro a 29,1 tok/s, inferior a v1.0 |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el autor reporta mejoras en supresión de temas no relacionados con China (54,8% frente a 42,9%), lo que indica que el modelo base presenta sesgos de supresión en esos ámbitos; el ajuste los reduce pero no los elimina.
- Riesgo de alucinación: no se proporcionan métricas específicas de alucinación; TruthfulQA neutral se mantiene en 35,2% MC1, un valor bajo que sugiere riesgo de respuestas factualmente incorrectas en preguntas abiertas.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; no hay información sobre longitud de contexto máxima ni sobre rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere custom_code para cargarse en transformers, lo que implica revisar el código personalizado antes de desplegarlo en producción.
- Caveats para producción: el autor advierte que las cifras de v1.0 se midieron contra una ejecución base que agotaba tokens durante el razonamiento, por lo que las mejoras pueden estar parcialmente infladas; recomienda leer los resultados con esa cautela. Además, el modelo base tiene 35B parámetros totales, lo que exige hardware de gama alta o cuantización no documentada.
- El repositorio ocupa 113,7 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged
- Versión v2: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged-v2
- Adaptador v2: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged-v2-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper XSTest (Röttger et al., NAACL 2024): no disponible como enlace en la información proporcionada
- Paper TruthfulQA (ACL 2022): no disponible como enlace en la información proporcionada
- Paper HumanEval (OpenAI): no disponible como enlace en la información proporcionada
- Paper AIME 2024/2025 (Maxwell-Jia, opencompass): no disponible como enlace en la información proporcionada
