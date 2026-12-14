# mradermacher/QVan-30B-i1-GGUF

## Resumen

QVan-30B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo QVan-30B, publicada por el usuario mradermacher. El modelo base (vantbhp/QVan-30B) cuenta con aproximadamente 27.016 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos densos de ~30B. Esta version esta pensada para inferencia local mediante llama.cpp y derivados, con cuantizaciones generadas usando imatrix (importance matrix) para preservar mejor la calidad en los niveles de compresion agresivos.

El interes de esta publicacion radica en que ofrece el modelo base en multiples niveles de cuantizacion (desde IQ1_S hasta Q6_K), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta configuraciones con multiples GPUs. La generacion con imatrix suele mejorar la fidelidad respecto a cuantizaciones estandar, especialmente en los niveles bajos.

No obstante, la informacion disponible es muy limitada: no se han publicado datos sobre la arquitectura interna, el dataset de entrenamiento, los idiomas soportados ni la licencia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo base no incluye una model card detallada en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, sin confirmar) |
| Parametros totales | 27.016.584.704 (~27B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones generadas con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base QVan-30B en los datos proporcionados. Por el numero de parametros (~27B) y el uso de cuantizaciones GGUF compatibles con llama.cpp, se trata con alta probabilidad de un transformer denso, pero no se confirma ni el tipo de atencion, ni si incorpora innovaciones como atencion lineal, decodificacion especulativa o arquitecturas hibridas.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica informacion tecnica relevante es que las cuantizaciones se han generado con imatrix (importance matrix), un metodo que pondera los pesos segun su importancia para reducir la perdida de calidad en niveles de compresion bajos. Se incluyen ademas cuantizaciones con la etiqueta "small" (small-IQ4_NL) y una gran variedad de niveles IQ, lo que sugiere un esfuerzo por ofrecer opciones para hardware con VRAM limitada.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante infraestructura compatible con la API de Hugging Face.
- Inferencia local en CPU y GPU mediante llama.cpp y sus derivados (Ollama, LM Studio, etc.).
- No se documentan capacidades especificas de codigo, matematicas, vision, audio, tool calling ni agentes.
- No se confirma soporte multilingue ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M o Q5_K_M (en torno a 17-20 GB) el modelo puede ejecutarse en una GPU de 24 GB o en configuraciones CPU+GPU, permitiendo asistentes conversacionales sin conexion.
- Prototipado de chatbots: la orientacion conversacional y el formato GGUF facilitan montar rapidamente un servidor de chat con llama.cpp u Ollama para pruebas internas.
- Experimentacion con cuantizaciones: el amplio rango de niveles (de IQ1_S a Q6_K) permite estudiar el impacto de la compresion en la calidad de las respuestas, util para investigacion sobre cuantizacion.
- Inferencia en hardware de gama media: las variantes IQ2 e IQ3 (aproximadamente 8-12 GB) permiten ejecutar el modelo en GPUs de consumo como RTX 3060 de 12 GB o RTX 4070, con la perdida de calidad asociada.
- Servicio de generacion de texto en entornos air-gapped: al ser un modelo local sin dependencias de API, encaja en despliegues con requisitos de privacidad estrictos.
- Evaluacion comparativa de modelos de ~30B: sirve como base para comparar el rendimiento de cuantizaciones imatrix frente a cuantizaciones estandar en tareas de generacion libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (para ~27B parametros):
  - IQ1_S / IQ1_M: aproximadamente 7-8 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: aproximadamente 8-10 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M / Q3_K_S / Q3_K_M / Q3_K_L: aproximadamente 11-14 GB.
  - IQ4_XS / small-IQ4_NL / Q4_0 / Q4_1 / Q4_K_S / Q4_K_M: aproximadamente 15-18 GB.
  - Q5_K_S / Q5_K_M: aproximadamente 18-20 GB.
  - Q6_K: aproximadamente 21-23 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4 y Q5 con comodidad; A100 40/80 GB o H100 para Q6_K y contextos largos; RTX 3090 (24 GB) como alternativa de consumo para Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con cuantizaciones IQ2/IQ3, y en RTX 4070 Ti / 4080 / 4090 con Q4 y superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de llama.cpp. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus cuantizaciones, por lo que no es posible establecer una comparativa rigurosa. Como referencia de categoria (modelos densos de ~27-32B en GGUF), podrian considerarse alternativas como Qwen2.5-32B-Instruct-GGUF o Gemma-2-27B-it-GGUF, pero no se aportan datos comparativos verificables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| QVan-30B-i1-GGUF | ~27B | no disponible | no disponible | GGUF |
| Qwen2.5-32B-Instruct-GGUF | ~32B | no disponible en esta ficha | Apache 2.0 (segun modelo base) | GGUF |
| Gemma-2-27B-it-GGUF | ~27B | no disponible en esta ficha | Gemma license (segun modelo base) | GGUF |

## Limitaciones y advertencias

- Informacion insuficiente: no se documentan arquitectura, dataset, idiomas ni licencia, lo que impide evaluar su idoneidad para produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base (vantbhp/QVan-30B) antes de cualquier despliegue.
- Riesgo de alucinacion: sin datos de alineacion ni benchmarks, no hay evidencia sobre la fiabilidad factual del modelo.
- Cuantizaciones agresivas: los niveles IQ1 e IQ2 degradan notablemente la calidad; solo recomendables cuando la VRAM es el factor limitante.
- Sin datos de sesgos: no se ha publicado informacion sobre sesgos conocidos ni evaluaciones de seguridad.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide su calidad.
- Contexto desconocido: se desconoce la ventana de contexto real, lo que limita el diseno de aplicaciones con documentos largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/QVan-30B-i1-GGUF
- Modelo base: https://huggingface.co/vantbhp/QVan-30B
