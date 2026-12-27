# mradermacher/Thaleia-13.3B-G1m-20261206-initial-GGUF

## Resumen

Thaleia-13.3B-G1m-20261206-initial-GGUF es un repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo base Lambent/Thaleia-13.3B-G1m-20261206-initial, un modelo conversacional de 13.270.822.912 parámetros (aproximadamente 13,3 mil millones) orientado al inglés. El repositorio no contiene pesos originales en safetensors, sino versiones cuantizadas en formato GGUF listas para su uso con llama.cpp, Ollama y otros motores compatibles con este formato.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 13,3B en hardware de consumo mediante cuantizaciones que van desde 5,5 GB (Q2_K) hasta 14,8 GB (Q8_0). El modelo está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines propios. La información disponible sobre el entrenamiento, la arquitectura interna, la longitud de contexto o los datos de benchmarks es muy limitada: la model card del cuantizador es una plantilla estándar de mradermacher y no detalla las características técnicas del modelo base.

El repositorio tiene un tamaño total de 96,6 GB y registra 1.255 descargas y 2 likes en el momento de la consulta, con fecha de creación el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 13.270.822.912 (aproximadamente 13,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas; el modelo base original no se incluye en este repo) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. Los metadatos del Hub indican una librería de transformers, una etiqueta de pipeline conversacional, un tamaño de parámetros de 13,27 mil millones y una licencia Apache 2.0, pero no detallan si se trata de un transformer denso, un MoE o una arquitectura híbrida. Tampoco se especifica la longitud de contexto, la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT.

Lo único verificable sobre el proceso de generación de este repositorio es que mradermacher aplicó cuantización estática con la versión 2 del procedimiento de cuantización, con salida en formato HF convertida a GGUF y sin cuantización de tipo imatrix. La model card del cuantizador indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicación y que el autor no tiene planes confirmados de generarlas.

## Capacidades

- Generación de texto y conversación: el modelo está etiquetado como conversacional y orientado al inglés.
- Razonamiento y matemáticas: no hay información específica disponible sobre capacidades de razonamiento o cálculo.
- Generación de código: no se detalla en la documentación disponible.
- Tool calling / function calling: no se indica soporte en los metadatos.
- Agentes y razonamiento multi-paso: no se indica soporte.
- Capacidades multilingües: no; la model card y los tags indican únicamente inglés.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.
- Cuantización: disponible en el rango estándar de cuantizaciones GGUF (de Q2_K a Q8_0) con tamaño reducido para despliegue local.

## Casos de uso

- Despliegue local de un chat en inglés en una estación de trabajo con GPU de consumo: el modelo cuantizado en Q4_K_M (8,5 GB) cabe en GPU de 12-16 GB y proporciona conversación multi-turno sin depender de servicios en la nube.
- Prototipado de aplicaciones conversacionales en una sola máquina: usando el formato GGUF con llama.cpp u Ollama, se puede integrar el modelo en un servidor local para pruebas de concepto y validación de prompts con rapidez.
- Evaluación comparativa de modelos cuantizados: el repositorio ofrece once variantes de cuantización del mismo modelo, lo que permite medir la degradación de calidad respecto a Q8_0 en tareas concretas del propio pipeline.
- Ejecución en entornos con requisitos de soberanía del dato: al no requerir servicios externos y tener licencia Apache 2.0, es apto para prototipos en organizaciones que necesitan mantener la inferencia en local.
- Generación de texto en inglés sobre documentos internos: para tareas de resumen o redacción en inglés donde no se requiere contexto largo ni capacidades multilingües específicas.
- Base para experimentos de ajuste fino: al ser un modelo con licencia Apache 2.0 y tamaño moderado, puede servir como punto de partida en investigaciones que necesiten adaptar el modelo (aunque el ajuste fino se haría mejor sobre los pesos originales que sobre GGUF).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, según la cuantización indicada por el autor:
  - Q2_K: 5,5 GB de pesos.
  - Q3_K_S, Q3_K_M, Q3_K_L: 6,8 GB (Q3_K_M está marcado como calidad inferior).
  - IQ4_XS: 8,1 GB.
  - Q4_K_S y Q4_K_M: 8,5 GB (recomendados por el autor).
  - Q5_K_S y Q5_K_M: 10,1 GB.
  - Q6_K: 11,7 GB (calidad "muy buena" según el autor).
  - Q8_0: 14,8 GB (mejor calidad según el autor).
- GPU recomendadas: no se ha publicado una recomendación oficial. Por tamaño de pesos, las cuantizaciones de 5,5-8,5 GB encajan en GPU de consumo de 8-12 GB; las de 10-12 GB requieren 12-16 GB de VRAM; Q8_0 (14,8 GB) necesita al menos 16 GB de VRAM.
- Cabe en GPU de consumo: sí, con las cuantizaciones hasta Q5_K (10,1 GB) en GPUs de 12 GB o superiores; Q6_K y Q8_0 exigen GPUs de 16 GB o más.
- Opciones de despliegue compatibles con GGUF: llama.cpp, Ollama, y los motores compatibles con el formato GGUF. Los benchmarks publicados por el autor usan la referencia de TheBloke para el uso de GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada, ni de datos de benchmarks que permitan una comparación objetiva.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Thaleia-13.3B (cuantizado GGUF) | 13,27B | no disponible | Apache 2.0 | GGUF en HF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio contiene únicamente cuantizaciones GGUF; no es posible obtener información sobre la arquitectura o el entrenamiento del modelo a partir de la model card de mradermacher.
- Sesgos conocidos: no disponibles en la información proporcionada, aunque al ser un modelo entrenado exclusivamente en inglés es previsible que no se comporte de forma adecuada en otros idiomas.
- Riesgo de alucinación: no cuantificado; no hay benchmarks publicados.
- Limitaciones de contexto e idioma: solo inglés; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base original (Lambent/Thaleia-13.3B-G1m-20261206-initial) no ha sido evaluado en este documento.
- En producción: el autor advierte que las cuantizaciones estáticas pueden ofrecer menos calidad que las ponderadas o con imatrix; el propio autor indica que puede solicitarse su generación a través de una discusión comunitaria.
- El tamaño del repositorio (96,6 GB) puede resultar excesivo para descargas parciales; conviene descargar únicamente la cuantización deseada.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Thaleia-13.3B-G1m-20261206-initial-GGUF
- Modelo base: https://huggingface.co/Lambent/Thaleia-13.3B-G1m-20261206-initial
- Página del cuantizador para este modelo: https://hf.tst.eu/model#Thaleia-13.3B-G1m-20261206-initial-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
