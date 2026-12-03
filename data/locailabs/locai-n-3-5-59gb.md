# locailabs/Locai-N-3.5-59GB

## Resumen

Locai-N-3.5-59GB es una versión comprimida del modelo multimodal NVIDIA Nemotron 3.5 Super VL 120B-A12B en precisión NVFP4, desarrollada por Locai Labs mediante su algoritmo propietario de compresión SPACE. El modelo reduce el checkpoint original de 75,0 GB a 58,7 GB (un 22% menos) podando un 25% de los expertos de la arquitectura Mixture-of-Experts, pasando de 120B a 93B parámetros totales pero manteniendo los mismos 12B parámetros activos por token. El objetivo es claro: hacer que un modelo de clase 120B quepa en una única GPU RTX Pro 6000 de 96 GB con espacio suficiente para la caché de contexto, que es precisamente el hardware que equipa la gama de ordenadores de IA Locai 1.

La estrategia de compresión es selectiva: SPACE dirige la poda hacia el conocimiento enciclopédico memorizado durante el preentrenamiento (closed-book knowledge), asumiendo que esos hechos pueden recuperarse mejor mediante búsqueda web. Por eso el modelo mantiene un 99% del rendimiento del original en tareas agénticas, de código, de instrucciones y de contexto largo, mientras que degrada notablemente el recuerdo factual sin herramientas (SimpleQA-Verified cae del 21,6% al 4,1%). Con acceso a un buscador, el modelo recupera la paridad con el original en tres benchmarks de conocimiento.

El modelo conserva las capacidades multimodales del original (texto e imagen de entrada, texto de salida), una ventana de contexto de 1M tokens y un cabezal MTP para decodificación especulativa. Está pensado para despliegues agénticos de alta concurrencia: según el autor, sirve hasta 50 agentes de código concurrentes en una sola RTX Pro 6000 con Locai OS, frente al colapso del modelo original a los 20 agentes con vLLM estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Nemotron H Omni), multimodal image-text-to-text |
| Parámetros totales | 93B (según model card); 51.303.156.106 según safetensors del repo |
| Parámetros activos | 12B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | NVFP4 (8-bit mixto, modelopt_mixed); no se listan otras variantes |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (custom_code, transformers) |

## Arquitectura y entrenamiento

Locai-N-3.5-59GB no es un modelo entrenado desde cero, sino el resultado de aplicar el algoritmo propietario SPACE sobre los pesos NVFP4 de NVIDIA Nemotron 3.5 Super VL 120B-A12B. La arquitectura de partida es un transformer Mixture-of-Experts de la familia Nemotron H Omni, con 120B parámetros totales y 12B activos por token, capacidades multimodales (texto e imagen de entrada) y un contexto de 1M tokens. La compresión consiste en podar el 25% de los expertos, lo que reduce el total a 93B parámetros manteniendo intactos los 12B activos por token y la misma precisión NVFP4 del original.

La innovación técnica central es la dirección selectiva de la poda: SPACE concentra la pérdida de capacidad en el conocimiento factual memorizado (closed-book knowledge), preservando las rutas de cómputo responsables de razonamiento agéntico, código, seguimiento de instrucciones y contexto largo. El modelo conserva además el cabezal MTP (Multi-Token Prediction) del original para decodificación especulativa. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que se trata de un derivado comprimido y no de un modelo entrenado de nuevo.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta texto e imágenes como entrada y produce texto como salida.
- Razonamiento agéntico multi-paso: mantiene el 99% del rendimiento del original en benchmarks agénticos (APEX Shortlist, AA-LCR, SWE-bench Verified con el agente OpenCode).
- Generación y edición de código: LiveCodeBench v6 al 87,1% y SWE-bench Verified al 68,9%, con soporte de tool calling implícito en flujos agénticos.
- Seguimiento de instrucciones: IFBench al 69,6% (avg@8), con una recuperación del 97% respecto al original.
- Contexto largo: ventana de 1M tokens, evaluada en AA-LCR v1.1 con un 67,4% (avg@16).
- Uso de herramientas de búsqueda: con un buscador y lector de páginas alcanza paridad con el original en QA de dominio abierto, HLE-Diamond y AA-Omniscience.
- Modo thinking: las evaluaciones del autor se realizaron con thinking activado (temperature 1.0, top_p 0.95).
- Decodificación especulativa mediante cabezal MTP incluido.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Atención al cliente automatizada con contexto largo: la ventana de 1M tokens permite mantener conversaciones multi-turno con historiales extensos, documentos de producto o transcripciones completas sin truncar, y el modo thinking mejora la coherencia en consultas complejas.
- Agentes de código concurrentes en producción: con Locai OS sobre una RTX Pro 6000 sirve hasta 50 agentes de codificación simultáneos, adecuado para pipelines de CI/CD, revisión automática de PRs o resolución de issues (SWE-bench Verified al 68,9%).
- Asistentes de investigación con búsqueda web: combinado con un buscador y lector de páginas, recupera la paridad con el modelo original en QA de dominio abierto (75,4%) y HLE-Diamond con búsqueda (33,2%), lo que lo hace idóneo para tareas de investigación profunda donde el conocimiento debe actualizarse en tiempo real.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto largo, útil en flujos de extracción y resumen documental.
- Despliegue en hardware de una sola GPU: encaja en una RTX Pro 6000 de 96 GB con margen para la caché de contexto, lo que permite ofrecer inferencia de clase 120B en entornos con restricciones de espacio o presupuesto de GPU.
- Automatización de tareas de oficina con herramientas: el soporte de tool calling y razonamiento multi-paso permite orquestar APIs, hojas de cálculo y sistemas internos en flujos agénticos.
- Evaluación y prototipado de agentes: su perfil de rendimiento (99% de recuperación en preserve set) lo convierte en un sustituto económico del Nemotron original para desarrollar y validar agentes antes de escalar.

## Benchmarks y rendimiento

Resultados publicados por el autor, en porcentaje, con temperature 1.0, top_p 0.95, thinking activado, usando NeMo Gym v0.7.0 y vLLM 0.30 sobre pesos NVFP4.

| Benchmark | Locai-N-3.5-59GB | Nemotron 3.5 Super 120B NVFP4 |
|---|---|---|
| IFBench (avg@8) | 69,6 | 71,7 |
| APEX Shortlist (avg@16) | 88,2 | 88,4 |
| AA-LCR v1.1 (avg@16) | 67,4 | 69,1 |
| LiveCodeBench v6 (avg@3) | 87,1 | 86,9 |
| SWE-bench Verified (avg@3) | 68,9 | 70,1 |
| Open-domain QA (con búsqueda) | 75,4 | 76,7 |
| HLE-Diamond (con búsqueda) | 33,2 | 33,5 |
| AA-Omniscience (con búsqueda) | 61,2 | 60,9 |
| Open-domain QA (sin herramientas) | 40,6 | 64,5 |
| HLE-Diamond (sin herramientas) | 10,7 | 11,4 |
| AA-Omniscience (sin herramientas) | 16,3 | 22,4 |
| SimpleQA-Verified | 4,1 | 21,6 |
| MMLU-Pro | 82,6 | 86,3 |

Recuperación de puntuación en el preserve set: media del 99% y mediana del 99%. La verbosidad aumenta un 8% de media (mediana +10%) en los benchmarks no agénticos. En cargas agénticas de código (trazas AgentX con prompts de 70-80K tokens), el modelo sirve hasta 50 agentes concurrentes en una RTX Pro 6000 con Locai OS; con vLLM estándar y la receta de NVIDIA, el original colapsa a los 20 agentes y Locai-N-3.5-59GB a los 30.

## Requisitos de hardware

- VRAM estimada: 58,7 GB de pesos en NVFP4, más la caché KV para contexto largo; encaja en una GPU de 96 GB con margen.
- GPU recomendada: NVIDIA RTX Pro 6000 (96 GB), que es el objetivo de diseño del modelo; también cabe en A100 80 GB o H100 80 GB con contexto más limitado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en NVFP4; requeriría cuantizaciones adicionales no publicadas.
- Despliegue: transformers con custom_code, vLLM (probado con vLLM 0.30 y 0.32) y Locai OS, el sistema operativo de IA de Locai 1 que gestiona el offload de la caché KV a memoria de CPU.
- Latencia y throughput: en cargas agénticas de código con prompts de 70-80K tokens, hasta 50 agentes concurrentes en una RTX Pro 6000 con Locai OS; el modelo original colapsa a los 20 agentes y este a los 30 con vLLM estándar. No se publican cifras absolutas de tokens por segundo ni de TTFT.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Locai-N-3.5-59GB | 93B | 12B | 1M | NVFP4 | OpenMDW-1.1 | Hugging Face |
| NVIDIA Nemotron 3.5 Super VL 120B-A12B NVFP4 | 120B | 12B | 1M | NVFP4 | OpenMDW-1.1 | Hugging Face |
| Nemotron 3.5 Super 120B (versión no cuantizada) | 120B | 12B | 1M | BF16 | OpenMDW-1.1 | Hugging Face |

La comparativa directa con el modelo base muestra que Locai-N-3.5-59GB sacrifica conocimiento factual sin herramientas (SimpleQA-Verified 4,1% frente a 21,6%; MMLU-Pro 82,6 frente a 86,3) a cambio de un 22% menos de tamaño y una mayor concurrencia agéntica. No se dispone de datos de benchmarks frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Degradación severa del conocimiento factual sin herramientas: SimpleQA-Verified cae del 21,6% al 4,1% y MMLU-Pro del 86,3 al 82,6; no debe usarse como fuente de verdad enciclopédica sin búsqueda.
- Dependencia de herramientas externas para conocimiento: la paridad con el original solo se recupera con un buscador y lector de páginas, lo que añade latencia y complejidad operativa.
- Aumento de verbosidad: un 8% de media y un 10% de mediana más de tokens generados en benchmarks no agénticos, con picos del 12% en LiveCodeBench, lo que encarece la inferencia.
- Idioma: solo inglés según la model card; no se garantiza rendimiento en castellano u otros idiomas.
- Licencia OpenMDW-1.1: es una licencia "other" con términos propios; conviene revisar las condiciones de uso comercial antes de desplegar en producción.
- Algoritmo de compresión propietario: SPACE no es reproducible ni auditable públicamente, lo que limita la verificación independiente de las pérdidas.
- Discrepancia de parámetros: la model card declara 93B pero los safetensors suman 51,3B; conviene verificar el recuento real antes de dimensionar el hardware.
- Riesgo de alucinación: la poda dirigida al conocimiento incrementa la probabilidad de respuestas inventadas en dominios factuales.
- Contexto de 1M tokens: la caché KV a esa longitud exige offload a CPU en cargas altas, lo que puede afectar a la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locailabs/Locai-N-3.5-59GB
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Gama Locai 1: https://locailabs.com/locai-1
- Nota de prensa de NVIDIA sobre Nemotron: https://nvidianews.nvidia.com/news/nvidia-introduces-nemotron-for-science-to-accelerate-discoveries-with-agents
- Repositorio DeepResearcher (benchmark de QA): https://github.com/GAIR-NLP/DeepResearcher
