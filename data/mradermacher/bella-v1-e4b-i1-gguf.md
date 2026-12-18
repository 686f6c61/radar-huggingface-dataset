# mradermacher/bella-v1-e4b-i1-GGUF

## Resumen

bella-v1-e4b-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base juiceb0xc0de/bella-v1-e4b, un modelo de lenguaje conversacional de aproximadamente 7.500 millones de parametros segun los metadatos del Hub (7.518.069.290). El sufijo "e4b" del nombre sugiere una arquitectura de tipo MoE con unos 4.000 millones de parametros activos, aunque no hay confirmacion oficial en la informacion disponible. El modelo esta etiquetado como conversacional y en ingles.

El valor practico de este repositorio no reside en el modelo original, sino en el trabajo de cuantizacion: mradermacher publica 25 variantes GGUF con cuantizacion por imatrix (metodo i1), desde IQ1_S de 3,4 GB hasta Q6_K de 6,3 GB, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. El repositorio acumula 5.374 descargas y ocupa 111,7 GB en total.

Es relevante ahora porque las cuantizaciones imatrix de baja precision (IQ2, IQ3) permiten desplegar modelos de ~7,5B en GPUs de 8 GB o incluso en CPU con RAM limitada, manteniendo una calidad razonablemente superior a las cuantizaciones estaticas equivalentes. No obstante, la ausencia de model card del modelo base, licencia y datos de entrenamiento limita seriamente su evaluacion para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el sufijo "e4b" sugiere MoE con ~4B activos, sin confirmar) |
| Parametros totales | 7.518.069.290 (~7,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; mas archivo imatrix |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones del base en formato transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base juiceb0xc0de/bella-v1-e4b: la model card del repositorio de cuantizacion no la describe, y no se ha proporcionado documentacion adicional. Los metadatos del Hub indican 7.518.069.290 parametros totales y la etiqueta "conversational", lo que apunta a un modelo ajustado para dialogo. El sufijo "e4b" es consistente con una arquitectura MoE de ~4B parametros activos, pero es una inferencia no verificada.

Tampoco hay datos sobre el dataset de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. La unica informacion tecnica concreta es el proceso de cuantizacion: mradermacher aplica cuantizacion ponderada por imatrix (i1) sobre el modelo convertido a GGUF, un metodo que calibra la importancia de cada tensor con un dataset de calibracion para reducir el error de cuantizacion frente a las cuantizaciones estaticas. El repositorio incluye el archivo imatrix (0,1 GB) para que terceros generen sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del modelo.
- No hay informacion sobre capacidades de razonamiento, codigo o matematicas.
- No hay informacion sobre soporte de tool calling o function calling.
- No hay informacion sobre capacidades de agentes o razonamiento multi-paso.
- Multilingue: no disponible; solo se declara ingles.
- No hay informacion sobre modo de pensamiento, vision, audio u otras capacidades especiales.

## Casos de uso

- Chat local en hardware de consumo: con las variantes Q4_K_M (5,4 GB) o IQ4_XS (5,2 GB) el modelo cabe en GPUs de 8 GB y permite ejecutar un asistente conversacional en ingles sin conexion mediante llama.cpp u Ollama.
- Prototipado rapido de aplicaciones conversacionales: las cuantizaciones IQ3_S o Q3_K_M (~4,8-5,0 GB) permiten levantar un endpoint de chat en portatiles con GPU de 6-8 GB para validar prompts y flujos antes de pasar a un modelo mayor.
- Despliegue en CPU con RAM limitada: las variantes IQ2_M (3,9 GB) o IQ3_XXS (4,1 GB) permiten inferencia en equipos sin GPU dedicada, utiles para demos offline o entornos aislados.
- Generacion de cuantizaciones propias: el archivo imatrix incluido (0,1 GB) permite a desarrolladores crear sus propias cuantizaciones GGUF calibradas con llama.cpp, ajustando el equilibrio tamano/calidad a su hardware.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 25 variantes del mismo modelo, lo que permite medir el impacto de la precision (de IQ1_S a Q6_K) en perplejidad y calidad de salida para un modelo de ~7,5B.
- Integracion en pipelines de inferencia local: al ser GGUF compatible con llama.cpp, Ollama y servidores compatibles con endpoints, puede integrarse en herramientas de escritorio o scripts de automatizacion que requieran un modelo conversacional ligero en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del archivo GGUF mas overhead de contexto): IQ1_S ~3,4 GB; IQ2_M ~3,9 GB; IQ3_S ~4,8 GB; IQ4_XS ~5,2 GB; Q4_K_M ~5,4 GB; Q5_K_M ~5,9 GB; Q6_K ~6,3 GB. Anadir aproximadamente 1-2 GB para la cache KV segun longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las variantes Q4-Q6; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) para IQ3/IQ4 con contexto moderado.
- Cabe en GPU de consumo: si, en todas las variantes hasta Q6_K en GPUs de 8 GB o superiores; las variantes IQ2/IQ3 caben incluso en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores GGUF compatibles con endpoints; el modelo base en transformers puede servirse con vLLM o TGI, pero las cuantizaciones GGUF requieren runtimes GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables verificados en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bella-v1-e4b-i1-GGUF | ~7,5B totales | no disponible | no disponible | GGUF (25 cuantizaciones) |
| Modelos comparables de ~7-8B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo critico para produccion.
- Model card del modelo base no disponible: se desconoce la arquitectura exacta, el dataset de entrenamiento y los sesgos conocidos.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks ni evaluaciones publicadas, no hay evidencia de fiabilidad.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" y "mostly desperate".
- El repositorio ocupa 111,7 GB; descargar todas las variantes no es practico, conviene seleccionar una o dos.
- No hay informacion sobre soporte de tool calling, agentes o contexto largo, lo que limita su uso en aplicaciones agenticas.
- El modelo base tiene 0 likes y no hay senales de mantenimiento o comunidad; el soporte a largo plazo es incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/bella-v1-e4b-i1-GGUF
- Modelo base: https://huggingface.co/juiceb0xc0de/bella-v1-e4b
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/bella-v1-e4b-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#bella-v1-e4b-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
