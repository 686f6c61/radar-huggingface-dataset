# muquanta-axel-v17/LTX-2.5-22B-Pareto-W8A16-g128

## Resumen

LTX-2.5-22B-Pareto-W8A16-g128 es una cuantizacion comunitaria del modelo de generacion de video y audio de Lightricks, LTX-2.5, publicada por el usuario muquanta-axel-v17. El modelo base es un modelo de difusion de 22.000 millones de parametros (22B) capaz de generar video a partir de texto y de producir audio sincronizado junto con el video. Esta version aplica cuantizacion de pesos a INT8 con activaciones en BFloat16 (esquema W8A16) y agrupacion de escalas en bloques de 128 elementos (g128), con kernels Triton para acelerar la inferencia.

El objetivo concreto es reducir el requisito de VRAM hasta permitir, segun los tags del repositorio, ejecutar el modelo en GPUs de 24 GB de VRAM, algo inviable con los pesos originales en BFloat16 (aproximadamente 44 GB solo en pesos). Al mantenerse en el ecosistema diffusers y conservar la libreria y la arquitectura del modelo base, la cuantizacion busca ser un reemplazo directo para pipelines de generacion texto-a-video sin reentrenamiento.

Es relevante ahora porque las cuantizaciones W8A16 con kernels Triton se han consolidado como una via practica para desplegar modelos de difusion grandes en hardware de consumo y en GPUs de gama media de datacenter, y porque LTX-2.5 es uno de los pocos modelos abiertos de video que incorpora generacion de audio conjunta. La publicacion es muy reciente (20 de diciembre de 2026) y no registra descargas ni likes, por lo que su validacion comunitaria es todavia inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video y audio (arquitectura interna no disponible en la informacion proporcionada) |
| Parametros totales | 22B (segun el nombre del repositorio) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16: pesos INT8, activaciones BFloat16, escalas por grupo de 128 (g128); cuantizacion con kernels Triton |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement (etiquetada como "other") |
| Formato de pesos | safetensors, repositorio de 19,8 GB compatible con diffusers |
| Modelo base | Lightricks/LTX-2.5 y Lightricks/LTX-2.5-Diffusers |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Libreria | diffusers |
| Pipeline | text-to-video |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza como modelo de difusion para generacion conjunta de video y audio. Lo que si se conoce es el esquema de cuantizacion aplicado en esta variante: cuantizacion post-entrenamiento del tipo W8A16, en la que los pesos se almacenan en INT8 con una escala compartida por cada bloque de 128 valores, mientras que las activaciones permanecen en BFloat16. Esta combinacion reduce aproximadamente a la mitad el espacio de pesos respecto a BFloat16 y evita cuantizar activaciones, lo que limita la perdida de precision frente a esquemas W8A8.

El autor proporciona kernels en Triton para ejecutar las operaciones cuantizadas, lo que indica que la inferencia no depende unicamente de rutas genericas de PyTorch. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base, ni sobre procesos de RLHF o DPO. Tampoco se documenta el impacto medido de la cuantizacion en la calidad de la generacion (PSNR, LPIPS, FVD o metricas equivalentes).

## Capacidades

- Generacion de video a partir de prompts de texto (pipeline text-to-video).
- Generacion conjunta de audio y video sincronizado, segun los tags audio-video-generation del repositorio.
- Inferencia cuantizada en INT8 con activaciones en BFloat16, orientada a GPUs de 24 GB de VRAM.
- Integracion con la libreria diffusers gracias a la compatibilidad declarada con el ecosistema del modelo base.
- Aceleracion mediante kernels Triton para las capas cuantizadas.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de clips de video para prototipado creativo: un equipo de diseno puede producir borradores de escenas a partir de descripciones textuales en una estacion de trabajo con una GPU de 24 GB, usando la version cuantizada en lugar de recurrir a servicios en la nube.
- Creacion de contenido para redes sociales con audio incorporado: el modelo genera video y audio de forma conjunta, lo que elimina la necesidad de un pipeline de doblaje o de sincronizacion posterior para clips cortos.
- Iteracion rapida en investigación sobre difusion de video: los investigadores pueden ejecutar experimentos de prompts, semillas y parametros de muestreo en hardware de gama media sin depender de clusters con A100 o H100.
- Integracion en pipelines de difusion basados en diffusers: al conservar la interfaz del modelo base, la cuantizacion puede sustituir a los pesos originales en codigo existente con cambios minimos en la carga del modelo.
- Demos locales y aplicaciones de escritorio: el requisito de 24 GB de VRAM permite empaquetar un generador de video en equipos con RTX 3090 o RTX 4090, habilitando demos sin conexion.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio sirve como referencia para medir la degradacion de calidad de W8A16 g128 frente a los pesos BFloat16 originales en tareas de generacion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los tags del repositorio indican 24 GB de VRAM como objetivo. Los pesos cuantizados ocupan del orden de 11 GB adicionales (22B parametros en INT8) frente a los aproximadamente 44 GB en BFloat16 del modelo base; el resto del presupuesto de VRAM se consume en activaciones, cache y el codificador de texto, cuya magnitud exacta no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el requisito declarado de 24 GB, GPUs con esa dotacion (RTX 3090, RTX 4090, A5000, L4 con 24 GB) serian las candidatas naturales, aunque el autor no publica una lista oficial.
- Cabe en GPU de consumo: si, segun el tag 24gb-vram, en GPUs de 24 GB como RTX 3090 o RTX 4090.
- Opciones de despliegue: diffusers como libreria principal, con kernels Triton para las capas cuantizadas. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a un modelo de difusion de video.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-22B-Pareto-W8A16-g128 | 22B | no disponible | W8A16 g128 (INT8) | ltx-2.x-community-license-agreement | Gated en Hugging Face |
| Lightricks/LTX-2.5 (base) | 22B | no disponible | BFloat16 | ltx-2.x-community-license-agreement | Gated en Hugging Face |
| Alternativas de generacion de video de 22B con audio | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada con precision es frente al modelo base: misma arquitectura, mismos 22B parametros y misma licencia, con la diferencia de que la variante cuantizada reduce el peso en disco a 19,8 GB y declara caber en 24 GB de VRAM. No se dispone de datos de rendimiento ni de calidad que permitan compararla con otros modelos de generacion de video.

## Limitaciones y advertencias

- La cuantizacion W8A16 introduce error numerico en los pesos; el autor no publica metricas de degradacion de calidad respecto al modelo base, por lo que conviene validar la calidad visual y de audio antes de usarla en produccion.
- El repositorio tiene 0 descargas y 0 likes y se creo el 20 de diciembre de 2026: no existe validacion comunitaria de su correcto funcionamiento.
- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face y disponer de una cuenta autorizada para descargar los pesos.
- La licencia ltx-2.x-community-license-agreement es una licencia comunitaria con condiciones especificas; no debe asumirse uso comercial libre sin revisar el texto completo de la licencia.
- Al ser una cuantizacion comunitaria no oficial, no esta respaldada por Lightricks y puede quedar desactualizada respecto al modelo base.
- Los kernels Triton pueden requerir versiones concretas de Triton, CUDA y PyTorch; no se documentan las versiones probadas.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada, aunque son aplicables los del modelo base de difusion subyacente.
- Idiomas soportados no disponibles: no se puede asumir un comportamiento multilingue en los prompts.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muquanta-axel-v17/LTX-2.5-22B-Pareto-W8A16-g128
- Modelo base (diffusers): https://huggingface.co/Lightricks/LTX-2.5-Diffusers
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
