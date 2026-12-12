# mradermacher/Adhara2-WSV-Pulsar-12B-GGUF

## Resumen

Adhara2-WSV-Pulsar-12B-GGUF es la distribucion en formato GGUF del modelo Adhara2-WSV-Pulsar-12B, un modelo multimodal de 11.907.350.576 parametros (~11,9 mil millones) orientado a robótica, modelado del mundo (world model) y generacion de salida estructurada. El modelo original lo desarrolla hoilai-ltd y esta cuantizado por mradermacher, un mantenedor habitual de cuantizaciones GGUF en Hugging Face. La ficha del repo lo etiqueta con la arquitectura `gemma4_unified`, lo que indica una base de la familia Gemma 4 adaptada a tareas de vision y video-texto-a-texto.

El modelo esta pensado para tareas discriminativas y de representacion estructurada del entorno: grafos de escena (scene-graph), comprension de video e imagen y generacion de salidas estructuradas para pipelines roboticos. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y declara soporte de ingles y chino. El repositorio GGUF ofrece un abanico amplio de cuantizaciones (desde Q2_K de 4,9 GB hasta Q8_0 de 12,8 GB) mas los ficheros mmproj necesarios para el procesamiento multimodal.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de ~12B en hardware de consumo mediante llama.cpp y derivados, algo poco habitual en modelos de vision y video orientados a robotica. El repo acumula 6543 descargas, lo que sugiere interes en despliegues locales para prototipado de agentes fisicos y percepcion estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal, familia `gemma4_unified` |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base original en safetensors) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se construye sobre una arquitectura `gemma4_unified`, es decir, una variante unificada de la familia Gemma 4 con capacidades multimodales. El tag `video-text-to-text` y la presencia de ficheros mmproj confirman un codificador visual acoplado al transformer de lenguaje, orientado a procesar imagen y video ademas de texto. Los tags `world-model`, `scene-graph`, `structured-output` y `discriminative` apuntan a un entrenamiento especifico para representar el estado del entorno y producir salidas estructuradas (grafos de escena, relaciones entre objetos) mas que para generacion de texto abierta.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La cuantizacion la realiza mradermacher con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, partiendo de los pesos originales en safetensors de hoilai-ltd. Existe ademas una variante con cuantizaciones ponderadas/imatrix en el repositorio `mradermacher/Adhara2-WSV-Pulsar-12B-i1-GGUF`.

## Capacidades

- Comprension de imagen y video: procesa entradas visuales y de video-texto-a-texto gracias al codificador multimodal y a los ficheros mmproj.
- Modelado del mundo y grafos de escena: genera representaciones estructuradas del entorno, relaciones entre objetos y estados de escena.
- Salida estructurada: produce respuestas en formatos estructurados (JSON, grafos) adecuadas para consumo por otros sistemas.
- Razonamiento discriminativo: orientado a clasificar, etiquetar y decidir sobre el estado del entorno mas que a generar prosa libre.
- Capacidades multilingues limitadas a ingles y chino.
- Uso en pipelines roboticos: el pipeline declarado es `robotics`, con soporte para percepcion y toma de decisiones.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a traves de la infraestructura de Hugging Face.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Percepcion robotica en tiempo real: el modelo puede procesar flujos de imagen o video y devolver grafos de escena con objetos, posiciones y relaciones, sirviendo como modulo de percepcion en un robot movil. Su tamano de ~12B en Q4_K_M (7,5 GB) permite ejecutarlo en una GPU de consumo junto al resto del stack.
- Planificacion de manipulacion de objetos: a partir de una imagen de la escena, el modelo genera una representacion estructurada que un planificador downstream usa para decidir agarres y trayectorias, gracias a su entrenamiento en salida estructurada.
- Anotacion automatica de datasets de video: procesa video-texto-a-texto para etiquetar secuencias con descripciones estructuradas y relaciones entre entidades, acelerando la creacion de datasets de robotica.
- Control de calidad visual en linea de produccion: el modelo inspecciona imagenes y devuelve un grafo de estado con defectos y su localizacion, integrándose en un pipeline de inspeccion industrial.
- Prototipado local de agentes fisicos: con llama.cpp u Ollama, un investigador puede desplegar el modelo en una estacion de trabajo con una RTX 4090 (24 GB) usando Q8_0 (12,8 GB) mas el mmproj, sin depender de la nube.
- Investigacion en world models: el modelo sirve como base para experimentos de representacion del entorno y prediccion de estados, al estar etiquetado explicitamente como `world-model` y `discriminative`.
- Asistencia multimodal bilingue en entornos tecnicos: atencion a operarios en ingles o chino con soporte de imagen, por ejemplo para identificar componentes en una fotografia y devolver su descripcion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto y mmproj):
  - Q2_K: ~4,9 GB de pesos; ~6-7 GB de VRAM total.
  - Q4_K_M: ~7,5 GB de pesos; ~9-10 GB de VRAM total, recomendado por el autor como rapido.
  - Q6_K: ~9,9 GB de pesos; ~12-13 GB de VRAM total.
  - Q8_0: ~12,8 GB de pesos; ~15-16 GB de VRAM total.
  - Hay que sumar el mmproj (0,2 GB en f16 o 0,3 GB en Q8_0) para el procesamiento multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0 con margen; RTX 4080/4070 Ti (16 GB) para Q4_K_M y Q5_K_M; RTX 4060 Ti (16 GB) para Q4_K_M; GPUs de 8 GB solo admiten Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con cuantizaciones Q4 y en 24 GB con Q8_0.
- Opciones de despliegue: llama.cpp, Ollama y derivados que soporten GGUF multimodal con mmproj; el modelo base en safetensors es compatible con transformers. Para serving de alto throughput, vLLM o TGI requeririan los pesos originales, no los GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Adhara2-WSV-Pulsar-12B-GGUF | ~11,9B | no disponible | texto, imagen, video | Apache 2.0 | GGUF |
| Modelos de vision-lenguaje de ~12B (familia Gemma 4 base) | ~12B | no disponible | texto, imagen | segun variante | safetensors, GGUF |
| Qwen2.5-VL-7B (referencia de VLM abierto) | ~7B | no disponible en esta ficha | texto, imagen, video | Apache 2.0 | safetensors, GGUF |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, licencia y formato. La ventaja principal frente a VLM genericos es su especializacion en salida estructurada y grafos de escena para robotica; la desventaja es la falta de documentacion publica sobre contexto y rendimiento.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano, lo que puede degradar la calidad en ese idioma.
- No se documenta la longitud de contexto, lo que impide planificar despliegues con ventanas largas de video o conversacion.
- Riesgo de alucinacion en la descripcion de escenas: al ser un modelo discriminativo y estructurado, puede inventar relaciones u objetos no presentes en la imagen; conviene validar la salida con reglas o modelos auxiliares.
- Sesgos desconocidos: no se publica informacion sobre la composicion del dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base original (hoilai-ltd/Adhara2-WSV-Pulsar-12B) y citar adecuadamente.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S, Q4_K_M y Q8_0 para produccion.
- El repo GGUF no incluye pesos en safetensors; para fine-tuning o serving con vLLM/TGI hay que acudir al modelo base original.
- La fecha de creacion del repo (2026-12-09) y la ausencia de likes y de documentacion adicional limitan la validacion independiente del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Adhara2-WSV-Pulsar-12B-GGUF
- Modelo base original: https://huggingface.co/hoilai-ltd/Adhara2-WSV-Pulsar-12B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Adhara2-WSV-Pulsar-12B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Adhara2-WSV-Pulsar-12B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub del autor: https://github.com/mradermacher
