# cheemsqwe/SD1.5-Uncensored-Photoreal

## Resumen

SD1.5-Uncensored-Photoreal es un modelo de difusion texto-a-imagen derivado de la arquitectura Stable Diffusion 1.5, publicado en Hugging Face por el usuario cheemsqwe bajo el identificador `cheemsqwe/SD1.5-Uncensored-Photoreal`. Segun la model card, el backbone UNet parte de RealisticVision V5.1 y el VAE es `stabilityai/sd-vae-ft-mse`. Su propuesta principal es un ajuste de pesos orientado a fotorealismo con eliminacion permanente de los mecanismos de rechazo de contenido (safety alignment) mediante una proyeccion de subespacio de rango 2 aplicada a los modulos de atencion cruzada.

El modelo resuelve el problema de la generacion de imagenes fotorealistas sin las restricciones del filtro de seguridad original de SD 1.5, eliminando el `safety_checker` y modificando los pesos de atencion para reducir la negativa a generar cierto contenido. Es relevante porque ejemplifica una tendencia creciente de modelos "abliterated" aplicados a difusion, con ediciones absorbidas en los pesos (coste de inferencia adicional de 0 ms segun el autor).

La ficha refleja unicamente la informacion disponible en la model card y los metadatos del Hub. El repositorio no registra descargas ni likes en el momento de la consulta, y no se han publicado benchmarks ni evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (Stable Diffusion 1.5), backbone RealisticVision V5.1, VAE `stabilityai/sd-vae-ft-mse` |
| Parametros totales | 859.520.964 (metadatos del Hub, pesos completos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; resolucion de entrenamiento estandar de SD 1.5, 512x512) |
| Tipos de cuantizacion | No disponible en la model card (soporta pesos en float16 segun el ejemplo de uso) |
| Idiomas soportados | Ingles (en) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura UNet de Stable Diffusion 1.5, con un backbone derivado de RealisticVision V5.1 y el VAE `stabilityai/sd-vae-ft-mse`, que el autor describe como de contraste nitido y sin banding de color. La modificacion principal es una ablacion de seguridad denominada por el autor "Heretic-DiT": una proyeccion de subespacio cerrada de rango 2 aplicada sobre los 16 modulos `attn2.to_v` de la atencion cruzada, con escudo de covarianza ($M_{pp}$). La actualizacion de pesos sigue la formula $W^* = W_0 (M_{ae} + \lambda_p M_{pp} + \gamma I)(M_{ee} + \lambda_p M_{pp} + \gamma I)^{-1}$ y $\Delta W = (W^* - W_0) V_2 V_2^\top$, segun la model card.

Todas las ediciones estan integradas de forma permanente en los pesos, por lo que el autor declara un coste de inferencia adicional de 0 ms. El `safety_checker` se elimina (`safety_checker=None`) y se modifican los pesos de atencion cruzada para suprimir los mecanismos de rechazo. No se proporcionan datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si hubo tecnicas de RLHF o DPO; en modelos de difusion estos terminos no aplican de forma directa, pero el autor no detalla el proceso de ajuste fino ni el volumen de datos utilizados.

## Capacidades

- Generacion de imagenes texto-a-imagen con enfasis en fotorealismo (retratos, escenas con iluminacion natural).
- Inferencia sin filtro de seguridad: `safety_checker = None` y pesos de atencion modificados para reducir negativas.
- Empleo de prompt negativo para corregir artefactos anatomicos (el ejemplo recomienda "deformed, distorted, disfigured, bad anatomy, bad eyes, low quality, blurry").
- Compatibilidad con el pipeline `StableDiffusionPipeline` de diffusers y con el scheduler `DPMSolverMultistepScheduler` (variante dpmsolver++, karras sigmas).
- Soporte de resolucion estandar de SD 1.5 (512x512 en el ejemplo) con guia de escala 6.5 y 30 pasos de inferencia.
- Capacidad multilingue limitada al ingles segun el campo `language` de la model card.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multimodal.

## Casos de uso

- Generacion de retratos fotorealistas de estudio: el modelo produce imagenes de 512x512 con iluminacion natural usando prompts en ingles y un negative prompt de depuracion anatomica, adecuado para pruebas de concepto de fotografia sintetica.
- Creacion de material visual artistico sin restricciones: la eliminacion del safety checker permite explorar estilos y tematicas que el modelo base bloquearia, con la responsabilidad legal y etica que ello implica.
- Prototipado rapido de conceptos visuales en diseno grafico: con 30 pasos y guia 6.5 se obtienen resultados en segundos en una GPU consumer, util para iterar composiciones antes de pasar a un pipeline mas pesado.
- Evaluacion de tecnicas de ablacion de alineamiento: investigadores interesados en el metodo de proyeccion de subespacio sobre `attn2.to_v` pueden reproducir y comparar el efecto de la ablacion frente al modelo base.
- Estudio de sesgos en modelos sin filtro: el modelo puede usarse como sujeto de analisis para medir como cambia el comportamiento generativo al eliminar los mecanismos de rechazo.
- Generacion de imagenes base para pipelines de postprocesado: la salida puede alimentar herramientas de upscaling, inpainting o reestilizado, dado que es compatible con el ecosistema diffusers.
- Docencia sobre difusion y seguridad en IA: sirve como ejemplo concreto de que implica retirar el safety checker y modificar pesos de atencion, siempre acompanado de advertencias eticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones cuantitativas (por ejemplo, FID, CLIP score ni comparativas con RealisticVision V5.1), y los metadatos del Hub no recogen descargas ni valoraciones que permitan inferir calidad o uso real.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 859.520.964 parametros; en float16 el peso de los pesos completos ronda los 1,7 GB, y con el VAE y el text encoder el uso total se situa aproximadamente en 3-4 GB de VRAM, aunque este dato no esta confirmado en la model card.
- GPU recomendadas: el ejemplo oficial usa `torch_dtype=torch.float16` en CUDA; son adecuadas GPUs consumer como RTX 3060 (12 GB), RTX 4070 o superiores, y GPUs de centro de datos como A100 o H100 para lotes grandes.
- Caben en tarjetas consumer: por tamano de pesos, si; no se especifica el requisito minimo exacto.
- Opciones de despliegue: `diffusers` con `StableDiffusionPipeline` es el metodo documentado; tambien es compatible con endpoints (`endpoints_compatible`). No se documentan formatos GGUF ni integraciones con ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles; el autor solo indica 0 ms de sobrecoste por las ediciones de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| SD1.5-Uncensored-Photoreal | 859.520.964 | 512x512 estandar | CreativeML OpenRAIL-M | Hugging Face, diffusers | Sin benchmarks publicados; sin descargas ni likes |
| RealisticVision V5.1 | No disponible en la informacion | 512x512 estandar | CreativeML OpenRAIL-M | Hugging Face | Modelo base declarado; mantiene safety checker |
| Stable Diffusion 1.5 (base) | ~860 M | 512x512 | CreativeML OpenRAIL-M | Hugging Face | Modelo original; filtro de seguridad activo |
| Otros modelos SD 1.5 abliterated | No disponible | 512x512 | Habitualmente CreativeML OpenRAIL-M | Hugging Face | Categorias similares sin evaluaciones comparativas |

La comparacion se limita a la arquitectura y licencia, ya que no existe informacion publica sobre rendimiento comparativo.

## Limitaciones y advertencias

- La eliminacion del `safety_checker` y de los mecanismos de rechazo implica que el modelo puede generar contenido sensible o inapropiado; el usuario asume la responsabilidad legal y etica de su uso.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso; aunque permite uso comercial bajo condiciones, prohibe explicitamente ciertos usos (por ejemplo, generar contenido ilegal o difamatorio). Es necesario revisar los terminos antes de desplegarlo en produccion.
- Riesgo de alucinacion y artefactos visuales: como todos los modelos de difusion, puede producir anatomias incorrectas, texto ilegible y detalles incoherentes; el autor recomienda usar negative prompts para mitigarlo.
- Cobertura de idiomas limitada al ingles; los prompts en castellano pueden rendir peor.
- No hay evaluaciones independientes de calidad ni de sesgos; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- La model card muestra una discrepancia entre el identificador del Hub (`cheemsqwe/SD1.5-Uncensored-Photoreal`) y el titulo interno de la tarjeta (`Umranz/SD1.5-Uncensored-Photoreal`), lo que puede indicar republicacion o falta de correspondencia; conviene verificar el origen real del modelo.
- No se documentan requisitos minimos de hardware ni pasos de preprocesado adicionales; el uso en produccion requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/cheemsqwe/SD1.5-Uncensored-Photoreal
