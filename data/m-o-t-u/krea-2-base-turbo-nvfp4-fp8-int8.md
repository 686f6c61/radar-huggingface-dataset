# m-o-t-u/Krea-2-Base-Turbo-NVFP4-FP8-INT8

## Resumen

Krea 2 Base Turbo NVFP4/FP8/INT8 es un paquete de pesos cuantizados del modelo generativo de imagenes Krea 2, desarrollado originalmente por Krea.ai y distribuido en este repositorio por el usuario m-o-t-u bajo el identificador `m-o-t-u/Krea-2-Base-Turbo-NVFP4-FP8-INT8`. No se trata de un modelo de lenguaje ni de un transformer autoregresivo de texto: es un modelo de difusion para sintesis de imagenes, empaquetado en cinco formatos de cuantizacion (FP8 Tensorwise, MXFP8, NVFP4, INT8 Row-wise e INT8 con ConvRot) para las variantes Base y Turbo. El repositorio ocupa 82,7 GB y esta pensado para su uso directo en ComfyUI.

La relevancia de esta publicacion es practica: ofrece versiones comprimidas del checkpoint original para que pueda ejecutarse en GPU de consumo de las familias RTX 30xx, 40xx y 50xx, con recomendaciones de formato segun la generacion de tarjeta grafica. La variante Turbo esta destilada para generar imagenes de alta calidad en 8 pasos con CFG desactivado, mientras que la variante Base (Raw) es el checkpoint sin destilar, orientado a entrenamiento de LoRAs y ajuste fino.

No se dispone de informacion sobre el numero de parametros del modelo original, la longitud de contexto (concepto no aplicable a un modelo de difusion de imagen) ni los idiomas soportados por el text encoder, mas alla de que requiere Qwen3-VL 4B como codificador de texto y un VAE compartido con Anima y Qwen-Image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de imagenes (perfil de conversion `flux2` en ctq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); resolucion de 1024-2048 px en Turbo y hasta 1024 px en Raw |
| Tipos de cuantizacion | FP8 Tensorwise, MXFP8, NVFP4, INT8 Row-wise, INT8 + ConvRot |
| Idiomas soportados | no disponible (depende del text encoder Qwen3-VL 4B) |
| Licencia | Krea 2 Community License Agreement v.1 (22 de junio de 2026) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Krea 2, un generador de imagenes por difusion desarrollado por Krea.ai. Se distribuye en dos variantes: Base (Raw), el checkpoint sin destilar, descrito como diverso y maleable, adecuado para entrenamiento de LoRAs y ajuste fino; y Turbo, un checkpoint destilado en 8 pasos optimizado para generacion rapida y de alta calidad en resoluciones de 1k a 2k. La conversion se realizo con la herramienta `silveroxides/convert_to_quant` (CLI `ctq`) usando el perfil `flux2`, con redondeo simple (round-to-nearest, sin learned rounding), metadatos compatibles con ComfyUI, informacion de cuantizacion embebida en el archivo y modo de bajo consumo de memoria durante la conversion. Las variantes ConvRot aplican ademas una rotacion de Hadamard antes de la cuantizacion para reducir valores atipicos y mejorar la precision.

El modelo requiere un codificador de texto externo, Qwen3-VL 4B, que debe cargarse en el nodo CLIPLoader de ComfyUI con el tipo `krea2`, y un VAE compartido con Anima y Qwen-Image (`qwen_image_vae.safetensors`). No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales, en resoluciones de 1024 a 2048 px con la variante Turbo y hasta 1024 px con la variante Raw.
- Generacion rapida en 8 pasos con CFG desactivado (Turbo), pensada para iteracion agil.
- Generacion de mayor fidelidad en 52 pasos con CFG 3.5 (Raw), a costa de mayor latencia.
- Soporte de LoRAs entrenados sobre el modelo Base, que segun el autor transfieren bien a Turbo para inferencia.
- Ejecucion nativa en ComfyUI mediante el nodo estandar de carga de modelos de difusion, con soporte de INT8 en cualquier GPU RTX 30xx, 40xx o 50xx.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio; el uso previsto es exclusivamente generacion de imagenes.

## Casos de uso

- Generacion de ilustraciones y arte conceptual: con la variante Turbo en 8 pasos y CFG 0.0 se pueden producir imagenes de 1024-2048 px de forma rapida, lo que encaja en flujos de exploracion visual donde se prueban muchas variantes por sesion.
- Prototipado de assets para videojuegos: el modelo Base permite entrenar LoRAs con un estilo o una IP concreta y luego usar Turbo para generar variaciones a velocidad de produccion.
- Creacion de contenido para redes sociales: el paquete incluye formatos optimizados para RTX 30xx (INT8 ConvRot), 40xx (FP8) y 50xx (NVFP4/MXFP8), de modo que un creador con una sola GPU de consumo puede integrar el modelo en su pipeline de ComfyUI.
- Ajuste fino con LoRA sobre el checkpoint Raw: al ser el modelo sin destilar, es el punto de partida recomendado para entrenar adaptadores personalizados que despues se aplican sobre Turbo en inferencia.
- Automatizacion de generacion por lotes en ComfyUI: los metadatos de cuantizacion embebidos y la compatibilidad con el nodo de carga estandar permiten encadenar el modelo en flujos de trabajo automatizados con otros nodos personalizados.
- Despliegue en estaciones de trabajo con GPU Blackwell: la variante NVFP4 esta disenada especificamente para RTX 50xx, lo que permite aprovechar el formato de 4 bits en hardware que lo soporta nativamente para reducir el uso de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que INT8 funciona en cualquier RTX 30xx, 40xx o 50xx, FP8 se recomienda para RTX 40xx y NVFP4/MXFP8 para RTX 50xx Blackwell.
- GPU recomendadas por formato: RTX 30xx con INT8 ConvRot (mejor calidad) o INT8 (mas rapido); RTX 40xx con FP8 Tensorwise; RTX 50xx Blackwell con NVFP4, MXFP8 o FP8 a eleccion.
- Cabe en GPU de consumo: si, segun el autor, en tarjetas RTX 30xx, 40xx y 50xx; no se especifica el minimo de VRAM necesario.
- Opciones de despliegue: ComfyUI con soporte de `comfy_quant`; se recomienda instalar los nodos de Bob Johnson (`ComfyUI-INT8-Fast`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; solo se indica que Turbo genera en 8 pasos y Raw en 52 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 (este paquete) | Difusion de imagen, cuantizado | no disponible | 1024-2048 px (Turbo) | Krea 2 Community License v.1 | Hugging Face, ComfyUI |
| Qwen-Image | Difusion de imagen | no disponible en la informacion | no disponible | no disponible | Hugging Face (comparte VAE) |
| Anima | Difusion de imagen | no disponible en la informacion | no disponible | no disponible | Hugging Face (comparte VAE) |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria; la comparativa se limita a los modelos mencionados en la propia model card como relacionados por el VAE compartido.

## Limitaciones y advertencias

- Licencia restrictiva: gratuita para uso personal y comercial solo por debajo de 1 millon de USD de ingresos anuales; por encima se requiere una licencia Enterprise de Krea.
- Las obras derivadas, incluidas estas cuantizaciones, deben distribuirse bajo la misma licencia con atribucion y el nombre debe comenzar por "Krea".
- Se exige filtrado de contenido en aplicaciones desplegadas.
- El modelo es de generacion de imagenes, no de texto: no admite tool calling, agentes ni razonamiento multi-paso.
- La cuantizacion INT8 con ConvRot no esta soportada por ComfyUI en el momento de la publicacion; solo los INT8 regulares funcionan con los nodos de carga estandar.
- Requiere actualizar ComfyUI y disponer de una build con soporte de `comfy_quant`; sin ello, los pesos no se cargan correctamente.
- Depende de dos artefactos externos (text encoder Qwen3-VL 4B y VAE `qwen_image_vae.safetensors`) que deben descargarse por separado.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo generativo de imagen, existe riesgo de sesgos en el contenido generado y de reproduccion de estilos protegidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor del paquete (m-o-t-u) no coincide con el autor de la model card original (Winnougan), lo que conviene verificar antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m-o-t-u/Krea-2-Base-Turbo-NVFP4-FP8-INT8
- Modelo original: https://huggingface.co/krea-community/krea-2
- Krea.ai: https://krea.ai
- Licencia: https://krea.ai/krea-2-licensing
- Herramienta de conversion: https://github.com/silveroxides/convert_to_quant
- Nodos ComfyUI INT8: https://github.com/BobJohnson24/ComfyUI-INT8-Fast
- Text encoder Qwen3-VL 4B: https://huggingface.co/Comfy-Org/Qwen3-VL/blob/main/text_encoders/qwen3vl_4b_fp8_scaled.safetensors
- VAE: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/blob/main/split_files/vae/qwen_image_vae.safetensors
- Perfil del cuantizador: https://huggingface.co/Winnougan
- Discord: https://discord.gg/CJv5wceJaN
- Ko-fi: https://ko-fi.com/winnougan
- YouTube: https://www.youtube.com/@Winnougan
