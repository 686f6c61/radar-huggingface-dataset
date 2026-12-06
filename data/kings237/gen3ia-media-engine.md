# Kings237/gen3ia-media-engine

## Resumen

gen3ia-media-engine es un paquete de pesos en formato ONNX publicado por el usuario Kings237 (proyecto Gen3ia) que empaqueta los tres componentes de inferencia de un pipeline de difusion estable: el UNet, el text encoder CLIP y el VAE decoder. No se trata de un modelo de lenguaje ni de un transformer generativo de texto, sino de un conjunto de artefactos pensados para ejecutar generacion de imagenes en el navegador mediante WebGPU o en GPUs de relais (por ejemplo, instancias de Colab). El repositorio ocupa 3,3 GB e incluye ademas un manifiesto JSON y un tokenizer CLIP.

La base declarada es Stable Diffusion 2.1-base (prediccion epsilon, scheduler DDIM con beta lineal), exportada a ONNX mediante optimum a partir del repositorio aislamov/stable-diffusion-2-1-base-onnx, con un fine-tune LoRA de fotorealismo propio del proyecto Gen3ia. El UNet se sirve en fp16 (~1,75 GB), el text encoder CLIP ViT-H en fp16 (~0,68 GB) y el VAE decoder (~0,10 GB), con contratos de entrada y salida explicitos documentados en la model card.

Su relevancia es acotada pero concreta: demuestra un patron de despliegue de difusion en cliente (navegador) con pesos ONNX y un manifiesto consumido por una capa TypeScript (`lib/neural/webgpu/manifest.ts`). No hay publicados datos de rendimiento, licencia ni idiomas soportados, lo que limita su uso en produccion sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion (UNet + text encoder CLIP ViT-H + VAE decoder) exportado a ONNX; base Stable Diffusion 2.1-base |
| Parametros totales | no disponible (el UNet SD 2.1-base ronda los 865 M, pero el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; el text encoder acepta secuencias de 77 tokens (`input_ids` [B,77]) |
| Tipos de cuantizacion | fp16 en los tres componentes (UNet, text encoder y VAE); no se documentan otras variantes |
| Idiomas soportados | no disponible (el text encoder CLIP es multilingue limitado, pero el autor no lo especifica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`.onnx`) + tokenizer CLIP en JSON |

## Arquitectura y entrenamiento

El paquete reproduce la arquitectura clasica de Stable Diffusion 2.1-base: un UNet con atencion cruzada sobre embeddings de texto, un text encoder CLIP ViT-H que produce `last_hidden_state` de forma [1,77,1024] y un VAE decoder que transforma latentes [1,4,H/8,W/8] en imagen. La prediccion es epsilon y el scheduler declarado es DDIM con beta lineal, coherente con el motor de inferencia del proyecto Gen3ia. La exportacion a ONNX se realizo con optimum y los nombres de entrada/salida estan normalizados (`sample`, `timestep`, `encoder_hidden_states` → `out_sample`; `latent` → `image`).

Sobre el entrenamiento no hay datos verificables: el autor menciona un fine-tune LoRA de fotorealismo cuyo notebook se referencia como `training/colab/gen3ia_gpu_media_training.ipynb`, pero no se publican numero de pasos, dataset, tokens de imagen, ni si hubo regularizacion o evaluacion cuantitativa. Tampoco se documenta el proceso de fusion del LoRA con el UNet base ni la perdida utilizada. La unica innovacion tecnica reseñable es el propio empaquetado para WebGPU con un manifiesto que gobierna la carga de tensores en el navegador.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts, mediante el pipeline UNet + CLIP + VAE.
- Inferencia en navegador con WebGPU (el layout y el manifiesto estan disenados para `lib/neural/webgpu/manifest.ts`).
- Inferencia en GPU de relais, con resultados de ejemplo almacenados en `colab-results/`.
- Control del scheduler en el cliente (DDIM, beta lineal), lo que permite integrar el modelo en motores de difusion propios.
- Exportacion ONNX con contratos de E/S estables, apta para otros runtimes (onnxruntime-web, onnxruntime-gpu).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento: no es un modelo de lenguaje.
- No se documentan capacidades de vision por entrada (image-to-image, inpainting) ni de audio.

## Casos de uso

- Demo de generacion de imagenes en el navegador: cargar los tres ONNX con onnxruntime-web y ejecutar el bucle DDIM en el cliente, aprovechando que el UNet fp16 (~1,75 GB) y el VAE (~0,10 GB) pueden descargarse por partes segun el manifiesto.
- Prototipado de interfaces creativas sin backend: un editor web puede ofrecer generacion de bocetos fotorealistas con el fine-tune LoRA sin enviar prompts a un servidor.
- Relay GPU bajo demanda: usar `colab-results/` como referencia para desplegar el pipeline en una instancia de Colab o GPU spot y servir lotes de imagenes a la web.
- Investigacion sobre exportacion ONNX de difusion: el repositorio sirve como ejemplo reproducible de nombres de E/S normalizados (`latent` → `image`) y de empaquetado con manifiesto para motores TypeScript.
- Benchmarking de WebGPU frente a CUDA: comparar latencia del mismo grafo ONNX en navegador y en GPU de relais con el mismo scheduler DDIM.
- Generacion de assets fotorealistas de baja resolucion para maquetas y pruebas de UI, donde la calidad del fine-tune es suficiente y no se requiere licencia comercial clara (ver limitaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye FID, CLIP score, tiempos de inferencia ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman aproximadamente 2,5 GB en fp16 (UNet 1,75 GB + text encoder 0,68 GB + VAE 0,10 GB); en la practica se necesita espacio adicional para activaciones y latentes, por lo que conviene reservar 4-6 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (por ejemplo, arquitecturas RDNA 2/3 en AMD, Ada Lovelace en NVIDIA) o GPUs de relais como T4, L4, A10G o A100 en cloud.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas (RTX 3060, RTX 4060, RX 6600 y superiores), siempre que el runtime ONNX soporte fp16.
- Opciones de despliegue: onnxruntime-web con WebGPU, onnxruntime-gpu, y servidores propios que carguen los `.onnx` directamente; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gen3ia-media-engine | no declarado (base SD 2.1-base) | 77 tokens de prompt; latentes H/8 x W/8 | ONNX fp16 | no disponible | Hugging Face, 0 descargas |
| Stable Diffusion 2.1-base (original) | ~865 M en UNet | 77 tokens; 512x512 nativo | safetensors | CreativeML OpenRAIL++-M | Ampliamente disponible |
| aislamov/stable-diffusion-2-1-base-onnx | ~865 M en UNet | 77 tokens; 512x512 | ONNX | heredada de SD 2.1 | Hugging Face |
| SDXL (referencia de mayor calidad) | ~2,6 B en UNet | 77 tokens por encoder, dos encoders | safetensors | CreativeML OpenRAIL++-M | Ampliamente disponible |

La comparativa se limita a la base declarada porque el autor no publica metricas propias; el valor diferencial frente a SD 2.1-base es el empaquetado ONNX con manifiesto y el fine-tune LoRA, no una mejora cuantificada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; la licencia de la base (CreativeML OpenRAIL++-M) impone restricciones de uso que el autor no confirma haber heredado.
- Ausencia total de evaluacion: sin FID, CLIP score ni ejemplos comparables, no hay evidencia de que el fine-tune LoRA mejore al modelo base.
- Riesgo de alucinacion visual y artefactos propios de SD 2.1-base, especialmente en manos, texto y composiciones con muchas personas.
- Sesgos inheridos del dataset de entrenamiento de Stable Diffusion 2.1, no auditados ni documentados por el autor.
- El text encoder esta limitado a 77 tokens; prompts largos requieren truncado o chunking manual.
- Sin idiomas declarados: el comportamiento multilingue de CLIP ViT-H es limitado y no esta verificado para castellano.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento activo.
- El pipeline no incluye scheduler ni bucle de difusion: el consumidor debe implementar DDIM con beta lineal para reproducir el comportamiento previsto.
- Compatibilidad WebGPU dependiente del navegador y del driver; el rendimiento en fp16 puede degradarse en GPUs sin soporte nativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kings237/gen3ia-media-engine
- Modelo base ONNX referenciado: https://huggingface.co/aislamov/stable-diffusion-2-1-base-onnx
- Modelo original Stable Diffusion 2.1-base: https://huggingface.co/stabilityai/stable-diffusion-2-1-base
- Notebook de entrenamiento citado en la model card: `training/colab/gen3ia_gpu_media_training.ipynb` (ruta interna, no se proporciona URL publica)
- Manifiesto del motor: `media/MANIFEST.json` (ruta interna del repositorio)
