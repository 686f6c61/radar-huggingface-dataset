# heyanzhuo/Portra-it

## Resumen

Portra-it es un conjunto de modelos de generacion de imagenes de retrato guiados por pose, desarrollado por el usuario heyanzhuo y publicado en Hugging Face. Se trata de modelos de difusion basados en arquitectura DiT (Diffusion Transformer) que operan en el espacio latente de Flux-2 con resolucion de 256×512 y una rejilla latente de 32×64×32. El repositorio incluye dos modelos "teacher" (Oleander), dos modelos "student" destilados de 12 pasos (Vinca), decodificadores VAE ligeros (TAEF2) y refinadores GAN, junto con el codigo de entrenamiento y la malla 3D de guia de pose.

El modelo resuelve la generacion de retratos de cuerpo superior con control de pose 3D, entrenado sobre el dataset Japanese-UpperPortrait-400K con guia de pose 3D sin pelo. Su relevancia radica en el enfoque de destilacion en pocos pasos (12 pasos con CFG) y en la orientacion a inferencia en NPU de dispositivo, lo que lo hace adecuado para despliegue en hardware de bajo consumo. El repositorio ocupa 3.0 GB e incluye pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) sobre espacio latente Flux-2 (32×64×32) |
| Parametros totales | no disponible (refinador GAN v2: 5.87M; v1: 3.30M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Portra-it emplea una arquitectura DiT (Diffusion Transformer) que genera retratos de 256×512 en el espacio latente de Flux-2 (rejilla 32×64×32). El entrenamiento se realizo sobre el dataset Japanese-UpperPortrait-400K con guia de pose 3D de cuerpo superior sin pelo, mediante una malla canonica de maniqui femenino (`hairless_female_upperbody.obj`) y un renderizador de mascaras SDF suave (`body3d_mask.py`, 128×256, feather gaussiano sigma=2.5). El teacher base (Oleander, 30 epocas) usa un 50% de guia de pose 3D y una perdida de doble mascara.

El pipeline incluye un teacher refinado con ponderacion de ojos y PatchGAN (`oleander-30e-eye-gan-ema`), que reduce `eye_lpips` un 46%. A partir de el se destilan estudiantes de 12 pasos con CFG (Vinca), que soportan tanto `pose_present=1` como `pose_present=0`. El repositorio tambien incluye un decodificador TAEF2 destilado y refinadores GAN (v1 con c=48, 3.30M; v2 con c=64, 5.87M entrenado sobre 384K retratos con ground truth de Flux VAE completo y PatchGAN a 3 escalas: Full/Face/Eye).

## Capacidades

- Generacion de imagenes de retrato de cuerpo superior a 256×512 en espacio latente Flux-2.
- Guia de pose 3D mediante malla de maniqui y mascaras renderizadas (pose-guided generation).
- Generacion condicionada opcional: soporta `pose_present=1` (con pose) y `pose_present=0` (sin pose).
- Destilacion en 12 pasos con CFG para inferencia rapida.
- Refinado de ojos y rostro mediante PatchGAN y ponderacion de ojos.
- Decodificacion ligera con TAEF2 y refinadores GAN compatibles con NPU.
- No se documentan capacidades de texto, codigo, tool calling ni agentes (es un modelo de generacion de imagen).

## Casos de uso

- Generacion de avatares para perfiles: el modelo produce retratos de cuerpo superior a 256×512 con control de pose, adecuado para avatares de usuario en aplicaciones moviles.
- Control de pose en retratos: mediante la malla 3D y el renderizador de mascaras, se puede fijar la postura del sujeto, util en herramientas de creacion de personajes.
- Inferencia en dispositivo (NPU): los estudiantes de 12 pasos y los refinadores GAN estan disenados para hardware NPU, lo que permite generacion local en moviles o edge.
- Pipelines de generacion rapida: la destilacion a 12 pasos con CFG reduce el coste computacional frente a muestreo completo, util en servicios de generacion interactiva.
- Refinado de calidad de rostro y ojos: el refinador GAN v2 (c=64) y el teacher con ponderacion de ojos mejoran detalle facial, aplicable en post-procesado de retratos.
- Investigacion en destilacion de difusion: el repositorio incluye codigo completo de entrenamiento, destilacion y cache de trayectorias, util para reproducir o adaptar el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una reduccion del 46% en `eye_lpips` para el teacher refinado con ojos, pero no se aportan tablas comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3.0 GB y los pesos son safetensors, por lo que la huella de memoria depende del modelo cargado (teacher, student o refinador).
- GPU recomendadas: no disponible; el modelo esta orientado a NPU de dispositivo, no se especifican GPU concretas.
- Cabe en consumer GPU: no disponible; los estudiantes de 12 pasos y refinadores GAN de pocos millones de parametros sugieren viabilidad en hardware modesto, pero no se confirma.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas de LLM, no aplicables a difusion). El repositorio incluye scripts de entrenamiento e inferencia propios.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia de categoria, los modelos de retrato guiado por pose basados en DiT (por ejemplo, variantes de Flux o SDXL con ControlNet de pose) comparten el enfoque de condicionamiento por pose, pero no se aportan numeros para comparar parametros, contexto, rendimiento ni licencia. Licencia y disponibilidad comercial de Portra-it: no disponible.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Sesgos conocidos: el entrenamiento sobre Japanese-UpperPortrait-400K puede introducir sesgos demograficos y esteticos hacia retratos japoneses; no se documenta analisis de sesgo.
- Riesgo de alucinacion visual: como modelo generativo de difusion, puede producir artefactos en manos, ojos y detalles finos; el refinador GAN mitiga parcialmente el detalle ocular.
- Limitaciones de resolucion: salida fija de 256×512 en espacio latente 32×64×32; no se documenta soporte para otras resoluciones.
- Idiomas: no aplica ni se documenta; el modelo es de imagen.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-21, por lo que no hay validacion comunitaria ni soporte garantizado.
- Dependencia de la malla 3D y del renderizador de mascaras para la guia de pose; su uso requiere integrar el codigo de `i2i-guidance/`.

## Enlaces

- Hugging Face: https://huggingface.co/heyanzhuo/Portra-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
