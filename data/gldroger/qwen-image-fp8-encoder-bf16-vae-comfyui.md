# gldroger/Qwen-Image-FP8-Encoder-BF16-VAE-ComfyUI

## Resumen

Este repositorio no contiene un modelo completo, sino dos componentes auxiliares empaquetados para su uso en ComfyUI junto a un modelo de difusion de Qwen Image Edit que el usuario debe obtener por separado. En concreto, incluye un codificador de texto Qwen2.5-VL de 7.000 millones de parametros cuantizado a FP8 y un VAE en BF16. El autor, gldroger, los ha extraido de la variante NSFW de "Qwen Image Edit Rapid AIO v23" de Phr00t, eliminando el prefijo del checkpoint del codificador y manteniendo el VAE identico (mismo SHA-256) al publicado por Comfy-Org.

La relevancia practica es inmediata para quien ya trabaje con Qwen Image Edit en ComfyUI: el codificador en FP8 reduce la huella de memoria frente al BF16 original y el VAE en BF16 permite integrar el pipeline completo sin descargar dos veces el fichero de Comfy-Org. Es un paquete de conveniencia, no un modelo nuevo, y no incorpora pesos de difusion, adaptadores ni medios de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (componentes: text encoder Qwen2.5-VL y VAE) |
| Parametros totales | no disponible (el fichero del codificador se denomina `qwen25_vl_7b`, lo que sugiere 7.000 millones en el codificador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (codificador de texto), BF16 (VAE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Ficheros y nodos en ComfyUI:

| Fichero | Ruta relativa | Nodo |
|---|---|---|
| `qwen25_vl_7b_rapid_aio_fp8.safetensors` | `text_encoders/` | Load CLIP, tipo `qwen_image` |
| `qwen_rapid_aio_vae_bf16.safetensors` | `vae/` | Load VAE |

El tamano total del repositorio es de 8,0 GB.

## Arquitectura y entrenamiento

El paquete agrupa dos piezas del pipeline de Qwen Image Edit. Por un lado, un codificador de texto derivado de Qwen2.5-VL de 7.000 millones de parametros, cuantizado a FP8 y con el prefijo del checkpoint retirado respecto al fichero original de Phr00t. Por otro, un VAE en BF16 cuyo SHA-256 coincide con el VAE publicado por Comfy-Org para Qwen Image. No se documenta el entrenamiento de estos componentes, su dataset, ni procesos de RLHF o DPO, ya que no son modelos entrenados por el autor sino ficheros reempaquetados.

La unica modificacion declarada es la eliminacion del prefijo del checkpoint del codificador, ademas del reempaquetado en la estructura de directorios que espera ComfyUI. El VAE, segun la model card, es identico al de Comfy-Org. El autor remite a los ficheros NOTICE y SHA256SUMS del repositorio para creditos, cambios y sumas de verificacion.

## Capacidades

- Codificacion de texto para el pipeline de Qwen Image Edit dentro de ComfyUI (nodo Load CLIP con tipo `qwen_image`).
- Decodificacion latente a imagen mediante el VAE en BF16 (nodo Load VAE).
- Cuantizacion FP8 en el codificador para reducir el consumo de VRAM respecto a BF16.
- Integracion directa como dependencias de un modelo de difusion Qwen Image ya instalado.
- No incorpora pesos de difusion, adaptadores ni medios de ejemplo; no funciona de forma autonoma.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modos de razonamiento, al no ser un modelo de lenguaje completo en este repositorio.

## Casos de uso

- Edicion de imagenes en ComfyUI: sustituir el codificador de texto por defecto del pipeline de Qwen Image Edit por esta version FP8 para ahorrar VRAM en la carga del nodo Load CLIP con tipo `qwen_image`.
- Despliegue en GPU de consumo: en equipos con 12-24 GB de VRAM, la reduccion a FP8 del codificador de 7.000 millones libera memoria para el modelo de difusion y el VAE.
- Reutilizacion del VAE de Comfy-Org: si ya se dispone del VAE oficial de Qwen Image, se puede seleccionar ese fichero en lugar de descargar una segunda copia, usando este como alternativa verificada por SHA-256.
- Flujos de edicion con instrucciones textuales: el codificador Qwen2.5-VL procesa prompts en lenguaje natural que guian la edicion grafica en el pipeline de difusion compatible.
- Reproducibilidad de entornos ComfyUI: al incluir SHA256SUMS y NOTICE, resulta util para auditar que el codificador y el VAE instalados coinciden con los componentes esperados.
- Montaje de pipelines "AIO" en produccion interna: como punto de partida para equipos que quieran un entorno ComfyUI con Qwen Image Edit Rapid AIO, usando estos dos ficheros como base y anadiendo el modelo de difusion aparte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 8,0 GB en disco y combina un codificador de 7.000 millones en FP8 con un VAE en BF16. A modo orientativo, un codificador de 7.000 millones en FP8 ocupa del orden de 7 GB, pero no se confirma en la informacion disponible.
- GPU recomendadas: no disponible.
- GPU de consumo: no disponible; la cuantizacion a FP8 sugiere que puede ejecutarse en GPU de consumo con soporte FP8, pero no se especifica.
- Opciones de despliegue: ComfyUI (libreria declarada `comfyui`), con los nodos Load CLIP (tipo `qwen_image`) y Load VAE. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Componente | Origen | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen25_vl_7b_rapid_aio_fp8.safetensors | gldroger (extraido de Phr00t Rapid AIO v23, variante NSFW) | FP8 | Apache 2.0 | Repositorio de gldroger |
| Codificador original de Qwen Image Edit Rapid AIO v23 | Phr00t | no disponible | no disponible | Hugging Face (Phr00t/Qwen-Image-Edit-Rapid-AIO) |
| qwen_rapid_aio_vae_bf16.safetensors | gldroger (identico por SHA-256 al de Comfy-Org) | BF16 | Apache 2.0 | Repositorio de gldroger |
| VAE de Qwen Image | Comfy-Org | BF16 | no disponible | Comfy-Org/Qwen-Image_ComfyUI |

No se dispone de comparativas frente a otros codificadores o VAEs alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un paquete de componentes auxiliares, no un modelo de edicion completo: requiere un modelo de difusion Qwen Image compatible obtenido por separado.
- La variante de origen es NSFW (etiqueta `not-for-all-audiences`), por lo que su uso en produccion publica o entornos regulados debe revisarse.
- No se documentan idiomas soportados ni longitud de contexto del codificador.
- La cuantizacion a FP8 puede introducir pequenas perdidas de calidad frente a BF16; no se han publicado mediciones en este repositorio.
- Las sumas SHA-256 del VAE coinciden con las de Comfy-Org, por lo que duplicar la descarga del VAE es innecesario.
- La licencia Apache 2.0 cubre el empaquetado, pero los creditos de los componentes originales estan en NOTICE; conviene revisarlos antes de redistribuir.
- El repositorio no incluye adaptadores ni medios de ejemplo, y las descargas y likes registrados son 0 en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gldroger/Qwen-Image-FP8-Encoder-BF16-VAE-ComfyUI
- Origen del codificador (Phr00t, Qwen Image Edit Rapid AIO v23): https://huggingface.co/Phr00t/Qwen-Image-Edit-Rapid-AIO/tree/main/v23
- VAE de referencia (Comfy-Org, Qwen Image): https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/tree/main/split_files/vae
- Ficheros NOTICE y SHA256SUMS del repositorio: disponibles en el propio repositorio de Hugging Face
