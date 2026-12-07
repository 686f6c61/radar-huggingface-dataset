# Comfy-Org/Direct3D-v3

## Resumen

Direct3D-v3 es un modelo de difusion para reconstruccion y generacion de mallas 3D a partir de una unica imagen de entrada (pipeline image-to-3d). El modelo original lo desarrolla wushuang98 y esta publicado bajo licencia MIT; el repositorio aqui descrito es un reempaquetado realizado por Comfy-Org para su uso directo dentro de ComfyUI, con los pesos ya convertidos al formato de un solo fichero que espera ese entorno.

El modelo se distribuye en tres resoluciones de trabajo (512, 1024 y 1536 pixeles) y en dos variantes de precision por resolucion: fp16 y una cuantizacion int8 con rotacion de convoluciones (int8_convrot). Ademas, requiere un codificador visual DINOv3 ViT-H/16 plus en bf16 para extraer las caracteristicas de la imagen de entrada. El repositorio completo ocupa 13,2 GB.

Su relevancia practica esta en que permite integrar generacion image-to-3D dentro de un flujo de ComfyUI sin necesidad de scripts externos ni de conversiones manuales de pesos, algo que hasta ahora requeria montar el pipeline de Direct3D por separado. La informacion publica sobre arquitectura interna, datos de entrenamiento y benchmarks es muy escasa en la model card, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para image-to-3D (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo image-to-3D) |
| Tipos de cuantizacion | fp16 e int8 con rotacion de convoluciones (int8_convrot) |
| Idiomas soportados | no disponible (la entrada es una imagen, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (ficheros unicos para ComfyUI) |

Variantes de pesos incluidas en el repositorio:

| Fichero | Resolucion | Precision |
|---|---|---|
| direct3d_v3_512_fp16.safetensors | 512 | fp16 |
| direct3d_v3_512_int8_convrot.safetensors | 512 | int8 |
| direct3d_v3_1024_fp16.safetensors | 1024 | fp16 |
| direct3d_v3_1024_int8_convrot.safetensors | 1024 | int8 |
| direct3d_v3_1536_fp16.safetensors | 1536 | fp16 |
| direct3d_v3_1536_int8_convrot.safetensors | 1536 | int8 |
| dino_v3_vit_h_bf16.safetensors | no aplica | bf16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo de difusion mas alla de su etiqueta de pipeline image-to-3d. Por el nombre y las dependencias se trata de un modelo de difusion que consume caracteristicas visuales extraidas por un codificador DINOv3 ViT-H/16 plus (variante preentrenada con el checkpoint lvd1689m) y genera una representacion 3D. La presencia de variantes int8 con rotacion de convoluciones sugiere que el modelo incluye capas convolucionales cuyo rango dinamico se estabiliza con esa tecnica antes de cuantizar.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (poco habitual en modelos de difusion 3D) ni innovaciones tecnicas especificas mas alla del esquema de cuantizacion mencionado. El modelo base declarado es wushuang98/Direct3D-V3, y este repositorio es un finetune/repack del mismo para ComfyUI.

## Capacidades

- Generacion image-to-3D: reconstruye una malla o representacion 3D a partir de una unica imagen de entrada.
- Multiples resoluciones de generacion: 512, 1024 y 1536 pixeles, seleccionables segun el equilibrio entre calidad y coste.
- Variantes de precision: fp16 para maxima fidelidad e int8_convrot para reducir requisitos de memoria.
- Integracion nativa con ComfyUI mediante el nodo correspondiente y el codificador DINOv3 incluido.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multilingues, vision general, audio ni modo thinking; su unica modalidad de entrada es la imagen.

## Casos de uso

- Prototipado rapido de assets 3D: un artista sube una imagen de concepto y obtiene una malla base en segundos o minutos para iterar en el modelado posterior, usando la variante 512 para pruebas rapidas.
- Generacion de assets para videojuegos y realidad aumentada: a partir de fotos de producto o bocetos se obtienen mallas que se pueden retocar en Blender; la variante 1024 ofrece un compromiso razonable entre detalle y tiempo de inferencia.
- Catalogos de e-commerce en 3D: convertir fotografias de producto en modelos 3D para visores web, usando la variante 1536 cuando se requiere detalle fino en la geometria.
- Escaneo y reconstruccion asistida: a partir de una foto de un objeto fisico se genera una malla de referencia que sirve como punto de partida para fotogrametria o para comparar con un escaneo real.
- Pipeline de contenido en ComfyUI: integrar el nodo image-to-3D en un grafo que encadene generacion de imagen (text-to-image) y posterior conversion a 3D, automatizando la produccion de assets.
- Investigacion en vision 3D: usar el modelo como baseline reproducible en experimentos de reconstruccion monocular, aprovechando las variantes de cuantizacion para ejecutar en GPUs de gama media.
- Educacion y demostraciones: desplegar el flujo en un taller o demo interactiva con la variante int8 para que funcione en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, el repositorio completo pesa 13,2 GB, pero cada variante individual es mucho menor; la variante 512 int8 es la mas ligera y la 1536 fp16 la mas exigente.
- GPU recomendadas: no disponibles en la model card. Por el tamano de los ficheros, una GPU con 16-24 GB de VRAM (RTX 4090, RTX 3090, A100) es un punto de partida razonable para las variantes de mayor resolucion en fp16.
- Cabe en GPU consumer: probablemente si para las variantes 512 e int8; la 1536 fp16 puede requerir 24 GB o mas. No hay confirmacion oficial.
- Opciones de despliegue: ComfyUI es el entorno soportado de forma nativa (ficheros en models/diffusion_models y models/clip_vision). No consta soporte oficial para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion 3D.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (image-to-3D), por lo que no es posible establecer una comparacion rigurosa.

## Limitaciones y advertencias

- La model card es un reempaquetado para ComfyUI y no documenta arquitectura, entrenamiento ni evaluacion; la trazabilidad tecnica es limitada.
- Al ser un modelo image-to-3D, la calidad de la malla depende fuertemente de la imagen de entrada; no se documentan sesgos especificos.
- Riesgo de geometrias incompletas o incorrectas en objetos con oclusiones, transparencias o superficies poco texturizadas (comportamiento tipico de la categoria, no confirmado en la documentacion).
- La licencia MIT del modelo original permite uso comercial, pero el codificador DINOv3 se distribuye bajo la DINOv3 License de Meta, con condiciones propias que deben revisarse antes de un despliegue comercial.
- No hay informacion sobre idiomas porque la entrada es visual; no aplica soporte multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su funcionamiento.
- Las fechas de creacion y actualizacion del repositorio (diciembre de 2026) deben tratarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Comfy-Org/Direct3D-v3
- Modelo original: https://huggingface.co/wushuang98/Direct3D-V3
- Codificador DINOv3: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Licencia MIT: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/mit.md
