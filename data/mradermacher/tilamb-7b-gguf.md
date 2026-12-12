# mradermacher/TiLamb-7B-GGUF

## Resumen

TiLamb-7B-GGUF es la version cuantizada en formato GGUF del modelo TiLamb-7B, publicado originalmente por el usuario YoLo2000 en Hugging Face. Esta version la mantiene mradermacher, un creador conocido por producir cuantizaciones estaticas de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base tiene 6.977.794.048 parametros (aproximadamente 7B) y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7B en hardware de consumo mediante cuantizaciones que van desde 2,8 GB (Q2_K) hasta 14,1 GB (f16). El modelo esta etiquetado con el idioma tibetano (codigo `bo`), lo que lo convierte en una opcion poco habitual para experimentacion con lenguas de bajos recursos. No obstante, la informacion publica sobre el modelo base es muy limitada: no se detallan la arquitectura interna, los datos de entrenamiento ni los resultados de benchmarks.

Al tratarse de una cuantizacion estatica (sin imatrix ni quants ponderados, segun indica el propio autor), el objetivo es ofrecer una via sencilla de desplegar el modelo en local con perdida de calidad controlada. La ficha se completa con los datos disponibles y se marca explicitamente como "no disponible" todo aquello que la model card no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido por el uso de transformers y GGUF) |
| Parametros totales | 6.977.794.048 (aproximadamente 7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | tibetano (bo) segun la etiqueta de la model card; no se detalla cobertura adicional |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 61,9 GB (incluye todas las cuantizaciones) |
| Cuantizacion mas pequena | Q2_K, 2,8 GB |
| Cuantizacion mas grande | f16, 14,1 GB |
| Fecha de creacion | 2024-12-31 |
| Descargas | 728 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base TiLamb-7B. Por el nombre, el tamano (aproximadamente 7B) y el uso de la libreria transformers, se trata presumiblemente de un transformer decoder-only, pero la model card no confirma ni el tipo de atencion, ni el numero de capas, ni la dimension oculta. Tampoco se documenta si emplea tecnicas como atencion lineal, mezcla de expertos o arquitecturas hibridas.

Respecto al entrenamiento, la informacion publica es practicamente inexistente: no se especifican el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. La unica senal sobre el dominio linguistico es la etiqueta `bo` (tibetano), que sugiere un enfasis en ese idioma, aunque sin datos que permitan evaluar la calidad o la cobertura real. Esta cuantizacion, por su parte, es estatica y no incluye variantes imatrix, tal como advierte el autor.

## Capacidades

- Generacion de texto autoregresiva, segun el formato estandar de los modelos causales en transformers y GGUF.
- Capacidad multilingue limitada segun la etiqueta oficial: tibetano (bo); no se documentan otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo thinking.
- Compatible con endpoints y con el ecosistema llama.cpp gracias al formato GGUF.
- No se detallan capacidades especificas de codigo o matematicas.

## Casos de uso

- Experimentacion linguistica con tibetano: el modelo puede emplearse para probar generacion de texto en una lengua de bajos recursos, comparando salidas entre cuantizaciones Q4_K_M y Q8_0 para medir el impacto de la cuantizacion en ese idioma.
- Despliegue en portatiles sin GPU dedicada: la cuantizacion Q2_K (2,8 GB) permite cargar el modelo en CPU con llama.cpp y realizar pruebas de inferencia basica en equipos con 8 GB de RAM.
- Prototipado rapido de aplicaciones de chat: con Q4_K_S (4,1 GB, marcada como "fast, recommended" por el autor) se puede integrar un servidor local compatible con la API de OpenAI y validar flujos conversacionales.
- Investigacion sobre cuantizacion: al ofrecer 12 variantes desde Q2_K hasta f16, el repositorio sirve para estudiar la degradacion de perplejidad y calidad entre tipos de cuantizacion en un modelo de 7B.
- Evaluacion comparativa de modelos pequenos: util como linea base en experimentos que comparen modelos de 7B en tareas de generacion libre, especialmente en contextos multilingues.
- Educacion y docencia: permite demostrar el funcionamiento de un pipeline completo (descarga GGUF, carga con llama.cpp u Ollama, generacion) sin requerir infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 3 GB; Q4_K_M aproximadamente 4,5 GB; Q5_K_M aproximadamente 5,5 GB; Q6_K aproximadamente 6 GB; Q8_0 aproximadamente 8 GB; f16 aproximadamente 14,5 GB.
- GPU recomendadas: para f16, una GPU con 16 GB o mas (RTX 4080, RTX 4090, A100); para Q8_0, 8-10 GB (RTX 3060 Ti, RTX 4060 Ti 16 GB); para Q4_K_M, 6 GB o mas (RTX 3060, RTX 2060).
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones; Q4_K_M funciona en GPUs con 6 GB de VRAM y Q2_K incluso en equipos con 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI basados en llama.cpp; vLLM y TGI requeririan convertir los pesos a safetensors, no incluidos en este repo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TiLamb-7B-GGUF | aproximadamente 7B | no disponible | Apache 2.0 | GGUF | Enfocado en tibetano; cuantizaciones estaticas |
| Qwen2.5-7B-Instruct-GGUF | 7,6B | 32.768 tokens (128K en variantes) | Apache 2.0 | GGUF | Multilingue amplio, tool calling, benchmarks publicos |
| Llama-3.1-8B-Instruct-GGUF | 8B | 131.072 tokens | Llama 3.1 Community License | GGUF | Multilingue, uso comercial con restricciones |
| Mistral-7B-Instruct-v0.3-GGUF | 7,2B | 32.768 tokens | Apache 2.0 | GGUF | Multilingue, function calling |

La comparativa se limita a parametros y licencia, ya que no hay datos de rendimiento publicados para TiLamb-7B. Frente a alternativas como Qwen2.5-7B o Llama-3.1-8B, TiLamb-7B carece de documentacion sobre contexto, benchmarks y capacidades de tool calling, lo que dificulta una evaluacion objetiva.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible verificar la calidad del modelo en tareas estandar.
- Informacion muy escasa sobre el modelo base: se desconocen arquitectura, datos de entrenamiento y proceso de alineacion.
- Cobertura linguistica practicamente limitada al tibetano segun la etiqueta oficial; el rendimiento en castellano o ingles no esta documentado y probablemente sea deficiente.
- Riesgo elevado de alucinacion y de respuestas incoherentes en dominios no entrenados, al no haber datos de evaluacion.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general.
- No se ofrecen cuantizaciones imatrix ni ponderadas, lo que limita la calidad maxima alcanzable en tamanos pequenos.
- Aunque la licencia es Apache 2.0, el uso comercial deberia acompanarse de una evaluacion propia del modelo base y de sus posibles sesgos, no documentados.
- El repositorio ocupa 61,9 GB; la descarga completa no es necesaria, pero conviene seleccionar una unica cuantizacion.
- No hay garantias de mantenimiento: la ultima actualizacion del repo es de diciembre de 2026 y el autor no ha publicado actividad reciente en GitHub.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/TiLamb-7B-GGUF
- Modelo base: https://huggingface.co/YoLo2000/TiLamb-7B
- Pagina de resumen de cuantizaciones del autor: https://hf.tst.eu/model#TiLamb-7B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del autor: https://github.com/mradermacher
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
