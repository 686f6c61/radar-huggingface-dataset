# 2000BC/afroxlmr-large-hausa-news-topics

## Resumen

AfroXLMR-large fine-tuned para clasificación de temas de noticias en hausa es un modelo de clasificación de texto derivado de Davlan/afro-xlmr-large, un encoder XLM-RoBERTa-large adaptado a lenguas africanas mediante fine-tuning adaptativo multilingüe (Alabi et al., 2022). El modelo ha sido ajustado sobre la porción en hausa del corpus MasakhaNEWS (Adelani et al., 2023) para clasificar artículos periodísticos en siete categorías: business, entertainment, health, politics, religion, sports y technology (ids 0 a 6 en ese orden).

El ajuste lo realizó Utin Ekpe Charles para el proyecto COEN870 de la Ahmadu Bello University (Zaria), replicando el baseline de AfroXLMR-large de MasakhaNEWS con un resultado de 92,06 de F1 ponderado en el conjunto de test en hausa, frente al 92,2 reportado en el artículo original. Con 559,9 millones de parámetros y un repositorio de 2,3 GB, es un modelo especializado de tamaño encoder grande, pensado para pipelines de clasificación documental en hausa, una lengua africana de bajos recursos donde los modelos multilingües genéricos suelen rendir peor.

Su relevancia radica en que demuestra que el fine-tuning adaptativo sobre lenguas africanas seguido de ajuste específico de tarea permite alcanzar métricas cercanas al estado del arte en clasificación de noticias en hausa, un caso de uso práctico para medios locales, agregadores y sistemas de moderación o indexación de contenido en esa lengua. El modelo tiene un uso moderado en el Hub (43 descargas, 0 likes) y no declara licencia explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-large (transformer encoder), base Davlan/afro-xlmr-large |
| Parametros totales | 559.897.607 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (XLM-RoBERTa-large admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; artefacto joblib adicional) |
| Idiomas soportados | hausa (ha) |
| Licencia | no disponible |
| Formato de pesos | safetensors, joblib |
| Tarea | text-classification (clasificacion de temas de noticias, 7 clases) |
| Dataset de ajuste | masakhane/masakhanews (porcion en hausa) |
| Tamano del repositorio | 2.3 GB |

## Arquitectura y entrenamiento

El modelo parte de Davlan/afro-xlmr-large, un encoder basado en XLM-RoBERTa-large (559,9 millones de parámetros) que fue adaptado a lenguas africanas mediante fine-tuning adaptativo multilingüe, según Alabi, Adelani, Mosbach y Klakow (COLING 2022). Sobre esa base se realizó un ajuste supervisado de clasificación de secuencias usando la porción en hausa de MasakhaNEWS, un corpus de noticias etiquetadas en siete temas.

El ajuste fue llevado a cabo por Utin Ekpe Charles en el marco del proyecto COEN870 de la Ahmadu Bello University, como replicación del baseline de AfroXLMR-large de MasakhaNEWS. No se dispone en la información proporcionada de detalles sobre hiperparámetros, número de épocas, datos de validación, ni de si hubo técnicas adicionales como destilación o regularización específica. El resultado reportado por el autor es 92,06 de F1 ponderado en el test en hausa, coherente con el 92,2 del artículo original.

## Capacidades

- Clasificación de texto en hausa en siete categorías: business, entertainment, health, politics, religion, sports y technology (ids 0-6).
- Clasificación de artículos periodísticos y documentos de noticias en hausa.
- Extracción de etiqueta temática a partir de texto de entrada (encoder de clasificación de secuencias).
- No soporta generación de texto, razonamiento generativo, código ni matemáticas: es un modelo discriminativo.
- No dispone de tool calling ni de capacidades de agentes o razonamiento multi-paso.
- Capacidad multilingüe limitada al hausa (el modelo base sí es multilingüe en lenguas africanas, pero el ajuste se centra en hausa).
- No tiene modo thinking, visión ni audio.

## Casos de uso

- Indexación temática de medios en hausa: clasificar automáticamente artículos de portales de noticias en hausa en las siete categorías para alimentar secciones, etiquetas y sistemas de búsqueda. El modelo está ajustado específicamente sobre noticias en hausa, por lo que la distribución de entrada coincide con la de producción.
- Agregadores de noticias regionales: asignar tema a titulares y cuerpos de noticias en hausa para agrupar contenido por categoría y personalizar feeds, aprovechando el F1 ponderado de 92,06 reportado en el test de MasakhaNEWS.
- Moderación y enrutamiento de contenido: dirigir artículos entrantes a equipos editoriales o flujos de revisión según el tema detectado (por ejemplo, salud o política) en redacciones que trabajan en hausa.
- Investigación en PLN para lenguas africanas: usar el modelo como baseline reproducible para experimentos de clasificación de noticias en hausa, comparando con el resultado de 92,2 del artículo de MasakhaNEWS.
- Análisis de tendencias mediáticas: procesar lotes históricos de noticias en hausa y contar la distribución de temas a lo largo del tiempo para estudios de agenda setting o cobertura temática.
- Sistemas de recomendación de contenido: clasificar artículos en hausa para construir perfiles de interés por tema y recomendar noticias relacionadas a lectores.
- Enriquecimiento de datasets: etiquetar automáticamente corpus no anotados en hausa para ampliar conjuntos de entrenamiento de otros modelos o para tareas posteriores de análisis.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| F1 ponderado (test hausa, MasakhaNEWS) | 92,06 | Resultado reportado por el autor del ajuste |
| F1 ponderado (test hausa, MasakhaNEWS) | 92,2 | Baseline AfroXLMR-large reportado en el articulo de MasakhaNEWS (Adelani et al., 2023) |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo, accuracy por clase, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,2 GB solo para pesos (559,9 M de parámetros), más memoria de activaciones y tokenizador; el repositorio ocupa 2,3 GB.
- En fp16/bf16: aproximadamente 1,1-1,2 GB de pesos, con margen adicional para activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16 (por ejemplo, RTX 3060, RTX 4060, T4). Para lotes grandes o entrenamiento, se recomienda A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs consumer con 6 GB o más de VRAM en fp16; en CPU es viable para inferencia por lotes con latencia mayor.
- Opciones de despliegue: transformers (pipeline de text-classification), TorchServe, ONNX Runtime, o exportación a otros runtimes; el artefacto joblib sugiere también uso con scikit-learn o pipelines personalizados. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos generativos).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / idioma | Rendimiento | Licencia |
|---|---|---|---|---|---|
| 2000BC/afroxlmr-large-hausa-news-topics | 559,9 M | no disponible (hasta 512 en XLM-R large) | Clasificacion de temas de noticias, hausa | F1 ponderado 92,06 (test hausa) | no disponible |
| Davlan/afro-xlmr-large | 559,9 M | hasta 512 | Modelo base multilingue africano (encoder) | No aplica sin ajuste de tarea | no disponible en esta ficha |
| Baseline AfroXLMR-large de MasakhaNEWS | 559,9 M | hasta 512 | Clasificacion de temas de noticias, hausa | F1 ponderado 92,2 (test hausa) | segun el articulo original |
| XLM-RoBERTa-large (base) | 559,9 M | hasta 512 | Modelo base multilingue generico (encoder) | No ajustado a hausa ni a la tarea | MIT (segun el modelo original) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al entrenarse sobre noticias en hausa de MasakhaNEWS, puede heredar los sesgos de cobertura temática del corpus.
- Riesgo de alucinación: al ser un modelo discriminativo de clasificación, no genera texto, por lo que el riesgo de alucinación se limita a etiquetas incorrectas en entradas fuera de distribución o ambiguas.
- Limitaciones de contexto e idioma: el modelo está ajustado únicamente para hausa; su uso en otras lenguas no está validado. La longitud máxima de contexto no se detalla en la información disponible (el base XLM-RoBERTa-large admite hasta 512 tokens).
- Restricciones de licencia: la licencia no está declarada en la información disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor o al repositorio.
- Caveats para producción: el modelo tiene un uso muy bajo en el Hub (43 descargas, 0 likes) y proviene de un proyecto académico (COEN870, Ahmadu Bello University); conviene validar su rendimiento en el dominio concreto antes de desplegarlo. El repositorio incluye un artefacto joblib además de los pesos safetensors, lo que puede requerir revisar el pipeline de carga.
- No se dispone de información sobre cuantizaciones soportadas ni sobre latencia/throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2000BC/afroxlmr-large-hausa-news-topics
- Modelo base: https://huggingface.co/Davlan/afro-xlmr-large
- Dataset MasakhaNEWS: https://huggingface.co/datasets/masakhane/masakhanews
- Articulo de AfroXLMR (Alabi et al., COLING 2022): no disponible como URL en la informacion proporcionada
- Articulo de MasakhaNEWS (Adelani et al., 2023): no disponible como URL en la informacion proporcionada
