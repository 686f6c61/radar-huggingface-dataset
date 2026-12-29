# FrugalSDCPP/Z-Image-Turbo-ControlNet-INT8

## Resumen

Z-Image-Turbo-ControlNet-INT8 es una cuantizacion a int8 de los modelos ControlNet de la familia Z-Image Turbo publicados por alibaba-pai, empaquetada por el proyecto FrugalSDCPP para su uso en equipos de consumo dentro de stable-diffusion.cpp. El repositorio agrupa cuatro ficheros safetensors en formato int8 (entre 1,01 GB y 3,36 GB) que permiten condicionar la generacion de imagenes de Z-Image Turbo mediante mapas de control como Canny (contornos), profundidad, pose, lineas rectas, garabatos, grises o tile (detalle fino).

La relevancia de esta publicacion radica en que las versiones originales en bf16 pesan 2,02 GB (variante lite) y 6,71 GB, lo que las deja fuera de muchas GPU consumer. Al comprimirlas a int8 se reduce aproximadamente a un tercio el espacio ocupado por la variante completa (3,36 GB frente a 6,71 GB) y a la mitad la lite (1,01 GB frente a 2,02 GB), manteniendo el mismo mecanismo de control. La cuantizacion se ha realizado directamente desde los pesos bf16 originales, no desde copias fp8 ya comprimidas, y el repositorio fue creado y actualizado el 28 de diciembre de 2026.

Se trata de un artefacto de terceros, no oficial de los autores originales del modelo, que requiere el modelo base Z-Image Turbo en int8 o int4 y el motor FrugalSDCPP 0.3.0 o superior. En la fecha de consulta el repositorio tiene 0 descargas y 0 likes, y los ficheros seguian subiendose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet sobre modelo de difusion Z-Image Turbo (repositorio de condicionamiento, no un modelo base completo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | int8 (formato `comfy_quant` de ComfyUI, convrot); el autor menciona que tambien publicara int4 |
| Idiomas soportados | no disponible (modelo imagen a imagen; el texto lo procesa el encoder de Z-Image Turbo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los ficheros son pesos de ControlNet que acompaÃ±an a Z-Image Turbo, un modelo de difusion de la familia desarrollada por alibaba-pai. El ControlNet introduce un condicionamiento por mapa espacial (bordes, profundidad, pose, lineas rectas, garabatos, gris o tile) que guia la imagen resultante; con `strength` entre 0,7 y 0,8 y 8 pasos de inferencia (4 como minimo) con CFG 1 se obtienen resultados utiles. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, composicion del dataset ni uso de RLHF/DPO, porque la model card del repositorio cuantizado no detalla el proceso de entrenamiento del modelo original.

La innovacion tecnica del repositorio es la cuantizacion a int8 desde los pesos bf16 originales mediante la funcion de cuantizacion de FrugalSDCPP, con layout `comfy_quant` de ComfyUI. El autor advierte que las variantes lite necesitan FrugalSDCPP 0.3.0 o superior porque el motor incluye una correccion especifica; un motor sin ella produce borrones o rejillas. Los pesos han sido verificados solo dentro de FrugalSDCPP, no en otros runtimes. La generacion de los mapas (por ejemplo, profundidad o pose) a partir de una foto la realiza el propio FrugalSDCPP y puede requerir ficheros auxiliares adicionales.

## Capacidades

- Condicionamiento de la generacion imagen a imagen de Z-Image Turbo mediante mapas de control: Canny (contornos), bordes suaves, profundidad, pose, lineas rectas, garabatos y gris (en los ficheros Union); tile para anadir detalle a imagenes pequenas o desenfocadas.
- Generacion de los mapas a partir de una fotografia de forma automatica dentro de FrugalSDCPP.
- Control de fuerza del condicionamiento mediante el parametro `strength` (0,7-0,8 recomendado) y del numero de pasos (8 por defecto, 4 minimo) con CFG 1.
- Ejecucion sin GPU en CPU (probado en Intel Core i5-12400 a 512x512 y 4 pasos).
- No incluye generacion de texto propio, tool calling, agentes ni capacidad multilingue: la interpretacion del prompt la realiza el encoder de texto del modelo base Z-Image Turbo.

## Casos de uso

- Reestilizacion de fotografias en equipos consumer: usar el fichero lite Union (1,01 GB) con Canny o bordes suaves para transformar una foto en una ilustracion manteniendo la composicion original, con requisito de 16 GB de RAM y ejecucion en CPU en torno a 83 segundos por imagen de 512x512 a 4 pasos.
- Generacion de variantes con control de pose: emplear el fichero Union 2602 de 3,36 GB para mantener la postura de una persona al generar una imagen nueva, usando mapas de pose generados por FrugalSDCPP.
- Retoque y superresolucion de detalle parcial: aplicar la variante Tile para enriquecer imagen pequena o desenfocada dentro de un flujo imagen a imagen, con mayor fidelidad al mapa de entrada que la lite.
- Prototipado de control de composicion para estudios de arte digital: combinar mapas de profundidad y lineas rectas en una misma sesion para explorar variaciones de una escena antes de renderizar en herramientas mas pesadas.
- Integracion en pipelines sin GPU de escritorio: usar las variantes lite con FrugalSDCPP en Windows o Linux para generar imagenes controladas en un PC de oficina con CPU.
- Generacion controlada desde bocetos: usar el modo garabato para convertir croquis simples en imagenes acabadas respetando las formas trazadas, sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es el tiempo de inferencia en CPU (Intel Core i5-12400, sin tarjeta grafica, 512x512, 4 pasos):

| Fichero | Tamano | Tiempo (CPU i5-12400) |
|---|---|---|
| Lite Union | 1,01 GB | 83 s |
| Lite Tile | 1,01 GB | 84 s |
| Union 2602 | 3,36 GB | 103 s |

## Requisitos de hardware

- VRAM/RAM: el autor indica que la variante lite Union cabe en 16 GB de RAM en CPU. No se especifican requisitos de VRAM para GPU.
- GPU recomendadas: no disponible; el autor no publica guia de GPU ni resultados en tarjetas concretas.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el diseno esta orientado a "PCs ordinarios" y la ejecucion de referencia es en CPU.
- Opciones de despliegue: FrugalSDCPP 0.3.0 o superior (Windows o Linux), con los ficheros en `models/controlnet`. El formato `comfy_quant` es el de ComfyUI, pero el autor solo verifico la carga en FrugalSDCPP.
- Latencia: 83-103 s por imagen de 512x512 a 4 pasos en CPU i5-12400, segun el fichero empleado.
- Modelo base necesario: Z-Image Turbo en int8 o int4 del mismo proyecto (FrugalSDCPP/Z-Image-Turbo-INT8-INT4), junto con su encoder de texto y su VAE; estos ficheros no funcionan con el Z-Image completo ni con otros modelos.
- Dependencias adicionales: los modos de profundidad y pose requieren ficheros auxiliares para construir el mapa, indicados por el programa.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo de control | Licencia | Disponibilidad |
|---|---|---|---|---|
| Z-Image-Turbo-Fun-Controlnet-Union-2.1 (original, bf16) | 2,02 GB (lite) / 6,71 GB | Canny, bordes, profundidad, pose, lineas, garabatos, gris | Apache 2.0 | Hugging Face, oficial de alibaba-pai |
| Z-Image-Turbo-ControlNet-INT8 (este repo) | 1,01 GB (lite) / 3,36 GB | Los mismos mapas, en int8 | Apache 2.0 | Hugging Face, FrugalSDCPP |
| ControlNet para otros modelos de difusion (p. ej. SDXL) | no disponible para comparar | no disponible | no disponible | no disponible |

La comparativa directa relevante es con el original bf16: el repositorio cuantizado ocupa aproximadamente la mitad (variante lite) y la mitad (variante completa, 3,36 GB frente a 6,71 GB) y se ejecuta en CPU, con la contrapartida de requerir FrugalSDCPP 0.3.0 o superior y de estar verificado solo en ese runtime.

## Limitaciones y advertencias

- Repositorio de terceros no oficial: no esta respaldado por los autores originales de Z-Image Turbo.
- Verificacion limitada: los ficheros solo se han comprobado en FrugalSDCPP; el uso con otros runtimes, pese al formato `comfy_quant`, no esta garantizado.
- Las variantes lite requieren FrugalSDCPP 0.3.0 o superior; con versiones anteriores la salida puede ser un borron o una rejilla.
- La variante Union 2602 de 3,36 GB sigue la guia con mas fuerza que la lite, pero tarda 103 s frente a 83 s en CPU i5-12400.
- No compatible con Z-Image completo ni con otros modelos: exige Z-Image Turbo int8 o int4 y su encoder de texto y VAE.
- Profundidad y pose requieren ficheros auxiliares adicionales para construir los mapas.
- Repositorio en estado de subida en el momento de la consulta: la model card advierte de que los ficheros int8 e int4 se estaban subiendo y la variante int4 no estaba disponible en ese instante.
- La cuantizacion int8 implica una perdida de fidelidad frente a los pesos bf16 originales; no se publican metricas objetivas que cuantifiquen dicha perdida.
- Sin datos demograficos, de sesgos ni de alucinacion visuales en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial cumpliendo sus condiciones (aviso de licencia y atribucion); el modelo se entrega "tal cual" y sin garantia, con las limitaciones de responsabilidad de la licencia aplicando tambien en favor de los autores originales.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/FrugalSDCPP/Z-Image-Turbo-ControlNet-INT8
- Modelo base original: https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1
- Modelo Z-Image Turbo int8/int4 requerido: https://huggingface.co/FrugalSDCPP/Z-Image-Turbo-INT8-INT4
- Aplicacion FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
