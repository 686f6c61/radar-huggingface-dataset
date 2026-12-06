# lugman/Llama-3.2-1B-KK-Self-Rewrite

## Resumen

Llama-3.2-1B-KK-Self-Rewrite es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos del tipo "caballeros y bribones" (Knights and Knaves), un formato de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad y hay que deducir la identidad de cada uno a partir de sus afirmaciones.

El entrenamiento se realizó sobre 3.000 puzles de entre 3 y 5 personas, cuyas soluciones del profesor (generadas por un modelo mayor, presumiblemente GPT-OSS-120B según el nombre del dataset) fueron reescritas por el propio modelo estudiante; cuando este no producía una reescritura válida, se conservaba la solución del profesor. Se trata, por tanto, de un experimento de destilación con auto-reescritura sobre una base de 1.235.814.400 parámetros.

El modelo es relevante como caso de estudio de ajuste fino especializado en un dominio muy concreto de razonamiento lógico, pero sus resultados son modestos: 17,0 % de acierto en puzles de 3 a 5 personas y 4,0 % en puzles de 6 a 8 personas, lo que indica una capacidad de generalización limitada fuera de la distribución de entrenamiento. No obstante, mantiene un rendimiento razonable en tareas generales para su tamaño (ARC-Challenge 50,7 %, IFEval 48,6 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según el modelo base |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 1B soporta 128K tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión completa; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 7,4 GB |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct |
| Dataset de entrenamiento | lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites (config `self-rewrite`) |
| Ramas disponibles | `main`, `epoch-1`, `epoch-2` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama 3.2 1B Instruct de Meta: un transformer decoder-only con atención por grupos (GQA, grouped-query attention) y normalización RMSNorm, con 1.235.814.400 parámetros. No se introducen modificaciones arquitectónicas; el trabajo se limita al ajuste fino supervisado sobre una tarea concreta.

El entrenamiento se realizó durante tres épocas sobre 3.000 puzles de Knights and Knaves de 3 a 5 personas, con semilla 3407. La innovación metodológica es la "auto-reescritura": las soluciones del profesor (procedentes de GPT-OSS-120B) se pasaron por el propio modelo estudiante para que las reformulara; cuando el estudiante no generaba una reescritura válida, se conservaba la solución original del profesor. Las ramas `epoch-1` y `epoch-2` contienen los pesos tras la primera y la segunda época, lo que permite estudiar el efecto del sobreajuste. No se documenta el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento deductivo especializado en puzles de Knights and Knaves de 3 a 5 personas (dominio de entrenamiento).
- Razonamiento matemático básico (MATH, 12,9 % de acierto).
- Generación de código en Python a nivel básico (MBPP, 35,3 % de pass rate).
- Seguimiento de instrucciones con formato (IFEval, 48,6 %).
- Conocimiento general y razonamiento científico a nivel de primaria/secundaria (ARC-Challenge, 50,7 %).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad específica; el razonamiento multi-paso se limita al formato de los puzles.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre auto-reescritura y destilación: el modelo sirve como caso de estudio para analizar si un estudiante de 1B parámetros puede reformular soluciones de un profesor mayor y mejorar con ello su propio aprendizaje; las ramas por época permiten medir el sobreajuste.
- Evaluación de razonamiento lógico en modelos pequeños: útil como banco de pruebas para comparar la capacidad deductiva de modelos de ~1B parámetros en puzles de Knights and Knaves de 3 a 5 personas.
- Generación de datos sintéticos para puzles lógicos: puede producir variantes de enunciados y soluciones dentro del dominio de entrenamiento, siempre con revisión humana dada su tasa de error del 83 % en el rango de 3 a 5 personas.
- Docencia y divulgación: demostración práctica de los límites del ajuste fino especializado en modelos pequeños, útil en cursos sobre fine-tuning y evaluación de LLM.
- Prototipado de asistentes conversacionales en inglés sobre hardware modesto: al ser un modelo de 1B parámetros, cabe en GPUs de consumo y permite experimentar con pipelines de generación de texto antes de escalar a modelos mayores.
- Tareas auxiliares de formato y seguimiento de instrucciones simples en inglés (IFEval ~49 %): clasificación de texto, reescritura de frases o generación de respuestas estructuradas en entornos de baja exigencia.
- No se recomienda para producción en atención al cliente, generación de código real ni aplicaciones matemáticas, dado su bajo rendimiento en esas áreas.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Métrica | Resultado |
|---|---|---|
| Knights and Knaves, 3-5 personas | Accuracy | 17,0 |
| Knights and Knaves, 6-8 personas | Accuracy | 4,0 |
| MATH | Accuracy | 12,9 |
| IFEval | Accuracy | 48,6 |
| ARC-Challenge | Accuracy | 50,7 |
| MBPP | Pass rate | 35,3 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para los pesos (1,23B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB.
- VRAM estimada en cuantización de 8 bits: ~1,3 GB de pesos; en 4 bits: ~0,7 GB de pesos (aunque no se publican versiones cuantizadas oficiales, el modelo base es convertible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. Cabe holgadamente en GPUs de consumo.
- Despliegue: compatible con transformers (librería declarada), text-generation-inference y endpoints_compatible según los tags; también es convertible a llama.cpp, Ollama o vLLM al derivar del modelo base Llama 3.2 1B, aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-Self-Rewrite | 1,23B | no disponible | KK 3-5: 17,0 %; ARC-C: 50,7 % | llama3.2 | Hugging Face (144 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,23B | 128K tokens | Modelo base generalista; sin especialización en KK | llama3.2 | Hugging Face (oficial) |
| Modelos de ~1B especializados en razonamiento lógico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base en la información proporcionada para comparar directamente; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Rendimiento bajo en la tarea objetivo: 17,0 % de acierto en el rango de entrenamiento (3-5 personas) y solo 4,0 % en el rango no visto (6-8 personas), lo que indica escasa generalización.
- Riesgo elevado de alucinación y de soluciones incorrectas en puzles lógicos y en matemáticas (MATH 12,9 %).
- Sesgos conocidos: no documentados en la model card; al derivar del Llama 3.2 Instruct, hereda los sesgos del modelo base, no evaluados aquí.
- Limitación de idioma: solo se declara inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto: no confirmada para este ajuste; no asumir los 128K del modelo base sin verificación.
- Restricciones de licencia: Llama 3.2 Community License; el uso comercial está permitido con condiciones (atribución, límite de 700 millones de usuarios mensuales para licenciatarios, etc.), pero debe revisarse el texto completo antes de desplegar.
- Dataset pequeño (3.000 ejemplos) y tres épocas: alta probabilidad de sobreajuste; las ramas por época permiten comprobarlo, pero no se publican curvas de validación.
- No apto para producción en tareas generales de código, matemáticas o atención al cliente sin una evaluación adicional.
- El repositorio tiene 7,4 GB, lo que sugiere que puede contener los pesos de varias ramas (main, epoch-1, epoch-2) además de los safetensors principales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-Self-Rewrite
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
