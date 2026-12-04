# Chungulus/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Chungulus. Se trata de un empaquetado orientado especificamente al ecosistema MLX de Apple (Apple Silicon), que conserva tanto el codificador de vision como el drafter MTP nativo del modelo original, lo que permite decodificacion especulativa en hardware Apple. El modelo base pertenece a la familia Qwen4 con arquitectura MoE (mixture of experts), segun se deduce de la nomenclatura A3B (aproximadamente 3 mil millones de parametros activos) y del pipeline image-text-to-text.

El interes de esta publicacion es practico: ofrece una ruta de ejecucion local en Macs con chip Apple Silicon para un modelo multimodal de gran tamano, sin necesidad de GPUs NVIDIA. El repositorio ocupa 61,6 GB y declara 55.964.637.075 parametros totales en los safetensors, un dato que no concuerda con la nomenclatura "35B" del modelo base y que conviene tratar con cautela.

La licencia es Apache 2.0, lo que facilita el uso comercial, aunque al ser una conversion no oficial de un tercero, la trazabilidad y el soporte son limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal con codificador de vision, segun nomenclatura del modelo base; detalles no disponibles |
| Parametros totales | 55.964.637.075 (segun safetensors del repo); el nombre del modelo base indica 35B |
| Parametros activos | Aproximadamente 3B (inferido de "A3B" en el nombre); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); ajustes de cuantizacion en config.json |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. Por la nomenclatura "Qwen4-35B-A3B" se infiere una arquitectura MoE con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, aunque el recuento real de safetensors del repositorio (55,96 mil millones) contradice esa cifra y no se explica en la documentacion. El pipeline declarado es image-text-to-text, por lo que incluye un codificador de vision que se conserva en la conversion.

La innovacion destacable de este empaquetado es la inclusion del drafter MTP (multi-token prediction) nativo en el subdirectorio `mtp-drafter/`, que habilita decodificacion especulativa en MLX. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Procesamiento de imagen y texto combinados (image-text-to-text), gracias al codificador de vision conservado.
- Decodificacion especulativa mediante el drafter MTP incluido, que puede acelerar la generacion en MLX.
- Ejecucion local en Apple Silicon a traves de MLX-VLM.
- Capacidades de razonamiento, codigo o tool calling: no documentadas en la informacion disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Prototipado multimodal local en Mac: usar MLX-VLM para probar tareas de imagen mas texto (descripcion de imagenes, preguntas sobre capturas) sin salir del ecosistema Apple.
- Asistentes de escritorio en macOS: integrar el modelo en aplicaciones nativas que aprovechen MLX y la memoria unificada del chip para conversaciones con soporte de imagenes.
- Investigacion sobre decodificacion especulativa: el drafter MTP incluido permite experimentar con aceleracion de inferencia en hardware Apple y comparar con generacion autoregresiva estandar.
- Evaluacion comparativa de cuantizaciones: servir como referencia de calidad 8-bit frente a otras precisiones del mismo modelo base en estudios de degradacion por cuantizacion.
- Generacion de descripciones de imagenes en pipelines de catalogacion: procesar lotes de imagenes y producir texto asociado en entornos sin GPU NVIDIA.
- Demos y docencia: desplegar un modelo multimodal de gran tamano en un portatil Apple Silicon para talleres o demostraciones sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio pesa 61,6 GB en 8-bit; se necesita memoria unificada suficiente para cargar los pesos mas el codificador de vision y el drafter. En la practica, un Mac con 64 GB o mas de memoria unificada es el minimo razonable; 96 GB o 128 GB ofrecen margen.
- GPU: disenado para Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). No esta pensado para CUDA.
- Consumer GPU: no aplica en el sentido habitual; el formato MLX no se ejecuta en GPUs NVIDIA o AMD convencionales.
- Despliegue: MLX-VLM con soporte Qwen4 (rama especifica indicada en la model card), con `--trust-remote-code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-8bit (este) | 55,96B en safetensors (nombre indica 35B) | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B (segun nombre) | no disponible | safetensors originales | Apache 2.0 (presumible) | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | ~35B | no disponible | GGUF/AWQ/etc. | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Conversion no oficial: publicada por un tercero (Chungulus) con 0 descargas y 0 likes, sin validacion de la comunidad; la calidad de la cuantizacion no esta contrastada.
- Discrepancia de parametros: el recuento de safetensors (55,96B) no coincide con la nomenclatura "35B" del modelo base; conviene verificar antes de planificar recursos.
- Dependencia de codigo: requiere `--trust-remote-code` y una rama concreta de MLX-VLM con soporte Qwen4, lo que implica riesgo de seguridad y de compatibilidad futura.
- Solo Apple Silicon: el formato MLX limita el despliegue a hardware Apple; no es portable a servidores CUDA.
- Idiomas, contexto y benchmarks no documentados: no se puede garantizar comportamiento multilingue ni ventanas largas.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas para este empaquetado.
- Licencia: Apache 2.0 permite uso comercial, pero la conversion no incluye garantias del autor original; revisar el fichero LICENSE del repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision citada: 849378c8db0d4537b7c6731738147378729d8920)
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Documentacion de MLX: no disponible en la informacion proporcionada
