# decido-ai/decido-1-xl

## Resumen

Decido-1-XL es un adaptador LoRA de rango 16 sobre el modelo base DeepSeek-V4-Flash-0731, desarrollado por decido-ai. No es un modelo generativo de propósito general, sino un clasificador especializado en la toma de decisiones estructuradas: recibe un documento y un conjunto de preguntas con opciones (por ejemplo, "¿el cliente pide un reembolso?") y devuelve la opción más probable con puntuaciones calibradas. El adaptador se entrena sobre atención y el experto compartido del modelo base, con 437.000 preguntas de decisión.

El modelo forma parte de la familia Decido 1, que abarca variantes desde 0,6B hasta el modelo base de 284B parámetros totales y 13B activos. Decido-1-XL es la variante de mayor tamaño de la familia y requiere un nodo de 4 GPU A100 de 80 GB, lo que lo posiciona como la opción de referencia para entornos con infraestructura dedicada. Su puntuación media en el conjunto de seis grupos de evaluación es de 87,25 (IC del 95 %: 86,22–88,29), frente a los 83,85 del modelo de referencia Jev 1.13.

La relevancia de este modelo radica en su enfoque: en lugar de competir en generación de texto, se especializa en clasificación y calibración de decisiones con un harness de evaluación reproducible. Es relevante para equipos que necesitan automatizar decisiones binarias o de múltiples opciones sobre documentos largos con garantías de calibración, aunque su licencia MIT y su dependencia de hardware de gama alta condicionan su adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4-Flash) con adaptador LoRA de rango 16 sobre atención y experto compartido |
| Parametros totales | 284B (modelo base); adaptador LoRA de 195 MB |
| Parametros activos | 13B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP4/FP8 para el modelo base (~156 GB); adaptador en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en su propio repo |
| Libreria | peft |
| Pipeline | text-classification |
| Tamano del repo | 0,2 GB (solo adaptador) |
| Inferencia | no (inference: false en model card) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4-Flash es un transformer con arquitectura Mixture of Experts (MoE) de 284B parámetros totales y 13B activos. Sobre él se aplica un adaptador LoRA de rango 16 que afecta a las capas de atención y al experto compartido, entrenado con 437.000 preguntas de decisión. El adaptador se distribuye como pesos PEFT en safetensors (195 MB) y requiere descargar el modelo base por separado (~156 GB en FP4/FP8).

El entrenamiento es supervisado en dominio (in-domain supervised): según las propias divulgaciones del autor, se usaron las particiones de entrenamiento de varios datasets cuyas particiones de test/evaluación forman parte de los grupos de benchmark (MASSIVE, VitaminC, tareas Open-Jev). La receta de Decido-1 sin ninguna partición de entrenamiento de un dataset puntuado obtiene 82,04, por debajo de Jev (83,85), por lo que el margen sobre Jev debe interpretarse como supervisado en dominio. El runtime incluye kernels fusionados FP4 para expertos, atención de banda exacta y numérica fp32 en router/MoE, con pipeline de 4 etapas. No se especifica el uso de RLHF o DPO.

## Capacidades

- Clasificación de decisiones: dado un documento y un conjunto de preguntas con opciones, devuelve la opción más probable con puntuaciones calibradas.
- Calibración de probabilidades: el modelo reporta Brier score y ECE competitivos frente a Jev en varias comprobaciones.
- Preguntas de opción múltiple y binarias sobre documentos largos (1.000 tokens de documento, 5 preguntas en los ejemplos de latencia).
- Evaluación multi-tarea: cubre los grupos JevBench, Kev, OpenJev (18 tareas), Nimble, VitaminC y MASSIVE-en.
- Determinismo bit-exacto en repeticiones (0/100 cambios en la prueba de repetibilidad).
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso: es un modelo de clasificación, no un LLM generativo.
- Capacidades multilingües limitadas al inglés (language: en).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de solicitudes de atención al cliente: el modelo recibe el texto de la conversación y un conjunto de preguntas (por ejemplo, "¿el cliente pide un reembolso?", "¿el cliente está enfadado?") y devuelve la opción más probable con calibración, lo que permite enrutar tickets automáticamente con umbrales de confianza.
- Moderación de contenido con decisiones binarias: clasificar documentos o mensajes según políticas predefinidas, usando las puntuaciones calibradas para decidir cuándo escalar a revisión humana.
- Análisis de documentos legales o contractuales: extraer decisiones estructuradas (tipo de cláusula, presencia de obligaciones) sobre documentos de hasta 1.000 tokens en los ejemplos del autor, con la ventaja de que el modelo base soporta contexto largo.
- Etiquetado automático de datasets: usar el modelo para pre-anotar grandes corpus con preguntas de clasificación y revisar solo los casos de baja confianza, aprovechando la calibración reportada.
- Evaluación de sistemas de decisión: servir como modelo de referencia en pipelines de evaluación de clasificadores, dado su harness reproducible y sus métricas publicadas (Brier, ECE, flips de orden de opciones).
- Investigación en calibración: estudiar el comportamiento de modelos MoE grandes con adaptadores LoRA en tareas de decisión, gracias a la disponibilidad del adaptador y del runtime empaquetado.
- Clasificación de intenciones en asistentes conversacionales: mapear la intención del usuario a un conjunto cerrado de acciones antes de invocar un sistema generativo separado.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (ejecuciones en GPU, bf16):

| Grupo de benchmark | Decido-1-XL (GPU) | Decido-1 (GPU) | Jev 1.13 (publicado) |
|---|---:|---:|---:|
| JevBench | 89,23 | 87,66 | 87,18 |
| Kev | 85,18 | 84,42 | 85,52 |
| OpenJev (18 tareas) | 82,70 | 78,26 | 72,96 |
| Nimble | 92,55 | 88,30 | 91,84 |
| VitaminC | 84,97 | 86,98 | 78,46 |
| MASSIVE | 88,86 | 88,29 | 87,14 |
| Media de seis grupos | 87,25 | 85,65 | 83,85 |

Comparación pareada frente a Decido-1 sobre las mismas 85.721 unidades: +1,60 (IC del 95 %: +0,53 a +2,64). El ensemble E = Decido-1 ⊕ XL obtiene 87,08. XL por sí solo: Brier ≤ Jev en 3 de 5 comprobaciones, flips de orden de opciones del 4,0 % agrupado. Coste de GPU: ~0,45 segundos A100 por pregunta (0,126 horas A100 por 1.000 prompts de ~330 tokens; pipeline de 4 GPU, ~3.000 tokens/s).

## Requisitos de hardware

- VRAM estimada: el modelo base ocupa ~156 GB en FP4/FP8; se necesita un nodo con 4 GPU A100 de 80 GB (320 GB totales) para cargar el modelo base y el adaptador.
- GPU recomendadas: 4× A100 80 GB (configuración probada de extremo a extremo desde un `pip install` limpio con decido-ai 1.0.2). No hay build para CPU.
- No cabe en GPU de consumo (RTX 4090, etc.) ni en un solo A100.
- Opciones de despliegue: paquete `decido-ai` con runtime propio (`decido._vendor.ds`) que incluye cargador A100 con kernels fusionados FP4 para expertos, atención de banda exacta, numérica fp32 en router/MoE y pipeline de 4 etapas. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~0,45 segundos A100 por pregunta; ~3.000 tokens/s en pipeline de 4 GPU; 0,126 horas A100 por 1.000 prompts de ~330 tokens. En la comparativa familiar, la latencia de XL se indica como "solo GPU" (~0,45 A100-s por pregunta).
- Reproducibilidad: en 79 preguntas de evaluación registradas, el mismo top answer se obtiene el 97,5 % de las veces (las numéricas greedy varían ligeramente entre configuraciones de GPU).

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Puntuación seis grupos | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Decido-1-XL | DeepSeek-V4-Flash | 284B totales / 13B activos | no disponible | 87,25 | MIT | 4× A100 80 GB |
| Decido-1-Max | Gemma-4-26B-A4B | 26B totales / 4B activos | no disponible | 89,23 | MIT | Laptop (lento) o GPU bf16 |
| Decido-1-Think | Gemma-4-26B-A4B | 26B totales / 4B activos | no disponible | 88,71 | MIT | Laptop (lento) o GPU |
| Decido-1 | Gemma-4-26B-A4B | 26B totales / 4B activos | no disponible | 85,38 (CPU) / 85,65 (GPU) | MIT | CPU 32 GB+ RAM o GPU |
| Jev 1.13 (referencia) | no disponible | no disponible | no disponible | 83,85 | no disponible | no disponible |

Decido-1-XL es el modelo de mayor tamaño de la familia y el que menor puntuación obtiene entre las variantes GPU de gama alta (Max: 89,23; Think: 88,71), pero supera a Decido-1 (85,65 en GPU) y a Jev 1.13 (83,85). Su ventaja frente a Max y Think es la base DeepSeek-V4-Flash, con mayor capacidad de parámetros totales, aunque su coste de hardware es mucho mayor.

## Limitaciones y advertencias

- Entrenamiento supervisado en dominio: se usaron particiones de entrenamiento de datasets cuyas particiones de test forman parte de los benchmarks (MASSIVE, VitaminC, tareas Open-Jev). El margen sobre Jev debe leerse como supervisado en dominio; Jev se evaluó zero-shot. La receta sin esas particiones obtiene 82,04, por debajo de Jev.
- Las cifras de Jev provienen de la ejecución publicada por AutoTrust, con una dispersión entre ejecuciones de hasta 1,6 puntos; no son una ejecución propia.
- Solo inglés: el modelo declara `language: en` y no se documentan capacidades multilingües.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre. Su uso está acotado a clasificación y calibración.
- Requiere hardware de gama alta (4× A100 80 GB) y no tiene build para CPU; el modelo base (~156 GB) debe descargarse por separado.
- Riesgo de alucinación en el sentido de asignar una opción con alta confianza cuando el documento no contiene información suficiente; la calibración reportada (Brier ≤ Jev en 3 de 5 comprobaciones, ECE ≤ Jev en 3 de 5) no elimina este riesgo.
- Flips de orden de opciones del 4,0 % agrupado: la respuesta puede depender del orden en que se presentan las opciones.
- Licencia MIT permite uso comercial, pero el modelo base DeepSeek-V4-Flash tiene su propia licencia que debe verificarse por separado.
- El adaptador no incluye el modelo base: el repositorio solo contiene 195 MB de pesos, temperaturas y el bundle de prompts.
- No se han publicado datos sobre sesgos demográficos o culturales en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/decido-ai/decido-1-xl
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Documentación y playground: https://getdecido.ai
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Decido-1: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Fast: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Ultra: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-1-Max: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Think: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Decido-Web v2: https://huggingface.co/decido-ai/decido-web-v2
- Decido-Web v2-Fast: https://huggingface.co/decido-ai/decido-web-v2-fast
- Decido-1 web-trained: https://huggingface.co/decido-ai/decido-1-web-26b-a4b
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
