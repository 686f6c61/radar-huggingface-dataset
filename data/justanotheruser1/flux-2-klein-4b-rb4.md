# JustAnotherUser1/FLUX.2-klein-4B-rb4

## Resumen

FLUX.2-klein-4B-rb4 es una cuantizacion INT4 del modelo de difusion FLUX.2 [klein] 4B, desarrollado originalmente por Black Forest Labs y cuantizado por el usuario JustAnotherUser1. Se trata de una variante de solo pesos (weight-only), simetrica, con tamano de grupo 64 y escalas fp16 por grupo, aplicada sin reentrenamiento. El modelo base es un transformer de difusion para generacion y edicion de imagenes condicionada por texto, que combina un transformer de 4B parametros con un text encoder Qwen3-4B y un VAE.

La relevancia de esta ficha radica en la drastica reduccion de requisitos de memoria: el pipeline completo pasa de 15,96 GB en bf16 a 4,59 GB en rb4, lo que permite ejecutar un modelo de edicion de imagenes de ultima generacion en GPUs de consumo. El autor recorta ademas el text encoder de 36 a 28 capas, ya que el pipeline solo consume los hidden states 9, 18 y 27, eliminando computo redundante sin afectar a la salida.

El modelo hereda la licencia Apache 2.0 del modelo base y se distribuye en formato safetensors empaquetado propietario (`.rb4.safetensors`), que requiere un loader incluido en el repositorio y no es compatible con `from_pretrained` de diffusers de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (FLUX.2) con text encoder Qwen3-4B y VAE |
| Parametros totales | 4B (transformer) + 4B (text encoder Qwen3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 weight-only, simetrica, group size 64, escalas fp16 por grupo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado (`.rb4.safetensors`), no compatible con `from_pretrained` directo |

## Arquitectura y entrenamiento

El modelo base FLUX.2 [klein] 4B es un transformer de difusion para image-to-image y text-to-image. La variante rb4 aplica cuantizacion de solo pesos sobre el transformer y sobre las capas lineales del text encoder, manteniendo en 16 bits los embedders, `norm_out` y `proj_out` del transformer. El text encoder Qwen3-4B se recorta de 36 a 28 capas porque el pipeline solo lee los hidden states 9, 18 y 27; las capas 28-35 no influyen en la salida. El VAE permanece sin cambios.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni sobre si hubo RLHF o DPO. La cuantizacion es training-free (sin reentrenamiento) y el autor no documenta calibracion especifica mas alla de la simetria por grupo. El repositorio incluye un runtime propio (`roundbit_code`) con capas INT4 y kernels Triton; en ausencia de GPU, las capas caen a una dequantizacion en PyTorch, funcional pero muy lenta.

## Capacidades

- Edicion de imagenes condicionada por texto (image-to-image) mediante `Flux2KleinPipeline`.
- Generacion de imagenes a partir de prompts textuales a traves del pipeline de difusion.
- Ejecucion con pocos pasos de inferencia: el ejemplo de la model card usa `num_inference_steps=4` y `guidance_scale=1.0`.
- Carga eficiente en memoria: el loader construye el transformer y el text encoder en meta device e inserta capas INT4, evitando asignar nunca los pesos de 16 bits.
- Compatibilidad con diffusers, transformers, accelerate, safetensors y pillow.
- Aceleracion por GPU via Triton (Linux) o fork `triton-windows` en Windows.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo thinking; es un modelo puramente generativo de imagenes.

## Casos de uso

- Edicion de imagenes en equipos de consumo: con 4,59 GB de pipeline completo, se puede ejecutar en GPUs de 8 GB o menos, permitiendo flujos de edicion fotografica local sin depender de la nube.
- Prototipado rapido de pipelines image-to-image: el script `run.py` permite probar prompts y ediciones desde linea de comandos con un solo comando, ideal para iterar sobre ideas antes de escalar a produccion.
- Generacion de variaciones de personajes: el ejemplo de la model card ("Same character, plain light grey background") ilustra el uso para crear fondos neutros o variaciones consistentes de un sujeto.
- Integracion en aplicaciones de escritorio o moviles con GPU limitada: al reducir el peso a menos de un tercio, encaja en entornos donde un modelo bf16 de 16 GB no cabria.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio documenta el formato empaquetado y el runtime, sirviendo como referencia para estudiar tecnicas weight-only INT4 en transformers de difusion.
- Despliegue en estaciones de trabajo con una sola GPU consumer para tareas de edicion por lotes de imagenes con contexto controlado por prompt.
- Evaluacion comparativa de calidad INT4 frente a bf16: al mantener el VAE y las capas criticas en 16 bits, es util para medir la perdida de fidelidad introducida por la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,59 GB para transformer + text encoder + VAE en rb4 (frente a 15,96 GB en bf16).
- Desglose: transformer 2,14 GB, text encoder 2,28 GB, VAE 0,17 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM efectiva; cabe en RTX 3060, RTX 4060, RTX 4070 y superiores. En A100/H100 sobra memoria y se puede priorizar throughput.
- Cabe en GPU de consumo: si, con margen para overhead de activaciones y buffers.
- Opciones de despliegue: loader propio `roundbit_code` + `Flux2KleinPipeline` de diffusers; requiere Triton en GPU (o `triton-windows` en Windows). Sin GPU, fallback a dequantizacion PyTorch (muy lento).
- Latencia y throughput: no disponibles; dependen del numero de pasos (el ejemplo usa 4) y de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-rb4 | 4B (transformer) + 4B (TE) | no disponible | INT4 weight-only | Apache 2.0 | Hugging Face (repo del autor) |
| FLUX.2-klein-4B (base) | 4B (transformer) + 4B (TE) | no disponible | bf16 | Apache 2.0 | Hugging Face (Black Forest Labs) |
| Alternativas de difusion de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 puede introducir perdida de fidelidad frente al modelo bf16; el autor no publica metricas de calidad comparativa.
- El formato `.rb4.safetensors` no es compatible con `from_pretrained` de diffusers; requiere el loader incluido en el repositorio, lo que limita la portabilidad.
- Dependencia de Triton para aceleracion; en Windows hace falta un fork (`triton-windows`) y sin GPU el rendimiento es muy bajo.
- El recorte del text encoder a 28 capas asume que solo se leen los hidden states 9, 18 y 27; cualquier cambio en el pipeline que acceda a otras capas romperia la premisa.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos para este modelo.
- Licencia Apache 2.0 permite uso comercial, pero se debe respetar la licencia del modelo base y citar a Black Forest Labs.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni garantias de mantenimiento.
- No apto para tareas de texto, codigo, razonamiento o vision general; su alcance es la generacion y edicion de imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/JustAnotherUser1/FLUX.2-klein-4B-rb4
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
