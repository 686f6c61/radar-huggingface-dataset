# mradermacher/QwENDEAVR-VL-GGUF

## Resumen

QwENDEAVR-VL-GGUF es la version cuantizada en formato GGUF del modelo multimodal prakcoin/QwENDEAVR-VL, un modelo de vision y lenguaje construido sobre la arquitectura Qwen2-VL. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de quants estaticos para la comunidad de inferencia local, y esta pensado para ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF.

El modelo base cuenta con 7.615.616.512 parametros (aproximadamente 7,6 mil millones), lo que lo situa en la categoria de modelos densos de 7-8B con capacidad de procesamiento de imagenes. Al derivar de Qwen2-VL, hereda la arquitectura transformer multimodal de Qwen con un encoder visual acoplado a un decodificador de lenguaje, y esta etiquetado como compatible con text-generation-inference, transformers y unsloth.

La relevancia de esta ficha es practica: el repositorio ofrece hasta trece variantes de cuantizacion (desde Q2_K de 3,1 GB hasta f16 de 15,3 GB) mas el proyector multimodal mmproj en fp16, lo que permite desplegar un modelo vision-lenguaje en GPUs de consumo. La licencia Apache 2.0 facilita el uso comercial, aunque la informacion disponible sobre el modelo base es escasa y no se han publicado benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2-VL (encoder visual + decodificador de lenguaje) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mas proyector mmproj-fp16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj separado para la parte multimodal) |

## Arquitectura y entrenamiento

El modelo base prakcoin/QwENDEAVR-VL se apoya en la arquitectura Qwen2-VL, segun indican las etiquetas del repositorio (qwen2_vl). Qwen2-VL es una familia de modelos multimodales de Qwen que combina un transformer de lenguaje con un encoder visual capaz de procesar imagenes de resolucion variable y video. El repositorio cuantizado incluye un fichero mmproj-fp16 de 1,5 GB que contiene el proyector multimodal necesario para que llama.cpp pueda procesar entradas visuales junto al modelo de lenguaje.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado en el modelo base. El proceso de cuantizacion realizado por mradermacher es estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf) y no se han generado quants ponderados con imatrix en el momento de la publicacion, segun indica la propia model card. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las inherentes a Qwen2-VL.

## Capacidades

- Generacion de texto y comprension de lenguaje natural en ingles.
- Procesamiento de imagenes: el modelo incorpora un encoder visual y un proyector multimodal (mmproj) que permiten entrada de imagenes junto a texto.
- Capacidad de vision-lenguaje: descripcion de imagenes, respuesta a preguntas sobre contenido visual y tareas que combinan texto e imagen.
- Generacion de codigo y matematicas: capacidad esperable por herencia de la familia Qwen, aunque no verificada con benchmarks en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede generar texto descriptivo a partir de imagenes usando el proyector mmproj y un quant Q4_K_M (4,8 GB), adecuado para catalogar fotos o generar alt-text en herramientas de escritorio.
- Asistente de accesibilidad: lectura de documentos escaneados o capturas de pantalla y explicacion de su contenido en ingles, ejecutable en una GPU de consumo con Q5_K_M (5,5 GB).
- Extraccion de informacion de formularios e imagenes: combinacion de OCR implicito y razonamiento sobre el contenido visual para poblar bases de datos, usando Q6_K (6,4 GB) cuando se requiera mayor fidelidad.
- Prototipado de aplicaciones vision-lenguaje: gracias a los multiples quants (desde 3,1 GB en Q2_K), permite iterar rapidamente en entornos con VRAM limitada antes de migrar a un despliegue mayor.
- Analisis de capturas tecnicas o graficos: interpretacion de diagramas y tablas en imagenes para generar resumenes o responder preguntas, con Q8_0 (8,2 GB) para maxima calidad en cuantizacion.
- Educacion y tutoria visual: responder preguntas sobre figuras, mapas o ilustraciones en ingles, desplegable con llama.cpp u Ollama en estaciones de trabajo con GPU consumer.
- Investigacion sobre cuantizacion: el repositorio sirve como banco de pruebas para comparar la degradacion de calidad entre Q2_K, IQ4_XS, Q4_K_M y Q8_0 en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje, sin contar overhead de contexto ni el mmproj):
  - Q2_K: aproximadamente 3,1 GB.
  - Q3_K_M: aproximadamente 3,9 GB.
  - IQ4_XS: aproximadamente 4,4 GB.
  - Q4_K_M: aproximadamente 4,8 GB (recomendado por el autor como rapido).
  - Q5_K_M: aproximadamente 5,5 GB.
  - Q6_K: aproximadamente 6,4 GB.
  - Q8_0: aproximadamente 8,2 GB.
  - f16: aproximadamente 15,3 GB.
- El proyector multimodal mmproj-fp16 anade 1,5 GB adicionales cuando se procesan imagenes.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para quants medios y altos; A100 o H100 para f16 y despliegues concurrentes.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 6 GB (con contexto reducido) hasta Q8_0 en GPUs de 12-16 GB. Para f16 se recomienda una GPU de 24 GB o superior.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El repositorio tambien esta etiquetado como compatible con text-generation-inference y transformers para los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| QwENDEAVR-VL-GGUF (este) | 7,6B | no disponible | Si (mmproj) | Apache 2.0 | GGUF |
| Qwen2-VL-7B-Instruct | 7,6B (aproximado) | no disponible en esta ficha | Si | Apache 2.0 | safetensors, GGUF |
| LLaVA-1.6 (7B) | 7B (aproximado) | no disponible en esta ficha | Si | Apache 2.0 (segun variante) | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo verificados en la informacion proporcionada para establecer una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se han publicado benchmarks, por lo que la calidad real del modelo base es desconocida y no puede validarse frente a alternativas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en descripcion de imagenes ambiguas o de baja calidad.
- Los quants de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia y la fidelidad visual; el autor recomienda Q4_K_M o superiores.
- No hay quants ponderados con imatrix disponibles, lo que limita la calidad maxima alcanzable en tamanos pequenos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia y los terminos del modelo base prakcoin/QwENDEAVR-VL, ya que la informacion publica es muy escasa.
- El modelo base tiene pocas descargas (270 en el repositorio cuantizado) y ningun like, lo que sugiere poca validacion por parte de la comunidad.
- El contexto maximo no esta documentado; en despliegues con llama.cpp habra que fijarlo manualmente y verificar su comportamiento.
- Para tareas multimodales es imprescindible cargar el fichero mmproj junto al quant, algo que algunos runtimes gestionan de forma distinta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/QwENDEAVR-VL-GGUF
- Modelo base: https://huggingface.co/prakcoin/QwENDEAVR-VL
- Pagina de descargas del autor: https://hf.tst.eu/model#QwENDEAVR-VL-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
