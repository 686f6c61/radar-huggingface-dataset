# kyunle/Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4-DQ8-Basalt

## Resumen

Este repositorio publica dos paquetes cuantizados en formato basalt v2 (fichero unico con magia `BASALTMF`) del modelo Uni-Merge-Qwen4-35B-A3B-General-10in1, un merge realizado por inclusionAI sin entrenamiento adicional (CalibFlow) a partir de diez especialistas Apache-2.0 construidos sobre Qwen/Qwen4-35B-A3B. Los paquetes los genera y publica Oleksii Honchar (kyunle) para que los usuarios del motor de inferencia basalt puedan ejecutar el merge con una huella de memoria reducida, sin necesidad de ensamblar shards safetensors ni de gestionar un arbol GGUF.

El objetivo es practico: el checkpoint BF16 original ocupa 113.646.722.664 bytes repartidos en 26 shards, mientras que los dos paquetes publicados ocupan 42,576 GiB (NVFP4-DQ8) y 57,111 GiB (MXFP8-PLE-Q8_0), e incluyen en un solo fichero pesos, tokenizador, tensores MTP y la torre de vision. El modelo base es un MoE disperso de 35.000 millones de parametros totales y 3.000 millones activos, con 256 expertos y enrutamiento top-8, contexto nativo de 1M tokens y capacidad multimodal.

Es relevante ahora porque demuestra un flujo de cuantizacion reproducido y trazable (revisiones fijadas, SHA-256, imagenes de contenedor y veredictos de intake) para un merge multimodal de gran contexto, y porque separa la capa de artefacto (formato basalt) de la capa de modelo (el merge de Qwen4), algo poco habitual en el ecosistema actual de cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con 256 expertos y enrutamiento top-8; incluye torre de vision y tensores MTP |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | NVFP4-DQ8 (expertos NVFP4, proyecciones densas y compartidas Q8_0, tabla PLE n-gram Q8_0 a 170 B/fila, hc8 int8); MXFP8-PLE-Q8_0 (expertos MXFP8 tipo 46, atencion, GDN y proyecciones compartidas Q8_0, tabla PLE Q8_0, hyper-connections hc8 int8, cabeza de salida int8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | basalt v2, fichero unico `.basalt` (magia `BASALTMF`), 18-19 secciones internas; el checkpoint de origen en BF16 safetensors (26 shards) y GGUF no forman parte del repo |
| Tamano del repositorio | 107.0 GB |
| Descargas y likes | 0 descargas, 2 likes |
| Modelo base | inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 |

## Arquitectura y entrenamiento

El modelo de base es un Mixture-of-Experts disperso sobre la arquitectura Qwen4-35B-A3B: 35B parametros totales, 3B activos por token, 256 expertos con top-8 y ventana de contexto nativa de 1M tokens. La model card menciona explicitamente capas GDN, hyper-connections (hc8) y una tabla PLE de n-gramas, ademas de una torre de vision y tensores MTP (multi-token prediction) que se empaquetan en el mismo fichero.

El merge que da origen al modelo es un CalibFlow training-free sobre diez especialistas Apache-2.0, es decir, una fusion de pesos sin reentrenamiento adicional. Los paquetes de este repositorio no anaden entrenamiento: son conversiones del checkpoint BF16 fijado por revision. La conversion de MXFP8-PLE-Q8_0 se hizo sobre la revision `9b5786bb4c5edfbf982b7cab5d3e2f7ae086ff9e` en 103 s, y la de NVFP4-DQ8 sobre la revision `dbb21dab7bfef8c159dc3b583974fdd417f1847f` en 687,7 s. En el paquete NVFP4 las proyecciones densas y compartidas usan Q8_0, los expertos enrutados NVFP4 segun la receta por defecto y la torre de vision se extrajo de los propios shards del checkpoint y de `vision_config`, con 18 secciones. El paquete MXFP8 usa 19 secciones, redondeando los expertos una sola vez desde BF16 y anadiendo una seccion `head_i8` para la cabeza de salida. Como el checkpoint original no traia `chat_template.jinja` en la raiz, ambos paquetes incorporan `tokenizer-compat/chat_template.jinja`. No se recogen datos sobre el dataset de entrenamiento de los especialistas originales ni sobre tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto multilingue: no hay idiomas declarados en la ficha, pero la arquitectura Qwen4 suele cubrir varios idiomas; confirmar con pruebas propias.
- Razonamiento de contexto largo: ventana nativa de 1M tokens, adecuada para documentos y trazas extensas.
- Capacidad multimodal: la torre de vision esta presente en los paquetes (`vision/mmproj`, `vision/text_vocab`), por lo que se pueden procesar imagenes.
- Decodificacion especulativa: los packs incluyen tensores MTP (`mtp/dense`, `mtp/experts`, `mtp/draft_vocab`), lo que permite decodificacion especulativa y acelera la generacion.
- MoE con enrutamiento top-8: 3B parametros activos, lo que reduce el coste por token frente a un modelo denso de 35B.
- Fusion de diez especialistas generales: el merge agrega capacidades de los especialistas, aunque no se detallan en la ficha cuales son.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de modo agentico y razonamiento multi-paso: no confirmado en la informacion disponible.
- No se menciona ningun modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Procesamiento de documentos muy extensos: gracias a 1M tokens de contexto nativo, se pueden analizar contratos, expedientes o bases de codigo completas en una sola llamada, sin trocear manualmente.
- Analisis de imagenes y texto combinados: al incluir la torre de vision, sirve para extraer informacion de capturas, diagramas o PDF escaneados junto a instrucciones de texto.
- Asistencia generalista de proposito multiple: al proceder de un merge de diez especialistas, cubre tareas variadas (redaccion, resumen, analisis) sin desplegar varios modelos.
- Generacion acelerada con MTP: los tensores de prediccion multi-token permiten decodificacion especulativa, util en entornos interactivos donde la latencia percibida es critica.
- Evaluacion de cuantizaciones en investigacion: al publicar medidas exactas (tamanos, SHA-256, recetas y tiempos de conversion), ideal para comparar NVFP4-DQ8 frente a MXFP8-PLE-Q8_0 en calidad y memoria.
- Integracion en pipelines propios con motor basalt: el fichero unico simplifica el despliegue, ya que No hay que ensamblar 26 shards ni un arbol GGUF.
- Experimentos de alineacion y fusion de modelos: el modelo base es un merge CalibFlow, util como punto de partida para pruebas de fusion sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada en inferencia: alrededor de 42,6 GiB para el pack NVFP4-DQ8 y 57,1 GiB para el MXFP8-PLE-Q8_0, ya que ambos son ficheros unicos que deben cargarse completos (mas overhead de KV cache).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para ambos packs sin problemas; una A100 40 GB es insuficiente para el pack MXFP8 y muy justa para el NVFP4.
- GPU de consumo: una RTX 4090 (24 GB) no puede cargar ninguno de los dos paquetes completos; se necesitarian configuraciones multi-GPU (2x RTX 4090 con NVLink/interconnect o similar) o cuantizaciones adicionales del checkpoint original.
- Opciones de despliegue: el repositorio esta pensado para el motor basalt, que consume el fichero `.basalt` directamente. No se declaran soportes para vLLM, llama.cpp, Ollama o TGI, aunque el checkpoint base en GGUF existe separadamente en el repositorio de origen.
- Latencia y throughput: no disponibles. El autor indica que solo se publican pesos y datos del tokenizador, sin configuracion de servicio ni gateway.
- Nota sobre el id: el nombre del repo menciona 35B, pero el identificador incluye "Qwen4-35B-A3B", coherente con 35B totales y 3B activos.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kyunle/Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4-DQ8-Basalt | 35B / 3B | 1M | NVFP4-DQ8 (basalt) | Apache 2.0 | Este repo, basalt |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B / 3B | 1M | BF16 safetensors y GGUF | Apache 2.0 | Repo de inclusionAI |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | 1M | BF16 y GGUF | Apache 2.0 | Repo de Qwen |
| merge especialistas (no disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |

Los tres modelos comparten la misma arquitectura y licencia; la diferencia principal es el formato y la receta de cuantizacion. No hay mas modelos comparables identificados en la informacion disponible.

## Limitaciones y advertencias

- Es un derivado de cuantizacion: no se ha validado con benchmarks de calidad; no hay evidencia de que el merge mantenga en la practica las capacidades de los diez especialistas.
- Riesgo de alucinacion no medido: no existen resultados publicados de MMLU, GSM8K, HumanEval ni similares.
- Idiomas: la ficha no declara idiomas soportados; no asumir cobertura multilingue sin pruebas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los diez especialistas mergeados, que la model card dice que son Apache-2.0.
- Sin configuracion de servicio: los packs son solo pesos y tokenizador; no incluyen plantilla de gateway ni configuracion de vLLM/llama.cpp.
- Formato especializado: el fichero `.basalt` solo lo consume el motor basalt; la seccion interna llamada `gguf` es una etiqueta del formato y no es interoperable con llama.cpp.
- Repo muy reciente: 0 descargas y 2 likes; no hay comunidad que haya validado el funcionamiento en produccion.
- Tamano del repo: 107 GB, lo que exige almacenamiento considerable y descarga larga.
- Advertencia de contexto: el contexto nativo es de 1M tokens, pero no se ha medido el consumo de KV cache ni la degradacion con contextos extremos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kyunle/Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4-DQ8-Basalt
- Modelo base (merge): https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Modelo Qwen4 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/kyunle
- Motor basalt: no disponible (solo se referencia la imagen `basalt:local`)
- Paper o blog del merge: no disponible en la informacion proporcionada
