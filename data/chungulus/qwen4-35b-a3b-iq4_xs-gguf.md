# Chungulus/Qwen4-35B-A3B-IQ4_XS-GGUF

## Resumen

Qwen4-35B-A3B-IQ4_XS-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). La cuantizacion la firma el usuario Chungulus y emplea el tipo IQ4_XS, generado directamente desde los pesos originales con llama.cpp. El modelo base es un transformer multimodal de tipo image-text-to-text, es decir, acepta tanto texto como imagenes como entrada.

El dato de parametros totales registrado en safetensors es de 20.480.458.752 (unos 20,5 mil millones), aunque el nombre comercial del modelo base indica 35B con 3B activos, lo que sugiere una arquitectura de mezcla de expertos (MoE) en la que solo una fraccion de los parametros se activa por token. Esta discrepancia entre el nombre y el recuento real de parametros conviene tenerla en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que ofrece una version cuantizada a 4 bits de un modelo multimodal de gran tamano, pensada para ejecucion local con llama.cpp. Incluye un fichero separado para el embedding n-gram original de Qwen4 y un fichero mmproj para el procesamiento de imagenes, lo que permite distribuir los componentes en disco de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), presumiblemente MoE segun el nombre del modelo base |
| Parametros totales | 20.480.458.752 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (este repositorio); fichero mmproj en F16; embedding n-gram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B mas alla de su caracter multimodal (pipeline image-text-to-text) y de la nomenclatura A3B, que en la familia Qwen suele indicar un diseno de mezcla de expertos con aproximadamente 3 mil millones de parametros activos por token. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Esta publicacion concreta es una cuantizacion, no un entrenamiento. Se genero con llama.cpp a partir de los pesos originales y conserva el embedding n-gram de Qwen4 en un fichero GGUF independiente (ple-Qwen4-35B-A3B-IQ4_NL.gguf), lo que permite colocarlo por separado en disco. El repositorio se divide en tres shards para los pesos principales y anade un fichero mmproj en F16 para la entrada de imagenes. El autor indica que verifico las codificaciones de tensores, la estructura de ficheros y los digests SHA-256, y que supero una prueba corta de generacion de texto con llama.cpp.

## Capacidades

- Generacion de texto y razonamiento, con un modo de razonamiento que puede desactivarse mediante el flag `--reasoning off`.
- Procesamiento de imagenes junto con texto (image-text-to-text) mediante el fichero mmproj.
- Soporte de entrada multimodal en una sola llamada, adjuntando imagen y prompt.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades especiales (vision, audio, thinking mode): vision confirmada; audio y modo thinking no disponibles.

## Casos de uso

- Inferencia local de un modelo multimodal de gran tamano: gracias a la cuantizacion IQ4_XS y al formato GGUF, se puede ejecutar con llama.cpp en equipos con recursos limitados frente al modelo original en precision completa.
- Descripcion y analisis de imagenes: adjuntando el fichero mmproj y una imagen, el modelo puede responder preguntas sobre el contenido visual combinado con instrucciones de texto.
- Prototipado de asistentes conversacionales multimodales: util para validar flujos de image-text-to-text antes de invertir en infraestructura de GPU de mayor capacidad.
- Investigacion y evaluacion de cuantizaciones: el repositorio permite comparar el comportamiento de IQ4_XS frente al modelo base y estudiar el impacto de la cuantizacion en tareas de vision y texto.
- Despliegue en entornos con almacenamiento fragmentado: la separacion del embedding n-gram en su propio fichero facilita colocar componentes en distintos discos o volumenes.
- Pruebas de razonamiento con y sin modo thinking: el flag `--reasoning off` permite comparar respuestas con y sin cadena de razonamiento en un mismo entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 31,6 GB en total, de modo que la inferencia completa requiere al menos esa cantidad de memoria (o descarga parcial a RAM/CPU con llama.cpp).
- El fichero mmproj en F16 anade requisitos adicionales para el procesamiento de imagenes.
- GPU recomendadas: no disponibles en la informacion; por el volumen de pesos, se situa en el rango de GPUs de 32-48 GB o superiores para carga completa en VRAM.
- Cabe en GPU de consumo: improbable en configuracion completa; posible con offloading parcial a CPU/RAM mediante llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server); otros motores no confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-IQ4_XS-GGUF (este) | 20,5B (segun safetensors) | no disponible | GGUF IQ4_XS | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 20,5B (segun safetensors) | no disponible | safetensors | apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo base; el impacto en tareas de vision y razonamiento no esta cuantificado en la informacion.
- El repositorio no registra descargas ni likes y fue creado y actualizado el mismo dia (2026-12-04), por lo que su validacion por la comunidad es practicamente nula.
- El recuento real de parametros (20,5B) difiere del que sugiere el nombre (35B); conviene verificar el comportamiento real antes de asumir capacidades del modelo base.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limites de contexto.
- La licencia apache-2.0 permite uso comercial, pero debe respetarse la atribucion y las condiciones del modelo base.
- Para produccion, se recomienda validar la calidad de la cuantizacion frente al modelo original en las tareas concretas de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- llama.cpp: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
