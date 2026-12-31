# alberto-jant/Deep-Subloops-16

## Resumen
Deep Subloops 16 es un modelo de lenguaje de investigación de tipo mixture-of-experts (MoE) desarrollado por alberto-jant, derivado de Sparse Subloops 16 (PR 162 de cervanteslabs/parametro-golfo) y del Cauce Léxico de EduardGilM (PR 48). El modelo emplea una arquitectura MoE con 130.277.104 parámetros totales y 93.579.944 parámetros ejecutados por token, con enrutamiento top-1 sobre 16 expertos por visita. Su diseño ABABCDCD comparte expertos en los bloques A y B, mientras que las dos visitas de C y D utilizan bancos independientes con inicialización idéntica.

El modelo está orientado a cuatro idiomas ibéricos (castellano, catalán, gallego y euskera) y se ha entrenado sobre el conjunto de datos rubenfb23/parametro-golfo-train con una ventana de contexto de 1000 tokens. Los resultados publicados por el autor se reportan en términos de bits-per-byte (BPB) ponderado v1.2 en cinco cortes EMA (prefijos de 1 a 50, 125, 250, 375 y 500 millones de tokens). No se trata de un modelo de producción sino de un artefacto de investigación con código personalizado (`custom_code`) en transformers y sin licencia especificada en la información disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con enrutamiento top-1 sobre 16 expertos por visita; patrón ABABCDCD con expertos compartidos en A y B y bancos independientes en C y D |
| Parametros totales | 130.277.104 |
| Parametros activos | 93.579.944 |
| Longitud de contexto | 1000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (castellano), ca (catalán), gl (gallego), eu (euskera) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento
Deep Subloops 16 es un modelo MoE derivado de Sparse Subloops 16 (PR 162 de cervanteslabs/parametro-golfo) y del Cauce Léxico de EduardGilM (PR 48). La innovación estructural reside en el patrón ABABCDCD: los expertos de los bloques A y B se comparten entre las dos visitas, mientras que las dos visitas de los bloques C y D utilizan bancos de expertos independientes con inicialización idéntica. El enrutamiento es top-1 sobre 16 expertos en cada visita, lo que da lugar a los 93.579.944 parámetros efectivamente ejecutados frente a los 130.277.104 totales.

El entrenamiento se realizó con semilla 101, procesando las primeras 500.000 filas del dataset `rubenfb23/parametro-golfo-train` en orden, con una longitud de contexto de 1000 tokens y cinco cortes EMA. La evaluación reportada por el autor usa BPB ponderado v1.2 con prefijos de 1 a 50, 125, 250, 375 y 500 millones de tokens. No consta información sobre número total de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni optimizador.

## Capacidades
- Generación de texto en cuatro lenguas ibéricas: castellano, catalán, gallego y euskera.
- Modelado de lenguaje autorregresivo con ventana de contexto de 1000 tokens.
- Enrutamiento MoE con expertos parcialmente compartidos (patrón ABABCDCD) que reduce el coste computacional por token frente al total de parámetros.
- Uso como modelo base de investigación para experimentos de arquitecturas MoE dispersas.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio en la información disponible.
- No se menciona modo de razonamiento extendido (etiquetas think) ni capacidades multimodales.

## Casos de uso
- Investigación sobre arquitecturas MoE dispersas: el patrón ABABCDCD con bancos de expertos independientes en C y D permite estudiar el efecto de compartir parámetros entre visitas y medirlo con BPB ponderado en cortes controlados.
- Experimentación en lenguas minoritarias ibéricas: es uno de los pocos modelos MoE publicados que declara soporte conjunto de catalán, gallego y euskera, útil para estudiar el comportamiento de enrutamiento por lengua en un contexto corto de 1000 tokens.
- Reproducción de resultados de PR 162 y PR 48: el modelo sirve como referencia reproducible (semilla 101, dataset fijado, cortes EMA definidos) para validar implementaciones de Sparse Subloops.
- Pruebas de fine-tuning de bajo coste: con 2,6 GB en disco y ~93,6 M parámetros activos, es viable ajustar con recursos modestos para estudiar transferencia entre las cuatro lenguas declaradas.
- Evaluación de métricas BPB en modelos pequeños: los valores publicados (1.258535, 1.168278, 1.119692, 1.079230, 1.030928 a 500 M tokens) permiten usar el modelo como baseline cuantitativo en pipelines de evaluación propios.
- Análisis de eficiencia de cuantización en MoE: al tener una fracción alta de parámetros no activados por token (aprox. 28 %), permite medir el impacto de distintas cuantizaciones sobre expertos que rara vez se activan.
- Docencia y divulgación: ilustra de forma concreta cómo se combinan enrutamiento top-1, inicialización compartida y evaluaciones por BPB con prefijos crecientes.

## Benchmarks y rendimiento
El autor publica únicamente valores de BPB ponderado v1.2 (menor es mejor) sobre el dataset de entrenamiento/evaluación, en cinco cortes EMA con prefijos crecientes de tokens. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Metrica | Prefijo 1-50 M | 125 M | 250 M | 375 M | 500 M |
|---|---|---|---|---|---|
| BPB ponderado v1.2 | 1.258535 | 1.168278 | 1.119692 | 1.079230 | 1.030928 |

## Requisitos de hardware
- Peso en disco: 2,6 GB según el tamaño del repositorio en Hugging Face (formato safetensors).
- VRAM estimada para inferencia en fp16/bf16: del orden de 2,6-3,5 GB para los 130,3 M parámetros totales, más overhead de activaciones y buffers de enrutamiento.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,3-1,8 GB; en 4 bits: aproximadamente 0,7-1,2 GB (estimaciones derivadas del tamaño de parámetros; no hay cuantizaciones oficiales publicadas).
- Cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB), en GPUs de portátil con ≥4 GB y en CPU con suficiente RAM.
- Despliegue: la model card indica `transformers` con `custom_code`, por lo que requiere cargar el código remoto del repositorio. No consta soporte oficial en vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos GGUF, llama.cpp/Ollama no son viables sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay datos suficientes en la información proporcionada para comparar con alternativas concretas en términos de benchmarks. Se ofrece una comparativa estructural mínima con los proyectos de los que deriva.

| Aspecto | Deep Subloops 16 | Sparse Subloops 16 (PR 162, cervanteslabs/parametro-golfo) | Cauce Léxico (PR 48, EduardGilM) |
|---|---|---|---|
| Tipo | MoE derivado | MoE disperso base | Componente léxico |
| Parametros totales | 130.277.104 | no disponible | no disponible |
| Parametros activos | 93.579.944 | no disponible | no disponible |
| Contexto | 1000 | no disponible | no disponible |
| Idiomas | es, ca, gl, eu | no disponible | no disponible |
| Licencia | no disponible en la ficha | Apache-2.0 (según la model card para el código fuente) | Apache-2.0 (según la model card) |
| Disponibilidad | Repo HF 2,6 GB, safetensors | PR en GitHub | PR en GitHub |

## Limitaciones y advertencias
- Estado experimental: la propia model card describe el modelo como "modelo base de investigación"; no hay evidencia de ajuste por instrucciones ni de evaluación en tareas downstream.
- Contexto muy limitado: 1000 tokens restringen su uso a tareas cortas o de completado local; no es adecuado para conversaciones multi-turno largas ni para procesar documentos.
- Licencia no especificada: la ficha de Hugging Face no declara licencia, aunque la model card menciona Apache-2.0 para el código fuente. Antes de cualquier uso comercial debe confirmarse la licencia de los pesos con el autor.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad, tasas de alucinación ni medidas de safety; es esperable un comportamiento no alineado propio de un modelo base de 130 M parámetros.
- Sesgos: el entrenamiento usa las primeras 500.000 filas de un único dataset (`rubenfb23/parametro-golfo-train`) sin información sobre su composición; los sesgos resultantes son desconocidos y no auditados.
- Cobertura idiomática desigual: declara cuatro idiomas, pero no se aportan métricas por idioma; el rendimiento en euskera y gallego puede ser sustancialmente inferior al del castellano.
- Requiere `custom_code`: la carga en transformers necesita ejecutar código remoto del repositorio, lo que implica una superficie de riesgo de seguridad y una dependencia de la implementación del autor.
- Sin soporte documentado de cuantización ni de servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama); el despliegue en producción exigiría trabajo adicional.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparativas frente a modelos de tamaño similar; las únicas métricas publicadas son de BPB en los cortes EMA del propio autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alberto-jant/Deep-Subloops-16
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Referencia PR 162 de cervanteslabs/parametro-golfo: no disponible como URL en la información proporcionada.
- Referencia PR 48 de EduardGilM (Cauce Léxico): no disponible como URL en la información proporcionada.
