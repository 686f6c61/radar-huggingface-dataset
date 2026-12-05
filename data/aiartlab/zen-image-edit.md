# AiArtLab/zen-image-edit

## Resumen

Zen Image Edit es un modelo de difusion para generacion y edicion de imagenes desarrollado por AiArtLab, publicado en Hugging Face bajo licencia qwen-research. Se construye sobre el transformer DiT de Qwen-Image-2.1 (32 capas, 14,5 GB en fp16) y sustituye el codificador de texto nativo Qwen3-VL-8B (17,5 GB) por un Qwen3.5-0.8B (1,7 GB) acompanado de un adaptador de fusion de texto de 158M parametros integrado dentro del propio DiT. El resultado es un pipeline autocontenido de unos 7.270 millones de parametros totales que cubre text-to-image, edicion con una o varias imagenes de condicion y generacion con canal alfa (RGBA).

La relevancia practica del modelo esta en la reduccion de huella: elimina la necesidad de cargar un codificador de vision-lenguaje de 17,5 GB y deja el pico de VRAM en torno a 17,5 GB en fp16, con opciones de offload y una version GGUF Q5_K que baja el transformer de 13,55 a 4,52 GiB. Ademas incluye un VAE decodificador reentrenado que elimina el patron de celosia de 2 px que deja el decodificador original de Qwen-Image-2.1.

El modelo esta pensado para flujos de edicion por instrucciones con multiples referencias (hasta tres imagenes de condicion en los ejemplos de la model card), manteniendo pose, vestuario y escena de la imagen objetivo mientras se importa identidad o iluminacion desde las referencias. La licencia qwen-research condiciona el uso comercial y debe revisarse antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DiT (diffusion transformer) de Qwen-Image-2.1, 32 capas, con bloque de fusion de texto (adaptador de 158M) integrado |
| Parametros totales | 7.274.869.766 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condiciones de ~2000 tokens a 1024 px segun la model card) |
| Tipos de cuantizacion | fp16 nativo; GGUF Q5_K disponible en repo de terceros (recoilme/zen-image-edit-gguf); text_fusion sin cuantizar en esa version |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors (diffusers); GGUF en repo alternativo |
| Codificador de texto | Qwen3.5-0.8B, 1,7 GB fp16 (nativo original: Qwen3-VL-8B, 17,5 GB) |
| VAE | Qwen-Image-2.1 finetuneado, 16x espacial, fp32; decodificador de madebyollin/texture-fix-vae-for-qwen-image-2.1 |
| Scheduler | FlowMatchEulerDiscreteScheduler, shift estatico 5.0 (dynamic shifting desactivado) |
| Resolucion | parametro output_resolution, 1024 por defecto; respeta el aspect ratio de la imagen de condicion |
| Precision | fp16 en todo excepto el VAE (fp32) |
| VRAM pico | ~17,5 GB residente; menor con enable_model_cpu_offload(); ~8,9 GB con GGUF Q5_K en tarjeta de 16 GB |
| Tamano del repo | 28,6 GB |
| Pipeline | image-to-image (diffusers: ZenImageEditPipeline, custom_pipeline="pipeline") |

## Arquitectura y entrenamiento

El nucleo es el DiT de Qwen-Image-2.1 con 32 capas y 14,5 GB en fp16. Sobre el se ha insertado un adaptador de fusion de texto de 158M parametros que ocupa el lugar del bloque text-fusion del DiT. Este adaptador se entreno para reproducir las representaciones que generaba el codificador nativo Qwen3-VL-8B, tanto a partir de texto plano como de texto leido conjuntamente con las imagenes de referencia. La similitud coseno alcanzada frente al codificador nativo es de 0,95 en texto y 0,97 en las posiciones de vision de los prompts de edicion. La revision del adaptador es v12: su tabla de posiciones de la rama de atencion cubre 2304 slots y se ajusto con la geometria real de inferencia (~2000 tokens de condicion a 1024 px), lo que evito que las imagenes de referencia cayeran en un tramo de relleno a cero y subio la coseno de vision de 0,93 a 0,97.

El VAE incluido no es el original de Qwen-Image-2.1, sino un decodificador finetuneado procedente de madebyollin/texture-fix-vae-for-qwen-image-2.1. El decodificador original aplica cuatro upsamplings con nearest-exact x2 mas Conv2d 3x3, y un kernel de 3 taps no puede deshacer la fase que fija nearest-exact, de modo que aparece una celosia regular de 2 px alineada con el stride de salida. El decodificador nuevo se entreno solo en la parte de decodificacion, 5300 pasos, con la mezcla habitual de lpips, mse, mae y edge mas un termino extra que penaliza la diferencia peak-to-peak entre las subredes 2x2 de la reconstruccion y del objetivo. El codificador es bit-identico, por lo que el espacio latente no cambia. En reconstruccion sobre 32 imagenes reservadas a 512 px, el VAE incluido obtiene PSNR 33,397, LPIPS 0,05291 y celosia 0,000 (frente a 33,073 / 0,05316 / 2,631 del original). El sampler usa un shift estatico de 5,0 en lugar del dynamic shifting original.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) con resolucion configurable, 1024 px por defecto.
- Edicion de imagen por instrucciones en lenguaje natural, con una o varias imagenes de condicion.
- Edicion multi-referencia: la primera imagen es el objetivo de edicion y conserva pose, vestuario y escena; las siguientes aportan identidad, composicion, color o iluminacion. Se referencian en el prompt con etiquetas de la forma image1, image2, image3.
- Generacion con transparencia (RGBA), util para assets que deben integrarse sobre fondos arbitrarios.
- Mantenimiento de la relacion de aspecto de la imagen de condicion mediante el parametro output_resolution.
- Control de la generacion mediante semilla (generator con manual_seed) y numero de pasos de inferencia.
- No se documenta soporte de tool calling, agentes, audio ni modo de razonamiento explicito; es un modelo de difusion, no un modelo de lenguaje conversacional.

## Casos de uso

- Edicion de producto en catalogo: sustituir el fondo de una fotografia manteniendo el sujeto intacto, usando una sola imagen de condicion y un prompt descriptivo. La ventana de condicion de ~2000 tokens permite describir con detalle el nuevo entorno sin perder el sujeto.
- Cambio de identidad en personajes: reemplazar la persona de una escena por otra tomada de una segunda referencia, conservando pose, ropa y escena de la imagen original. Es el flujo de dos imagenes que documenta la model card.
- Composicion con direccion de arte: combinar tres referencias (objetivo, persona y paleta de color/iluminacion) para generar variantes de una escena con coherencia cromatica, util en previsualizacion de storyboards.
- Generacion de assets con transparencia: producir recortes RGBA de personajes u objetos para integrarlos en motores de juego o maquetas web sin trabajo manual de mascara.
- Iteracion rapida de conceptos: text-to-image a 30 pasos y 1024 px con semilla fija para comparar variaciones controladas de un mismo prompt en sesiones de ideacion.
- Prototipado en estaciones de trabajo de 16 GB: con la version GGUF Q5_K el transformer cabe residente (~4,52 GiB, pico ~8,9 GB), lo que permite edicion interactiva en tarjetas consumer sin offload por paso.
- Automatizacion de retoque por lotes: pipeline de diffusers con semilla fija y parametros deterministas para regenerar fondos o iluminacion de series de imagenes con criterios homogeneos.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar de generacion (MMLU, HumanEval, GSM8K no aplican; tampoco FID, CLIP score ni GenEval). Los unicos datos cuantitativos son las metricas de reconstruccion del VAE y las medidas de celosia.

| Metrica (reconstruccion, 32 imagenes, 512 px) | Qwen-Image-2.1 original | texture-fix | VAE de este modelo |
|---|---:|---:|---:|
| PSNR | 33,073 | 32,840 | 33,397 |
| LPIPS | 0,05316 | 0,05388 | 0,05291 |
| Celosia (/255) | 2,631 | 0,125 | 0,000 |

| Metrica (generacion 768x1280, 50 pasos, semilla fija) | Original | Este VAE |
|---|---|---|
| Celosia, prompt 1 (/255) | 1,78 | 0,09 |
| Celosia, prompt 2 (/255) | 1,70 | 0,25 |
| Celosia, prompt 3 (/255) | 2,59 | 0,17 |

| Metrica de fidelidad del adaptador | Valor |
|---|---|
| Coseno texto vs. Qwen3-VL-8B nativo | 0,95 |
| Coseno vision vs. Qwen3-VL-8B nativo (v12) | 0,97 (0,93 en revision anterior) |

No se han publicado resultados de benchmarks de calidad de generacion en la informacion disponible.

## Requisitos de hardware

- VRAM en fp16: ~17,5 GB residentes (DiT de 14,5 GB mas decodificador VAE en fp32); el propio autor advierte que DiT y VAE no co-residen en 32 GB sin offload.
- Con enable_model_cpu_offload() el pico baja y permite ejecutar en GPUs de 24 GB, a costa de transferencias por paso.
- Version GGUF Q5_K (recoilme/zen-image-edit-gguf): transformer de 13,55 a 4,52 GiB y pico de ~8,9 GB, apta para tarjetas de 16 GB (RTX 4080, RTX 4090, RTX 5070 Ti y similares) sin offload por paso; text_fusion queda sin cuantizar.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con margen; RTX 4090 y 4080 para la variante GGUF.
- Despliegue: diffusers con custom_pipeline="pipeline" y trust_remote_code=True; llama.cpp/Ollama solo para la variante GGUF del transformer, no para el pipeline completo.
- Latencia y throughput: no disponibles. La model card solo indica 30 pasos y 1024 px para los ejemplos mostrados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicion | Licencia | Notas |
|---|---|---|---|---|
| Zen Image Edit (este) | 7.274.869.766 | ~2000 tokens de condicion a 1024 px | qwen-research | Codificador de texto 0.8B + adaptador 158M; edicion multi-referencia y RGBA |
| Qwen-Image-2.1 (base) | no disponible | no disponible | no disponible | Codificador nativo Qwen3-VL-8B de 17,5 GB; VAE original con celosia de 2 px |
| madebyollin/texture-fix-vae-for-qwen-image-2.1 | no disponible (solo VAE) | no aplica | no disponible | Decodificador alternativo; PSNR 32,840 y celosia 0,125 en la tabla del autor |
| recoilme/zen-image-edit-gguf | mismo modelo cuantizado | no aplica | hereda qwen-research | Transformer en GGUF Q5_K, 4,52 GiB, para GPUs de 16 GB |

No se dispone de datos de benchmarks de generacion que permitan comparar calidad frente a otros modelos de edicion de imagen de la misma categoria.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier despliegue productivo.
- El adaptador de texto aproxima al codificador nativo (coseno 0,95 en texto, 0,97 en vision), no lo replica exactamente; pueden aparecer desviaciones en prompts muy alejados de la distribucion de entrenamiento.
- El VAE incluido no es el oficial de Qwen-Image-2.1; aunque el codificador es bit-identico y el espacio latente no cambia, conviene validar la salida en el dominio concreto de uso.
- El sampler usa shift estatico de 5,0 en lugar del dynamic shifting original: los parametros de muestreo no son intercambiables con el modelo base sin reajuste.
- Riesgo de alucinacion visual y de fidelidad parcial en la edicion: la model card no documenta tasas de exito ni evaluaciones con metricas de preservacion de identidad.
- Idiomas soportados no disponibles; el comportamiento multilingue del codificador Qwen3.5-0.8B no se ha caracterizado en esta ficha.
- Sesgos conocidos no documentados por el autor; cabe esperar los sesgos propios de los datos de entrenamiento de Qwen-Image-2.1, no evaluados aqui.
- Requiere trust_remote_code=True y un custom_pipeline, lo que implica ejecutar codigo del repositorio; auditar antes de usar en entornos sensibles.
- Repo de 28,6 GB: la descarga y el almacenamiento son costosos; la variante GGUF mitiga el problema de VRAM pero no el de tamano en disco del pipeline completo.
- Solo 144 descargas y 33 likes en el momento de la ficha: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiArtLab/zen-image-edit
- Licencia: https://huggingface.co/AiArtLab/zen-image-edit/blob/main/LICENSE
- Version GGUF de terceros: https://huggingface.co/recoilme/zen-image-edit-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-0.8B
- VAE de referencia: https://huggingface.co/madebyollin/texture-fix-vae-for-qwen-image-2.1
- VAE original de Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1/vae
