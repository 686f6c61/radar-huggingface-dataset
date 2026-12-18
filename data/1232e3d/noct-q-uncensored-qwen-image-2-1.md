# 1232e3d/Noct-Q-Uncensored-Qwen-Image-2.1

## Resumen

Noct Q es un modelo de generacion de imagenes texto-a-imagen derivado de Qwen/Qwen-Image-2.1 mediante una fusion (merge) de pesos del transformer, publicado por el usuario 1232e3d. Su proposito declarado es eliminar las restricciones de contenido del modelo base para generar desnudos y escenas explicitas sin necesidad de aplicar un LoRA adicional, manteniendo al mismo tiempo la capacidad de renderizar texto legible en carteles y etiquetas y de producir ilustracion anime y pintada.

El modelo se distribuye como un unico archivo safetensors cuantizado en int8 con la tecnica convrot (7,3 GB), pensado para tarjetas graficas de 8 a 12 GB de VRAM y para ejecutarse en ComfyUI 0.37 o superior usando solo nodos del nucleo. No es un modelo autonomo: requiere el codificador de texto Qwen3-VL 8B en int8 y el VAE de Qwen Image 2.1 en bf16, ambos publicados por Comfy-Org.

Su relevancia es acotada pero concreta: cubre el nicho de generacion fotorrealista sin censura sobre la arquitectura Qwen Image 2.1, con una licencia de investigacion que restringe el uso comercial. El repositorio no registra descargas ni likes en el momento de la consulta, y no hay informacion publica sobre el proceso de fusion, el dataset o evaluaciones cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image) derivado de Qwen/Qwen-Image-2.1; pesos del transformer modificados por fusion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; el codificador de texto es Qwen3-VL 8B) |
| Tipos de cuantizacion | int8 (convrot) en el archivo principal; el autor menciona variantes int4, fp8, bf16 y fp16 alojadas en Civitai |
| Idiomas soportados | no disponible (prompts en ingles y chino documentados en la model card) |
| Licencia | qwen-research (Qwen Research License Agreement), solo uso no comercial |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion texto-a-imagen basado en Qwen Image 2.1. El autor declara explicitamente que se trata de un trabajo derivado con pesos del transformer modificados mediante fusion (`base_model_relation: merge`), y remite a un archivo `NOTICE` para los detalles de la modificacion. No se documenta el numero de parametros del transformer, la resolucion nativa de entrenamiento ni la composicion del dataset utilizado para la fusion.

El flujo de inferencia se compone de tres piezas: el transformer cuantizado en int8 con convrot (`NoctQ_V4_int8_convrot.safetensors`, 7,3 GB), el codificador de texto `qwen3vl_8b_int8_convrot.safetensors` y el VAE `qwen_image_2.1_vae_bf16.safetensors`. La configuracion recomendada es de 25 pasos con sampler euler, scheduler simple y CFG 3 usando prompt negativo; con CFG 1 la generacion es aproximadamente el doble de rapida pero se ignora el prompt negativo. La resolucion sugerida es 1024x1536 en vertical. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, ni fases de RLHF o DPO.

## Capacidades

- Generacion de imagenes fotorrealistas texto-a-imagen, con enfasis declarado en cuerpo completo en exteriores, con flash y en escenas nocturnas.
- Generacion de contenido explicito y desnudos sin LoRA adicional; el autor afirma que la version V4 produce escenas con pareja "tres veces mas a menudo" que la V3.
- Renderizado de texto legible en carteles y etiquetas dentro de la imagen.
- Estilo anime e ilustracion pintada.
- Edicion de imagen con los mismos archivos, usando la plantilla de edicion de Qwen Image 2.1 en ComfyUI.
- Interpretacion de prompts en prosa (frases completas tipo pie de foto), no de listas de etiquetas; no requiere palabra activadora.
- Soporte de prompt negativo cuando se usa CFG mayor que 1.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada mas alla del codificador de texto.

## Casos de uso

- Ilustracion editorial para adultos: el modelo genera escenas explicitas sin necesidad de cargar un LoRA, lo que simplifica el pipeline en ComfyUI al reducir el numero de nodos y archivos a gestionar.
- Prototipado rapido de conceptos fotorrealistas: con 25 pasos y CFG 3 en 1024x1536 se obtienen imagenes listas para revision en tarjetas de 8 a 12 GB, adecuado para iterar sobre composicion e iluminacion antes de un render final de mayor calidad.
- Generacion de carteles y rotulos con texto legible: la capacidad de renderizar texto en la imagen permite crear mockups de senalizacion o packaging sin postprocesado tipografico.
- Edicion de imagen dentro de ComfyUI: reutilizando la plantilla de edicion de Qwen Image 2.1, el mismo archivo sirve para modificar imagenes existentes (cambios de vestuario, fondo o iluminacion) en lugar de solo generar desde cero.
- Creacion de ilustracion anime y pintada: el modelo cubre estilos no fotograficos, util para portadas, avatares o material de ambientacion.
- Investigacion sobre alineacion y censura en modelos de difusion: al ser una fusion no censurada de un modelo base con licencia de investigacion, sirve como caso de estudio de como la fusion de pesos altera el comportamiento de rechazo del modelo original.
- Generacion por lotes en equipos de consumo: la cuantizacion int8 convrot y la opcion de CFG 1 (aproximadamente el doble de rapida) permiten ejecutar tandas de imagenes en GPUs de gama media sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas ni comparativas numericas); la unica afirmacion comparativa es cualitativa y se refiere a la frecuencia de generacion de escenas explicitas entre las versiones V3 y V4.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 a 12 GB con el archivo int8 convrot de 7,3 GB, segun el propio autor.
- GPU recomendadas: no se especifican modelos concretos; el rango de 8 a 12 GB cubre tarjetas consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y RTX 4080. No hay datos para A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU consumer: si, en el rango de 8 a 12 GB indicado por el autor.
- Opciones de despliegue: ComfyUI 0.37 o superior con nodos del nucleo (flujo recomendado); el formato diffusion-single-file y el workflow JSON incluido apuntan a ComfyUI como via principal. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de este tipo.
- Latencia y throughput estimados: no disponibles. El autor solo indica que CFG 1 es aproximadamente el doble de rapido que CFG 3, sin cifras absolutas de tiempo por imagen.
- Requisitos adicionales: codificador de texto `qwen3vl_8b_int8_convrot.safetensors` en `models/text_encoders` y VAE `qwen_image_2.1_vae_bf16.safetensors` en `models/vae`; el transformer va en `models/diffusion_models`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Noct Q (V4 int8) | Difusion text-to-image derivada de Qwen Image 2.1 | no disponible | no disponible | sin benchmarks publicados | qwen-research (no comercial) | Hugging Face (0 descargas, 0 likes) y Civitai |
| Qwen/Qwen-Image-2.1 | Difusion text-to-image base | no disponible | no disponible | no disponible en la informacion proporcionada | Qwen Research License Agreement | Hugging Face (modelo base oficial) |
| Noct Q V3 | Version anterior de la misma fusion | no disponible | no disponible | el autor afirma que V4 genera escenas explicitas con pareja tres veces mas a menudo | qwen-research (no comercial) | Hugging Face y Civitai |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores (por ejemplo, familias SDXL o Flux) porque la informacion proporcionada no incluye sus especificaciones ni resultados de benchmarks.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como `nsfw` y `not-for-all-audiences`; genera desnudos y escenas explicitas de forma deliberada, lo que exige controles de acceso y moderacion en cualquier despliegue.
- Licencia restrictiva: se distribuye bajo Qwen Research License Agreement y es "free for non-commercial use only". Cualquier uso comercial requiere autorizacion expresa; ademas, al ser un trabajo derivado con pesos modificados, las obligaciones de la licencia del modelo base se trasladan al usuario.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede producir anatomia incorrecta, manos deformes, texto ilegible o incoherencias entre el prompt y la imagen; no hay evaluaciones publicadas que cuantifiquen esta tasa.
- Sesgos: no se documenta analisis de sesgos demograficos ni de representacion; el entrenamiento del modelo base y de la fusion no esta descrito.
- Idioma: la model card solo documenta prompts en ingles y chino; no hay informacion sobre el rendimiento con prompts en castellano.
- Dependencias externas: el archivo principal no funciona de forma aislada; requiere versiones concretas del codificador de texto y del VAE, y ComfyUI 0.37 o superior, lo que limita la portabilidad a otros entornos.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes, sin historial de versiones en Hugging Face (creado y actualizado en la misma fecha); la documentacion de la fusion, el `NOTICE` y las variantes int4, fp8, bf16 y fp16 estan fuera de Hugging Face, en Civitai.
- Sin datos de entrenamiento: no se especifica el dataset, el numero de pasos de fusion ni el metodo exacto, lo que impide reproducir el modelo o auditar sus cambios respecto al base.
- Sin benchmarks: no existen metricas publicadas que permitan verificar las afirmaciones cualitativas del autor sobre calidad fotorrealista o legibilidad de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1232e3d/Noct-Q-Uncensored-Qwen-Image-2.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Galeria, prompts y variantes int4, fp8, bf16 y fp16 en Civitai: https://civitai.com/models/2958896
- Codificador de texto (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/text_encoders/qwen3vl_8b_int8_convrot.safetensors
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/vae/qwen_image_2.1_vae_bf16.safetensors
- Licencia (enlace declarado en la model card): https://huggingface.co/Noctaluna/Noct-Q-Uncensored-Qwen-Image-2.1/blob/main/LICENSE
