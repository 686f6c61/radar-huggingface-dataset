# fefofico/sovereignty_trained

## Resumen

`fefofico/sovereignty_trained` es un clasificador de texto multietiqueta (4 clases) entrenado con la técnica SetFit sobre el modelo de embeddings `microsoft/harrier-oss-v1-0.6b`. Lo publica el usuario `fefofico` en Hugging Face y su propósito aparente es clasificar fragmentos de discurso diplomático o jurídico internacional en función de si abordan el concepto de soberanía estatal (los ejemplos de la model card son citas de documentos de Naciones Unidas sobre uso de la fuerza, integridad territorial y soberanía limitada).

SetFit es un método de aprendizaje few-shot que combina el ajuste fino contrastivo de un Sentence Transformer con una cabeza de clasificación (en este caso, una regresión logística de scikit-learn), lo que permite obtener un clasificador funcional con muy pocos ejemplos etiquetados por clase. El resultado es un modelo pequeño (unos 596 millones de parámetros en el encoder) con una ventana de contexto declarada de 32.768 tokens, adecuado para clasificación documental de alta longitud y no para generación de texto.

Su relevancia es limitada pero concreta: es un ejemplo de pipeline SetFit aplicado a un dominio jurídico-diplomático especializado, reproducible y ligero, aunque con métricas modestas (F1 macro de 0,672) y sin información pública sobre el conjunto de datos de entrenamiento ni la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SetFit: Sentence Transformer (`microsoft/harrier-oss-v1-0.6b`) como encoder de embeddings + cabeza de clasificación LogisticRegression (scikit-learn) |
| Parametros totales | 596.049.920 (metadatos del Hub, correspondientes al encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (Maximum Sequence Length declarada) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (los ejemplos de la model card están en inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 2,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue el esquema estándar de SetFit en dos fases. Primero se ajusta el Sentence Transformer base (`microsoft/harrier-oss-v1-0.6b`) mediante aprendizaje contrastivo sobre pares de frases generados a partir de los ejemplos etiquetados; después se entrena una cabeza de clasificación —una regresión logística de scikit-learn— sobre los embeddings producidos por el encoder ya ajustado. La inferencia consiste en codificar el texto de entrada con el encoder y aplicar la regresión logística para obtener la clase predicha entre las 4 clases definidas.

No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un clasificador de este tipo). Tampoco se especifica el número de ejemplos por clase utilizados en el ajuste few-shot, dato clave para valorar la robustez del modelo. La innovación técnica relevante es la propia metodología SetFit (paper arXiv:2209.11055), que evita el prompt engineering y reduce drásticamente los requisitos de datos y cómputo frente al ajuste fino clásico de modelos de lenguaje.

## Capacidades

- Clasificación de texto en 4 clases sobre fragmentos de discurso jurídico o diplomático relacionados con soberanía estatal.
- Codificación de textos largos: la ventana declarada de 32.768 tokens permite procesar documentos completos o secciones extensas sin truncar.
- Aprendizaje few-shot: el pipeline SetFit está diseñado para funcionar con pocas muestras etiquetadas por clase.
- Extracción de embeddings de frase mediante el Sentence Transformer subyacente, reutilizable para búsqueda semántica o clustering.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling: es un clasificador, no un modelo generativo.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; los ejemplos de la model card están en inglés y no se declara cobertura de otros idiomas.

## Casos de uso

- Clasificación de resoluciones y declaraciones de Naciones Unidas: el modelo puede etiquetar automáticamente párrafos de documentos diplomáticos según su tratamiento de la soberanía, aprovechando la ventana de 32.768 tokens para procesar secciones extensas sin fragmentar en exceso.
- Análisis de corpus jurídico internacional: permite construir series temporales de frecuencia de argumentos sobre soberanía en tratados, declaraciones y sentencias, alimentando estudios cuantitativos de derecho internacional.
- Filtrado y enrutado documental en archivos diplomáticos: un pipeline que descarte o derive a revisión humana los documentos irrelevantes antes de un análisis más costoso, usando el clasificador como primera etapa de bajo coste.
- Monitorización de discurso político y mediático: detección de encuadres de "soberanía" en declaraciones oficiales o prensa, con la cautela de que el modelo se entrenó sobre registro jurídico y puede degradarse en otros dominios.
- Etiquetado asistido para anotadores humanos: pre-anotación de lotes de textos para que revisores corrijan las predicciones, reduciendo el tiempo de anotación en proyectos de creación de datasets.
- Búsqueda semántica sobre documentos soberanistas: reutilizar el encoder `microsoft/harrier-oss-v1-0.6b` ajustado para indexar embeddings y recuperar pasajes similares a una consulta, combinando recuperación y clasificación en un mismo pipeline.
- Prototipado rápido de clasificadores de dominio: servir como plantilla reproducible de SetFit para equipos que necesiten replicar el flujo con sus propios datos y clases.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (conjunto de evaluación "Unknown", split test, no verificados):

| Metrica | Valor |
|---|---|
| F1 macro | 0,6724 |
| F1 weighted | 0,6844 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos de referencia. El dataset de evaluación no está identificado, por lo que las cifras deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, el encoder de 596 millones de parámetros ocupa aproximadamente 1,2 GB de pesos; con overhead de activaciones y el tokenizador, entre 2 y 4 GB según el tamaño de lote y la longitud de secuencia. En cuantización de 8 bits bajaría a unos 0,6 GB de pesos, aunque no se distribuyen variantes cuantizadas.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; una RTX 3060, RTX 4060 o RTX 4090 cubren el caso con holgura. Para lotes grandes o secuencias cercanas a 32.768 tokens, se recomienda A100 o H100 por memoria y ancho de banda.
- Cabe en GPU de consumo: sí, en tarjetas de gama media con 4-8 GB de VRAM, especialmente si se procesan secuencias cortas o medias.
- Opciones de despliegue: la model card declara compatibilidad con `text-embeddings-inference` y `endpoints_compatible`; también puede servirse con la librería `setfit`/`sentence-transformers` en Python, o exportando el encoder a ONNX. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. Al ser un encoder de 0,6 B con cabeza logística, la latencia por petición debería ser de milisegundos en GPU de gama media para textos cortos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fefofico/sovereignty_trained | Clasificador SetFit (4 clases) | 596 M (encoder) | 32.768 tokens | No disponible | Hugging Face (0 descargas) |
| microsoft/harrier-oss-v1-0.6b | Sentence Transformer base | 596 M | No disponible en esta ficha | No disponible | Hugging Face |
| Clasificador SetFit genérico sobre MiniLM | Clasificador SetFit | ~22-33 M (encoder) | 512 tokens típicos | MIT/Apache según encoder | Hugging Face / GitHub |

La diferencia principal frente a un SetFit estándar sobre MiniLM es el tamaño del encoder (596 M frente a ~22-33 M) y la ventana de contexto mucho mayor, a costa de más VRAM y latencia. Frente al modelo base `microsoft/harrier-oss-v1-0.6b`, este modelo añade la cabeza de clasificación y el ajuste específico del dominio, pero pierde la generalidad del encoder original.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó sobre un subconjunto estrecho de discurso jurídico-diplomático en inglés; es probable que presente sesgo hacia ese registro y hacia las posturas representadas en los ejemplos de entrenamiento.
- Riesgo de alucinación: no aplica en sentido generativo (no produce texto libre), pero sí existe riesgo de clasificaciones erróneas confiadas; el F1 macro de 0,672 indica un margen de error considerable.
- Limitaciones de contexto e idioma: aunque la ventana declarada es de 32.768 tokens, no se documenta cómo se comporta el encoder en secuencias muy largas ni si el ajuste SetFit se realizó con textos de esa longitud. Los idiomas soportados no están declarados; los ejemplos son en inglés.
- Restricciones de licencia: la licencia no está disponible, lo que impide determinar si el uso comercial está permitido. No debe desplegarse en producción sin aclarar este punto con el autor.
- Caveats para producción: el dataset de entrenamiento y evaluación no está identificado, las métricas no están verificadas, el modelo tiene 0 descargas y 0 likes, y no hay documentación sobre el número de ejemplos por clase. Todo ello sugiere un artefacto experimental más que un modelo listo para producción.
- La cabeza de clasificación es una regresión logística entrenada sobre 4 clases concretas; no es posible añadir clases nuevas sin reentrenar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fefofico/sovereignty_trained
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Repositorio SetFit: https://github.com/huggingface/setfit
- Paper SetFit (arXiv:2209.11055): https://arxiv.org/abs/2209.11055
- Blogpost SetFit: https://huggingface.co/blog/setfit
- Documentación de Sentence Transformers: https://www.sbert.net
- Documentación de scikit-learn LogisticRegression: https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html
