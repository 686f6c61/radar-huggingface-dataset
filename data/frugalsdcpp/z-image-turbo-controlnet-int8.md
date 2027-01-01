# FrugalSDCPP/Z-Image-Turbo-ControlNet-INT8

## Resumen

Z-Image-Turbo-ControlNet-INT8 es una cuantizacion no oficial del ControlNet Union 2.1 de Z-Image Turbo, publicada por FrugalSDCPP para ejecutar modelos de difusion con mapas de control en equipos de consumo. El modelo base es alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1, un ControlNet de tipo union que permite condicionar la generacion de imagenes con mapas de Canny, bordes suaves, profundidad, pose, lineas rectas, garabatos y grises, ademas de una variante Tile para añadir detalle a imagenes pequenas o borrosas.

La relevancia de esta ficha es practica: reduce el ControlNet original de 2.02 GB (lite) o 6.71 GB (bf16) a ficheros int8 de 1.01 GB / 3.36 GB e int4 de 0.51 GB / 1.68 GB, generados directamente desde los pesos bf16 originales y no desde copias fp8. El pipeline declarado es image-to-image y la licencia es Apache 2.0, la misma del modelo original. El repositorio ocupa 11.4 GB en total y fue creado el 28 de diciembre de 2026.

No es una publicacion oficial de los autores de Z-Image ni cuenta con su respaldo. Ademas, los ficheros no funcionan con el Z-Image completo: requieren la version Z-Image Turbo cuantizada int8 o int4 de FrugalSDCPP junto con su text encoder y VAE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet Union sobre modelo de difusion Z-Image Turbo (arquitectura interna del difusor no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica contexto de texto) |
| Tipos de cuantizacion | int8 e int4, en variantes lite y completas; los pesos originales bf16 se pueden abrir y cuantizar desde la herramienta FrugalSDCPP |
| Idiomas soportados | No disponible (el modelo opera sobre mapas e imagenes; depende del text encoder del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Layout `comfy_quant` de ComfyUI (convrot), verificado solo en FrugalSDCPP |

Tamanos de fichero por variante:

| Fichero | int8 | int4 | Mapas |
|---|---|---|---|
| `Z-Image-Turbo-Fun-Controlnet-Union-2.1-lite-2602-8steps_fsdcpp_...` | 1.01 GB | 0.51 GB | Canny, bordes suaves, profundidad, pose, lineas rectas, garabato, gris |
| `Z-Image-Turbo-Fun-Controlnet-Union-2.1-2602-8steps_fsdcpp_...` | 3.36 GB | 1.68 GB | Los mismos |
| `Z-Image-Turbo-Fun-Controlnet-Tile-2.1-lite-2601-8steps_fsdcpp_...` | 1.01 GB | 0.51 GB | Tile: mas detalle en imagenes pequenas o borrosas |

Ficheros bf16 originales en la pagina oficial: 2.02 GB (lite) y 6.71 GB. Los checksums estan en `SHA256SUMS`.

## Arquitectura y entrenamiento

ControlNet de tipo union pensado para condicionar la generacion de Z-Image Turbo con mapas estructurales como Canny, profundidad, pose, lineas rectas, garabatos y grises, o con el mapa Tile. El modulo actua como adaptador de control del difusor y no incluye el difusor completo. No se han publicado en la informacion disponible datos sobre el numero de tokens o imagenes de entrenamiento, composicion del dataset, ni sobre el uso de RLHF o DPO.

La innovacion relevante de esta publicacion es la cuantizacion int8 e int4 realizada directamente desde los pesos bf16 originales, en lugar de re-cuantizar una copia fp8, junto con una variante lite de aproximadamente un tercio del tamano de la completa. Los ficheros lite requieren FrugalSDCPP 0.3.0 o superior porque incorporan un arreglo en el motor; sin dicho arreglo, el resultado presenta borron o cuadricula. El flujo de uso es quantizar a int8 o int4 en la propia herramienta (opcion Quantization) y cargar los pesos en formato `comfy_quant` (convrot). Los parametros recomendados son strength 0.7 (0.8 en el ejemplo de la model card), 8 pasos (minimo 4) y CFG 1. Depth y pose necesitan ficheros extra pequenos para generar el mapa.

## Capacidades

- Generacion image-to-image condicionada por mapa de control: Canny, bordes suaves, profundidad, pose, lineas rectas, garabatos y gris.
- Control Tile para ampliar detalle en imagenes pequenas o borrosas.
- Variante Union capaz de seguir el mapa con mayor fidelidad que la lite.
- Integracion con Z-Image Turbo y su text encoder y VAE, ambos cuantizados int8 o int4.
- Ejecucion en CPU sin GPU, segun las mediciones publicadas por el autor.
- No hay soporte de tool calling, agentes, multi-step reasoning, audio ni otros modos declarados en la informacion disponible.
- Capacidades multilingues: no disponibles; la generacion textual depende del text encoder del modelo base.

## Casos de uso

- Reestilizacion de fotografias manteniendo la composicion: se extrae un mapa Canny o de bordes suaves de la foto original y se genera una nueva imagen que respeta las lineas, con strength alrededor de 0.7 y 8 pasos.
- Animacion y transferencia de personajes desde pose: se usa el mapa de pose para fijar la postura del sujeto antes de aplicar el estilo, con los ficheros auxiliares de extraccion de mapa que indica la herramienta.
- Retoque de profundidad en escenas 3D o arquitectura: el mapa de depth permite conservar la estructura espacial al cambiar la iluminacion o el acabado.
- Upscaling y mejora de detalle con Tile: la variante lite Tile (1.01 GB en int8, 0.51 GB en int4) aplica detalle adicional a imagenes pequenas o desenfocadas sobre una base Z-Image Turbo.
- Ilustracion asistida por garabatos o lineas rectas: bocetos trazados a mano o esquemas de perspectiva sirven como mapa de control para generar ilustraciones coherentes.
- Prototipado en equipos sin GPU: el autor reporta 83 segundos por imagen en 512x512 a 4 pasos con lite Union int8 en un Core i5-12400 y 172 segundos en Core i3-12100 con 16 GB de RAM en int4, lo que permite iterar en portatiles u ordenadores de oficina.
- Pipelines internos de generacion asistida en un entorno con FrugalSDCPP: se automatiza la transformacion de lotes fotograficos con una configuracion fija de control y strength.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Si se ofrecen mediciones de velocidad del propio autor en CPU (512x512, 4 pasos, sin GPU):

| Fichero | int8, Core i5-12400 | int4, Core i3-12100, 16 GB RAM |
|---|---|---|
| lite Union | 83 s | 172 s |
| lite Tile | 84 s | 171 s |
| Union 2602 | 103 s | 241 s |

Los tiempos int4 incluyen la carga del modelo y se midieron con otra carga ejecutandose en el equipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los ficheros del ControlNet ocupan 0.51 GB a 3.36 GB segun variante, a lo que hay que añadir el modelo Z-Image Turbo cuantizado y su text encoder y VAE.
- GPU recomendadas: no disponibles en la informacion del autor; las mediciones publicadas son en CPU (Core i5-12400 y Core i3-12100).
- El autor indica que los ficheros lite Union son "suficientes para 16 GB de RAM", y recomienda int4 cuando la tarjeta grafica o la RAM del PC son limitadas.
- Compatibilidad con GPU de consumo: no disponible explicitamente; la reduccion a int4 e int8, con ficheros lite de 0.51 GB, apunta a equipos modestos, pero no hay datos de VRAM verificados.
- Opciones de despliegue: FrugalSDCPP 0.3.0 o superior (Windows y Linux, gratuito). Los ficheros usan el layout `comfy_quant` (convrot) de ComfyUI, pero solo se comprobaron en FrugalSDCPP. No hay informacion sobre vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen.
- Latencia y throughput conocidos: ver tabla de velocidad en CPU. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Formato y tamano | Mapas | Requisito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-ControlNet-INT8 (esta ficha) | int8 1.01 GB / 3.36 GB; int4 0.51 GB / 1.68 GB | Canny, bordes, profundidad, pose, lineas rectas, garabato, gris y Tile | Z-Image Turbo cuantizado + FrugalSDCPP 0.3.0+ | Apache 2.0 | Hugging Face, 0 descargas, 1 love |
| alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1 (original) | bf16, 2.02 GB (lite) y 6.71 GB | Los mismos | Z-Image completo (no compatible con los ficheros cuantizados segun el autor) | Apache 2.0 | Hugging Face, oficial |
| FrugalSDCPP/Z-Image-Turbo-INT8-INT4 | int8 / int4 | No es ControlNet, es el modelo de generacion base | Requiere text encoder y VAE indicados en su pagina | No disponible | Hugging Face, del mismo autor |

Otras alternativas de ControlNet Union para difusion no estan descritas en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Publicacion no oficial: no cuenta con el respaldo de los autores de Z-Image Turbo.
- Solo verificada en FrugalSDCPP. Es compatible con el layout `comfy_quant` de ComfyUI en formato, pero no se ha probado en ese entorno.
- Los ficheros lite requieren FrugalSDCPP 0.3.0 o superior; con un motor anterior el resultado puede mostrar borrones o una cuadricula.
- No son compatibles con el Z-Image completo ni con otros modelos; requieren la version Z-Image Turbo cuantizada junto a su text encoder y VAE.
- Los mapas de profundidad y pose necesitan ficheros auxiliares adicionales para su extraccion.
- Riesgo de alucinacion estructural: la fidelidad al mapa es mayor en la variante completa Union 2602 que en la lite, por lo que en contextos donde la geometria exacta sea critica conviene usar la denominada completa.
- La cuantizacion int4 distorsiona mas que int8 respecto a los pesos originales; el autor recomienda int4 solo por restricciones de memoria.
- Sin datos disponibles sobre sesgos, idiomas del text encoder ni evaluaciones de calidad perceptual.
- Licencia Apache 2.0 sin garantia de ningun tipo, con las limitaciones de responsabilidad extendidas tambien a los autores originales.
- Uso comercial permitido por licencia, pero sin soporte ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrugalSDCPP/Z-Image-Turbo-ControlNet-INT8
- Modelo base oficial: https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1
- Z-Image Turbo cuantizado del mismo autor: https://huggingface.co/FrugalSDCPP/Z-Image-Turbo-INT8-INT4
- Repositorio de la herramienta FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
