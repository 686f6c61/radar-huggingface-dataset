# FrugalSDCPP/LTX-2.3-Distilled-INT8-INT4

## Resumen

LTX-2.3-Distilled-INT8-INT4 es una cuantizacion no oficial del modelo de generacion de video con audio Lightricks/LTX-2.3 (22 mil millones de parametros, variante destilada 1.1), publicada por el usuario FrugalSDCPP. El objetivo es reducir el peso del modelo para que sea ejecutable en equipos de consumo: el archivo int4 ocupa 13,71 GB y, segun el autor, permite generar video con sonido en una tarjeta grafica con 8 GB de VRAM y unos 32 GB de RAM.

La cuantizacion se realizo directamente desde los pesos bf16 originales (transformer only, 42,02 GB, empaquetados por Kijai), no desde copias ya comprimidas en fp8. El modelo cubre tres modos de generacion: texto a video, imagen inicial a video y video entre una imagen inicial y una final, con pista de audio generada de forma conjunta.

La relevancia de esta publicacion radica en que acerca un modelo de video de 22B a hardware domestico mediante los formatos INT8 e INT4 en el layout `comfy_quant` de ComfyUI, aunque el autor advierte de que solo ha verificado los archivos en su propia herramienta, FrugalSDCPP, y de que no se trata de una release oficial de Lightricks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para video y audio; derivado de LTX-2.3, transformer de 22B) |
| Parametros totales | 22B (modelo base LTX-2.3, variante destilada 1.1) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 e INT4 (layout `comfy_quant` de ComfyUI, convrot) |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License Agreement (categoria "other") |
| Formato de pesos | safetensors (`ltx-2.3-22b-distilled-1.1_fsdcpp_int4.safetensors`, 13,71 GB) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos de la arquitectura interna en la informacion proporcionada. Se sabe que el modelo base es Lightricks/LTX-2.3, un modelo de 22B en su variante destilada 1.1, orientado a generacion conjunta de video y audio (pipeline text-to-video). La destilacion (1.1) permite reducir el numero de pasos de inferencia: las instrucciones recomiendan 8 pasos, CFG 1 y sampler euler.

La cuantizacion se genero desde los pesos bf16 completos del transformer (42,02 GB), repackaged por Kijai, que incluye el modelo de video y sonido sin el encoder de texto ni el VAE. FrugalSDCPP puede abrir ese archivo y producir INT8, mixto o INT4 desde su seccion de cuantizacion; los checksums estan en `SHA256SUMS`. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video), con audio sintetizado de forma conjunta.
- Generacion de video a partir de una primera imagen (image-to-video).
- Generacion de video entre una primera y una ultima imagen (first-to-last frame).
- Salida con sonido: el prompt puede terminar con una descripcion de audio (por ejemplo, "Audio: wind, birds. No music.").
- Resoluciones de trabajo documentadas: 1280x704 y 1024x576, con 24 fotogramas por segundo.
- Duracion de clips de hasta 15 segundos segun los ejemplos del autor.
- Uso de un upscaler espacial x2 opcional (`ltx-2.3-spatial-upscaler-x2-1.1.safetensors`, 1,00 GB) para duplicar la resolucion del video.
- No consta soporte de tool calling, agentes ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de clips de video con audio en equipos domesticos: con el archivo int4 (13,71 GB) y una GPU de 8 GB de VRAM se pueden producir videos de 1280x704 con sonido en tiempos de 1,5 a 8 minutos segun la duracion, lo que permite prototipado local sin servicios en la nube.
- Creacion rapida de prototipos y storyboards con movimiento: usar el modo first-to-last frame (por ejemplo, 1024x576, 5 segundos) para interpolar entre dos fotogramas clave en fases de preproduccion audiovisual.
- Contenido para redes sociales y publicidad de bajo coste: generacion de clips de 3 a 15 segundos con pista de audio sincronizada sin necesidad de infraestructura GPU dedicada.
- Efectos de transicion entre imagenes: la capacidad de generar entre una imagen inicial y una final permite construir transiciones controladas entre escenas para edicion o presentaciones.
- Iteracion de prompts creativos en local: al eliminar la dependencia de APIs externas, un equipo puede iterar prompts de texto a video de forma privada y reproducible fijando semilla (en el ejemplo, seed 42).
- Pruebas de pipelines de video generativo en entornos con presupuesto limitado: el formato INT4 cabe en tarjetas de gama media y permite validar workflows de ComfyUI o FrugalSDCPP antes de escalar a hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB para el archivo INT4 (requisito declarado por el autor); el archivo INT8 requiere mas VRAM, pero no se especifica.
- RAM: aproximadamente 32 GB para la ejecucion en INT4.
- GPU verificada por el autor: GeForce RTX 5060 de 8 GB, con un Intel Core i3-12100F y 64 GB de RAM, en CUDA.
- Tiempos medidos en esa configuracion: 1280x704 con sonido y 3 segundos en 1,5 a 2 minutos; 8 segundos en 3,5 minutos; 15 segundos en 8 minutos; de primera a ultima imagen, 1024x576 y 5 segundos en 2 minutos 38 segundos.
- Opciones de despliegue: FrugalSDCPP 0.3.0 o superior (Windows y Linux), que soporta el layout `comfy_quant` de ComfyUI. Los archivos solo se verificaron en FrugalSDCPP.
- Dependencias adicionales de almacenamiento: text encoder Gemma 3 12B en INT4 (8,05 GB) o INT8 (13,50 GB), proyeccion de texto bf16 (2,31 GB), VAE de video y audio bf16 (1,45 y 0,36 GB) y, opcionalmente, upscaler espacial x2 (1,00 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Hardware minimo declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.3-Distilled-INT8-INT4 (esta version) | 22B | INT4 / INT8 | 8 GB VRAM (INT4), ~32 GB RAM | LTX-2 Community License | Comunidad (no oficial, FrugalSDCPP) |
| Lightricks/LTX-2.3 (bf16) | 22B | bf16 | no disponible | LTX-2 Community License | Oficial, Lightricks |
| ltX-2.3 transformer only bf16 (Kijai) | 22B | bf16 | no disponible | LTX-2 Community License | Repackaging por Kijai |

No se dispone de datos de benchmarks ni de otros modelos comparables dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion no oficial: no cuenta con el respaldo de Lightricks.
- El archivo INT4 reduce calidad: segun el autor, la escena se mantiene pero los detalles pequenos pueden diferir del modelo original.
- Los archivos solo se han verificado en FrugalSDCPP; aunque usan el layout `comfy_quant` de ComfyUI, no hay confirmacion de compatibilidad en otras herramientas.
- La licencia LTX-2 Community License impone restricciones de uso (parrafo 4 y apendice A), y las empresas con ingresos anuales de 10 millones de dolares o mas necesitan licencia de pago de Lightricks.
- Es obligatorio redistribuir los archivos `LICENSE` y `NOTICE` junto con los pesos.
- El modelo se entrega "tal cual", sin garantias, con las limitaciones de responsabilidad de la licencia aplicandose tambien a los autores originales.
- No se documentan sesgos, riesgos de alucinacion en video ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- A fecha de la informacion, los archivos INT8 e INT4 estaban en proceso de subida ("The files are being uploaded now"), y el tamano del repositorio figura como 0.0 GB, por lo que pueden no estar completos.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/FrugalSDCPP/LTX-2.3-Distilled-INT8-INT4
- Modelo base oficial: https://huggingface.co/Lightricks/LTX-2.3
- Text encoder Gemma 3 12B cuantizado: https://huggingface.co/FrugalSDCPP/Gemma-3-12B-Text-Encoder-INT8-INT4
- Transfomer bf16 y componentes (Kijai): https://huggingface.co/Kijai/LTX2.3_comfy
- Repositorio de la herramienta: https://github.com/Rogala/FrugalSDCPP
- Ejemplo de video con sonido: https://huggingface.co/spaces/FrugalSDCPP/README/resolve/main/video-fox-15s.mp4
- Texto de la licencia: https://huggingface.co/FrugalSDCPP/LTX-2.3-Distilled-INT8-INT4/blob/main/LICENSE
