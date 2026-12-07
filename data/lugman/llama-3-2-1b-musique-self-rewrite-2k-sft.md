# lugman/Llama-3.2-1B-MuSiQue-Self-Rewrite-2K-SFT

## Resumen

Llama-3.2-1B-MuSiQue-Self-Rewrite-2K-SFT es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct publicado por el usuario lugman en Hugging Face. El modelo está especializado en responder preguntas de razonamiento multi-salto (multi-hop) del conjunto de datos MuSiQue, con preguntas de 2 y 3 saltos, y ha sido entrenado sobre 2.000 ejemplos cuyas soluciones del profesor fueron reescritas por el propio modelo estudiante (de ahí el término "self-rewrite"). Cuando el estudiante no generaba una reescritura válida, se conservaba la solución del profesor.

El modelo parte de la arquitectura Llama 3.2 de Meta, un transformer decoder-only de 1.235.814.400 parámetros (aproximadamente 1,2 mil millones), y hereda la ventana de contexto de 128.000 tokens de la familia Llama 3.2. Su relevancia radica en explorar técnicas de destilación y auto-reescritura sobre modelos pequeños: en lugar de entrenar directamente con las respuestas del profesor, se fuerza al estudiante a reformular las soluciones, lo que puede mejorar la alineación entre la capacidad del estudiante y el formato de la respuesta esperada.

Es un modelo de nicho, con solo 83 descargas y sin likes en el momento de la consulta, orientado a investigación sobre razonamiento multi-hop y a experimentos de ajuste fino eficiente en modelos de 1B. No está pensado como modelo de propósito general, sino como artefacto de investigación con un dominio de evaluación muy concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parámetros totales | 1.235.814.400 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2-1B-Instruct) |
| Tipos de cuantización | no disponible (el repo solo contiene safetensors en precisión original; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2-1B-Instruct: un transformer decoder-only con atención causal estándar, normalización RMSNorm y activación SwiGLU, con aproximadamente 1,2 mil millones de parámetros. No incorpora innovaciones arquitectónicas propias; el interés del modelo reside en el procedimiento de entrenamiento, no en la arquitectura.

El ajuste fino se realizó mediante SFT sobre 2.000 preguntas de MuSiQue (2 y 3 saltos). El dataset de entrenamiento es lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites, configuración `self-rewrite`. La particularidad metodológica es que las soluciones del profesor (generadas presumiblemente por un modelo mayor, referenciado como GPT-OSS-120B en el nombre del dataset) fueron reescritas por el propio estudiante Llama-3.2-1B; cuando la reescritura no era válida, se usó la solución original del profesor. El entrenamiento se ejecutó con semilla 3407 y tres épocas, con ramas `epoch-1` y `epoch-2` que contienen los pesos tras la primera y segunda época. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Razonamiento multi-hop sobre preguntas de 2 y 3 saltos (dominio específico de MuSiQue).
- Respuesta a preguntas que requieren encadenar información de múltiples pasajes.
- Capacidades básicas de instrucción (IFEval) y razonamiento científico (ARC-Challenge), aunque con rendimiento limitado.
- Generación de código a nivel básico (MBPP), con tasa de acierto modesta.
- Razonamiento matemático elemental (MATH), con rendimiento bajo.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y multi-step reasoning: no documentado explícitamente; el modelo está entrenado para multi-hop pero no se especifica integración con frameworks de agentes.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en razonamiento multi-hop: el modelo sirve como banco de pruebas para estudiar cómo el ajuste fino con auto-reescritura afecta al rendimiento en MuSiQue, comparando las ramas epoch-1 y epoch-2 frente al modelo base.
- Destilación de conocimiento desde modelos mayores: permite analizar si un estudiante de 1B puede aproximarse a las soluciones de un profesor de mayor tamaño cuando se le obliga a reformularlas, útil para diseñar pipelines de destilación más eficientes.
- Evaluación de técnicas de SFT de bajo coste: con solo 2.000 ejemplos y un modelo de 1B, es un caso práctico para estudiar la relación entre tamaño de dataset, épocas y rendimiento en tareas de razonamiento.
- Generación de respuestas encadenadas en dominios documentales: en escenarios donde la respuesta requiere combinar dos o tres fragmentos de información (por ejemplo, preguntas sobre entidades relacionadas en un corpus), el modelo puede emplearse como componente de un sistema de QA multi-hop.
- Reproducción de experimentos académicos: la semilla 3407 y las ramas por época facilitan la reproducibilidad de resultados en papers sobre ajuste fino de modelos pequeños.
- Prototipado rápido en entornos con recursos limitados: al ser un modelo de 1,2B, puede desplegarse en una sola GPU consumer para experimentos de investigación sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Puntuación |
|---|---|
| MuSiQue (F1) | 36,0 |
| MuSiQue (exact match) | 27,0 |
| MATH (accuracy) | 7,9 |
| IFEval (accuracy) | 40,7 |
| ARC-Challenge (accuracy) | 54,3 |
| MBPP (pass rate) | 35,5 |

No se proporcionan en la información disponible resultados comparativos con el modelo base ni con otros modelos de referencia, por lo que no es posible establecer una comparación directa con las cifras publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 3-4 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3-1,5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,8-1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en GPUs de datacenter (A100, H100) sobra capacidad y se puede aumentar el tamaño de batch.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con 6 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers (librería nativa del repo), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo). vLLM es compatible con la arquitectura Llama, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-Self-Rewrite-2K-SFT | 1,2B | 128K | llama3.2 | Hugging Face (83 descargas) | Ajuste específico para MuSiQue multi-hop |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128K | llama3.2 | Hugging Face (modelo base) | Modelo generalista de referencia; sin ajuste multi-hop |
| Llama-3.2-3B-Instruct | 3,2B | 128K | llama3.2 | Hugging Face | Mayor capacidad general, más coste de inferencia |

No se dispone de datos de rendimiento comparativos publicados en la información proporcionada para establecer diferencias cuantitativas con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar de Llama 3.2-1B-Instruct, es previsible que arrastre sesgos del modelo base, pero no se aportan análisis específicos.
- Riesgo de alucinación: elevado en tareas de razonamiento multi-hop y matemáticas, dado el bajo rendimiento en MATH (7,9 %) y el F1 moderado en MuSiQue (36,0 %); no debe usarse como fuente fiable sin verificación.
- Limitaciones de contexto o idioma: solo inglés; aunque hereda 128K de contexto, el entrenamiento se limita a preguntas cortas de MuSiQue y no se valida el uso con contextos largos.
- Restricciones de licencia: licencia llama3.2 (Llama 3.2 Community License), que impone restricciones de uso comercial, obligaciones de atribución y límites para usuarios con más de 700 millones de usuarios mensuales; revisar los términos antes de uso en producción.
- Caveats para producción: modelo de nicho con muy pocas descargas y sin validación externa; el dataset de entrenamiento es pequeño (2.000 ejemplos) y el procedimiento de auto-reescritura puede introducir artefactos; no se documentan evaluaciones de robustez, seguridad ni sesgo.
- El modelo está pensado para investigación; no se recomienda su despliegue en producción sin una evaluación adicional específica del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-Self-Rewrite-2K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Paper de MuSiQue: no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
