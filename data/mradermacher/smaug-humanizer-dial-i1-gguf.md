# mradermacher/Smaug-Humanizer-Dial-i1-GGUF

## Resumen

Smaug-Humanizer-Dial-i1-GGUF es una colección de cuantizaciones GGUF (con y sin imatrix) del modelo abacusai/Smaug-Humanizer-Dial, publicada por mradermacher. El modelo original es un transformer denso de aproximadamente 9.200 millones de parámetros (9.197.093.888 según los pesos en safetensors), afinado para tareas de "humanización" de texto y reescritura de diálogos. Esta variante no es un modelo nuevo, sino una redistribución optimizada para inferencia local con llama.cpp y otros runtimes compatibles con GGUF.

La relevancia de esta ficha radica en que el repositorio i1-GGUF ofrece cuantizaciones con imatrix (de Q2_K hasta Q6_K, pasando por IQ1_M, IQ2, IQ3, IQ4 y Q5), lo que permite ejecutar un modelo de casi 9B en hardware de consumo con un rango de tamaño de 4,1 GB a 7,7 GB por fichero. El modelo base está publicado bajo licencia Apache 2.0 y solo declara soporte para inglés, con etiquetas que lo asocian a reescritura de diálogo y humanización de texto.

Es importante subrayar que la model card del repositorio es escueta: no aporta información sobre arquitectura interna, datos de entrenamiento, benchmarks ni longitud de contexto. Todo lo que no figure en la información proporcionada se marcará como "no disponible" en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles internos no disponibles) |
| Parámetros totales | 9.197.093.888 (≈9,2B) |
| Parámetros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: Q2_K, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_S, IQ3_M, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_NL, Q5_K_S, Q5_K_M, Q6_K (variantes i1 con imatrix); también existen quants estáticos en el repo hermano |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo base) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base más allá de que se trata de un transformer de aproximadamente 9,2B parámetros. La model card indica que es un modelo de visión ("This is a vision model"), lo que sugiere que el modelo base podría incluir un codificador visual y ficheros mmproj; sin embargo, los mmproj no se distribuyen en este repositorio i1-GGUF sino en el repositorio estático hermano. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o similares.

En cuanto al proceso de cuantización, mradermacher aplica cuantización con imatrix (matriz de importancia) generada a partir del modelo base, lo que según la propia model card mejora la calidad frente a cuantizaciones estáticas del mismo tamaño. El repositorio incluye el fichero imatrix (`Smaug-Humanizer-Dial.imatrix.gguf`, 0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. La model card menciona compatibilidad con vLLM y endpoints, aunque la ejecución práctica de GGUF suele realizarse con llama.cpp u Ollama.

## Capacidades

- Generación de texto y reescritura: el modelo está etiquetado como "humanizer" y "rewriting", por lo que su uso previsto es reescribir texto para que suene más natural o humano.
- Diálogo conversacional: la etiqueta "dial" y "conversational" indica afinamiento para conversaciones multi-turno.
- Procesamiento de visión: la model card afirma que es un modelo de visión, aunque los ficheros mmproj están en el repositorio estático, no en este.
- Compatibilidad con vLLM y endpoints: la etiqueta "endpoints_compatible" sugiere despliegue en servicios de inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Humanización de textos generados por IA: el modelo puede reescribir borradores producidos por otros modelos para reducir marcas típicas de generación automática (frases formulaicas, estructuras repetitivas), aprovechando su afinamiento específico en "humanizer".
- Reescritura de diálogos en guiones y narrativa: dado su entrenamiento en "dial", puede reformular líneas de diálogo para que suenen más naturales en contextos de ficción o doblaje.
- Preprocesado de contenido para publicación: integrado en un pipeline, puede normalizar y suavizar textos antes de su publicación en blogs o documentación, con la ventaja de ejecutarse localmente en GGUF.
- Asistencia editorial en inglés: revisión de estilo de artículos y correos, reescribiendo párrafos para un tono más conversacional, con despliegue en una sola GPU de consumo.
- Prototipado de chatbots con tono humano: al ser conversacional y ligero en cuantizaciones Q4, sirve para experimentar con agentes de chat en local antes de escalar a modelos mayores.
- Evaluación de cuantizaciones: investigadores pueden usar los distintos niveles (IQ2 a Q6) para medir la degradación de calidad en tareas de reescritura, comparando imatrix frente a quants estáticos del repo hermano.
- Inferencia en entornos con recursos limitados: con cuantizaciones de 4-6 GB, puede desplegarse en estaciones de trabajo sin GPU dedicada de gama alta, usando llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de humanización o reescritura. Tampoco se aportan comparativas de perplejidad entre las distintas cuantizaciones, más allá de la gráfica genérica de ikawrakow enlazada en el README, que no es específica de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,1 GB (i1-Q2_K) y 7,7 GB (i1-Q6_K) solo para los pesos; hay que añadir el espacio para el contexto KV, que depende de la longitud de contexto no documentada. Como referencia práctica, para un modelo de ~9B en Q4_K_M se suele reservar 1-2 GB adicionales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M (RTX 3060 Ti, RTX 4060 Ti, RTX 3070); 12-16 GB para Q5/Q6 con contexto amplio (RTX 4070 Ti, RTX 4080, RTX 4090); A100/H100 no son necesarias para este tamaño, pero permitirían mayor throughput y contexto.
- ¿Cabe en GPU de consumo? Sí: las cuantizaciones Q4 (5,6-5,9 GB) caben en GPUs de 8 GB, y las Q5/Q6 en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; la etiqueta vLLM sugiere compatibilidad con ese runtime, aunque vLLM prioriza safetensors y AWQ/GPTQ, no GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles. Dependen del hardware y de la cuantización; a modo orientativo, un 9B en Q4_K_M en una RTX 4090 suele generar decenas de tokens por segundo, pero no hay datos publicados para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Smaug-Humanizer-Dial-i1-GGUF (este) | ≈9,2B | no disponible | apache-2.0 | GGUF | Afinado para humanización y diálogo; solo inglés |
| Smaug-Humanizer-Dial (base) | ≈9,2B | no disponible | apache-2.0 | safetensors | Modelo original de abacusai; misma funcionalidad |
| Smaug-Humanizer-Dial-GGUF (estático) | ≈9,2B | no disponible | apache-2.0 | GGUF | Quants estáticos del mismo autor; incluye mmproj |
| Modelos de reescritura genéricos (p. ej. variantes de Mistral/Llama afinadas) | 7-8B | variable | variable | safetensors/GGUF | Alternativas de tamaño similar, pero sin afinamiento específico en "humanizer" |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo entrenado solo en inglés, puede reflejar sesgos culturales y lingüísticos del corpus angloparlante.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede introducir contenido inventado al reescribir, especialmente en tareas de resumen o transformación agresiva.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no está documentada, lo que dificulta planificar despliegues con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (abacusai/Smaug-Humanizer-Dial) por si impone condiciones adicionales.
- Caveat de producción: el repositorio es una cuantización de terceros, no el modelo oficial; la calidad puede degradarse en cuantizaciones bajas (Q2, IQ1) y la model card no ofrece evaluaciones que lo cuantifiquen.
- Visión: aunque la model card afirma que es un modelo de visión, los ficheros mmproj no están en este repositorio, por lo que la funcionalidad visual requeriría descargar el repo estático.
- Fecha de creación: el repositorio figura creado el 2026-12-01, fecha futura respecto a la información habitual; conviene verificar su vigencia antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Smaug-Humanizer-Dial-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Humanizer-Dial
- Quants estáticos del mismo autor: https://huggingface.co/mradermacher/Smaug-Humanizer-Dial-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Smaug-Humanizer-Dial-i1-GGUF
- README de referencia de TheBloke sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de comparación de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
