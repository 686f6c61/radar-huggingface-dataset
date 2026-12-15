# mradermacher/ProtScribe-SoT-RL-i1-GGUF

## Resumen

ProtScribe-SoT-RL-i1-GGUF es la versión cuantizada en formato GGUF del modelo ProtScribe-SoT-RL, un modelo de lenguaje especializado en diseño y ingeniería de proteínas desarrollado originalmente por Hanlard. La cuantización la realiza mradermacher, un conocido creador de versiones GGUF para modelos open source, e incluye cuantizaciones con imatrix (etiquetadas como i1) que preservan mejor la calidad en tamaños reducidos.

El modelo se construye sobre una arquitectura basada en transformers con aproximadamente 9.019 millones de parámetros totales, según los metadatos del Hub. Incorpora las técnicas "Structure-of-Thought" (SoT) y chain-of-thought aplicadas al dominio de las proteínas, con referencias a DPLM2 (protein language model) y a la familia Qwen3.5 en sus etiquetas, lo que sugiere una base de modelo de lenguaje general adaptada al dominio biológico mediante entrenamiento específico y refuerzo (RL).

Su relevancia radica en que ofrece una alternativa cuantizada y ejecutable localmente para tareas de diseño de proteínas y descubrimiento científico, con licencia Apache 2.0, lo que facilita su uso comercial e integración en pipelines de investigación. El repositorio acumula 3.482 descargas y un tamaño total de 113 GB, reflejando el amplio abanico de cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5 según etiquetas; adaptada al dominio de proteínas con DPLM2 y Structure-of-Thought) |
| Parametros totales | 9.019.339.264 (~9,02 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también static quants en repositorio separado |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato transformers safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un transformer de aproximadamente 9 mil millones de parámetros. Las etiquetas de la model card indican que combina conceptos de Qwen3.5 (probablemente como modelo base de lenguaje), DPLM2 (modelo de lenguaje de proteínas) y una metodología de "Structure-of-Thought" que aplica razonamiento estructurado tipo chain-of-thought al diseño de proteínas. El sufijo "RL" en el nombre sugiere un entrenamiento con refuerzo (reinforcement learning) para alinear o mejorar la generación de secuencias y estructuras proteicas.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO específicas más allá de lo que implica el sufijo RL. La model card del repositorio cuantizado no incluye detalles técnicos del entrenamiento original, solo metadatos y la lista de cuantizaciones. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto y razonamiento estructurado aplicado al dominio de proteínas (Structure-of-Thought y chain-of-thought).
- Diseño de proteínas: generación de secuencias y estructuras proteicas orientadas a ingeniería de proteínas.
- Descubrimiento científico asistido: apoyo a tareas de investigación biológica computacional.
- Modelo conversacional (etiqueta "conversational" en el Hub).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidad multimodal: la model card indica que es un "vision model" y que los archivos mmproj, si existen, se encuentran en el repositorio de cuantizaciones estáticas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Diseño computacional de proteínas: el modelo puede generar secuencias candidatas de aminoácidos a partir de especificaciones funcionales o estructurales, acelerando la fase de exploración en proyectos de ingeniería de proteínas.
- Análisis de estructura proteica asistido por razonamiento: gracias a las técnicas Structure-of-Thought, puede descomponer problemas de plegamiento o función en pasos intermedios, útil para investigadores que necesitan explicaciones trazables.
- Investigación en descubrimiento de fármacos: integrado en pipelines de cribado in silico para proponer variantes de proteínas con propiedades deseadas antes de validación experimental.
- Asistente conversacional para biólogos computacionales: al ser un modelo conversacional en inglés, puede responder consultas sobre diseño de proteínas y guiar a usuarios no expertos en el uso de herramientas bioinformáticas.
- Ejecución local en estaciones de trabajo científicas: las cuantizaciones GGUF (desde ~3 GB en IQ1_S hasta ~7,5 GB en Q6_K) permiten desplegar el modelo en GPUs de consumo o incluso CPU, facilitando su uso en entornos con requisitos de confidencialidad de datos.
- Generación de documentación y anotaciones de experimentos: puede redactar descripciones de variantes proteicas, hipótesis y resúmenes de resultados en inglés para informes de laboratorio.
- Prototipado rápido en entornos de investigación con presupuesto limitado: la disponibilidad de cuantizaciones de distintos tamaños permite ajustar el equilibrio calidad/recursos según la fase del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3 GB (IQ1_S, 3,0 GB) y ~7,5 GB (Q6_K) solo para los pesos cuantizados; hay que añadir memoria para el contexto KV, que depende de la longitud de contexto (no disponible).
- Cuantización recomendada para equilibrio calidad/velocidad: Q4_K_M (~5,8 GB) o Q4_K_S (~5,5 GB), ambas etiquetadas como "fast, recommended" y "optimal size/speed/quality" respectivamente.
- GPU recomendadas: para cuantizaciones Q4-Q6, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten ejecución holgada con contexto amplio; GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) pueden ejecutar cuantizaciones Q4 con contexto moderado.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 o inferiores en GPUs de 8 GB o más; las cuantizaciones IQ2/IQ3 (~3,4-4,8 GB) pueden caber en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia. Para el modelo base en transformers, vLLM o TGI serían opciones si el formato lo permite.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio total ocupa 113 GB, por lo que conviene descargar solo la cuantización deseada.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables en la misma categoría (modelos de lenguaje para diseño de proteínas cuantizados en GGUF) en la información proporcionada. El modelo base DPLM2 y otros modelos de proteínas como ESM-2 podrían ser alternativas conceptuales, pero no se dispone de datos comparativos verificables (parámetros, contexto, benchmarks) en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Datos comparativos |
|---|---|---|---|---|---|
| ProtScribe-SoT-RL-i1-GGUF | ~9,02 B | no disponible | Apache 2.0 | Sí | no disponible |
| DPLM2 (referencia en etiquetas) | no disponible | no disponible | no disponible | no disponible | no disponible |
| ESM-2 (alternativa de dominio) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo de dominio científico entrenado principalmente en inglés, puede presentar sesgos hacia datos de proteínas sobrerrepresentadas en la literatura.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar secuencias o afirmaciones plausibles pero incorrectas; en diseño de proteínas esto es crítico y requiere validación experimental.
- Limitaciones de contexto o idioma: el modelo está orientado al inglés; no se especifica la longitud de contexto, lo que limita la planificación de aplicaciones con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar la licencia del modelo base original (Hanlard/ProtScribe-SoT-RL) por si hubiera términos adicionales.
- Caveats para producción: las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) pueden degradar significativamente la calidad; la model card advierte explícitamente de "very low quality" en Q2_K_S y "for the desperate" en IQ1_S. Para producción se recomienda Q4_K_M o superior.
- El modelo se etiqueta como "vision model", pero los archivos mmproj (proyección multimodal) no están en este repositorio sino en el de cuantizaciones estáticas; si se necesita la capacidad visual hay que descargarlos por separado.
- El tamaño del repositorio (113 GB) puede complicar la descarga y el almacenamiento; se recomienda seleccionar únicamente el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/ProtScribe-SoT-RL-i1-GGUF
- Modelo base: https://huggingface.co/Hanlard/ProtScribe-SoT-RL
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/ProtScribe-SoT-RL-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#ProtScribe-SoT-RL-i1-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
