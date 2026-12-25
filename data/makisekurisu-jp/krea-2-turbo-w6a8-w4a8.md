# makisekurisu-jp/Krea-2-Turbo-w6a8-w4a8

## Resumen

Krea-2-Turbo-w6a8-w4a8 es una cuantizacion de un solo fichero (diffusion-single-file) del modelo de difusion para generacion de imagenes Krea 2 Turbo, publicada por el usuario makisekurisu-jp el 24 de diciembre de 2026. El modelo base es krea/Krea-2-Turbo, y la cuantizacion se ha generado con la herramienta comfyui-native-quantizer, pensada para su uso directo en flujos de trabajo de ComfyUI. El sufijo w6a8-w4a8 indica una cuantizacion mixta de pesos y activaciones, aunque la model card no detalla la precision exacta aplicada a cada componente.

El problema que resuelve es el de reducir los requisitos de memoria del modelo base manteniendo un formato compatible con ComfyUI y con los parametros de inferencia recomendados para Krea 2 Turbo (cfg 1, 8 pasos, muestreador euler, scheduler simple, 4 megapixeles y borde maximo de 2048 px, con multiplos de dimension de 16). Debido a su publicacion reciente, el repositorio cuenta con 0 descargas y 0 likes en el momento de la consulta.

No se dispone de informacion sobre arquitectura interna, numero de parametros, datos de entrenamiento ni benchmarks; el peso total del repositorio es de 29.1 GB en un unico fichero de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion, segun la libreria diffusion-single-file) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion mixta w6a8/w4a8 (segun el nombre del repositorio); precision exacta por componente no disponible |
| Idiomas soportados | no disponible (el modelo trabaja con prompts de texto; no se declara lista de idiomas) |
| Licencia | krea-2-community-license |
| Formato de pesos | fichero unico de difusion para ComfyUI (diffusion-single-file) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo base Krea 2 Turbo, ni sobre el numero de parametros, la composicion del dataset o si se empleo RLHF o DPO. Se trata de la cuantizacion de un modelo base existente (krea/Krea-2-Turbo), no de un modelo entrenado desde cero.

La unica informacion tecnica proporcionada describe el esquema de cuantizacion: un fichero unico generado mediante comfyui-native-quantizer con cuantizacion mixta w6a8 y w4a8, orientada a su carga directa en ComfyUI. Los parametros de inferencia recomendados en la model card para Krea 2 Turbo son cfg 1, 8 pasos, muestreador euler, scheduler simple, 4 megapixeles maximos, borde maximo de 2048 px y multiplo de dimension de 16.

## Capacidades

- Generacion de imagenes a partir de prompts de texto mediante difusion, con la configuracion de inferencia indicada (cfg 1, 8 pasos, euler, simple).
- Muestreo rapido: 8 pasos de denoising, heredado del modelo Turbo en el que se basa.
- Resolucion de salida hasta 4 megapixeles con borde maximo de 2048 px y dimensiones en multiplos de 16.
- Integracion nativa en ComfyUI gracias al formato de fichero unico.
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generacion de imagenes en ComfyUI: carga directa del fichero unico en un flujo de trabajo de ComfyUI usando cfg 1, 8 pasos, euler y simple, con resoluciones de hasta 4 megapixeles en multiplos de 16.
- Prototipado rapido de ilustraciones: los 8 pasos de muestreo del modelo Turbo permiten iterar sobre prompts con tiempos de generacion reducidos en comparacion con modelos RAW, como indica la tabla de parametros de la model card.
- Generacion de recursos visuales para web y redes sociales: el limite de 2048 px de borde y 4 megapixeles cubre formatos de banner, portada y carteleria digital sin reescalado adicional.
- Entornos con memoria de GPU limitada: la cuantizacion w6a8/w4a8 reduce la huella del modelo base, lo que resulta relevante cuando el modelo sin cuantizar no cabe en la GPU disponible.
- Pipelines automatizados de generacion por lotes: el scheduler simple y el bajo numero de pasos facilitan la ejecucion desatendida con parametros fijos.
- Experimentacion comparativa de cuantizaciones: el repositorio permite evaluar visualmente la perdida de calidad de la cuantizacion mixta frente al modelo base krea/Krea-2-Turbo usando la misma configuracion de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 29.1 GB en disco; el espacio en disco para cargar el fichero unico debe ser al menos ese valor, mas los ficheros temporales del loader.
- VRAM precisa para inferencia segun cuantizacion: no disponible. La cuantizacion w6a8/w4a8 reduce el peso respecto al modelo base, pero la model card no indica el consumo resultante ni el del modelo original.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; no se puede confirmar con los datos proporcionados.
- Opciones de despliegue: ComfyUI mediante el nodo de carga de fichero unico de difusion. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card incluye una tabla de parametros de inferencia recomendados para modelos de imagen comparables, que se reproduce a continuacion junto con el modelo base:

| Modelo | cfg | pasos | sampler | scheduler | Max pixeles | Borde maximo | Multiplo de dimension |
|---|---|---|---|---|---|---|---|
| Krea 2 Turbo (y esta cuantizacion) | 1 | 8 | euler | simple | 4 MP | 2048 px | 16 |
| Krea 2 RAW | 3.5 | 52 | euler | simple | 1 MP | 1024 px | 16 |
| Z-Image | 4 | 28–50 | res_multistep | simple | 4 MP | limitado por max pixeles | 16 |
| Z-Image-Turbo | 1 | 8 | res_multistep | simple | 4 MP | limitado por max pixeles | 16 |
| MOSS-Image-Base | 3 | 50 | euler | sgm_uniform | 4 MP | limitado por max pixeles | 16 |
| MOSS-Image-SFT | 3 | 50 | euler | sgm_uniform | 4 MP | limitado por max pixeles | 16 |
| Qwen-Image-2.1 | 1 | 40 | euler | simple | 4 MP | 2752 px | 32 |
| Qwen-Image-2.1-Turbo | 1 | 8 | euler | ManualSigmas | 4 MP | 2752 px | 32 |
| MiniMax-H3-Image | 1 | 6 | euler | simple | 20 MP | 6272 px | 32 |
| Ideogram 4.6 dev | none | 12 | V4_6_TURBO_12 | Adaptive schedule | 16 MP | 8192 px | 32 |

Los datos de parametros, contexto, rendimiento medido, licencia y disponibilidad de estos modelos comparables no se incluyen en la informacion proporcionada, salvo los enlaces a sus repositorios de Hugging Face que figuran en la model card.

## Limitaciones y advertencias

- La cuantizacion w6a8/w4a8 puede introducir degradacion de calidad frente al modelo base krea/Krea-2-Turbo; no se publica ninguna evaluacion que cuantifique esta perdida.
- La model card no documenta sesgos conocidos, riesgos de alucinacion visual ni limitaciones de idioma en los prompts.
- Los parametros de inferencia recomendados son especificos de Krea 2 Turbo; usar valores distintos de cfg 1, 8 pasos o un multiplo de dimension no ajustado a 16 puede producir resultados de baja calidad.
- La resolucion esta limitada a 4 megapixeles y 2048 px de borde; superar estos limites puede degradar la imagen.
- La licencia krea-2-community-license es una licencia comunitaria "other" cuyo texto completo esta en un PDF externo; es necesario revisarla antes de cualquier uso comercial, ya que no se detallan las restricciones en la model card.
- El repositorio tiene 0 descargas y 0 likes y fue actualizado el 25 de diciembre de 2026; no hay evidencia de validacion comunitaria del fichero publicado.
- La model card no proporciona sumas de comprobacion ni firmas para verificar la integridad del fichero de 29.1 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/makisekurisu-jp/Krea-2-Turbo-w6a8-w4a8
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia (PDF): https://huggingface.co/krea/Krea-2-Turbo/blob/main/LICENSE.pdf
- Herramienta de cuantizacion: https://github.com/NidAll/comfyui-native-quantizer
- Krea 2 RAW: https://huggingface.co/krea/Krea-2-Raw
- Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Qwen-Image-2.1-Turbo: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- MiniMax-H3-Image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Ideogram 4.6 dev: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
