# MusicForge/cover-cyberrealistic-lcm

## Resumen

MusicForge/cover-cyberrealistic-lcm es un paquete de pesos en formato Core ML derivado de CyberRealistic Final (un fine-tune fotorrealista de Stable Diffusion 1.5) al que se ha fusionado el LCM-LoRA oficial de SD 1.5 y se ha aplicado una paletización k-means de 6 bits sobre el UNet y el codificador de texto CLIP. Lo publica el usuario MusicForge con el objetivo declarado de servir como conversión reproducible para la aplicación iOS LocalMuse, orientada a la generación de imágenes en el Apple Neural Engine. El resultado es un paquete de aproximadamente 0,9 GB con resolución fija de 512 × 512, pensado para ejecutarse en dispositivo con un scheduler LCM de 4 a 10 pasos en lugar de los 20-50 pasos típicos de un SD 1.5 estándar.

La relevancia de este modelo es de nicho: no es un modelo de lenguaje ni un modelo fundacional nuevo, sino un artefacto de despliegue que combina tres piezas conocidas (CyberRealistic, LCM-LoRA y la herramienta de conversión de Apple) para hacer viable la inferencia fotorrealista en iPhone y iPad con iOS 17 o superior. No incluye safety checker embebido y hereda las restricciones de uso de CreativeML Open RAIL-M y OpenRAIL++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + CLIP text encoder + VAE), con LCM-LoRA fusionado |
| Parametros totales | No disponible de forma explicita; el checkpoint base FP16 ocupa 2.132.651.162 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image); resolucion fija de 512 × 512 |
| Tipos de cuantizacion | Paletizacion k-means de 6 bits en UNet y TextEncoder; VAE decoder y VAE encoder en FP16 |
| Idiomas soportados | No disponible (los prompts se procesan con el tokenizador CLIP de SD 1.5) |
| Licencia | openrail++ (con restricciones heredadas de CreativeML Open RAIL-M) |
| Formato de pesos | Core ML (.mlmodelc), paquete de 957.838.366 bytes en produccion; repo de 0,9 GB |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento desde cero. Parte de `CyberRealistic_FINAL_FP16.safetensors` (revision `99827f96edd717dacb28c68560680c201c55df05`, SHA-256 `2209c07b331a06cb28cf7c830ec758ae5b49eb97fab21f5de6b18c7be8b41554`), al que se fusiona el adaptador `latent-consistency/lcm-lora-sdv1-5` con escala 1.0 (revision `cf2fced511dbe7e26c8d1d397e728fbab875db4b`, 134.621.556 bytes). La configuracion de componentes y el tokenizador provienen de `stable-diffusion-v1-5/stable-diffusion-v1-5` en la revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`. Todos los ficheros fuente se autentican antes de cargar o trazar el pipeline, y el LoRA se descarga de memoria antes de la conversion a Core ML.

La conversion se realiza con `ml-stable-diffusion` de Apple en la revision `e12202c1f6405b83918b58a5d097cd61e3e1f702` y Core ML Tools 8.3.0, con politica de computo CPU y GPU, atencion `SPLIT_EINSUM_V2` y objetivo de despliegue iOS 17 o superior. El layout resultante incluye `Unet.mlmodelc` (FP16 mixto con 282 operaciones LUT de 6 bits), `TextEncoder.mlmodelc` (FP16 mixto con 74 operaciones LUT de 6 bits), `VAEDecoder.mlmodelc` en FP16 y `VAEEncoder.mlmodelc` en FP16 para image-to-image y Face Detail. Se realizaron comprobaciones de paridad PyTorch/Core ML a nivel de componente antes de la paletizacion, y el paquete final se valido de extremo a extremo con el scheduler LCM de LocalMuse, incluido el refinamiento image-to-image con el VAE encoder.

## Capacidades

- Generacion de imagenes text-to-image a resolucion fija de 512 × 512 con estetica fotorrealista heredada de CyberRealistic.
- Image-to-image y refinamiento de detalle facial mediante el VAE encoder incluido en FP16.
- Inferencia acelerada con LCM: 4 a 10 pasos, con 8 pasos como valor por defecto y CFG recomendado de 1,5 (rango 1,0-2,0).
- Ejecucion en dispositivo Apple con Core ML y Apple Neural Engine, sin dependencia de servidor.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de difusion para imagenes.
- No dispone de safety checker embebido en el paquete de produccion.

## Casos de uso

- Generacion de avatares y retratos fotorrealistas en apps iOS: el modelo produce imagenes de 512 × 512 en 4-10 pasos LCM, lo que permite generar variaciones en segundos directamente en el dispositivo sin enviar datos a la nube.
- Edicion y refinamiento de fotos en local: el VAE encoder en FP16 habilita image-to-image y Face Detail, de modo que la app puede mejorar retratos existentes del carrete sin subirlos a un servidor.
- Creacion de portadas y arte promocional para musica o podcasts: el fine-tune CyberRealistic esta orientado a realismo fotografico, adecuado para mockups y portadas que requieren textura de piel y luz creibles.
- Prototipado de conceptos visuales sin conexion: al caber en un paquete de menos de 1 GB, se puede distribuir dentro de la app y funcionar en modo avion, util para demos en ferias o entornos sin red.
- Generacion de imagenes para juegos o apps de contenido: la licencia OpenRAIL++ permite uso comercial con restricciones basadas en uso, y el modelo se puede integrar en pipelines de contenido generado por el usuario.
- Pruebas de concepto de inferencia on-device para investigadores: sirve como referencia reproducible de un pipeline completo (fusion de LoRA, paletizacion 6 bits, paridad PyTorch/Core ML) para medir latencia y calidad en Apple Silicon.
- Generacion de fondos y escenas para apps de productividad: la resolucion 512 × 512 y el CFG bajo permiten lotes rapidos de fondos para tarjetas, presentaciones o widgets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas cualitativas con 4, 6, 8 y 10 pasos sobre el mismo prompt y semilla, indicando que 8 pasos ofrece el mejor equilibrio calidad/velocidad y que 10 pasos se mantiene estable. No hay metricas FID, CLIP score ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el paquete de produccion ocupa 957.838.366 bytes (aproximadamente 0,9 GB), por lo que la huella en memoria unificada de Apple Silicon sera del orden de 1-2 GB segun el runtime y los buffers intermedios.
- GPU recomendadas: el modelo esta disenado para Apple Neural Engine y GPU de Apple Silicon (iPhone, iPad y Mac con iOS 17 o macOS equivalente); no se distribuyen pesos para CUDA.
- Cabe en consumer GPU: si, en equipos Apple Silicon; en GPU NVIDIA no es directamente utilizable sin reconvertir los pesos a otro formato.
- Opciones de despliegue: Core ML mediante `ml-stable-diffusion` y la app LocalMuse; no se proporcionan pesos GGUF, safetensors ni checkpoints Diffusers en este repositorio.
- Latencia y throughput: no disponibles; dependen del dispositivo y del numero de pasos LCM (4-10).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MusicForge/cover-cyberrealistic-lcm | Base SD 1.5 (~860 M en UNet) | 512 × 512 fijo | Sin benchmarks publicados; 4-10 pasos LCM | openrail++ | Core ML, repo de 0,9 GB |
| cyberdelia/CyberRealistic | Base SD 1.5 | 512 × 512 (flexible en SD 1.5) | Sin datos en esta ficha | CreativeML Open RAIL-M | safetensors FP16, 2,13 GB |
| latent-consistency/lcm-lora-sdv1-5 | Adaptador LoRA (~135 MB) | No aplica | No disponible | OpenRAIL++ | safetensors LoRA |
| Stable Diffusion 1.5 | ~860 M en UNet | 512 × 512 | Referencia ampliamente documentada | CreativeML Open RAIL-M | Multiples formatos |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento cuantitativos para establecer diferencias numericas frente a alternativas como SDXL o modelos fotorrealistas mas recientes.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Stable Diffusion 1.5 y del dataset de CyberRealistic; no se documenta ninguna mitigacion especifica.
- Riesgo de alucinacion: propio de los modelos de difusion; pueden aparecer artefactos anatomicos, manos deformes y texto ilegible, especialmente con CFG bajo y pocos pasos.
- Limitaciones de contexto o idioma: resolucion fija de 512 × 512; no se documenta soporte multilingue de prompts, aunque el tokenizador CLIP de SD 1.5 funciona razonablemente en ingles y de forma irregular en otros idiomas.
- Restricciones de licencia: OpenRAIL++ con restricciones basadas en uso y requisitos de atribucion; se deben respetar los terminos de CreativeML Open RAIL-M de CyberRealistic y SD 1.5 y los de OpenRAIL++ del LCM-LoRA (incluidos en `LCM_LORA_LICENSE.md`). El repositorio no anade restricciones nuevas pero tampoco reclama autoria del modelo original.
- Ausencia de safety checker: el paquete de produccion no incluye filtro de seguridad, por lo que la moderacion de contenido debe implementarse en la aplicacion.
- Dependencia de plataforma: los pesos son Core ML y estan atados a iOS 17+ y Apple Silicon; no son portables a CUDA, ROCm ni CPU x86 sin reconversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por terceros fuera del entorno LocalMuse.
- La paletizacion de 6 bits en UNet y TextEncoder puede introducir perdida de calidad frente al checkpoint FP16 original; la model card no cuantifica esa degradacion.

## Enlaces

- Hugging Face: https://huggingface.co/MusicForge/cover-cyberrealistic-lcm
- Modelo base CyberRealistic: https://huggingface.co/cyberdelia/CyberRealistic
- Adaptador LCM-LoRA SD 1.5: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Herramienta de conversion de Apple: https://github.com/apple/ml-stable-diffusion
