# Enntity/Image-2.1-Turbo-NVFP4-Sparkle

## Resumen

Image-2.1-Turbo-NVFP4-Sparkle es un paquete de conversion del modelo de generacion de imagenes Qwen-Image-2.1-Turbo, publicado por Enntity para su uso dentro de Glitter, un runtime de inferencia orientado a un unico dispositivo NVIDIA DGX Spark. El modelo base lo desarrolla el equipo Qwen y este paquete lo reempaqueta en un formato propietario (`.glit` para los componentes cuantizados y `.plan` para los motores TensorRT), de modo que no es un checkpoint convencional de Hugging Face sino un artefacto de despliegue cerrado a un hardware concreto.

La relevancia del paquete es practica: demuestra un flujo de text-to-image que cabe y funciona en un DGX Spark con GPU GB10, con una latencia declarada de unos 7 segundos para una imagen de 768x768. El autor lo emplea en SparkLive para generar opciones de retrato de un avatar nuevo. La cuantizacion NVFP4 procede del trabajo de BennyDaBall sobre el mismo modelo base y Enntity la ha convertido a su formato.

Se distribuye bajo licencia Qwen Research, que restringe el uso a investigacion y evaluacion y excluye el uso comercial. El repositorio ocupa 14,5 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para text-to-image, con text encoder y VAE; empaquetado como motores TensorRT y pesos NVFP4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 para el transformer de imagen y el text encoder; BF16 para los motores VAE (TensorRT) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (research and evaluation only; no comercial) |
| Formato de pesos | `.glit` (formato propietario de Glitter), `.plan` (motores TensorRT), tokenizer en JSON; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen-Image-2.1-Turbo, un generador text-to-image de la familia Qwen-Image. En este paquete la arquitectura se descompone en cuatro piezas: un transformer de difusion de imagen (`qwen_image_dit_nvfp4.glit`), un text encoder sin su cabeza de salida (`qwen_image_enc_nvfp4.glit`), y dos motores TensorRT para el decodificador y el codificador del VAE (`qwen_image_vae_dec_bf16.plan` y `qwen_image_vae_enc_bf16.plan`). El tokenizer se incluye sin modificar.

No se aportan datos sobre el entrenamiento del modelo base ni sobre el proceso de cuantizacion mas alla de su origen: la cuantizacion NVFP4 la realizo BennyDaBall y Enntity la convirtio al formato de Glitter. Los motores TensorRT se compilaron especificamente para la GPU GB10 del DGX Spark con TensorRT 10.13.3.9, la version incluida en la imagen `nvcr.io/nvidia/pytorch:25.10-py3` sobre la que se construye la imagen Docker de Glitter. Por tanto, los `.plan` no cargan en otras GPU ni con otras versiones de TensorRT.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el pipeline declarado.
- Generacion de retratos y opciones de avatar, uso para el que el autor lo emplea en SparkLive.
- Cuantizacion NVFP4 que reduce el peso del transformer y del text encoder para caber en un DGX Spark.
- Decodificacion y codificacion de imagenes mediante VAE acelerado con TensorRT.
- Carga y descarga bajo demanda: el modelo se carga cuando se solicita y se libera despues.
- No se documentan capacidades de edicion de imagen, inpainting, tool calling, agentes ni multilingues.

## Casos de uso

- Generacion de retratos para avatares: el autor lo usa en SparkLive para producir varias opciones de retrato a partir de una descripcion textual, con un tiempo de unos 7 segundos por imagen a 768x768 en un DGX Spark.
- Prototipado de pipelines text-to-image en hardware de borde: sirve para validar un flujo de generacion de imagenes en un unico dispositivo sin depender de GPU de centro de datos.
- Evaluacion de cuantizacion NVFP4: util para investigadores que quieran medir la calidad y la velocidad de un DiT en 4 bits frente a la version en BF16.
- Demos de generacion de imagenes en local: al ejecutarse en un DGX Spark, permite montar una demostracion sin enviar datos a servicios en la nube.
- Investigacion sobre runtimes propietarios: el paquete es un ejemplo de empaquetado con manifiesto, checksums SHA-256 y motores TensorRT precompilados, util para estudiar formatos de distribucion de modelos.
- Generacion de material visual para experimentos de investigacion: siempre que el uso se mantenga dentro de la licencia Qwen Research (evaluacion y no comercial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la latencia declarada por el autor: aproximadamente 7 segundos para una imagen de 768x768 en un DGX Spark, medida el 2026-12-12.

## Requisitos de hardware

- GPU: exclusivamente NVIDIA DGX Spark con GPU GB10; los motores TensorRT `.plan` no cargan en otras GPU.
- Version de TensorRT: 10.13.3.9, la de la imagen `nvcr.io/nvidia/pytorch:25.10-py3`; otras versiones no son compatibles con los motores.
- VRAM estimada: no disponible de forma explicita; el paquete pesa 14,5 GB en disco y esta pensado para caber en un DGX Spark.
- GPU de consumo: no compatible; el paquete no esta pensado para RTX 4090, A100 ni H100.
- Despliegue: mediante Glitter (`glitter install qwen-image`), que descarga los ficheros, verifica cada uno contra el checksum de `sparkle.json` y carga el paquete. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: unos 7 segundos por imagen de 768x768 en un DGX Spark. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Image-2.1-Turbo-NVFP4-Sparkle | no disponible | no disponible | `.glit` + `.plan` (TensorRT) | Qwen Research (no comercial) | DGX Spark (GB10) |
| Qwen-Image-2.1-Turbo (base) | no disponible | no disponible | no disponible | Qwen Research | no disponible |
| Qwen-Image-2.1-Turbo-NVFP4 (BennyDaBall) | no disponible | no disponible | NVFP4 | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas en la informacion proporcionada, por lo que la comparacion se limita a formato, licencia y hardware objetivo.

## Limitaciones y advertencias

- Licencia Qwen Research: uso restringido a investigacion y evaluacion; el uso comercial requiere solicitar licencia al equipo Qwen.
- Dependencia total del hardware: los motores TensorRT solo cargan en la GPU GB10 del DGX Spark y con TensorRT 10.13.3.9; no son portables.
- Formato propietario: los pesos `.glit` y los `.plan` no son safetensors ni GGUF, lo que limita su uso fuera de Glitter.
- Sin datos de sesgos, alucinacion visual ni calidad de generacion en la informacion disponible.
- Idiomas soportados no documentados; no se puede confirmar el comportamiento con prompts en castellano.
- El paquete no incluye la cabeza de salida del text encoder, por lo que no es reutilizable como encoder de texto generico.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- El autor indica que no es necesario este paquete si se dispone de una foto de retrato propia, lo que sugiere que su valor es acotado a un flujo concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Enntity/Image-2.1-Turbo-NVFP4-Sparkle
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Cuantizacion NVFP4 original: https://huggingface.co/BennyDaBall/Qwen-Image-2.1-Turbo-NVFP4
- Repositorio de Glitter: https://github.com/Enntity/glitter
- Repositorio de SparkLive: https://github.com/Enntity/sparklive
- Licencia (LICENSE.md en el repositorio del modelo)
- Aviso de atribucion y cambios (NOTICE en el repositorio del modelo)
