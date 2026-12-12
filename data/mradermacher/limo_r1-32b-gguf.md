# mradermacher/limo_R1-32B-GGUF

## Resumen

limo_R1-32B-GGUF es la version cuantizada en formato GGUF del modelo AugustJW/limo_R1-32B, un modelo de lenguaje de 32.763.876.352 parametros (aproximadamente 32,8 mil millones) construido sobre una arquitectura transformer densa. La cuantizacion la mantiene el usuario mradermacher, conocido en Hugging Face por publicar versiones GGUF de multiples modelos para su uso en entornos de inferencia local. El modelo base parece derivar de la familia R1, orientada al razonamiento, aunque la model card no detalla el proceso de entrenamiento ni el linaje exacto.

El modelo resuelve el problema de ejecutar un LLM de gran tamano en hardware de consumo o en servidores sin GPUs de gama alta, ofreciendo cuantizaciones que van desde Q2_K (12,4 GB) hasta Q8_0 (34,9 GB). Esta pensado para generacion de texto conversacional en ingles, segun los metadatos de idioma declarados. Su relevancia actual radica en que permite desplegar un modelo de 32B con llama.cpp u Ollama en equipos con 16-24 GB de VRAM, algo inviable con los pesos originales en precision completa.

La informacion disponible es limitada: no se publican resultados de benchmarks, no se especifica la licencia y la model card del cuantizador es generica, centrada en el proceso de cuantizacion mas que en las capacidades del modelo. Esta ficha refleja unicamente los datos verificables de los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica variante concreta; probablemente decoder-only) |
| Parametros totales | 32.763.876.352 (aprox. 32,8B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 224,0 GB |
| Modelo base | AugustJW/limo_R1-32B |
| Cuantizador | mradermacher |
| Fecha de creacion | 2025-03-24 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base AugustJW/limo_R1-32B. Por el numero de parametros y la nomenclatura "R1", se trata presumiblemente de un transformer decoder-only denso de aproximadamente 32,8 mil millones de parametros, posiblemente derivado o inspirado en la familia DeepSeek-R1, aunque esta afirmacion no puede confirmarse con los datos proporcionados. No se especifica el numero de capas, dimensiones ocultas, cabezas de atencion ni el mecanismo de atencion empleado.

Tampoco se documentan los datos de entrenamiento: numero de tokens, composicion del corpus, uso de RLHF, DPO u otras tecnicas de alineacion. La model card del cuantizador se limita a describir el proceso de cuantizacion estatica (con la etiqueta interna "quantize_version: 2" y "output_tensor_quantised: 1"), e indica que no se han generado cuantizaciones ponderadas con imatrix. Todas las cuantizaciones son estaticas, lo que implica una calidad ligeramente inferior en los formatos de baja precision respecto a las versiones imatrix.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Razonamiento: la nomenclatura "R1" sugiere capacidades de razonamiento por pasos, aunque no se documenta explicitamente ni se confirma el uso de etiquetas think.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de lo implicito en el nombre.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio ni modalidades adicionales.

## Casos de uso

- Inferencia local en estaciones de trabajo: con la cuantizacion Q4_K_M (20,0 GB) el modelo cabe en GPUs de 24 GB como la RTX 4090, permitiendo ejecutar un modelo de 32B en local sin depender de la nube.
- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno en ingles, adecuado para entornos de desarrollo donde se quiera validar una idea antes de escalar a un modelo mayor o a una API.
- Despliegue en servidores con VRAM limitada: las cuantizaciones Q3_K_S (14,5 GB) o IQ4_XS (18,0 GB) permiten servir el modelo en GPUs de 16 GB o 24 GB respectivamente, con llama.cpp como backend.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes de cuantizacion, lo que facilita experimentar con el compromiso entre calidad y consumo de memoria para un mismo modelo base.
- Educacion e investigacion: util para estudiar el comportamiento de modelos de razonamiento de ~32B en entornos con recursos acotados, sin necesidad de infraestructura de centro de datos.
- Generacion de texto offline: al ser un GGUF ejecutable con llama.cpp u Ollama, puede desplegarse en entornos air-gapped donde no se permite el acceso a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: 12,4 GB
  - Q3_K_S: 14,5 GB
  - Q3_K_M: 16,0 GB
  - Q3_K_L: 17,3 GB
  - IQ4_XS: 18,0 GB
  - Q4_K_S: 18,9 GB
  - Q4_K_M: 20,0 GB
  - Q5_K_S: 22,7 GB
  - Q5_K_M: 23,4 GB
  - Q6_K: 27,0 GB
  - Q8_0: 34,9 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; A100 40 GB o H100 para Q6_K y Q8_0; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para Q3_K_S.
- Cabe en GPU de consumo: si, en la RTX 4090 con cuantizaciones hasta Q5_K_M; en GPUs de 16 GB con Q2_K, Q3_K_S o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Al ser cuantizaciones estaticas, no se benefician de las optimizaciones de imatrix.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base AugustJW/limo_R1-32B antes de cualquier despliegue en produccion.
- Solo ingles: los metadatos declaran unicamente el idioma ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, lo que dificulta evaluar su idoneidad frente a alternativas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan medidas de mitigacion especificas.
- Sesgos: no se documenta el corpus de entrenamiento ni los procesos de alineacion, por lo que no es posible evaluar sesgos conocidos.
- Cuantizaciones estaticas: al no haber versiones imatrix, las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad mas que sus equivalentes ponderadas.
- Informacion del modelo base muy escasa: no se conoce la longitud de contexto, lo que limita la planificacion de casos de uso que requieran ventanas largas.
- Repositorio de 224 GB: el conjunto completo de cuantizaciones ocupa un espacio considerable; conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/limo_R1-32B-GGUF
- Modelo base: https://huggingface.co/AugustJW/limo_R1-32B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#limo_R1-32B-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
