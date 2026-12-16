# mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-GGUF` es una coleccion de cuantizaciones GGUF del modelo base `InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4`, un modelo de lenguaje de arquitectura Qwen4 con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token (la nomenclatura A3B indica un diseno de mezcla de expertos con activacion dispersa). El modelo base deriva de la familia Qwen4 y ha sido ajustado por InterpreticAI para eliminar las capas de rechazo tipicas de los modelos alineados, de ahi el sufijo "Uncensored". El trabajo de cuantizacion lo firma mradermacher, un conocido distribuidor de pesos GGUF para inferencia local.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 35B con activacion de 3B en hardware de consumo mediante cuantizaciones de 2 a 8 bits, con tamanos que van desde 25,7 GB (Q2_K) hasta 60,4 GB (Q8_0). El repositorio incluye ademas ficheros `mmproj` (multi-modal projection), lo que sugiere soporte de entrada multimodal, aunque la model card no detalla las capacidades exactas.

El modelo esta publicado bajo licencia Apache 2.0 y solo declara soporte de ingles en sus metadatos. Los pesos completos en bf16 alcanzan 56.376.690.560 parametros segun los metadatos del Hub, y el repositorio GGUF ocupa 413 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 (transformer con mezcla de expertos, segun nomenclatura A3B) |
| Parametros totales | 56.376.690.560 (pesos completos reportados por el Hub); 35B nominales en el nombre del modelo |
| Parametros activos | Aproximadamente 3B (indicado por el sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (declarado en metadatos del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); bf16 en el modelo base |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen4 con un diseno de mezcla de expertos (MoE) de activacion dispersa: el nombre "35B-A3B" indica 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

El ajuste "Uncensored-v3_4" realizado por InterpreticAI corresponde a una variante que elimina o reduce los mecanismos de rechazo del modelo original. No se documenta en la informacion disponible la metodologia exacta de ese ajuste (fine-tuning, abliteration u otras tecnicas), ni datos sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La presencia de ficheros `mmproj` en el repositorio indica que el modelo base incorpora algun componente de proyeccion multimodal, pero no se detalla su naturaleza.

## Capacidades

- Generacion de texto conversacional en ingles, segun los metadatos y la etiqueta `conversational`.
- Arquitectura MoE con activacion de aproximadamente 3B parametros, orientada a un equilibrio entre calidad y coste de inferencia.
- Entrada multimodal probable: el repositorio incluye ficheros `mmproj-Q8_0` y `mmproj-f16` (proyeccion multimodal), lo que sugiere soporte de imagenes, aunque no se documenta explicitamente.
- Comportamiento sin capas de rechazo ("uncensored"), lo que permite respuestas sobre temas que los modelos alineados suelen declinar.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- **Inferencia local en estaciones de trabajo con GPU de 24 GB**: usando la cuantizacion Q2_K (25,7 GB) o Q3_K_S (27,9 GB) con offload parcial, o Q4_K_S (35,3 GB) en configuraciones con 48 GB de VRAM, se puede ejecutar el modelo en local con llama.cpp u Ollama sin depender de la nube.
- **Generacion de texto creativo sin filtros editoriales**: el ajuste "uncensored" es adecuado para escenarios de escritura de ficcion, guiones o contenido donde los modelos alineados aplican rechazos excesivos, siempre que el usuario asuma la responsabilidad del contenido generado.
- **Prototipado de asistentes conversacionales en ingles**: la etiqueta `conversational` y el formato GGUF permiten desplegar rapidamente un chatbot en ingles con llama.cpp o servidores compatibles con OpenAI API.
- **Evaluacion comparativa de cuantizaciones**: el repositorio ofrece 11 niveles de cuantizacion (de Q2_K a Q8_0) mas dos variantes de proyeccion multimodal, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de generacion sobre un mismo modelo base.
- **Investigacion sobre alineacion y seguridad**: la variante "uncensored" sirve como objeto de estudio para comparar el comportamiento de un modelo sin capas de rechazo frente a su version alineada, en entornos controlados de investigacion.
- **Despliegue en servidores con multiples GPU consumer**: las cuantizaciones Q5_K_M (41,6 GB) y Q6_K (51,8 GB) permiten servir el modelo en configuraciones de 2x RTX 4090 o 2x RTX 3090 con tensor parallelism en llama.cpp.
- **Procesamiento de entradas multimodales** (si se confirma el soporte): los ficheros `mmproj` permiten cargar el proyector multimodal en llama.cpp para tareas de descripcion de imagenes o preguntas visuales, aunque esta capacidad no esta documentada en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 26 GB (Q2_K) y 61 GB (Q8_0) solo para los pesos; hay que anadir el espacio para la cache KV, que depende de la longitud de contexto (no disponible).
- **GPU recomendadas**: A100 80 GB o H100 para Q8_0 sin offload; 2x RTX 4090 (48 GB) para Q4_K_M o Q5_K_M; RTX 4090 unica (24 GB) solo con cuantizaciones muy bajas y offload parcial a RAM.
- **Cabe en GPU consumer**: si, en configuraciones de 2x RTX 4090 o 2x RTX 3090 para cuantizaciones Q4 y Q5; en una unica GPU de 24 GB solo con Q2_K o Q3_K_S y offload.
- **Opciones de despliegue**: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui, servidores compatibles con la API de OpenAI que acepten GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en safetensors/bf16.
- **Latencia y throughput estimados**: no disponibles. Al ser un MoE con aproximadamente 3B parametros activos, el throughput por token deberia ser sustancialmente mayor que el de un modelo denso de 35B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_4 (este) | 35B nominales, ~3B activos | No disponible | Apache 2.0 | GGUF, bf16 | Variante uncensored, solo ingles declarado |
| Modelo base InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4 | 35B nominales, ~3B activos | No disponible | Apache 2.0 | safetensors (bf16) | Version sin cuantizar del mismo modelo |
| Qwen4-35B-A3B (familia original) | 35B nominales, ~3B activos | No disponible | Apache 2.0 (segun familia Qwen) | safetensors, GGUF | Version alineada de la que deriva el ajuste |
| Variantes i1-GGUF de mradermacher | 35B nominales, ~3B activos | No disponible | Apache 2.0 | GGUF con imatrix | Cuantizaciones ponderadas de mayor calidad |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento que permitan contrastarlo con alternativas de otros autores.

## Limitaciones y advertencias

- **Modelo "uncensored"**: el ajuste elimina o reduce las capas de rechazo, por lo que puede generar contenido sensible, ofensivo o inapropiado. No es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- **Solo ingles declarado**: los metadatos indican soporte unicamente de ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de fidelidad; como cualquier modelo de lenguaje, puede inventar hechos, citas o codigo.
- **Sesgos**: no se documenta ninguna evaluacion de sesgos; los modelos uncensored tienden a reproducir sesgos de los datos de entrenamiento sin las correcciones habituales del ajuste por RLHF.
- **Licencia Apache 2.0**: permite uso comercial, pero al tratarse de un modelo derivado de Qwen4 conviene verificar que la licencia del modelo original sea compatible y revisar las condiciones de la familia Qwen.
- **Contexto no documentado**: se desconoce la longitud maxima de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas.
- **Cuantizaciones de baja calidad**: Q2_K y Q3_K_S degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- **Soporte multimodal no confirmado**: la presencia de ficheros `mmproj` sugiere capacidad multimodal, pero la model card no la documenta; no debe asumirse en produccion sin verificacion.
- **Repositorio de 413 GB**: el espacio en disco necesario para descargar todas las cuantizaciones es elevado; conviene descargar solo la variante requerida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-GGUF
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-i1-GGUF
- Pagina de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-v3_4-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
