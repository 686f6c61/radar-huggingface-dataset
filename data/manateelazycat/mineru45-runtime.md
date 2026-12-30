# manateelazycat/mineru45-runtime

## Resumen

`manateelazycat/mineru45-runtime` es un repositorio de archivos de runtime (no de pesos) para ejecutar **MinerU 4.5**, el pipeline de parseo de documentos y OCR de OpenDataLab, en dispositivos NVIDIA Jetson. Lo publica el usuario `manateelazycat` bajo licencia Apache 2.0 y contiene dos archivos tar construidos con `FROM scratch`, sin pesos incluidos, pensados para entornos distroless con un runtime nativo escrito en Rust y aceleracion CUDA.

El problema que resuelve es el despliegue de MinerU 4.5 en hardware embebido Jetson, donde las dependencias habituales de Python y PyTorch complican la instalacion. Los archivos cubren dos plataformas: Jetson AGX Thor (`sm_110a`, CUDA 13.2, cuBLAS 13.4) y Jetson AGX Orin (`sm_87`, CUDA 13.2, cuBLAS 13.4). Los pesos del modelo no se incluyen; se montan en solo lectura en `/model` desde `opendatalab/MinerU-4.5_models_torch`.

Es relevante ahora porque permite desplegar parseo de documentos con OCR en dispositivos de borde con Jetson, sin arrastrar una imagen completa de Python, y con un binario Rust compilado especificamente para las arquitecturas `sm_110a` y `sm_87`. El repositorio ocupa 1.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime nativo en Rust con aceleracion CUDA para MinerU 4.5 (no incluye pesos del modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no incluidos en el repositorio; se montan desde `opendatalab/MinerU-4.5_models_torch` en `/model` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino dos archivos de runtime empaquetados como imagenes `FROM scratch` (distroless) para Lazycat AI Pod. El runtime esta implementado en Rust y enlaza contra CUDA 13.2 y cuBLAS 13.4, con kernels compilados para las arquitecturas `sm_110a` (Jetson AGX Thor) y `sm_87` (Jetson AGX Orin). Al no incluir pesos, la arquitectura del modelo subyacente corresponde a la de MinerU 4.5, cuyos detalles de entrenamiento, numero de tokens y dataset no se describen en la informacion disponible.

No se documenta en la model card si hubo tecnicas de alineacion como RLHF o DPO, ni innovaciones de decodificacion. El aporte tecnico del repositorio es la ausencia de dependencias de Python y la compilacion especifica por arquitectura de GPU, lo que reduce el tamano de la imagen y elimina capas innecesarias para ejecutar el pipeline de OCR y parseo de documentos.

## Capacidades

- Parseo de documentos y OCR mediante el pipeline MinerU 4.5, segun las etiquetas `document-parsing` y `ocr`.
- Ejecucion en GPU NVIDIA Jetson AGX Thor y Jetson AGX Orin con CUDA 13.2 y cuBLAS 13.4.
- Runtime nativo en Rust sin Python, en imagenes distroless construidas desde cero.
- Montaje de pesos en solo lectura en `/model` desde el repositorio `opendatalab/MinerU-4.5_models_torch`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en dispositivos Jetson AGX Orin: el runtime permite ejecutar OCR y parseo de PDF o imagenes localmente sin conexion, con los pesos montados en `/model`, adecuado para entornos industriales o de campo.
- Procesamiento documental en Jetson AGX Thor: el archivo especifico para `sm_110a` aprovecha la generacion Thor en tareas de extraccion de texto y estructura de documentos.
- Pipelines de ingesta documental en el borde: al no depender de Python, el runtime reduce superficie de ataque y simplifica el mantenimiento en produccion.
- Extraccion de tablas y texto en flujos de auditoria o archivo: MinerU esta orientado al parseo de documentos estructurados, lo que encaja con digitalizacion masiva en local.
- Despliegue reproducible con contenedores distroless: el formato `FROM scratch` facilita integrar el runtime en infraestructura orquestada sin capas adicionales.
- Procesamiento offline de documentos con requisitos de privacidad: los pesos se montan localmente y la inferencia ocurre en el dispositivo, sin envio de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU compatible: NVIDIA Jetson AGX Thor (`sm_110a`) mediante `runtime/0.1.0/mineru45-thor-0.1.0.tar`, o NVIDIA Jetson AGX Orin (`sm_87`) mediante `runtime/0.1.0/mineru45-orin-0.1.0.tar`.
- CUDA 13.2 y cuBLAS 13.4, segun la model card.
- VRAM estimada: no disponible; depende de los pesos de MinerU 4.5 montados desde `opendatalab/MinerU-4.5_models_torch`.
- Compatibilidad con GPU de consumo: no disponible; los binarios estan compilados especificamente para arquitecturas Jetson `sm_110a` y `sm_87`.
- Opciones de despliegue: extraccion de los archivos tar en un entorno Lazycat AI Pod con los pesos montados en `/model` en solo lectura. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Hardware objetivo | Licencia | Pesos incluidos | Disponibilidad |
|---|---|---|---|---|---|
| manateelazycat/mineru45-runtime | Runtime Rust + CUDA para MinerU 4.5 | Jetson AGX Thor y Orin | apache-2.0 | No; montados desde `opendatalab/MinerU-4.5_models_torch` | Hugging Face, 0 descargas |
| opendatalab/MinerU-4.5_models_torch | Pesos del modelo MinerU 4.5 | GPU NVIDIA (no especificado en la informacion) | no disponible | Si | Referenciado en la model card |
| Alternativas de runtime para MinerU | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin montar `opendatalab/MinerU-4.5_models_torch` en `/model`, el runtime no puede ejecutar inferencia.
- Los binarios estan compilados solo para `sm_110a` y `sm_87`; no funcionaran en otras GPU NVIDIA sin recompilacion.
- Dependencia estricta de CUDA 13.2 y cuBLAS 13.4, lo que limita la portabilidad a entornos con esas versiones.
- Licencia Apache 2.0 permite uso comercial, pero no cubre los terminos de los pesos montados desde el repositorio externo, que no se detallan.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limites de contexto en la documentacion disponible.
- Repositorio sin descargas ni likes registrados; madurez y soporte de la comunidad no verificables.
- No se documentan pruebas de rendimiento, latencia ni consumo de memoria en Jetson.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/mineru45-runtime
- Repositorio de pesos referenciado: https://huggingface.co/opendatalab/MinerU-4.5_models_torch
