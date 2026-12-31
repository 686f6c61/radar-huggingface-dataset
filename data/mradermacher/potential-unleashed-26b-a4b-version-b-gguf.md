# mradermacher/Potential-Unleashed-26B-A4B-Version-B-GGUF

## Resumen

Potential-Unleashed-26B-A4B-Version-B es un modelo de lenguaje de gran escala obtenido mediante la fusión (merge) de otros modelos, publicado por el usuario Sorihon en Hugging Face y cuantizado a formato GGUF por mradermacher. Según los metadatos del Hub, el checkpoint completo contiene 25.233.142.046 parámetros (aproximadamente 25,2 mil millones), lo que encaja con la denominación comercial de "26B". La nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con unos 4 mil millones de parámetros activos por token, aunque la model card no detalla la configuración exacta del modelo base.

El modelo está orientado a un uso general de generación de texto y razonamiento en inglés, y se distribuye como cuantizaciones estáticas GGUF para facilitar la inferencia local con herramientas compatibles con llama.cpp. La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamaño en hardware de consumo mediante cuantización agresiva, si bien la documentación disponible es mínima.

Hay que subrayar que la información pública es muy escasa: no se detallan datos de entrenamiento, benchmarks ni licencia, y el número de descargas y likes registrados es cero en el momento de la consulta. Esta ficha recoge únicamente los datos verificables en el Hub y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mezcla de expertos (MoE) inferida por la nomenclatura "A4B"; configuración exacta no disponible |
| Parametros totales | 25.233.142.046 (aproximadamente 25,2 B) |
| Parametros activos | Aproximadamente 4 B según el nombre del modelo; cifra oficial no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16; complementos multimodales mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors en el modelo base; GGUF en esta cuantización |
| Modelo base | Sorihon/Potential-Unleashed-26B-A4B-Version-B |
| Tamano del repositorio | 151,7 GB |
| Creado en el Hub | 2026-12-31 |
| Creador de la cuantización | mradermacher |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo. Los metadatos y la etiqueta "A4B" indican que se trata de un modelo de mezcla de expertos con unos 26 mil millones de parámetros totales y alrededor de 4 mil millones activos, aunque no se especifica el número de expertos, la top-k de enrutamiento ni la dimensión de las capas.

El modelo base es una fusión creada con mergekit, según las etiquetas `mergekit` y `merge`. No se documentan los modelos participantes en la fusión, la estrategia empleada (por ejemplo, SLERP, TIES o DARE) ni los datos de entrenamiento o ajuste posterior (RLHF, DPO u otros). Tampoco se describe ninguna innovación técnica como decodificación especulativa o atención lineal. La cuantización GGUF es de tipo estático, generada con la versión 2 del proceso de mradermacher; no se ofrecen cuantizaciones ponderadas con imatrix, y la autora indica que probablemente no las planificará a menos que se soliciten mediante una discusión comunitaria. La presencia de archivos mmproj-Q8_0 y mmproj-f16 indica que el modelo base dispone de un componente multimodal, probablemente un proyector de visión, aunque no se documenta su funcionamiento.

## Capacidades

- Generación de texto autoregresivo en inglés.
- Razonamiento y respuesta a instrucciones de propósito general, condicionados a la calidad de la fusión subyacente, no evaluada públicamente.
- Componente multimodal presumiblemente soportado gracias a los archivos mmproj-Q8_0 y mmproj-f16 incluidos en el repositorio, aunque la model card no detalla qué modalidades o tareas vision-language cubre.
- Compatibilidad declarada con Transformers (`library_name: transformers`) y con herramientas de inferencia GGUF como llama.cpp, Ollama o LM Studio.
- Etiqueta `endpoints_compatible`, que indica que el repositorio puede servirse mediante la infraestructura de endpoints de Hugging Face.
- Soporte de tool calling, function calling, agentes y modo pensamiento: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Ejecución local de un modelo de escala 26B: la disponibilidad de cuantizaciones Q4_K_M y Q5_K_M permite desplegar el modelo en una única GPU de gama alta de consumo (por ejemplo, con 24 GB de VRAM) o en un Mac con memoria unificada de 32 GB o más, algo inviable con los pesos en fp16.
- Prototipado de aplicaciones de razonamiento en inglés: al ser un merge de modelos, puede usarse para generar explicaciones, resumir documentos o responder preguntas en entornos de desarrollo donde se quiera evitar una API externa.
- Inferencia multimodal experimental: los archivos mmproj-Q8_0 y mmproj-f16 permiten cargar un proyector de visión en llama.cpp, lo que habilita pruebas con entradas de imagen y texto, aunque la documentación no garantiza la calidad de los resultados.
- Evaluación comparativa de fusiones: investigadores que estudien técnicas de merge pueden usar este modelo como punto de partida para medir degradación causada por la cuantización en un modelo MoE grande.
- Despliegue en entornos con restricciones de red y privacidad: al ser pesos abiertos descargables del Hub, el modelo puede ejecutarse en máquinas aisladas sin conexión a internet, siempre que se tenga un cliente compatible con GGUF.
- Benchmarking interno de cuantización: el repositorio incluye una gradación amplia desde Q2_K hasta Q8_0, lo que permite a un equipo medir el compromiso entre tamaño y calidad en sus propios estándares.
- Servidores de inferencia con endpoints: la etiqueta `endpoints_compatible` permite servir el modelo en un endpoint gestionado de Hugging Face o en un servidor propio con vLLM o llama.cpp, para consumo interno de una organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, alrededor de 15 a 17 GB (25,2 B × 4,5 bits/parámetro más sobrecarga de contexto); en Q5_K_M, alrededor de 18 a 20 GB; en Q6_K, alrededor de 21 a 23 GB; en Q8_0, alrededor de 27 a 30 GB; en fp16 (x-f16), alrededor de 50 GB. En Q2_K, aproximadamente 9 a 10 GB. Estas cifras son estimaciones basadas en el número de parámetros y no en mediciones publicadas.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, RTX 6000 Ada o RTX 4090 para cuantizaciones Q4 y Q5; RTX 3090/4090 para Q3 y Q4; tarjetas con 16 GB o menos solo viables con Q2_K o Q3_K_S y contexto reducido.
- ¿Cabe en GPU de consumo? Sí, las cuantizaciones Q2_K, Q3_K y Q4_K caben en tarjetas de 24 GB (RTX 3090, RTX 4090). Las Q5 y Q6 pueden requerir gestión cuidadosa del contexto; Q8_0 no cabe en 24 GB sin offload a CPU.
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama y LM Studio para GGUF; vLLM y TGI solo si se dispone del modelo base en safetensors (no se distribuye en este repositorio). La etiqueta `endpoints_compatible` indica compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible, al no haberse publicado mediciones. Con 4 B de parámetros activos por token se espera una velocidad notablemente superior a la de un modelo denso de 25 B, pero no hay datos verificados.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Potential-Unleashed-26B-A4B-Version-B (esta cuantización) | 25,2 B | ~4 B (según nombre) | No disponible | No disponible | GGUF en Hugging Face; ningún dato de benchmarks |
| Modelos MoE dense-like de ~25-30 B (por ejemplo, variantes Mixtral-8x7B o Qwen MoE) | ~8x7 B / ~14 B | ~13 B / ~2,7 B | Hasta 32 K en algunas variantes | Licencias personalizadas o Apache 2.0 según familia | Amplia disponibilidad en GGUF y safetensors |
| Modelos densos de 24-27 B (por ejemplo, Mistral Small 24B o Gemma 2 27B) | 24-27 B | 24-27 B | 32 K a 128 K | Apache 2.0 / Gemma Terms | Amplia disponibilidad |

Nota: no se dispone de datos comparativos de rendimiento para este modelo concreto; la fila se ofrece como referencia de categoría y no procede de mediciones publicadas en la model card. Los modelos de la comparativa se citan como clase, no como evaluación directa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Probablemente hereda los sesgos de los modelos que componen la fusión, pero no se documenta la composición.
- Riesgo de alucinación: no disponible. No se han publicado evaluaciones de fiabilidad, y el origen como fusión (merge) puede aumentar la deriva respecto de los modelos base.
- Limitaciones de idioma: el modelo está etiquetado únicamente como inglés (`en`); el rendimiento en castellano u otros idiomas no está verificado y puede ser deficiente.
- Limitaciones de contexto: la longitud de contexto no está documentada; muchas cuantizaciones Q2 y Q3 degradan la calidad de forma notable, especialmente en modelos MoE.
- Restricciones de licencia: la licencia no está indicada en el Hub ni en la model card. Esto impide confirmar si el uso comercial está permitido; no se debe emplear en producción sin verificar la licencia del modelo base original.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes y no tiene documentación técnica. No hay evidencia pública de que el modelo funcione correctamente, y su calidad no ha sido evaluada de forma independiente.
- La cuantización x-f16 y Q8_0 requieren hardware con más de 30 GB de memoria; se utilizan principalmente para evaluación, no para producción.
- Las cuantizaciones ponderadas (imatrix) no están disponibles; la autora indica que puede no generarlas. Quien necesite mejor relación calidad-tamaño deberá solicitarlas o generarlas él mismo.
- Los archivos mmproj-Q8_0 y mmproj-f16 apuntan a una capacidad multimodal no documentada; su calidad y el formato de entrada soportado no están descritos.
- Cualquier despliegue en producción debería realizarse detrás de una evaluación adicional y con monitorización, dado el historial mínimo del repositorio.

## Enlaces

- [Cuántización GGUF en Hugging Face](https://huggingface.co/mradermacher/Potential-Unleashed-26B-A4B-Version-B-GGUF)
- [Modelo base: Sorihon/Potential-Unleashed-26B-A4B-Version-B](https://huggingface.co/Sorihon/Potential-Unleashed-26B-A4B-Version-B)
- [Página de resumen y descargas de la autora](https://hf.tst.eu/model#Potential-Unleashed-26B-A4B-Version-B-GGUF)
- [Readme de ejemplo sobre uso de GGUF (TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Notas sobre cuantización de Artefact2](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [FAQ y solicitudes de cuantización de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [Gráfica de calidad de cuantizaciones de ikawrakow](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Nethype GmbH, empresa financiadora del trabajo](https://www.nethype.de/)
