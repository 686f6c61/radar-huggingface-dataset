# mradermacher/SceneLM-4B-GGUF

## Resumen

SceneLM-4B es un modelo multimodal de tipo vision-language orientado a deteccion de objetos y robótica, desarrollado por scenelm y distribuido en cuantizaciones GGUF por mradermacher. Se construye sobre la arquitectura Qwen3-VL, con 4.411.424.256 parametros totales (aproximadamente 4,4B), y esta especializado en tareas de comprension de escenas, deteccion de objetos y aplicaciones roboticas. Su pipeline en Hugging Face es object-detection y su licencia es Apache 2.0.

Esta ficha corresponde a la version cuantizada en GGUF del modelo base scenelm/SceneLM-4B, publicada por mradermacher. El repositorio ofrece un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta f16) junto con dos archivos mmproj (Q8_0 y f16) necesarios para el procesamiento multimodal. Esta distribucion permite ejecutar el modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles, algo relevante para despliegues en robotica embebida o estaciones de trabajo con GPU de consumo.

La relevancia actual del modelo radica en su enfoque especifico hacia percepcion visual y robótica con un tamano compacto (4,4B), lo que facilita su integracion en sistemas de deteccion de objetos y control robotico en tiempo real, un nicho donde los modelos generalistas de mayor tamano resultan menos practicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3-VL (vision-language) |
| Parametros totales | 4.411.424.256 (aproximadamente 4,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base; mmproj para vision |

## Arquitectura y entrenamiento

SceneLM-4B se basa en la arquitectura Qwen3-VL, un modelo transformer multimodal de tipo vision-language que procesa tanto imagenes como texto. La etiqueta scene-lm y el pipeline object-detection indican que el modelo ha sido adaptado o afinado para tareas de comprension de escenas y deteccion de objetos, con aplicaciones en robótica. El modelo base tiene 4.411.424.256 parametros, lo que lo situa en la categoria de 4B.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla de las propias de la familia Qwen3-VL. La version aqui descrita es una cuantizacion GGUF estatica generada por mradermacher a partir del modelo base scenelm/SceneLM-4B, con cuantizaciones de tipo estatico (sin imatrix ponderada disponible en el momento de la publicacion).

## Capacidades

- Procesamiento multimodal de imagenes y texto (vision-language) gracias a los archivos mmproj.
- Deteccion de objetos y comprension de escenas, segun el pipeline declarado object-detection.
- Generacion de texto conversacional (etiqueta conversational).
- Aplicaciones orientadas a robótica y percepcion visual.
- Soporte de inferencia en ingles (unico idioma declarado).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Deteccion de objetos en robotica movil: el modelo puede procesar imagenes de camaras a bordo para identificar obstaculos y objetos del entorno, aprovechando su pipeline object-detection y su tamano compacto de 4,4B para inferencia en tiempo real.
- Percepcion de escenas en brazos roboticos: integracion en pipelines de manipulacion donde el modelo describe objetos y su disposicion espacial a partir de imagenes, facilitando la planificacion de agarre.
- Asistencia a personas con discapacidad visual: el modelo puede describir escenas capturadas por camara y responder preguntas en ingles sobre los objetos presentes, con despliegue local via GGUF.
- Analisis de imagenes en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones Q4_K_M (2,8 GB) o Q5_K_M (3,3 GB), el modelo cabe en GPUs consumer y permite prototipado rapido de aplicaciones de vision.
- Sistemas de vigilancia o monitorizacion industrial: el modelo puede analizar fotogramas para detectar objetos o anomalias en entornos controlados, ejecutandose en hardware modesto mediante llama.cpp.
- Educacion e investigacion en vision-language: sirve como modelo base ligero para experimentos de deteccion de objetos y comprension de escenas, con licencia Apache 2.0 que permite uso comercial y modificaciones.
- Prototipado de agentes roboticos simulados: combinado con entornos de simulacion, el modelo puede interpretar observaciones visuales y generar respuestas textuales sobre el estado de la escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB (Q3_K_S) hasta 4,8 GB (Q8_0) para los pesos del modelo, mas 0,6-0,9 GB adicionales para el archivo mmproj de vision. La version f16 requiere unos 8,9 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores son adecuadas. Para f16 se recomienda al menos 10-12 GB (RTX 3080, RTX 4080, A100, H100).
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M (2,8 GB) y Q5_K_M (3,3 GB) con mmproj Q8_0 (0,6 GB), es decir, en torno a 3,5-4 GB totales, compatible con GPUs de 6 GB o superiores.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SceneLM-4B (este) | 4,4B | no disponible | Vision-language, deteccion de objetos, robotica | Apache 2.0 | GGUF (mradermacher) y safetensors (scenelm) |
| Qwen3-VL (familia base) | variable | no disponible | Vision-language generalista | no disponible | Hugging Face |
| Modelos VLM de ~4B | no disponible | no disponible | Vision-language | variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. La principal referencia es la propia familia Qwen3-VL, de la que SceneLM-4B deriva, y que constituye la alternativa natural para tareas generales de vision-language.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos del modelo.
- Riesgo de alucinacion: como todo modelo generativo, puede producir descripciones inexactas de imagenes; no se han publicado evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para conversaciones largas o imagenes de alta resolucion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de incluir aviso de licencia y atribucion.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion. La ausencia de cuantizaciones imatrix ponderadas en el momento de la publicacion puede limitar la calidad de las cuantizaciones de baja precision. El modelo es una cuantizacion de terceros (mradermacher), no la version oficial del autor original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SceneLM-4B-GGUF
- Modelo base: https://huggingface.co/scenelm/SceneLM-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#SceneLM-4B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
