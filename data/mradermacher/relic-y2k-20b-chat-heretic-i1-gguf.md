# mradermacher/Relic-Y2K-20B-Chat-heretic-i1-GGUF

## Resumen

Relic-Y2K-20B-Chat-heretic-i1-GGUF es el conjunto de cuantizaciones GGUF, generadas con el método imatrix/i-quants de mradermacher, del modelo cointeleporting/Relic-Y2K-20B-Chat-heretic. Se trata de un modelo conversacional de la familia "Relic", orientada a la simulación de puntos en el tiempo (point-in-time) con temática Y2K, y que además ha sido sometido a un proceso de "abliteration" (eliminación de rechazos, también etiquetado como heretic/uncensored) sobre datos de comportamiento dañino e inocuo de mlabonne.

El modelo base tiene, según su nombre, 20.000 millones de parámetros, y está pensado para generación de texto y chat reproducible en inglés, con una licencia Apache 2.0 permisiva. Este repositorio concreto aporta decenas de variantes de cuantización en formato GGUF (desde ~11,3 GB en IQ1 hasta ~21,3 GB en Q6_K) junto con el fichero de importance matrix, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama y similares.

Es relevante ahora porque combina dos tendencias recientes: modelos de rol o forecasting histórico ("relic") y derivados ablacionados que buscan eliminar filtros de contenido, distribuidos en formatos GGUF listos para inferencia local. La información pública disponible es escasa: la model card solo documenta el proceso de cuantización y la lista de ficheros.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformers) |
| Parámetros totales | 20B según el nombre del modelo (no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (quants ponderados/imatrix) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix/i-quants) y safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, atención, posición, número de capas o dimensiones ocultas). El identificador y los tags apuntan a un modelo de 20.000 millones de parámetros de tipo transformers, sin indicios de arquitectura híbrida o MoE.

El proceso de entrenamiento tampoco está documentado en la información disponible. Los metadatos declaran el uso de dos datasets de mlabonne (harmful_behaviors y harmless_alpaca), compatibles con un procedimiento de abliteration o ajuste para eliminar rechazos ("heretic", "uncensored", "decensored"). El autor de la cuantización indica que se empleó una importance matrix (imatrix) generada específicamente para producir los quants i1, lo que optimize la preservación de calidad en compresiones agresivas.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Comportamiento "desinhibido" (abliterated) que reduce los rechazos a peticiones sensibles.
- Orientación a simulación de contexto temporal "point-in-time" / Y2K (según los tags, no documentado en detalle).
- Razonamiento y generación de código: no verificado en la información.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: las variantes Q4_K_M (~15,1 GB) o Q4_K_S (~14,1 GB) pueden ejecutarse en tarjetas de 24 GB (RTX 4090, RTX 3090) con llama.cpp, permitiendo experimentación sin depender de la nube.
- Investigación sobre alineación y abliteration: el modelo permite estudiar cómo varía el rechazo de contenido frente a peticiones sensibles, comparándolo con variantes no ablacionadas.
- Prototipado de personajes o simulaciones de rol con estética Y2K: la orientación "relic" y la licencia Apache 2.0 facilitan embeberlo en proyectos de chatbot o juegos.
- Evaluación forense de cuantizaciones: los distintos niveles (IQ1 a Q6) permiten medir la degradación de calidad (perplejidad) frente al modelo base con hardware limitado.
- Pipelines de generación reproducible: el uso de imatrix y tags "reproducible" permite reconstruir los quants y verificar resultados.
- Despliegue en entornos aislados: al ser GGUF y Apache 2.0, puede integrarse en servicios internos sin conexión a internet, con la variante de cuantización ajustada al presupuesto de memoria disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre ~11,3 GB (IQ1/IQ2) y ~21,3 GB (Q6_K) solo para pesos; añadir overhead de contexto (típicamente 1-4 GB según longitud).
- GPU recomendadas: RTX 4090/3090 (24 GB) para quants de 14-16 GB con holgura; A6000/A100 40-80 GB para cuantizaciones altas y contextos largos.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o más usando Q4_K_S o inferiores; en 12 GB solo con cuantizaciones IQ2 o menores, con pérdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, entre otras herramientas compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables ni resultados de benchmarks que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El modelo base ha sido ablacionado ("heretic"/uncensored), por lo que puede producir contenido sensible o inapropiado sin filtros; requiere moderación adicional en producción.
- Solo idioma inglés declarado; el rendimiento en castellano no está verificado.
- La cuantización a niveles muy bajos (IQ1, IQ2, Q2_K) degrada notablemente la calidad; el propio autor advierte "very low quality" o "mostly desperate" en varias entradas.
- No se dispone de datos de arquitectura, entrenamiento, contexto máximo ni benchmarks; cualquier uso en producción requiere evaluación propia.
- Licencia Apache 2.0: permisiva, permite uso comercial, pero el comportamiento del modelo ablacionado puede contravenir políticas de contenido de la plataforma donde se despliegue.
- El tamaño del repositorio (292,6 GB) implica descargas grandes si se quieren todas las variantes.
- Riesgo de alucinación no cuantificado en la documentación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Relic-Y2K-20B-Chat-heretic-i1-GGUF
- Modelo base: https://huggingface.co/cointeleporting/Relic-Y2K-20B-Chat-heretic
- Quants estáticos: https://huggingface.co/mradermacher/Relic-Y2K-20B-Chat-heretic-GGUF
- Página de resumen de mradermacher: https://hf.tst.eu/model#Relic-Y2K-20B-Chat-heretic-i1-GGUF
- Guía de uso GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
