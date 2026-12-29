# FrugalSDCPP/Z-Image-Turbo-ControlNet-INT8-INT4

## Resumen

Z-Image-Turbo-ControlNet-INT8-INT4 es una versión cuantizada en int8 e int4 del ControlNet Union 2.1 y del ControlNet Tile 2.1 para el modelo de generación de imágenes Z-Image Turbo, publicada por FrugalSDCPP. El modelo base original pertenece a alibaba-pai (`alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1`) y este repositorio es una redistribución no oficial, sin aval de los autores originales, pensada para ejecutar ControlNet en equipos domésticos con RAM y VRAM limitadas.

La cuantización se realizó directamente desde los pesos originales en bf16 (no desde copias fp8 ni ya comprimidas), generando variantes int8 e int4 del ControlNet Union lite, del ControlNet Union completo y del ControlNet Tile lite. El repositorio ocupa 11,4 GB e incluye checksums SHA256 de los ficheros.

Es relevante porque reduce el peso de un ControlNet de 6,71 GB (bf16) a 3,36 GB en int8 o 1,68 GB en int4, y el modelo lite de 2,02 GB a 1,01 GB o 0,51 GB, permitiendo inferencia en CPU en tiempos de entre 83 y 241 segundos por imagen de 512x512 a 4 pasos. Los ficheros usan el layout `comfy_quant` de ComfyUI (convrot) y están verificados únicamente en el motor FrugalSDCPP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet (adaptador de condicionamiento espacial) para modelo de difusión Z-Image Turbo; layout `comfy_quant` (convrot) |
| Parametros totales | no disponible (el repo distribuye ficheros de 0,51 GB a 3,36 GB según variante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | int8 e int4 |
| Idiomas soportados | no disponible (modelo de imagen; el text encoder depende del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato propio de FrugalSDCPP / `comfy_quant` (convrot) de ComfyUI; checksums en `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un ControlNet: un adaptador que condiciona la generación de un modelo de difusión (Z-Image Turbo) para que la imagen resultante siga un mapa de control (bordes Canny, profundidad, pose, líneas rectas, garabatos, escala de grises o tile). No se ha entrenado desde cero en este repositorio: es una cuantización post-entrenamiento de los pesos bf16 originales de alibaba-pai, realizada con la función de cuantización de FrugalSDCPP.

Hay tres variantes por familia: `lite-2602` (Union, 1,01 GB int8 / 0,51 GB int4), `2602` (Union completo, 3,36 GB int8 / 1,68 GB int4) y `lite-2601` (Tile, 1,01 GB int8 / 0,51 GB int4). El Union completo se adhiere con más fuerza al mapa de control; el lite es un tercio del tamaño y suficiente para 16 GB de RAM. Los ficheros lite requieren FrugalSDCPP 0.3.0 o superior, que incorpora un parche del motor; sin él la imagen sale borrosa o con una rejilla. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación imagen-a-imagen condicionada por mapas de control: Canny, bordes suaves, profundidad, pose, líneas rectas, garabatos y escala de grises (variantes Union).
- Superresolución y mejora de detalle de imágenes pequeñas o borrosas mediante la variante Tile.
- Generación automática del mapa de control a partir de una foto: FrugalSDCPP construye el mapa (Canny, profundidad, pose) por sí mismo.
- Inferencia en CPU sin GPU, con tiempos medidos de 83 a 241 segundos por imagen de 512x512 a 4 pasos.
- Compatibilidad con el layout `comfy_quant` (convrot) de ComfyUI, aunque verificado solo en FrugalSDCPP.
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento (es un modelo de imagen, no de texto).

## Casos de uso

- Edición guiada por pose en equipos domésticos: a partir de una foto de referencia se extrae el esqueleto de pose y se genera una imagen nueva que respeta la postura, usando la variante Union lite int4 en un PC con 16 GB de RAM.
- Recoloreado o rediseño manteniendo contornos: con Canny como mapa de control, se genera una versión estilizada de un producto o personaje conservando su silueta, útil para prototipado de ilustración.
- Superresolución de imágenes pequeñas o borrosas: la variante Tile lite añade detalle a miniaturas o capturas de baja resolución antes de publicarlas o integrarlas en un catálogo.
- Generación de variantes de escena a partir de un boceto: con el mapa de garabatos o líneas rectas, un diseñador convierte un sketch en una imagen final respetando la composición.
- Control de profundidad para composición fotográfica: usando el mapa de profundidad se mantiene la disposición espacial de primer plano y fondo al cambiar el estilo o el contenido de la escena.
- Despliegue en CPU para prototipado y pruebas: con FrugalSDCPP 0.3.0 o superior se pueden generar imágenes de 512x512 en 83-172 segundos en un Core i5-12400 o Core i3-12100 sin GPU, adecuado para validar pipelines antes de escalar a hardware con GPU.
- Integración en flujos de ComfyUI: los ficheros emplean el layout `comfy_quant` (convrot), lo que facilita su carga en nodos de ComfyUI aunque el autor solo ha verificado el funcionamiento en FrugalSDCPP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta tiempos de inferencia en CPU:

| Fichero | int8, Core i5-12400 | int4, Core i3-12100, 16 GB RAM |
|---|---|---|
| lite Union | 83 s | 172 s |
| lite Tile | 84 s | 171 s |
| Union 2602 | 103 s | 241 s |

Mediciones a 512x512, 4 pasos, sin tarjeta gráfica. Los tiempos int4 incluyen la carga del modelo y se tomaron con otras tareas ejecutándose en el equipo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los ficheros de ControlNet pesan entre 0,51 GB (int4 lite) y 3,36 GB (int8 Union completo), a lo que hay que sumar el modelo Z-Image Turbo, su text encoder y su VAE.
- GPU recomendadas: no disponible (el autor no publica requisitos de GPU).
- Cabe en consumer GPU: sí, en principio, gracias a las variantes int4 e int8; el autor recomienda int4 para tarjetas con poca memoria o equipos con poca RAM.
- Opciones de despliegue: FrugalSDCPP 0.3.0 o superior (Windows y Linux, gratuito) es el único motor verificado; los ficheros usan el layout `comfy_quant` (convrot) de ComfyUI, pero no hay confirmación de funcionamiento en ComfyUI, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU, 83-103 s (int8, Core i5-12400) y 171-241 s (int4, Core i3-12100) por imagen de 512x512 a 4 pasos. No hay datos de GPU.
- Ajustes recomendados: strength 0,7 inicial, 8 pasos (mínimo 4), CFG 1. Profundidad y pose requieren ficheros auxiliares adicionales para construir el mapa.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrugalSDCPP/Z-Image-Turbo-ControlNet-INT8-INT4 (este) | int8 / int4, `comfy_quant` | 0,51-3,36 GB por fichero | no aplica | Apache 2.0 | Hugging Face, verificado en FrugalSDCPP |
| alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1 | bf16 original | 2,02 GB (lite) / 6,71 GB | no aplica | Apache 2.0 | Hugging Face, oficial |
| FrugalSDCPP/Z-Image-Turbo-INT8-INT4 | int8 / int4 | no disponible | no aplica | Apache 2.0 | Hugging Face (modelo base requerido, no es un ControlNet) |

No se dispone de información sobre otros ControlNet cuantizados comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es una publicación oficial de los autores originales y no está avalada por ellos; es una cuantización de terceros.
- Los ficheros solo se han verificado en FrugalSDCPP; su funcionamiento en ComfyUI u otros motores no está confirmado pese a usar el layout `comfy_quant` (convrot).
- Los ficheros lite requieren FrugalSDCPP 0.3.0 o superior; con versiones anteriores la imagen sale borrosa o con una rejilla.
- La cuantización int4 introduce pérdida de fidelidad respecto al bf16 original; int8 es más fiel, int4 es la opción más pequeña.
- Estos ficheros no encajan con el Z-Image Turbo completo ni con otros modelos; requieren la versión int8 o int4 de Z-Image Turbo junto con su text encoder y VAE.
- Los mapas de profundidad y pose necesitan ficheros auxiliares adicionales para construirse.
- No se dispone de datos sobre sesgos, tasas de alucinación (concepto poco aplicable a un modelo de imagen) ni idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero los ficheros se ofrecen "tal cual", sin garantía de ningún tipo, y se aplican las limitaciones de responsabilidad de la licencia también en favor de los autores originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/FrugalSDCPP/Z-Image-Turbo-ControlNet-INT8-INT4
- Modelo base oficial: https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1
- Z-Image Turbo cuantizado requerido: https://huggingface.co/FrugalSDCPP/Z-Image-Turbo-INT8-INT4
- Motor FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
