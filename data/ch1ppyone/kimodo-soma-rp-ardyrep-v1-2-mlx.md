# Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX

## Resumen

Kimodo-SOMA-RP-ArdyRep-v1.2-MLX es un port independiente a MLX del checkpoint de generacion de movimiento humano de NVIDIA, Kimodo-SOMA-RP-ArdyRep-v1.2, preparado para ejecutarse en Apple Silicon con Metal. Lo publica el usuario Ch1ppyone y no es un modelo de lenguaje: es un modelo de generacion de movimiento que traduce prompts en ingles a secuencias de pose esqueletica de 77 articulaciones a 30 Hz, con prediccion directa de la traslacion de la pelvis mediante 366 caracteristicas por fotograma (variante ArdyRep).

El modelo base pertenece a NVIDIA y se distribuye bajo la licencia NVIDIA Open Model License, mientras que este repositorio aporta la implementacion MLX, la integracion con Blender y el soporte experimental de un codificador de texto alternativo Qwen3-Embedding-0.6B. La relevancia practica es que permite generar animaciones humanas a partir de texto en un Mac con GPU integrada, sin depender de CUDA ni de infraestructura en la nube.

El checkpoint se ha actualizado en diciembre de 2026 y la version del paquete asociado es kimodo-mlx 0.2.1. La cuantizacion del modelo de movimiento sigue siendo experimental y el checkpoint genera movimiento de forma independiente del controlador ARDY autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de movimiento humano con esqueleto SOMA de 77 articulaciones a 30 Hz; prediccion directa de traslacion de pelvis con 366 caracteristicas por fotograma |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (genera clips de 3 a 5 segundos en los ejemplos publicados) |
| Tipos de cuantizacion | BF16 (por defecto), FP32, cuantizacion experimental de movimiento a 8 bits y de adaptador a 8 bits |
| Idiomas soportados | en (ingles) |
| Licencia | NVIDIA Open Model License (campo `license: other` en el repositorio) |
| Formato de pesos | MLX (`library_name: mlx`); exportacion de resultados en BVH, NPZ y JSON |

## Arquitectura y entrenamiento

El modelo genera movimiento humano condicionado por texto en ingles sobre un esqueleto de 77 articulaciones muestreado a 30 Hz. La variante ArdyRep anade una cabeza de prediccion directa de la traslacion de la pelvis, lo que se traduce en 366 caracteristicas por fotograma, y opera de manera desacoplada del controlador ARDY autonomo. La inferencia se ejecuta con el backend MLX sobre Metal en Apple Silicon.

El checkpoint original es de NVIDIA; el repositorio de Ch1ppyone es un port que no entrena el modelo de movimiento, sino que lo adapta a MLX y anade piezas de integracion. En concreto, la version 0.2.1 incorpora inferencia nativa para Qwen3, streaming, cuantizacion y un flujo de generacion para Blender. El adaptador LoRA y el proyector para Qwen3-Embedding-0.6B fueron entrenados por Ubaada, mientras que el trabajo de este repositorio cubre la implementacion MLX y las pruebas en Apple Silicon. Llama en BF16 sigue siendo el codificador de texto predeterminado para este checkpoint.

No se publican en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de etapas de RLHF o DPO.

## Capacidades

- Generacion de movimiento humano 3D a partir de prompts en ingles, con esqueleto de 77 articulaciones a 30 Hz.
- Prediccion directa de la traslacion de la pelvis (366 caracteristicas por fotograma), lo que permite representar desplazamientos en el espacio sin soporte de un controlador externo.
- Generacion de clips de 3 a 5 segundos con control de duracion y numero de pasos de muestreo (por ejemplo, 50 pasos para 3 segundos).
- Reproducibilidad determinista mediante semilla (`seed`): los ejemplos publicados usan semillas 21, 42, 13, 87 y 95.
- Exportacion de resultados en BVH, NPZ y JSON para todos los joints.
- Visor HTML de salida (`outputs/demo.html`) para previsualizar la animacion generada.
- Integracion con Blender mediante extension propia (documentacion en `docs/BLENDER.md`).
- Soporte de codificador de texto alternativo Qwen3-Embedding-0.6B mediante LoRA y proyector externos, con opcion de streaming del codificador y cuantizacion a 8 bits.
- Ejecucion completamente offline tras la descarga inicial: el modelo puede correr sin descargar Llama.
- No es un modelo de lenguaje: no aplican capacidades de generacion de texto, tool calling, razonamiento multi-paso ni agentes.

## Casos de uso

- Animacion procedural en Blender: el modelo traduce prompts como "A person jumps over a small obstacle" a animaciones de 77 articulaciones exportables a BVH, integrables en un pipeline de personajes sin captura de movimiento.
- Prototipado creativo en estudio de animacion: generar variantes rapidas de una accion (caminar, correr, saltar, bailar, saludar) para iterar guiones antes de producir la animacion final.
- Previsualizacion en la fase de blockout de produccion audiovisual: obtener clips de 3 a 5 segundos a partir de una descripcion para validar timing y composicion de plano en un Mac con Apple Silicon.
- Generacion de datos sinteticos de movimiento para entrenamiento de modelos de vision o de control robotico en entornos simulados.
- Demo y prototipado en local para desarrolladores con Apple Silicon: la ejecucion es offline tras la descarga (~17 GB) y el setting de baja memoria alcanza 0.950–0.957 GB de huella pico en macOS con M4 Max, 90 fotogramas y 30 pasos.
- Integracion en herramientas de autorizacion con Qwen3-Embedding-0.6B como codificador, con streaming y cuantizacion a 8 bits para reducir el uso de memoria en equipos con menos RAM.
- Evaluacion comparativa de codificadores de texto para condicionamiento de movimiento: el port ofrece dos rutas (Llama en BF16 o Qwen3 con adaptador) comparables sobre el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos verificables son de concordancia numerica: en la comprobacion con 50 clips de referencia, 13 de 50 alcanzaron la tolerancia de 1 mm con texto BF16 por defecto, y 50 de 50 con texto FP32, en ambos entornos de ejecucion. En M4 Max, el ajuste de baja memoria alcanzo un pico de 0.950–0.957 GB en tres procesos nuevos, con 90 fotogramas y 30 pasos en ambos checkpoints. La evaluacion de 64 captions de SOMA RP se reporta por separado en el informe QWEN.md.

## Requisitos de hardware

- Requiere Apple Silicon con Metal y Python 3.12 o 3.13; no se menciona soporte para CUDA ni para x86.
- Descarga inicial aproximada de 17 GB (checkpoint y codificador de texto original).
- Huella de memoria: en M4 Max, 0.950–0.957 GB de pico en macOS con el modo de baja memoria (adaptador y movimiento cuantizados a 8 bits), 90 fotogramas y 30 pasos.
- Cuantizacion experimental: adaptador a 8 bits y movimiento a 8 bits; la cuantizacion del modelo de movimiento no es definitiva.
- Opciones de despliegue: paquete `kimodo-mlx==0.2.1` desde PyPI o el wheel de GitHub, mas un extension de Blender que se actualiza por separado.
- No hay datos publicados de latencia o throughput mas alla del numero de pasos de muestreo y los clips de referencia (3-5 segundos con 40-50 pasos segun el ejemplo).
- Flujo offline: tras la primera ejecucion con `--download`, la repeticion del comando sin ese flag funciona sin red.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimodo-SOMA-RP-ArdyRep-v1.2-MLX | Port MLX de generacion de movimiento | no disponible | no disponible | NVIDIA Open Model License | Hugging Face + PyPI `kimodo-mlx` 0.2.1 |
| nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2 | Checkpoint original de NVIDIA | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |
| Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX | Variante SOMA RP para MLX | no disponible | no disponible | no disponible | Hugging Face |
| ubaada/kimodo-qwen3-0.6b-adapter | Adaptador LoRA y proyector para Qwen3-Embedding-0.6B | no disponible | no disponible | no disponible | Hugging Face |

La diferenciacion principal frente al checkpoint de NVIDIA es la ejecucion en Apple Silicon mediante MLX y la integracion con Blender. Frente a la variante SOMA RP para MLX, este checkpoint usa la cabeza ArdyRep con prediccion directa de la pelvis y 366 caracteristicas por fotograma.

## Limitaciones y advertencias

- Solo acepta prompts en ingles; no se declara soporte multilingue.
- No es un modelo de lenguaje: no tiene utilidad para generacion de texto, codigo, razonamiento ni tareas de agentes.
- Genera clips cortos (3-5 segundos en los ejemplos); no se documenta la generacion de secuencias largas ni la composicion de clips.
- Las animaciones de ejemplo no aplican edicion de pose, keyframes ni correccion de contacto; los objetos mencionados en el prompt (por ejemplo, un obstaculo) no se representan en la escena, solo en el texto.
- La cuantizacion de movimiento a 8 bits es experimental y no esta validada de forma definitiva.
- La concordancia numerica con el runtime de referencia no es perfecta: con texto BF16 solo 13 de 50 clips cumplen la tolerancia de 1 mm, frente a 50 de 50 con FP32. Para trabajos que requieran fidelidad numerica estricta, usar FP32 en el texto.
- La licencia NVIDIA Open Model License impone restricciones propias; hay que revisar los terminos de NVIDIA y Meta en ATTRIBUTION.md antes del primer uso.
- El port depende de terceros: el adaptador Qwen3 proviene de Ubaada y el codificador de Qwen/Qwen3-Embedding-0.6B; sus condiciones se aplican por separado.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: no hay evidencia de uso comunitario ni de soporte activo.
- Exige Apple Silicon con Metal; no hay ruta de despliegue documentada para CUDA, Linux o Windows.
- El campo de la tarjeta del modelo usa `license: other` con nombre `nvidia-open-model-license`; hay que verificar la compatibilidad con el caso de uso comercial concreto antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX
- Checkpoint original de NVIDIA: https://huggingface.co/nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2
- Licencia NVIDIA Open Model License: https://huggingface.co/nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2/blob/032d1ee4725587b04615d765243a9ce40ad17915/LICENSE
- Codigo fuente de Kimodo MLX: https://github.com/ch1ppyone/kimodo-mlx
- Notas de version 0.2.1: https://github.com/ch1ppyone/kimodo-mlx/releases/tag/v0.2.1
- Paquete en PyPI: https://pypi.org/project/kimodo-mlx/
- Documentacion de Blender: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.2.1/docs/BLENDER.md
- Informe de mediciones Qwen: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.2.1/reports/QWEN.md
- Terminos y atribucion: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.2.1/ATTRIBUTION.md
- Comparativa 3D offline: https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.2.1/Kimodo-MLX-0.2.1-Compare.zip
- Wheel de Python: https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.2.1/kimodo_mlx-0.2.1-py3-none-any.whl
- Variante SOMA RP para MLX: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX
- Adaptador Qwen3: https://huggingface.co/ubaada/kimodo-qwen3-0.6b-adapter
- Repositorio del adaptador: https://github.com/ubaada/kimodo-qwen-adapter
- Codificador Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Hashes de movimiento: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX/blob/v0.2.1/pure_demo.json
- Reproduccion y renderizado: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX/blob/v0.2.1/PURE_DEMO.md
