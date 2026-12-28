# makisekurisu-jp/Krea-2-w6a8-w4a8

## Resumen

Krea-2-w6a8-w4a8 es una cuantizacion single-file del modelo de difusion de imagenes Krea 2 Turbo, publicada por el usuario makisekurisu-jp el 24 de diciembre de 2026. El modelo deriva del checkpoint oficial krea/Krea-2-Turbo mediante la herramienta comfyui-native-quantizer, que genera pesos cuantizados empaquetados en un unico fichero compatible con ComfyUI (formato diffusion-single-file). El nombre indica pesos con activaciones de 6 bits y 8 bits (w6a8) y, alternativamente, 4 bits y 8 bits (w4a8).

El proposito de esta publicacion es reducir el espacio de almacenamiento y los requisitos de VRAM del Krea 2 Turbo original para su uso en ComfyUI sobre GPUs de gama alta de consumo, manteniendo el esquema de inferencia del modelo base: 8 pasos con sampler euler, scheduler simple, CFG 1, hasta 4 megapixeles y 2048 px de lado mayor, con dimensiones multiplos de 16.

Es relevante para desarrolladores que quieran ejecutar Krea 2 Turbo en flujos de generacion de imagen locales con ComfyUI sin disponer de VRAM de centro de datos. El repo ocupa 29,1 GB y cuenta con 60 descargas y 1 like en el momento de redactar esta ficha. No se dispone de informacion sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento del modelo base en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de imagenes (detalles internos: no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de difusion de imagen; no disponible) |
| Tipos de cuantizacion | Pesos de 6 y 8 bits (w6a8) y de 4 y 8 bits (w4a8), segun el nombre del repo |
| Idiomas soportados | no disponible (no aplica: modelo de imagen) |
| Licencia | krea-2-community-license (licencia propietaria comunitaria de Krea) |
| Formato de pesos | diffusion-single-file (unico fichero compatible con ComfyUI) |

Parametros de inferencia recomendados para el modelo base Krea 2 Turbo (segun la tabla de la model card):

| cfg | steps | sampler | scheduler | Max Pixels | Longest Edge | Dimension Multiple |
|---|---|---|---|---|---|---|
| 1 | 8 | euler | simple | 4 MP | 2048 px | 16 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base Krea 2 Turbo en la documentacion disponible. La model card unicamente indica que Krea 2 Turbo es un modelo de difusion de imagenes con un regimen de inferencia de 8 pasos, CFG 1, sampler euler y scheduler simple, capaz de generar hasta 4 megapixeles con un lado mayor de 2048 px y dimensiones multiplos de 16.

Esta variante concreta es una cuantizacion del modelo base, generada con la herramienta comfyui-native-quantizer (https://github.com/NidAll/comfyui-native-quantizer). La cuantizacion reduce la precision de los pesos a 6 u 8 bits y a 4 u 8 bits, respectivamente, empaquetando el resultado en un unico fichero compatible con ComfyUI. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si se aplico refinamiento con RLHF o DPO.

## Capacidades

- Generacion de imagenes de texto a imagen en ComfyUI usando el formato diffusion-single-file.
- Generacion de alta resolucion: hasta 4 MP y 2048 px de lado mayor, con dimensiones multiplos de 16.
- Inferencia rapida: 8 pasos con sampler euler y scheduler simple a CFG 1.
- Compatibilidad directa con ComfyUI como fichero unico sin necesidad de convertir pesos.
- Ejecucion en precision reducida (6/8 bits y 4/8 bits) para ahorrar VRAM y almacenamiento frente al modelo base.
- No se dispone de informacion sobre otras capacidades (edicion, inpainting, control por prompt negativo, etc.).
- No aplican capacidades de texto, codigo, tool calling ni agentes: es un modelo de difusion de imagen.

## Casos de uso

- Generacion de imagenes en local con ComfyUI: el fichero unico quantizado se carga en un nodo de ComfyUI y permite generar imagenes de hasta 4 MP en 8 pasos, reduciendo el consumo de VRAM frente a los pesos originales de Krea 2 Turbo.
- Prototipado de flujos de trabajo de imagen generativa: la cuantizacion agiliza la carga del modelo en entornos de desarrollo y permite iterar sobre pipelines de ComfyUI sin requerir el peso completo.
- Generacion de assets visuales para aplicaciones: imagenes de 1024-2048 px con dimensiones multiplas de 16, utiles como fondos, ilustraciones o recursos para interfaz.
- Flujos de imagen por lotes en entornos con VRAM limitada: el regimen de 8 pasos y CFG 1 maximiza el throughput por peticion, mientras que la cuantizacion w6a8/w4a8 permite ejecutar en GPUs de consumo.
- Investigacion sobre cuantizacion de modelos de difusion: esta ficha sirve como referencia practica para comparar la calidad de salida entre pesos completos, w6a8 y w4a8 con la misma configuracion de muestreo.
- Integracion en pipelines de ComfyUI existentes: al respetar el formato diffusion-single-file y los parametros recomendados del modelo base, puede sustituirse directamente Krea 2 Turbo por esta version cuantizada para ahorrar recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanos de fichero: el repositorio ocupa 29,1 GB, lo que sugiere ficheros cuantizados de varios GB por variante; no se detalla el tamano de cada fichero.
- VRAM estimada para inferencia: no disponible. La model card no incluye cifras de VRAM.
- GPUs recomendadas: no disponible; la cuantizacion esta pensada para reducir los requisitos frente al modelo base, pero no se indican modelos concretos.
- Compatibilidad con GPU de consumo: probable por el uso de cuantizacion y de ComfyUI, pero no confirmada con datos en la informacion proporcionada.
- Opciones de despliegue: ComfyUI (formato diffusion-single-file); compatible con la herramienta comfyui-native-quantizer. No se indican soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el modelo base emplea 8 pasos con euler/simple y CFG 1, lo que indica un regimen de inferencia rapida.

## Comparativa con modelos similares

La model card incluye una tabla comparativa de parametros de inferencia de modelos de difusion de imagen relacionados:

| Modelo | cfg | steps | sampler | scheduler | Max Pixels | Longest Edge | Dimension Multiple |
|---|---|---|---|---|---|---|---|
| Z-Image | 4 | 28-50 | res_multistep | simple | 4 MP | Limitado por max pixels | 16 |
| Z-Image-Turbo | 1 | 8 | res_multistep | simple | 4 MP | Limitado por max pixels | 16 |
| Krea 2 RAW | 3.5 | 52 | euler | simple | 1 MP | 1024 px | 16 |
| **Krea 2 Turbo (base de esta ficha)** | 1 | 8 | euler | simple | 4 MP | 2048 px | 16 |
| MOSS-Image-Base | 3 | 50 | euler | sgm_uniform | 4 MP | Limitado por max pixels | 16 |
| MOSS-Image-SFT | 3 | 50 | euler | sgm_uniform | 4 MP | Limitado por max pixels | 16 |
| Qwen-Image-2.1 | 1 | 40 | euler | simple | 4 MP | 2752 px | 32 |
| Qwen-Image-2.1-Turbo | 1 | 8 | euler | ManualSigmas | 4 MP | 2752 px | 32 |
| MiniMax-H3-Image | 1 | 6 | euler | simple | 20 MP | 6272 px | 32 |
| Ideogram 4.6 dev | None | 12 | V4_6_TURBO_12 | Adaptive schedule | 16 MP | 8192 px | 32 |

Datos comparativos de parametros, contexto, rendimiento y licencia de estas alternativas: no disponible. La tabla proporcionada solo compara configuracion de muestreo y limites de resolucion.

## Limitaciones y advertencias

- La cuantizacion a 6/8 y 4/8 bits puede degradar la fidelidad de las imagenes generadas respecto a los pesos originales de Krea 2 Turbo; no se han publicado evaluaciones de calidad de esta variante.
- La inferencia debe realizarse con los parametros del modelo base (cfg 1, 8 pasos, euler, simple, max 4 MP, 2048 px de lado mayor, multiplos de 16); apartarse de ellos puede producir artefactos.
- La licencia krea-2-community-license es una licencia propietaria comunitaria: es imprescindible revisar sus terminos en https://huggingface.co/krea/Krea-2-Turbo/blob/main/LICENSE.pdf antes de cualquier uso comercial o redistribucion.
- Esta es una publicacion de terceros (makisekurisu-jp) sin validacion oficial de Krea; el estado del arte en calidad y estabilidad no esta documentado.
- El repositorio es muy reciente (creado el 24 de diciembre de 2026) y cuenta con 60 descargas; no hay evidencia comunitaria de robustez en produccion.
- No se dispone de informacion sobre sesgos, alucinacion en el sentido de generacion de contenido inapropiado, ni sobre filtros de seguridad del modelo.
- No se dispone de informacion sobre idiomas ni prompts multilingues: el modelo no procesa texto como salida, pero se desconoce si soporta prompts en idiomas distintos del ingles.
- Existe riesgo de que la cuantizacion introduzca incompatibilidades con versiones de ComfyUI o con nodos especificos; se recomienda validar en un entorno aislado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/makisekurisu-jp/Krea-2-w6a8-w4a8
- Modelo base Krea 2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Licencia (PDF): https://huggingface.co/krea/Krea-2-Turbo/blob/main/LICENSE.pdf
- Herramienta de cuantizacion comfyui-native-quantizer: https://github.com/NidAll/comfyui-native-quantizer
- Krea 2 RAW: https://huggingface.co/krea/Krea-2-Raw
- Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Qwen-Image-2.1-Turbo: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- MiniMax-H3-Image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Ideogram 4.6 dev: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
