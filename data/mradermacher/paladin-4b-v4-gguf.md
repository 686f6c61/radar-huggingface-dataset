# mradermacher/paladin-4b-v4-GGUF

## Resumen

Paladin 4B v4 es un modelo de lenguaje de 4.022 millones de parametros (aproximadamente 4B) desarrollado originalmente por KeremTT y cuantizado a formato GGUF por mradermacher. Se trata de un modelo derivado de la familia Qwen3, segun indican las etiquetas del repositorio, y ha sido sometido a un proceso de fusión de adaptadores LoRA (lora-merged) sobre el modelo base. Su enfoque declarado es el ambito educativo (tag "education") y esta orientado a conversacion, con soporte para turco e ingles.

La relevancia de esta ficha radica en que se trata de una cuantizacion estatica publicada en GGUF, lo que permite ejecutar un modelo de 4B parametros en hardware de consumo. El repositorio de cuantizaciones ofrece un abanico de 12 variantes que van desde Q2_K (1,8 GB) hasta f16 (8,2 GB), lo que facilita el despliegue en escenarios con recursos limitados. El modelo base esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

No obstante, conviene senalar que el repositorio esta marcado con la etiqueta "archived" y que no se han publicado resultados de benchmarks ni detalles sobre el entrenamiento en la informacion disponible. La model card se limita a describir el proceso de cuantizacion, sin aportar informacion sobre la composicion del dataset, el numero de tokens de entrenamiento ni las tecnicas de alineacion empleadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3, segun etiquetas) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 36,4 GB (incluye todas las variantes) |
| Modelo base | KeremTT/paladin-4b-v4 |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio, que apuntan a un transformer decoder-only derivado de Qwen3 y con fusion de adaptadores LoRA. El modelo base KeremTT/paladin-4b-v4 fue entrenado o ajustado por KeremTT, y la version aqui descrita es una cuantizacion estatica realizada por mradermacher mediante su pipeline habitual (convert_type: hf, output_tensor_quantised: 1, quantize_version: 2).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras formas de alineacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card del cuantizador es puramente operativa y no incluye informacion sobre el proceso de entrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional en turco e ingles, segun los idiomas declarados en la model card.
- Razonamiento basico y respuesta a instrucciones, heredado de la familia Qwen3 (no verificado con benchmarks).
- Capacidad de ejecucion local en CPU y GPU gracias al formato GGUF y a las multiples cuantizaciones disponibles.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere integracion con infraestructuras de inferencia estandar.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue educativo en aulas y talleres: el modelo esta etiquetado como "education" y su tamano de 4B permite ejecutarlo en portatiles con GPU de gama media, lo que lo hace adecuado para demostraciones de IA generativa sin depender de la nube.
- Prototipado rapido de asistentes conversacionales en turco: al ser uno de los pocos modelos ligeros con soporte declarado de turco, sirve para validar flujos de chatbot antes de escalar a modelos mayores.
- Inferencia en dispositivos con recursos limitados: la variante Q4_K_M (2,6 GB) permite ejecutar el modelo en GPUs de 4-6 GB de VRAM o incluso en CPU con llama.cpp, util para entornos embebidos o sin acelerador.
- Traduccion y generacion de contenido bilingue turco-ingles: el modelo puede emplearse para tareas de redaccion y adaptacion de textos entre ambos idiomas en pipelines de publicacion.
- Generacion de codigo asistida en entornos de desarrollo locales: aunque no hay benchmarks que lo confirmen, la herencia de Qwen3 sugiere capacidades de codigo que pueden aprovecharse en editores con integracion local via GGUF.
- Experimentacion academica con cuantizacion: el repositorio ofrece 12 variantes de cuantizacion, lo que lo convierte en un banco de pruebas util para estudiar el impacto de la cuantizacion en la calidad de un modelo de 4B.
- Filtrado y clasificacion de texto en produccion: su bajo coste de inferencia permite usarlo como clasificador o generador de resumenes en pipelines de alto volumen donde un modelo mayor resultaria prohibitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y tampoco se aportan datos de perplexity comparativos entre las distintas cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB (Q2_K), 2,5-2,6 GB (Q4_K_S / Q4_K_M), 3,0 GB (Q5_K_M), 3,4 GB (Q6_K), 4,4 GB (Q8_0) y 8,2 GB (f16). Estas cifras corresponden al tamano del fichero y no incluyen el overhead de contexto KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para las variantes de mayor calidad; cualquier GPU con 4 GB o mas puede ejecutar Q4_K_M.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM para cuantizaciones Q4 y Q5; las variantes Q6_K y Q8_0 requieren 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Paladin 4B v4 (este) | 4,02B | no disponible | tr, en | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-3B | 3,09B | 32K (128K en variantes) | multilingue | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B | 3,21B | 128K | multilingue | Llama 3.2 Community | safetensors, GGUF |
| Phi-3.5-mini | 3,82B | 128K | multilingue | MIT | safetensors, GGUF |

Nota: los datos de los modelos comparativos son de referencia general y no provienen de la informacion proporcionada en esta ficha. El modelo Paladin 4B v4 no publica contexto ni benchmarks, por lo que la comparacion en rendimiento no es posible. Su principal diferenciador es el soporte declarado de turco y la disponibilidad de cuantizaciones GGUF estaticas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada sobre la calidad del modelo en tareas estandar, lo que impide garantizar su rendimiento en produccion.
- Repositorio archivado: la etiqueta "archived" sugiere que el autor no planea mantenerlo ni actualizarlo, con el riesgo de falta de soporte a largo plazo.
- Idiomas limitados: solo turco e ingles declarados; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Contexto desconocido: se desconoce la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.
- Riesgo de alucinacion: inherente a los modelos de 4B sin alineacion documentada; no se han publicado evaluaciones de fidelidad.
- Sesgos: no documentados; al no conocerse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de genero, etnia o idioma.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M estan marcadas como de menor calidad en la propia model card; para produccion se recomienda Q4_K_M o superior.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo derivado de Qwen3 conviene verificar que la cadena de licencias del modelo base sea compatible.
- Sin garantias del cuantizador: mradermacher no publica evaluaciones de las cuantizaciones, solo el proceso de conversion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/paladin-4b-v4-GGUF
- Modelo base: https://huggingface.co/KeremTT/paladin-4b-v4
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#paladin-4b-v4-GGUF
- Repositorio de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
