# leo20000306/cv801_models

## Resumen

CV801 Models es un repositorio que agrupa los checkpoints entrenados por el proyecto CV801 para tareas de deteccion de objetos y vision-lenguaje aplicadas al ambito agricola. Lo publica el usuario leo20000306 en Hugging Face y no se trata de un unico modelo, sino de una coleccion de nueve artefactos derivados de modelos upstream distintos: un checkpoint completo de YOLO26x, un checkpoint completo de Grounding DINO Tiny, un ajuste fino completo de LocateAnything-3B y seis adaptadores PEFT/LoRA sobre la familia Qwen3.5 (tamanos 2B, 4B y 9B, con dos variantes T1 y T2 cada uno).

El proposito del repositorio es consolidar los resultados de un experimento de ajuste fino sobre datos agricolas cerrados, incluyendo tanto los artefactos con buen rendimiento como los que dieron resultados debiles (los adaptadores de 2B y 4B), que se publican de forma explicita como evidencia de escalado. El repositorio ocupa 11,3 GB e incluye metadatos de entrenamiento, metricas congeladas y manifiestos de integridad por directorio. No incluye ni el dataset ni imagenes, anotaciones o salidas derivadas.

La relevancia es acotada: es un repositorio de artefactos de investigacion, no un modelo listo para produccion. La licencia es heterogenea (cada artefacto hereda los terminos de su modelo upstream) y el dataset subyacente es cerrado, lo que limita la reproducibilidad y el uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: YOLO26x (detector), Grounding DINO Tiny (detector vision-lenguaje), LocateAnything-3B (VLM de localizacion), adaptadores LoRA sobre Qwen3.5 (2B, 4B, 9B) |
| Parametros totales | Variable por artefacto: 3B en LocateAnything; 2B, 4B y 9B en los adaptadores Qwen3.5; YOLO26x y Grounding DINO Tiny sin dato de parametros en la informacion disponible |
| Parametros activos | No aplica (no se describe arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Other; licencia heterogenea por artefacto. `locateanything-3b/` incluye la NVIDIA License y se restringe a investigacion o evaluacion no comercial |
| Formato de pesos | safetensors (checkpoints completos y adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura unica. Combina tres familias: detectores puros (YOLO26x de Ultralytics como checkpoint completo ajustado, y Grounding DINO Tiny de IDEA-Research como checkpoint completo en formato Transformers), un modelo de vision-lenguaje orientado a localizacion (LocateAnything-3B de NVIDIA, ajustado de forma completa) y adaptadores LoRA/PEFT sobre Qwen3.5 en tres tamanos (2B, 4B, 9B), cada uno con dos variantes T1 y T2. Los adaptadores de 2B y 4B se etiquetan como "Small-Writer" y el de 4B T2 es el usado en la ejecucion reportada.

El entrenamiento se realizo sobre un dataset agricola cerrado que no se distribuye. El repositorio incluye por directorio metadatos de entrenamiento, metricas congeladas y un `MANIFEST.sha256`, y remite al repositorio de GitHub del proyecto para los comandos exactos de entrenamiento e inferencia. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo RLHF/DPO. La publicacion explicita de los adaptadores de 2B y 4B pese a sus bajas tasas de validez de esquema se presenta como evidencia de escalado, no como artefactos recomendados.

## Capacidades

- Deteccion de objetos en imagenes agricolas mediante los checkpoints de YOLO26x y Grounding DINO Tiny.
- Deteccion abierta guiada por texto con Grounding DINO Tiny (vision-lenguaje).
- Localizacion visual con LocateAnything-3B, orientada a tareas de grounding.
- Ajuste fino eficiente mediante adaptadores LoRA sobre Qwen3.5 para tareas de generacion estructurada (variantes T1 y T2).
- Generacion de texto y razonamiento heredados de la base Qwen3.5 en los adaptadores (capacidad del modelo base, no verificada en la informacion disponible para el ajuste).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): vision en los artefactos de deteccion y en LocateAnything; no se documentan otras.

## Casos de uso

- Deteccion de plagas y enfermedades en cultivos: usar el checkpoint de YOLO26x ajustado para localizar lesiones foliares en imagenes de campo, aprovechando que es un detector completo listo para inferencia con Ultralytics.
- Deteccion guiada por texto en inventario agricola: emplear Grounding DINO Tiny para localizar objetos descritos con lenguaje natural (por ejemplo, "fruto maduro" o "hoja seca") sin reentrenar el detector.
- Anotacion asistida de datasets agricolas: combinar LocateAnything-3B con los detectores para preetiquetar imagenes y reducir el coste de anotacion manual, con revision humana posterior.
- Extraccion estructurada de informacion desde imagenes: usar los adaptadores LoRA sobre Qwen3.5-9B (T1/T2) para generar salidas con esquema fijo a partir de descripciones visuales, verificando la tasa de validez de esquema antes de desplegar.
- Investigacion sobre escalado de adaptadores: los adaptadores de 2B y 4B sirven como evidencia comparativa de como degrada la validez de esquema al reducir el tamano del modelo base.
- Evaluacion de modelos de localizacion en dominio agricola: usar los checkpoints completos como linea base para comparar detectores cerrados frente a modelos vision-lenguaje en el mismo conjunto de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas congeladas y tasas de validez de esquema por directorio, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del artefacto. Los adaptadores LoRA sobre Qwen3.5-2B y 4B son los mas ligeros; el ajuste completo de LocateAnything-3B y los adaptadores sobre Qwen3.5-9B requieren mas memoria.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente los adaptadores de 2B y 4B en cuantizacion, pero no se documenta; los checkpoints completos de 3B y los adaptadores de 9B requieren planificacion de memoria no especificada.
- Opciones de despliegue: Ultralytics para YOLO26x; Transformers para Grounding DINO Tiny y LocateAnything-3B; PEFT para los adaptadores LoRA. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CV801 Models (este repo) | Variable (2B-9B y detectores) | No disponible | Deteccion y vision-lenguaje agricola | Other, heterogenea | Hugging Face, dataset cerrado |
| YOLO26x (Ultralytics) | No disponible | No aplica | Deteccion de objetos | Terminos Ultralytics | Upstream publico |
| Grounding DINO Tiny (IDEA-Research) | No disponible | No disponible | Deteccion abierta por texto | Terminos upstream | Upstream publico |
| LocateAnything-3B (NVIDIA) | 3B | No disponible | Localizacion visual | NVIDIA License (no comercial) | Upstream publico |

## Limitaciones y advertencias

- El dataset agricola de entrenamiento y evaluacion es cerrado; no se distribuyen imagenes, anotaciones ni salidas derivadas, lo que impide reproducir los resultados.
- La licencia no es unica: cada artefacto conserva los terminos de su modelo upstream. `locateanything-3b/` esta restringido a investigacion o evaluacion no comercial por la NVIDIA License.
- Los adaptadores de 2B y 4B presentan tasas bajas de validez de esquema segun la propia model card; no deben presentarse como artefactos de produccion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- El repositorio no incluye modelos upstream; es necesario descargarlos por separado desde sus publicadores originales.
- No se documentan requisitos de hardware, latencia ni opciones de despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/leo20000306/cv801_models
- Modelo upstream YOLO26x: Ultralytics (no se proporciona URL en la informacion disponible)
- Modelo upstream Grounding DINO Tiny: https://huggingface.co/IDEA-Research/grounding-dino-tiny
- Modelo upstream LocateAnything-3B: https://huggingface.co/nvidia/LocateAnything-3B
- Modelos base Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-9B, https://huggingface.co/Qwen/Qwen3.5-4B, https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub del proyecto: mencionado en la model card, URL no disponible en la informacion proporcionada
