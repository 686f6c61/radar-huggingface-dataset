# ausboss/Qwen-Image-2.1-Outpaint-LoRA

## Resumen

Qwen Image 2.1 Outpaint LoRA es un adaptador de bajo rango (LoRA) desarrollado por ausboss para el modelo de difusion de imagenes Qwen/Qwen-Image-2.1. Su funcion es el outpainting o uncrop: extender una imagen existente en cualquier direccion (un lado, dos, una esquina, tres o los cuatro) rellenando de forma coherente el area nueva a partir de un lienzo ampliado con gris plano `#808080`. El modelo base es un difusion transformer de Qwen, y el LoRA se aplica sobre sus pesos con formato de claves de ComfyUI.

El adaptador resuelve un problema concreto del modelo base: sin el LoRA, Qwen Image 2.1 tiende a reencuadrar, reescalar o recomponer la imagen original en lugar de mantenerla fija, lo que provoca costuras visibles y elementos duplicados al pegar de vuelta los pixeles originales. Con el LoRA, la imagen conocida permanece registrada a nivel de pixel, lo que permite un stitch limpio y una continuacion de la escena sin cortes.

Se distribuye en dos versiones (v1, paso 1500, y v2, paso 2000), ambas de rango 32 y formato safetensors, con un repositorio de 0,6 GB. La licencia es la qwen-research-license, lo que restringe el uso comercial segun los terminos del modelo base. Es relevante para flujos de trabajo de edicion de imagen en ComfyUI que necesiten ampliar fotografias, corregir encuadres o preparar lienzos para impresion sin perder el contenido original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusion transformer Qwen Image 2.1 |
| Parametros totales | no disponible (adaptador de rango 32; repo de 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible para el LoRA; el modelo base se usa en INT8 segun la model card |
| Idiomas soportados | no disponibles (el prompt de entrenamiento esta en ingles) |
| Licencia | qwen-research-license |
| Formato de pesos | safetensors (formato de claves de ComfyUI, `diffusion_model.transformer_blocks.*`) |

## Arquitectura y entrenamiento

El LoRA se entrena sobre Qwen/Qwen-Image-2.1, un modelo de difusion para generacion y edicion de imagenes, con un adaptador de rango 32 que cubre los 384 tensores del transformer y carga sobre los pesos oficiales de Comfy-Org. El entrenamiento se realizo con ai-toolkit, segun las etiquetas de la model card, y las captions de entrenamiento describian la imagen completa, no solo la zona a rellenar. El procedimiento de inferencia consiste en ampliar la imagen con gris plano `#808080`, pasar el lienzo como referencia al codificador de Qwen Image 2.1 y dejar que el LoRA rellene el gris con una continuacion de la escena.

La version v1 (paso 1500) se entreno a aproximadamente 1 MP y vio mas zoom-outs extremos; la v2 (paso 2000) se entreno a 1-2 MP sobre un conjunto con abundancia de personas y moda, y rinde algo mejor en extensiones pequenas y medianas. Se incluyen checkpoints intermedios en el paso 500 (ya corrige el encuadre, con rellenos mas planos) y en el paso 1250 (practicamente identico a v1). No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Outpainting en cualquier direccion: un lado, dos lados, una esquina, tres lados o los cuatro, asi como una imagen pequena sobre un lienzo grande vacio.
- Mantenimiento de la imagen original en su posicion exacta (registro a nivel de pixel), lo que permite pegar de vuelta los pixeles originales sin costuras visibles.
- Relleno de areas grises con continuacion coherente de la escena, incluyendo personas, ropa y entornos.
- Manejo de bordes diagonales: funciona con imagenes rotadas o inclinadas que dejan cunas grises en las esquinas.
- Integracion con ComfyUI mediante flujos predefinidos y nodos especificos (Text Encode Qwen Image 2.1, KSampler, VAE Decode, Stitch Inpaint).
- Generacion automatica de descripcion de escena mediante el encoder Qwen3-VL 8B en ComfyUI (Text Generate).
- No soporta tool calling ni agentes: es un adaptador de difusion de imagen, no un modelo de lenguaje.

## Casos de uso

- Ampliacion de fotografias para impresion: se parte de una imagen con recorte ajustado, se amplia el lienzo con gris `#808080` y el LoRA rellena los margenes con la continuacion de la escena, permitiendo obtener una relacion de aspecto apta para impresion sin recortar contenido original.
- Correccion de encuadres en postproduccion: fotografias con sujetos descentrados o cortes incomodos se reencuadran ampliando el lienzo por el lado necesario, manteniendo el sujeto y los pixeles originales intactos gracias al registro de la imagen.
- Preparacion de lienzos para composicion grafica: se coloca una imagen pequena sobre un lienzo grande y el LoRA genera el entorno que la rodea, util para maquetas, carteles o presentaciones.
- Restauracion de bordes en digitalizaciones: imagenes escaneadas con margenes irregulares o recortes parciales se completan en los bordes con contenido coherente, usando el checkpoint v1 para extensiones grandes.
- Enderezado de imagenes inclinadas: tras rotar una foto con el nodo Image Crop + Rotate + Pad, el LoRA rellena las cunas grises de las esquinas, segun los datos de la model card con 0 desplazamientos en 12 renders frente a 12 de 12 sin LoRA.
- Generacion de variantes de formato: a partir de una misma imagen se generan versiones cuadradas, verticales y horizontales ampliando el lienzo en cada direccion, util para catalogos de producto o redes sociales.
- Edicion asistida en ComfyUI: integracion en pipelines de image-to-image donde se necesita conservar la imagen fuente y solo extender el entorno, con prompt de instruccion fijo y descripcion de escena opcional generada por Qwen3-VL 8B.

## Benchmarks y rendimiento

Datos publicados en la model card sobre imagenes no vistas, renderizadas en ComfyUI con el modelo INT8, 25 pasos, CFG 1 y semilla 42:

| Metrica (imagenes no vistas) | Sin LoRA | v1 | v2 |
|---|---|---|---|
| Recortes sutiles (~75 % conservado): imagen fija, PSNR | 16,4 dB | 34,6 dB | 34,7 dB |
| Recortes sutiles: error de relleno (menor es mejor) | 16,3 | 10,5 | 10,2 |
| Recortes grandes (36-50 % conservado): imagen fija, PSNR | 25,5 dB | 33,9 dB | 34,0 dB |
| Recortes grandes: error de relleno (menor es mejor) | 29,8 | 27,0 | 27,2 |

| Metrica (12 imagenes reservadas) | Qwen 2.1 base | + LoRA 500 | + LoRA 1250 | + LoRA 1500 |
|---|---|---|---|---|
| Gris sin rellenar | 9,1 % | 1,1 % | 1,0 % | 0,9 % |
| PSNR del area conservada | 23,6 dB | 33,6 dB | 33,6 dB | 33,5 dB |
| Salto medio de color en la costura | +2,2 | -0,8 | -0,7 | -0,6 |

| Imagenes rotadas 17 grados | Sin LoRA | v1 | v2 |
|---|---|---|---|
| Renders con desplazamiento > 2 px en bordes inclinados | 12 / 12 | 0 / 12 | 0 / 12 |
| Desplazamiento maximo | 95 px | 0 px | 0 px |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un modelo de imagen.

## Requisitos de hardware

- El LoRA en si ocupa 0,6 GB en disco; los requisitos reales vienen del modelo base Qwen Image 2.1, que debe cargarse completo.
- La model card menciona el uso del modelo base en INT8 en ComfyUI; no se especifica la VRAM exacta necesaria.
- No se indican GPU recomendadas ni umbrales de VRAM en la informacion disponible.
- Despliegue: ComfyUI con los nodos Text Encode Qwen Image 2.1, KSampler, VAE Decode y Stitch Inpaint; se mencionan flujos predefinidos en Civitai. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen en este formato).
- Latencia y throughput: no disponibles; la model card solo indica 25 pasos de muestreo con euler/simple y CFG 1.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen Image 2.1 Outpaint LoRA (este) | LoRA de outpainting sobre Qwen Image 2.1 | rango 32, 0,6 GB | no aplica | qwen-research-license | Hugging Face, workflows en Civitai |
| Qwen Image 2.1 (base) | Difusion transformer de imagen | no disponible | no aplica | qwen-research-license | Hugging Face, Comfy-Org |
| Alternativas de outpainting para FLUX o SDXL | LoRA o modelos especializados | no disponible | no aplica | variable | no disponible |

No se dispone de datos de rendimiento comparables de otras alternativas de outpainting en la informacion proporcionada.

## Limitaciones y advertencias

- El LoRA no fue entrenado con bordes diagonales de forma explicita, aunque la model card indica que los maneja; su rendimiento en angulos extremos no esta cuantificado.
- El prompt de instruccion es obligatorio y debe colocarse primero; sin el, el comportamiento no esta garantizado.
- No se debe fijar el area conocida con Set Latent Noise Mask en Qwen 2.1: dibuja un rectangulo visible en la costura.
- La metrica de "gris sin rellenar" cuenta cualquier gris medio plano, por lo que pavimento o cielo gris pueden leerse como un pequeno porcentaje de error.
- Riesgo de duplicacion de personas o elementos si el LoRA no esta activo o si la extension es muy grande.
- Licencia qwen-research-license: restringe el uso comercial; es necesario revisar los terminos del modelo base antes de desplegar en produccion.
- El modelo base puede reencuadrar o reescalar la imagen sin el LoRA, lo que rompe el stitch; verificar que la fila del LoRA este activa en ComfyUI.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue del prompt.
- La v2 esta orientada a personas y moda; para zoom-outs extremos puede ser preferible la v1.

## Enlaces

- Hugging Face: https://huggingface.co/ausboss/Qwen-Image-2.1-Outpaint-LoRA
- Workflow ComfyUI Outpaint en Civitai: https://civitai.com/models/2964810
- Workflow ComfyUI Rotate + Outpaint en Civitai: https://civitai.com/models/2966883
- LoRA en Civitai: https://civitai.com/models/2967375
- Video de YouTube: https://youtu.be/GociGWQQDSs
- Canal de YouTube: https://www.youtube.com/@ausbossdev
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
