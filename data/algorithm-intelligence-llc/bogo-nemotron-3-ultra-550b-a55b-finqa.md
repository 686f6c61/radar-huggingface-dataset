# algorithm-intelligence-llc/BOGO-Nemotron-3-Ultra-550B-A55B-FinQA

## Resumen

BOGO-Nemotron-3-Ultra-550B-A55B-FinQA es un ajuste fino de parámetros completos (full fine-tune) del modelo Nemotron 3 Ultra de NVIDIA, con 550 mil millones de parámetros totales y 55 mil millones activos por token (arquitectura MoE), especializado en el dominio financiero mediante un epoch de entrenamiento sobre el conjunto de datos FinQA. Lo desarrolla Algorithm Intelligence LLC, que lo entrena sobre un nodo de ocho GPU NVIDIA H200 utilizando BOGO, su optimizador de memoria eficiente, lo que permite un ajuste fino a esa escala en un único nodo.

El modelo parte de los pesos BF16 de `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16` y hereda su licencia OpenMDW-1.1. Su propósito es resolver tareas de razonamiento numérico y pregunta-respuesta sobre documentos financieros (estados de resultados, informes anuales, tablas contables), un nicho donde los modelos generalistas suelen fallar por la combinación de aritmética multietapa y contexto tabular.

Es relevante ahora porque demuestra que un ajuste fino de parámetros completos a escala de 550B es viable en hardware modesto (un solo nodo de 8x H200) gracias a técnicas de optimización de memoria. La model card advierte que el repositorio está en proceso de llenado y que los pesos se suben directamente desde el entrenamiento, por lo que deben tratarse como no verificados hasta que se publique la ficha completa con métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base Nemotron 3 Ultra |
| Parametros totales | 550B |
| Parametros activos | 55B (A55B, por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | OpenMDW-1.1 (licencia del modelo base) |
| Formato de pesos | safetensors (formato estándar de transformers; no confirmado en la información disponible) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Nemotron 3 Ultra de NVIDIA: un transformer con mezcla de expertos de 550B parámetros totales y 55B activos por token, lo que sitúa su coste de inferencia en el orden de un modelo denso de 55B. La información disponible no detalla el número de expertos, el mecanismo de enrutamiento ni la ventana de contexto del modelo base.

El entrenamiento consiste en un ajuste fino de parámetros completos durante un epoch sobre FinQA, un conjunto de datos de pregunta-respuesta financiera que exige razonamiento numérico sobre tablas y texto de informes corporativos. Se ejecutó en un nodo de ocho GPU NVIDIA H200 con BOGO, el optimizador de memoria eficiente de Algorithm Intelligence, que reduce el estado del optimizador para hacer viable el ajuste completo de todos los pesos a esa escala. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO posteriores.

## Capacidades

- Generación de texto y razonamiento en inglés, heredado del modelo base.
- Pregunta-respuesta sobre documentos financieros: extracción de cifras de tablas y texto, y razonamiento aritmético multietapa (FinQA).
- Razonamiento numérico y cálculo sobre datos contables (márgenes, variaciones interanuales, ratios).
- Capacidades generales del modelo base Nemotron 3 Ultra, no documentadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Análisis de estados financieros: el modelo puede responder preguntas del tipo "¿cuál fue el margen operativo de 2023?" extrayendo las cifras de tablas de informes anuales y realizando el cálculo, tarea para la que fue ajustado con FinQA.
- Extracción estructurada de KPIs: a partir de un 10-K o memoria anual, generar pares pregunta-respuesta y valores numéricos verificables para alimentar pipelines de datos financieros.
- Asistentes de research para analistas: consultas multi-turno sobre varios ejercicios contables, apoyándose en el conocimiento del modelo base y el ajuste específico en razonamiento numérico.
- Validación de cálculos en informes: contrastar ratios y variaciones calculadas por otros sistemas contra la respuesta del modelo sobre el documento fuente.
- Generación de resúmenes financieros con cifras: producir narrativas que citen magnitudes concretas extraídas de tablas, reduciendo el riesgo de cifras inventadas en comparación con un modelo generalista.
- Evaluación comparativa de modelos financieros: servir como referencia de ajuste fino a gran escala en benchmarks de QA financiero (FinQA) para equipos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las métricas de memoria, velocidad y puntuaciones del run se publicarán más adelante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; en BF16 los 550B parámetros ocupan aproximadamente 1,1 TB, por lo que requiere múltiples GPU de 80 GB (del orden de 14-16 H100/H200) o cuantización agresiva.
- GPU recomendadas: NVIDIA H200 o H100 para inferencia en BF16; el modelo base se entrenó en nodos de 8x H200.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090, 24 GB) en BF16 ni en cuantizaciones habituales de 4 bits sin descarga a CPU/RAM, dado el tamaño total de 550B.
- Opciones de despliegue: no disponibles en la información proporcionada; por formato transformers se esperaría compatibilidad con vLLM o TGI, pero no está confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Nemotron-3-Ultra-550B-A55B-FinQA | 550B | 55B | no disponible | OpenMDW-1.1 | Hugging Face (pesos sin verificar) |
| NVIDIA Nemotron-3-Ultra-550B-A55B (base) | 550B | 55B | no disponible | OpenMDW-1.1 | Hugging Face |
| Alternativas financieras de escala comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la información proporcionada, por lo que la comparativa se limita a parámetros y licencia.

## Limitaciones y advertencias

- Pesos no verificados: la model card advierte que el repositorio está en proceso de llenado y que los archivos deben tratarse como no verificados hasta la publicación de la ficha completa.
- Riesgo de alucinación en cifras: aunque el ajuste en FinQA busca mejorar el razonamiento numérico, un modelo de lenguaje puede generar magnitudes plausibles pero incorrectas; requiere validación contra la fuente.
- Dominio restringido: el ajuste se hizo sobre un único epoch de FinQA, lo que puede especializar en exceso y degradar capacidades generales del modelo base.
- Idioma: solo inglés según la model card.
- Licencia: OpenMDW-1.1, con términos específicos que deben revisarse antes de uso comercial (enlace en la sección de enlaces).
- Contexto y cuantizaciones no documentados: no hay información sobre la ventana de contexto efectiva ni sobre pesos GGUF o cuantizados.
- Sesgos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Nemotron-3-Ultra-550B-A55B-FinQA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16
- Dataset FinQA: https://github.com/czyssrs/FinQA
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
