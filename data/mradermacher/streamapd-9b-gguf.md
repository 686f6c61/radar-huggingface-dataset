# mradermacher/StreamAPD-9B-GGUF

## Resumen

StreamAPD-9B-GGUF es la version cuantizada en formato GGUF del modelo StreamAPD-9B, desarrollado originalmente por el usuario Alexislhb y convertido a GGUF por mradermacher. Se trata de un modelo multimodal de video en streaming, disenado para procesar flujos de video continuos e interactuar de forma proactiva con el usuario. El modelo base cuenta con aproximadamente 8.950 millones de parametros y esta construido sobre la libreria transformers, con licencia Apache 2.0.

La relevancia de este modelo radica en su enfoque en la interaccion proactiva sobre video en streaming, una capacidad poco comun en la mayoria de modelos video-LLM disponibles, que suelen limitarse al analisis de video pregrabado. Esto lo hace adecuado para aplicaciones en tiempo real como asistentes de videollamadas, monitorizacion inteligente o agentes conversacionales que observan un flujo de video.

Esta ficha se centra en la version GGUF, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, con un rango de cuantizaciones que van desde Q2_K (4,0 GB) hasta f16 (18,0 GB), lo que facilita su despliegue en GPUs consumer con VRAM limitada. La informacion publica disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada, por lo que muchos apartados tecnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal video-LLM basado en transformers) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj separados para el componente multimodal) |

## Arquitectura y entrenamiento

La informacion publica disponible no detalla la arquitectura interna del modelo base StreamAPD-9B. Por los tags de la model card (video-llm, streaming-video, multimodal, proactive-interaction) se deduce que se trata de un modelo multimodal que combina un codificador visual con un modelo de lenguaje, orientado al procesamiento de video en streaming y a la interaccion proactiva. El numero de parametros totales (unos 8,95 mil millones) corresponde al conjunto del modelo segun los pesos en safetensors del repositorio base.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal. La model card del repositorio GGUF se limita a describir el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) y a listar los ficheros generados, sin aportar detalles sobre el entrenamiento del modelo original.

## Capacidades

- Procesamiento de video en streaming: el modelo esta disenado para consumir flujos de video continuos, no solo clips pregrabados.
- Interaccion proactiva: segun los tags del modelo, puede iniciar interacciones sin esperar una consulta explicita del usuario.
- Modalidad multimodal: combina entrada visual (video) con procesamiento de lenguaje natural.
- Generacion de texto conversacional: etiquetado como conversational en Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles.
- Capacidades especiales (modo thinking, audio, vision estatica): no disponible; solo se confirma la componente de video.

## Casos de uso

- Asistentes en videollamadas: el modelo puede observar el flujo de video de una reunion y generar intervenciones proactivas o resumenes en tiempo real, aprovechando su naturaleza de streaming-video.
- Monitorizacion inteligente de camaras: analisis continuo de un feed de video para detectar eventos y generar alertas descriptivas, adecuado por su capacidad de procesar video en flujo continuo.
- Soporte remoto tecnico: un agente que observa lo que el usuario muestra por camara y ofrece instrucciones paso a paso, gracias a la combinacion de vision y dialogo conversacional.
- Tutoria interactiva: seguimiento de una sesion de aprendizaje o demostracion practica por video, con intervenciones proactivas cuando el modelo detecta errores o pausas.
- Analisis de accesibilidad: descripcion en tiempo real de contenido de video para personas con discapacidad visual, usando el modo streaming.
- Agentes conversacionales con percepcion visual: integracion en un pipeline de agente que recibe video en directo y mantiene una conversacion multi-turno, desplegable en local mediante llama.cpp con cuantizaciones Q4_K_M o Q5_K_M.
- Prototipado en hardware de consumo: gracias a las cuantizaciones GGUF desde 4,0 GB, permite experimentar con un video-LLM en una estacion de trabajo con GPU consumer sin necesidad de infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje, sin contar el contexto ni el mmproj):
  - Q2_K: ~4,0 GB
  - Q3_K_S: ~4,4 GB
  - Q3_K_M: ~4,8 GB
  - Q3_K_L: ~5,1 GB
  - IQ4_XS: ~5,4 GB
  - Q4_K_S: ~5,5 GB
  - Q4_K_M: ~5,8 GB
  - Q5_K_S: ~6,4 GB
  - Q5_K_M: ~6,6 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9,6 GB
  - f16: ~18,0 GB
- Componente multimodal (mmproj): ~0,7 GB en Q8_0 y ~1,0 GB en f16, que debe sumarse a la VRAM anterior.
- GPU recomendadas: para cuantizaciones Q4 a Q5, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente; para Q8_0 se recomienda una RTX 4090 (24 GB) o superior; para f16, una A100 40 GB o H100.
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones. Q2_K a Q5_K_M caben en GPUs de 8-12 GB; Q6_K y Q8_0 requieren 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers. Los ficheros mmproj deben cargarse junto al modelo para habilitar la entrada visual.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| StreamAPD-9B-GGUF | ~8,95 B | no disponible | video en streaming + texto | apache-2.0 | si |
| Modelos video-LLM comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria (video-LLM con soporte de streaming e interaccion proactiva) en la informacion proporcionada para establecer una comparativa rigurosa con cifras. Se indica como no disponible.

## Limitaciones y advertencias

- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo multimodal entrenado con datos no especificados, pueden aparecer sesgos visuales y culturales no evaluados.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir descripciones inexactas del contenido de video.
- Contexto: la longitud de contexto no esta publicada, lo que dificulta planificar despliegues con flujos de video prolongados.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality".
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original (Alexislhb/StreamAPD-9B) y de los posibles componentes preentrenados que incluya.
- Produccion: al no haber benchmarks publicados ni documentacion sobre latencia, no se recomienda su uso en produccion sin una evaluacion previa propia.
- Fecha de creacion del repositorio: la metadata indica 2026-12-03, lo que puede deberse a un error de la plataforma; conviene contrastar la vigencia del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/StreamAPD-9B-GGUF
- Modelo base: https://huggingface.co/Alexislhb/StreamAPD-9B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#StreamAPD-9B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
