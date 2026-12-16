# DALabCommunity/Haidass-Image-Base-v1_0.6B_512px

## Resumen

Haidass-Image-Base-v1_0.6B_512px es un modelo compacto de generacion de imagenes a partir de texto (text-to-image) desarrollado por DALabCommunity. Se trata de un diffusion transformer de 0,6B de parametros en su backbone de generacion, basado en Qwen-Image-2.1 y entrenado con flow matching, que incorpora un codificador de texto congelado Qwen3-0.6B y un VAE congelado Qwen-Image-2.1. El modelo esta disenado para generar imagenes de 512 x 512 pixeles en BF16 con actualizaciones de latente en FP32.

El proyecto destaca por su enfoque de eficiencia: un backbone de tan solo 0,6B de parametros que compite en benchmarks de generacion de imagenes con modelos significativamente mas grandes. El entrenamiento se realizo en dos fases (256p y luego continuo a 512p) sobre NPUs Huawei Ascend, lo que lo convierte en una referencia relevante para el ecosistema de hardware alternativo y para despliegues de bajo coste. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer de flujo unico (single-stream), basado en Qwen-Image-2.1, con flow matching |
| Parametros totales | 0,6B (backbone de generacion); el codificador de texto Qwen3-0.6B y el VAE Qwen-Image-2.1 se usan congelados |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; latentes en FP32) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`checkpoint/model.safetensors`, `checkpoint/ema.safetensors`) |

## Arquitectura y entrenamiento

Haidass-Image-Base-512p v1 emplea un diffusion transformer de flujo unico basado en Qwen-Image-2.1, entrenado con flow matching. El pipeline completo combina tres componentes: el backbone de generacion de 0,6B de parametros (entrenable), un codificador de texto Qwen3-0.6B congelado y un VAE Qwen-Image-2.1 congelado. El entrenamiento se realizo en dos etapas: primero a 256p y posteriormente un entrenamiento continuo a 512p.

La infraestructura de entrenamiento utilizo NPUs Huawei Ascend, lo que diferencia a este modelo de la mayoria de modelos de difusion entrenados en GPUs NVIDIA. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) a resolucion de 512 x 512 pixeles.
- Generacion en multiples estilos visuales: fotografia, paisajes, anime, pintura, pixel art y brick art (segun la galeria del autor).
- Soporte de prompts en ingles y chino.
- Sampling mediante sampler Euler con 50 pasos y CFG de 8.0 como configuracion recomendada.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No es un modelo de lenguaje: no genera texto.

## Casos de uso

- Generacion de ilustraciones para prototipado rapido: el modelo produce imagenes de 512 x 512 en BF16 con 50 pasos Euler, adecuado para iterar sobre conceptos visuales en diseno de producto o interfaces.
- Creacion de assets para videojuegos en pixel art y estilos estilizados: la galeria del autor demuestra capacidad en pixel art y brick art, util para sprites y fondos de baja resolucion.
- Generacion de imagenes para redes sociales y marketing: con soporte de prompts en ingles y chino, resulta util para campanas en mercados angloparlantes y chinos.
- Pruebas de concepto en investigacion sobre diffusion models: su tamano de 0,6B y su licencia Apache 2.0 lo hacen adecuado para experimentacion academica y fine-tuning con recursos limitados.
- Despliegue en entornos con NPUs Huawei Ascend: al haber sido entrenado en Ascend, es una opcion natural para pipelines de inferencia sobre ese hardware.
- Generacion de fondos y texturas a baja resolucion: la resolucion nativa de 512 x 512 es suficiente para texturas, fondos de interfaz y thumbnails.
- Educacion y demostraciones: el modelo cabe en el repositorio de 4,8 GB y puede ejecutarse en entornos de demostracion como el Space del autor.

## Benchmarks y rendimiento

| Benchmark | Puntuacion |
|---|---:|
| GenEval (PixelGenEva) | 67,0481 |
| DPG-Bench | 83,9811 |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 4,8 GB, por lo que se estima un requisito en torno a 6-8 GB en BF16 considerando backbone, codificador de texto y VAE.
- GPU recomendadas: no disponible. El modelo fue entrenado en NPUs Huawei Ascend, por lo que se recomienda ese hardware para inferencia nativa.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible; el tamano de 0,6B sugiere que podria caber en GPUs consumer con VRAM suficiente, pero no hay datos oficiales.
- Opciones de despliegue: no se especifican frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI no aplican a modelos de difusion); el autor proporciona instrucciones de descarga con `hf download` y configuracion de sampling.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haidass-Image-Base-512p v1 | 0,6B (backbone) | no disponible | GenEval 67,0481; DPG-Bench 83,9811 | Apache 2.0 | Hugging Face |
| Alternativas de text-to-image de 0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa con modelos similares concretos.

## Limitaciones y advertencias

- Resolucion fija de 512 x 512 en la configuracion recomendada; no se documenta soporte para resoluciones superiores.
- Soporte linguistico limitado a ingles y chino; no se garantiza calidad en otros idiomas.
- No se dispone de informacion sobre sesgos conocidos en el dataset de entrenamiento.
- Riesgo de alucinacion visual inherente a los modelos de difusion: puede generar detalles inexistentes o incoherentes con el prompt.
- No se documentan restricciones de licencia para uso comercial mas alla de la licencia Apache 2.0, que permite uso comercial.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica que es un lanzamiento reciente sin validacion comunitaria amplia.
- No se especifican frameworks de inferencia soportados ni requisitos de hardware oficiales, lo que puede complicar su integracion en produccion.
- La model card menciona el ID `DALabCommunity/Haidass-Image-Base-512p_v1` en el comando de descarga, ligeramente distinto del ID del repositorio (`DALabCommunity/Haidass-Image-Base-v1_0.6B_512px`), lo que puede causar confusion.

## Enlaces

- Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Image-Base-v1_0.6B_512px
- Space de demostracion: https://huggingface.co/spaces/HanWangTJU/Haidass-Image-App
- README en chino: README_zh.md (referenciado en la model card)
- Galeria de imagenes y prompts: assets/gallery_prompts.json (referenciado en la model card)
