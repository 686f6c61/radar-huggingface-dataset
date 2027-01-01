# Hearmeman/krea2-loras

## Resumen
Hearmeman/krea2-loras es un repositorio de adaptadores LoRA para el modelo de generacion de imagenes Krea 2 Raw (krea/Krea-2-Raw). Lo publica el usuario Hearmeman (HearmemanAI) como espejo en Hugging Face de una coleccion de LoRAs previamente distribuida en CivitAI, con la particularidad de que cada archivo mantiene el mismo checksum SHA-256 que su version original, de modo que los pesos puedan descargarse mediante una URL `resolve` sin necesidad de crear cuenta.

Se trata, por tanto, de un paquete de adaptadores de un solo concepto (single-concept) orientados a contenido para adultos (etiqueta `not-for-all-audiences` / `nsfw`) que se apilan sobre Krea 2. La coleccion se organiza en tres grupos: adaptadores de escena, adaptadores de cuerpo y anatomia, y adaptadores de realismo fotografico. El repositorio ocupa 5,2 GB y aloja archivos individuales en formato safetensors con tamanos que van desde los 114 MB hasta los 939 MB.

Su relevancia es practica para quien ya trabaje con ComfyUI y Krea 2: permite incorporar estilos y conceptos especificos mediante LoRA sin reentrenar el modelo base, consultando la fuerza (strength) recomendada y las palabras disparadoras (trigger) que el autor documenta para cada adaptador.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelo base de difusion Krea-2-Raw |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base no se especifica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El repositorio no contiene un modelo completo, sino un conjunto de adaptadores LoRA (Low-Rank Adaptation) entrenados sobre el modelo base krea/Krea-2-Raw. Cada archivo `.safetensors` modifica capas del modelo base mediante matrices de bajo rango, de modo que el modelo original permanece congelado y el adaptador se carga por encima en tiempo de inferencia. Los ficheros individuales tienen tamanos entre 114 MB y 939 MB, lo que ubica el rango y la dimension de los adaptadores en el orden tipico de LoRAs para modelos de difusion de gran tamano.

La informacion disponible no detalla hiperparametros de entrenamiento (rango, alpha, tasa de aprendizaje), numero de imagenes del dataset, ni si hubo tecnicas como DreamBooth o fine-tuning de text encoder. Algunos nombres de archivo sugieren el numero de epoca o paso de entrenamiento (por ejemplo, `epoch30`, `epoch12`, `epoch10`, `r16_step704`), pero no se aportan cifras de tokens, composicion de dataset ni proceso de RLHF/DPO, conceptos que por otro lado no aplican a modelos de difusion.

## Capacidades
- Generacion de imagenes texto-a-imagen (pipeline `text-to-image`) mediante adaptadores LoRA que se combinan con el modelo base Krea 2.
- Apilamiento de adaptadores: el autor indica que son single-concept y pueden componerse (escena + cuerpo/anatomia + realismo).
- Control de intensidad por adaptador: cada LoRA documenta un valor de fuerza recomendado (por ejemplo, 0,75; 0,8; 0,85; 0,9; 1,0; hasta 1,5-2,0).
- Palabras disparadoras (trigger): algunos adaptadores requieren tokens especificos (por ejemplo, `SBBT`, `HMNSFW`, `HMBody`, `HMBreasts`, `Vagina`, `HMCum`, `HMCockFace`).
- Compatibilidad con ComfyUI, segun las etiquetas del repositorio.
- Contenido explicito para adultos (etiqueta `nsfw`, `not-for-all-audiences`).
- No dispone de capacidades de vision, audio, tool calling, razonamiento multi-paso ni multilingue propia del repositorio.

## Casos de uso
- Generacion de imagen con estilo fotografico realista: apilando un adaptador de realismo como `HMOnlyGens_v1` (fuerza 0,8) sobre Krea 2 en ComfyUI se obtiene acabado tipo camara de movil, util para probar pipelines de generacion fotorrealista.
- Control de apariencia corporal en produccion creativa: `HMBody` a fuerza 1,5-2,0 permite forzar escenas de desnudo manteniendo el resto de la composicion del prompt.
- Composicion de escenas especificas: `Krea2_AIO_NSFW_v2` (895 MB, fuerza 0,85) actua como adaptador de escena que puede combinarse con adaptadores de anatomia para variar el resultado sin reentrenar.
- Automatizacion de descargas sin cuenta: al ser espejo con URL publica `resolve`, un pipeline de CI o un script puede descargar los safetensors sin autenticacion frente a CivitAI, validando el SHA-256 contra el publicado.
- Evaluacion de adaptadores en investigacion sobre personalizacion: el conjunto permite estudiar el efecto de la fuerza del LoRA y del apilamiento de distintos rangos en el resultado final con un modelo base fijo (Krea-2-Raw).
- Despliegue en la nube para generacion bajo demanda: el template Runpod "ComfyUI All-in-One" documentado por el autor permite instalar Krea 2 y pegar la URL del LoRA para generar imagenes sin configurar el entorno local.
- Composicion de multiples conceptos para ilustracion digital para adultos: combinacion de `HM1Girl-V1` (realismo tipo camara de movil) con adaptadores de anatomia y escena para producir variantes coherentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en el repositorio; depende del modelo base Krea-2-Raw y del numero de LoRAs apilados.
- Los adaptadores individuales ocupan entre 114 MB y 939 MB en disco; el repositorio completo pesa 5,2 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y del backend.
- Opciones de despliegue: ComfyUI (referenciado en las etiquetas) y el template Runpod "ComfyUI All-in-One" del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo / repositorio | Tipo | Tamanos de archivo | Licencia | Observaciones |
|---|---|---|---|---|
| Hearmeman/krea2-loras | LoRA para Krea 2 | 114 MB - 939 MB por archivo; 5,2 GB repo | krea-2-community-license | Espejo de CivitAI con checksum SHA-256; contenido NSFW |
| Hearmeman/minimax-h3-loras | LoRA para MiniMax H3 | no disponible | no disponible | Otro repositorio LoRA del mismo autor, para base MiniMax H3 |
| krea/Krea-2-Raw | Modelo base | no disponible | krea-2-community-license | Modelo sobre el que se aplican estos adaptadores |

No hay en la informacion proporcionada una comparativa de rendimiento (FID, CLIP score, etc.) frente a otros adaptadores.

## Limitaciones y advertencias
- Contenido explicito para adultos: todos los adaptadores estan orientados a contenido NSFW y llevan la etiqueta `not-for-all-audiences` y `nsfw`; no son aptos para distribucion generalista.
- Licencia: krea-2-community-license; hay que revisar el enlace de la licencia en krea/Krea-2-Raw (https://huggingface.co/krea/Krea-2-Raw) antes de cualquier uso comercial, ya que las condiciones no vienen detalladas en este repositorio.
- Autor y reputacion: el repositorio tiene 0 descargas y 4 likes en el momento de la captura; no es un release oficial del proyecto Krea.
- Dependencia del modelo base: sin Krea-2-Raw cargado, los LoRAs no sirven; los requisitos de VRAM, cuantizacion y versiones de ComfyUI dependen completamente del base.
- Sin datos de evaluacion: no se han publicado benchmarks ni metricas de calidad, por lo que el rendimiento real y la fidelidad de los conceptos no estan verificados.
- Palabras disparadoras imprescindibles: varios adaptadores solo se activan correctamente con triggers concretos (por ejemplo, `HMBBody`, `HMBreasts`, `SBBT`); omitirlos puede dar resultados inconsistentes.
- Posibles sesgos y riesgo de alucinacion visual (artefactos de anatomia o identidad): al no haber documentacion sobre el dataset, no se puede valorar la calidad ni los sesgos, por lo que conviene validar las salidas antes de un uso en produccion.
- Restricciones de redistribucion: el autor no especifica condiciones propias de redistribucion, limitandose a remitir a la licencia del modelo base.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Hearmeman/krea2-loras
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia Krea 2: https://huggingface.co/krea/Krea-2-Raw
- Perfil del autor en CivitAI: https://civitai.com/user/HearmemanAI
- Sitio del autor: https://hearmemanai.com/?utm_source=huggingface&utm_medium=referral&utm_campaign=model-card
- Kit "InfluencerMaxxing101": https://hearmemanai.com/influencer-maxxing/?utm_source=huggingface&utm_medium=referral&utm_campaign=influencer-maxxing
- Template Runpod ComfyUI All-in-One: https://get.runpod.io/comfyui-all-in-one
- Guia escrita: https://civitai.com/articles/42096
- Video de configuracion: https://www.youtube.com/watch?v=IFBi1PAi0tk
- Discord: https://discord.gg/ZVWVhT43GW
- Repositorio MiniMax H3 LoRAs: https://huggingface.co/Hearmeman/minimax-h3-loras
- Template GitHub: https://raw.githubusercontent.com/Hearmeman24/comfyui-aio-template/master
