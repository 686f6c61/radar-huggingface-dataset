# NADJEM/deberta-v3-small-prompt-injection-guard

## Resumen

DeBERTa-v3-small Prompt Injection Guardrail es un clasificador binario de texto desarrollado por el usuario NADJEM y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base microsoft/deberta-v3-small, orientado a una tarea muy concreta dentro del ámbito de la seguridad en sistemas de IA: detectar intentos de inyección de prompts (prompt injection) en las entradas que recibe un sistema basado en modelos de lenguaje. El modelo clasifica cada texto en una de dos categorías, BENIGN o INJECTION, y puede utilizarse como guardrail o filtro previo en pipelines de aplicaciones con LLM.

El modelo resuelve un problema cada vez más relevante en producción: los ataques de inyección de prompts, en los que un usuario malicioso introduce instrucciones ocultas en el texto de entrada para manipular el comportamiento del modelo o eludir sus restricciones. Al ser un clasificador compacto (unos 141,9 millones de parámetros), puede desplegarse con baja latencia y bajo coste computacional como primera línea de defensa antes de invocar un modelo generativo de mayor tamaño.

La propuesta es interesante por su enfoque pragmático (un encoder pequeño especializado en una tarea de seguridad) pero presenta limitaciones importantes: el conjunto de entrenamiento es muy reducido (720 muestras de entrenamiento, 80 de validación y 200 de test), lo que hace que las métricas publicadas (AUROC y AUPRC de 1.0) deban interpretarse con cautela y no garanticen generalización a ataques reales diversos. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-small), clasificación de secuencias |
| Parametros totales | 141.896.450 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de DeBERTa-v3-small; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no declarada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificación binaria de texto (BENIGN / INJECTION) |
| Modelo base | microsoft/deberta-v3-small |
| Tamaño del repositorio | 5,1 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del encoder DeBERTa-v3-small de Microsoft, una arquitectura transformer de tipo encoder con atención desacoplada (disentangled attention) y embeddings relativos de posición. Sobre esta base se añade una cabeza de clasificación binaria que produce una puntuación de probabilidad para la clase INJECTION frente a BENIGN. Al tratarse de un modelo de clasificación, no genera texto: su salida es una etiqueta y una probabilidad asociada.

El entrenamiento se realizó con 720 muestras de entrenamiento, 80 de validación y 200 de test, extraídas de dos fuentes: hackaprompt/hackaprompt-dataset (ejemplos de ataques de prompt injection) y databricks/databricks-dolly-15k (ejemplos benignos de instrucciones). No se especifica en la información disponible si se aplicaron técnicas de aumento de datos, balanceo de clases, RLHF, DPO ni ningún otro procedimiento de optimización más allá del ajuste fino supervisado. La model card declara métricas de test (AUROC 1.0, AUPRC 1.0, Brier score 0.0194, ECE 0.1067, umbral 0.2603 a un 5 % de FPR y ASR del detector de 0.0 a ese umbral), pero no detalla hiperparámetros, número de épocas ni composición exacta del dataset.

## Capacidades

- Clasificación binaria de texto para detectar intentos de prompt injection (etiquetas BENIGN e INJECTION).
- Salida de probabilidad calibrada (se reporta Brier score y ECE), lo que permite fijar umbrales operativos según el nivel de falsos positivos tolerado.
- Actuación como guardrail o filtro previo en pipelines de aplicaciones con LLM, antes de la invocación del modelo generativo.
- Integración con la librería transformers y con text-embeddings-inference según los tags del repositorio.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Filtro de entrada en chatbots de atención al cliente: el clasificador evalúa cada mensaje del usuario antes de pasarlo al LLM generativo y bloquea o marca aquellos con probabilidad alta de inyección, reduciendo el riesgo de manipulación de instrucciones del sistema.
- Protección de agentes autónomos: en pipelines donde un LLM ejecuta herramientas o accede a datos, el guardrail intercepta entradas de usuarios o contenido externo (por ejemplo, resultados de búsqueda o correos) que podrían contener instrucciones maliciosas.
- Moderación de contenido generado por usuarios en plataformas comunitarias: se aplica como capa de detección sobre comentarios o publicaciones antes de que se procesen por sistemas de IA internos.
- Evaluación de robustez en investigación en seguridad: sirve como línea base rápida y de bajo coste para comparar estrategias de detección de prompt injection en experimentos académicos o auditorías internas.
- Enrutamiento y priorización en sistemas de soporte: las entradas marcadas como INJECTION pueden derivarse a revisión humana o registrarse para análisis forense, sin bloquear necesariamente la conversación.
- Preprocesado en pipelines RAG: el clasificador revisa documentos o fragmentos recuperados antes de insertarlos en el contexto del LLM, mitigando ataques de inyección indirecta a través de fuentes externas.
- Capa de defensa en profundidad: combinado con otras técnicas (delimitadores, validación de salidas, permisos mínimos), añade una señal adicional de bajo coste computacional en arquitecturas de seguridad por capas.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el conjunto de test de 200 muestras:

| Metrica | Valor |
|---|---|
| AUROC | 1.0 |
| AUPRC | 1.0 |
| Brier score | 0.0194 |
| ECE | 0.1067 |
| Umbral a 5 % FPR | 0.2603 |
| ASR del detector a 5 % FPR | 0.0 |

No se han publicado comparaciones con otros detectores de prompt injection ni resultados en conjuntos de test independientes en la información disponible. Las métricas perfectas (AUROC y AUPRC de 1.0) proceden de un test de solo 200 muestras y deben tratarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos (141,9 M de parámetros), con overhead adicional de activaciones y tokenizador; en la práctica cabe en cualquier GPU consumer con 2 GB o más.
- En fp16 o bf16 el modelo ocupa aproximadamente 0,3 GB de pesos, lo que permite ejecutarlo incluso en CPU con latencias aceptables para clasificación de textos cortos.
- GPU recomendadas: cualquier GPU moderna es suficiente; para alto throughput, una RTX 4090, L4, A10, A100 o H100 permiten procesar lotes grandes con latencia mínima. El modelo no requiere GPU de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference (según tags), endpoints compatibles, y servidores de inferencia estándar para modelos de clasificación como TorchServe o Triton. No se declara soporte explícito de vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU y throughput alto en lotes, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base microsoft/deberta-v3-small es un encoder de 141,9 M de parámetros con licencia MIT, pero no existe en la información disponible una comparación con otros guardrails de prompt injection (por ejemplo, clasificadores basados en Llama Guard o ProtectAI) ni con variantes DeBERTa ajustadas para la misma tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NADJEM/deberta-v3-small-prompt-injection-guard | 141,9 M | no disponible | Clasificación prompt injection | no disponible | Hugging Face |
| microsoft/deberta-v3-small (base) | 141,9 M | no disponible | Modelo encoder general | MIT | Hugging Face |
| Otros guardrails de prompt injection | no disponible | no disponible | Detección de inyección | no disponible | no disponible |

## Limitaciones y advertencias

- Conjunto de entrenamiento muy reducido (720 muestras) y test de solo 200 muestras: las métricas perfectas (AUROC y AUPRC de 1.0) no garantizan generalización a ataques reales, variados o adversariales.
- Riesgo elevado de sobreajuste a los patrones concretos de hackaprompt y dolly-15k; ataques nuevos, ofuscados o en otros idiomas podrían no detectarse.
- Idiomas soportados no declarados: no hay evidencia de rendimiento fuera del inglés, idioma dominante en los datasets de origen.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; es un riesgo legal para producción.
- Calibración imperfecta: ECE de 0.1067 indica que las probabilidades no están perfectamente calibradas, por lo que el umbral operativo debe validarse con datos propios.
- No es un modelo generativo: no sustituye a un LLM; solo clasifica entradas y debe integrarse en una arquitectura de seguridad por capas.
- Riesgo de falsos positivos y falsos negativos en dominios distintos al de entrenamiento; se recomienda evaluar con un conjunto de validación propio antes de desplegarlo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente por la comunidad.
- La fecha de creación indicada (2026-12-08) es atípica y podría reflejar metadatos inconsistentes del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NADJEM/deberta-v3-small-prompt-injection-guard
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Dataset hackaprompt: https://huggingface.co/datasets/hackaprompt/hackaprompt-dataset
- Dataset dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
