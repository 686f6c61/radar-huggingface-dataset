# Comfy-Org/MiniMax-H3-Image

## Resumen

MiniMax-H3-Image es un modelo de difusion texto-a-imagen desarrollado por MiniMax y reempaquetado por Comfy-Org para su uso directo en ComfyUI. Este repositorio no contiene el modelo original, sino los pesos convertidos al formato de archivo unico que consume el nodo de difusion de ComfyUI, junto con los codificadores de texto y el VAE necesarios para completar el pipeline. El modelo base es `MiniMaxAI/MiniMax-H3-Image`, y existe un repositorio complementario de prompt enhancer (`MiniMaxAI/MiniMax-H3-Image-PE`) que aporta un modelo Qwen afinado para reescribir prompts antes de la generacion.

La relevancia practica del repositorio radica en que elimina la friccion de integracion: los archivos ya estan podados y cuantizados en cuatro variantes (bf16, int8 con convrot, nvfp4 y w4a8), de modo que el usuario elige el equilibrio entre fidelidad y huella de VRAM sin tener que convertir pesos. El repo pesa 172,8 GB e incluye tambien codificadores de texto Qwen en varias cuantizaciones, lo que refleja un pipeline completo de generacion y edicion de imagenes.

No se dispone de informacion publica en esta ficha sobre el numero de parametros del difusor, la longitud de contexto textual soportada ni los idiomas, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusion (diffusion-single-file) para texto-a-imagen; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8 (convrot), nvfp4, w4a8 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement |
| Formato de pesos | safetensors (archivo unico para ComfyUI) |

## Arquitectura y entrenamiento

El repositorio es un reempaquetado para ComfyUI del modelo MiniMax-H3-Image, un difusor texto-a-imagen. La model card no describe la arquitectura interna (tipo de backbone, mecanismo de atencion, uso de transformers o hibridos), el volumen de datos de entrenamiento ni si hubo etapas de alineacion como RLHF o DPO. Lo que si se documenta es la estructura del pipeline: un difusor principal, un VAE en fp16 y varios codificadores de texto basados en la familia Qwen (Qwen3.5 de 9B en w4a8, Qwen3-VL de 32B en int8 convrot y nvfp4 AWQ, y un Qwen3.8 de 27B especifico del prompt enhancer).

La innovacion operativa destacable es la disponibilidad de pesos podados y cuantizados de fabrica en cuatro precisiones, incluida nvfp4, orientada a GPUs Blackwell, y w4a8, que reduce el peso del difusor manteniendo activaciones en 8 bits. El repositorio incluye ademas flujos de trabajo oficiales para edicion de imagen, texto-a-imagen y character swap, lo que sugiere que el modelo soporta tanto generacion pura como edicion condicionada por imagen de referencia.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Edicion de imagen guiada por prompt, segun el workflow oficial "Image Edit".
- Intercambio de personajes (character swap) manteniendo la identidad del sujeto, segun el workflow oficial.
- Mejora de prompts mediante un modelo dedicado (prompt enhancer) con system prompts oficiales para T2I.
- Soporte de multiples codificadores de texto de la familia Qwen, incluido un modelo vision-lenguaje (Qwen3-VL 32B), lo que sugiere capacidad de condicionamiento multimodal en el pipeline.
- Integracion nativa con ComfyUI mediante archivos de difusion de formato unico.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por tratarse de un modelo generativo de imagenes.

## Casos de uso

- Generacion de ilustraciones para articulos y documentacion tecnica: el workflow T2I permite producir imagenes coherentes con descripciones detalladas, y el prompt enhancer reescribe la entrada para mejorar la fidelidad del resultado.
- Edicion de imagenes en produccion editorial: el workflow "Image Edit" permite modificar una imagen existente mediante instrucciones en lenguaje natural, util para retoques sin salir de ComfyUI.
- Creacion de personajes consistentes en series de contenido: el workflow "Character Swap" sustituye la identidad de un personaje manteniendo composicion y estilo, adecuado para comics, storyboards o campanas.
- Prototipado rapido de conceptos visuales en estudios de diseno: con la variante nvfp4 o w4a8 se reduce la VRAM necesaria, lo que permite iterar en estaciones de trabajo con GPUs de gama alta consumer.
- Generacion de material grafico para videojuegos indie: assets de concepto, iconos y variaciones de personaje a partir de prompts, integrados en un pipeline de ComfyUI con nodos de postproceso.
- Automatizacion de contenido para marketing: generacion por lotes de variantes de una imagen base usando el mismo pipeline y el prompt enhancer para mantener calidad consistente entre ejecuciones.
- Investigacion en difusion: al ofrecer pesos en bf16, int8, nvfp4 y w4a8 del mismo modelo, sirve para estudiar el impacto de la cuantizacion en la calidad visual con una base controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repo completo ocupa 172,8 GB, pero ese tamano incluye todas las variantes de difusor, codificadores y VAE; la huella real depende de la variante elegida.
- Variante bf16: mayor fidelidad y mayor consumo de VRAM; requiere GPUs de datacenter o workstation (A100, H100, L40S) o GPUs consumer de gama alta con suficiente memoria.
- Variante int8 (convrot): compromiso entre calidad y memoria, apta para GPUs con soporte de kernels int8.
- Variante nvfp4: pensada para GPUs Blackwell con soporte nativo de FP4; en arquitecturas anteriores puede no ser utilizable.
- Variante w4a8: la mas ligera de las documentadas, orientada a reducir el peso del difusor y facilitar el despliegue en GPUs consumer.
- Codificadores de texto: Qwen3.5 9B (w4a8), Qwen3-VL 32B (int8 y nvfp4) y Qwen3.8 27B para el prompt enhancer; el codificador de 32B es el que mas VRAM exige y condiciona el requisito total del pipeline.
- Opciones de despliegue: ComfyUI es el entorno soportado de forma nativa; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria, por lo que no es posible establecer una comparacion rigurosa sin inventar cifras.

## Limitaciones y advertencias

- La licencia `minimax-h3-image-community-license-agreement` es distinta de la licencia del MiniMax H3 original y exige autorizacion previa por escrito de MiniMax si los ingresos anualizados del usuario o sus afiliados superan 1 millon de USD, o si se ofrece un servicio alojado a terceros.
- El uso comercial por encima de ese umbral o como servicio gestionado requiere solicitud a traves de https://platform.minimax.io/license.
- No se documentan sesgos conocidos del modelo ni evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion visual: como todo difusor texto-a-imagen, puede generar detalles incoherentes, anatomia incorrecta o texto ilegible en las imagenes; no hay datos publicados de tasas de error.
- No se dispone de informacion sobre idiomas soportados ni sobre el comportamiento del codificador de texto con prompts en castellano.
- Las variantes nvfp4 requieren hardware Blackwell; usarlas en GPUs sin soporte FP4 puede degradar el rendimiento o impedir la ejecucion.
- El tamano del repositorio (172,8 GB) implica un coste de almacenamiento y descarga considerable; conviene descargar solo los archivos de la variante elegida.
- El prompt enhancer es un componente separado; omitirlo puede reducir la calidad de los resultados, segun la recomendacion del autor.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Modelo original: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Prompt enhancer: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image-PE
- System prompts oficiales para T2I: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image-PE/tree/main/prompt
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Solicitud de licencia comercial: https://platform.minimax.io/license
- Workflow Image Edit: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_minimax_h3_image_edit.json
- Workflow Text to Image: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_minimax_h3_image_t2i.json
- Workflow Character Swap: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_minimax_h3_image_character_swap.json
