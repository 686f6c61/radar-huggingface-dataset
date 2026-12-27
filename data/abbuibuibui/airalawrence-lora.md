# abbuibuibui/AiraLawrence-Lora

## Resumen
AiraLawrence-Lora es un LoRA de personaje no oficial de Aira Lawrence, personaje de la obra *Hazure Skill: Kinomi Master*, desarrollado por el usuario abbuibuibui y publicado en Hugging Face. El adaptador se entrena sobre la base AutismMix Pony, una variante de Stable Diffusion XL (SDXL) orientada a estilos anime, y sirve para reproducir de forma consistente la identidad visual del personaje (bob lavanda, ojos verdes) en tareas de generacion de imagenes texto-a-imagen.

El repositorio contiene unicamente la linea AutismMix Pony, con pesos en la subcarpeta `autism_pony/`. El archivo recomendado es `aira_lawrence-000006.safetensors` (epoch E6), de aproximadamente 456 MB, un LoRA de rango 64 y alpha 32 entrenado con 61 imagenes fijas, 2 repeticiones y 7 epochs. El repositorio completo ocupa 3,2 GB.

Es relevante para desarrolladores y creadores que necesiten integrar un personaje concreto en flujos de generacion de imagen con difusion, ya sea mediante la libreria `diffusers` o en interfaces como ComfyUI y Automatic1111, con soporte declarado para texto en ingles y chino. Se trata de un derivado hecho por fans, sin caracter oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre SDXL / AutismMix Pony (modelo de difusion) |
| Parametros totales | No disponible (peso del archivo E6: 456 527 404 bytes; rango 64, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen texto-a-imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, chino |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (LoRA) |
| Libreria | diffusers |
| Tamano del repositorio | 3,2 GB |
| Epoch recomendado | E6 (`aira_lawrence-000006.safetensors`) a escala 1.0 |
| SHA-256 de E6 | 5bb022da7e14df6970983acca4205d815f921b96a7e0e53694d6575e36f5b92e |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA aplicado sobre AutismMix Pony, una comprobacion de SDXL especializada en ilustracion anime con etiquetado de calidad estilo Pony (`score_9`, `score_8_up`, `score_7_up`). El LoRA se entrena con rango 64 y alpha 32, lo que condiciona la magnitud de la actualizacion sobre las matrices del modelo base. El conjunto de entrenamiento consta de 61 imagenes fijas, con 2 repeticiones por imagen y 7 epochs, lo que se traduce en 322 pasos de optimizacion.

Las captions de entrenamiento son prosa en lenguaje natural y describen la indumentaria sin token de outfit dedicado; la identidad del personaje se invoca con el token `aira_lawrence`, acompanado por los descriptores `lavender bob, green eyes`. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo de lenguaje. Las imagenes de muestra se generaron con AutismMix Confetti a 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades
- Generacion de imagenes texto-a-imagen con identidad coherente del personaje Aira Lawrence en el modelo base AutismMix Pony.
- Reproduccion de atributos fijos del personaje: bob lavanda y ojos verdes, con variaciones de vestuario (boina roja, abrigo blanco, capa rosa) especificadas en el prompt.
- Control de escena mediante prompts en lenguaje natural: planos (medium shot), expresiones (sonrisa, ojos cerrados) y poses (peeking, eating, fists).
- Compatibilidad con prompts negativos Pony para filtrar estilos indeseados (`source_pony`, `source_furry`, rasgos de otros personajes).
- Integracion con `diffusers` y, por formato safetensors, con interfaces de difusion habituales (ComfyUI, Automatic1111/Forge) cuando se combina con el checkpoint base correcto.
- Soporte declarado de idioma ingles y chino en la metadata del repositorio.
- No dispone de tool calling, razonamiento multi-paso, vision, audio ni modo de razonamiento, por ser un adaptador de difusion.

## Casos de uso
- Ilustracion de fan art: aplicar el LoRA a escala 1.0 sobre AutismMix Pony con el prompt de disparo para obtener representaciones consistentes del personaje con el outfit descrito.
- Generacion de hojas de personaje: producir variaciones controladas de expresion y plano (sonrisa, mirada, plano medio) manteniendo el rostro y el pelo, util para referencias de diseno.
- Creacion de assets para proyectos derivados de *Hazure Skill: Kinomi Master*: escenas y poses para fan comics o material promocional hecho por fans.
- Integracion en pipelines de difusion automaticos: cargar el safetensors en `diffusers` con `PeftModel`/`load_lora_weights` y generar lotes por lotes desde scripts en Python.
- Flujos en ComfyUI o Automatic1111: encadenar el LoRA con controladores de composicion (ControlNet, IP-Adapter) para encuadrar al personaje en escenas especificas.
- Prototipado de estilos para la comunidad Pony: comparar E1-E6 y E7 en una misma semilla para evaluar fidelidad y sobreajuste antes de elegir version.
- Generacion de material en entornos con prompts en ingles o chino: aprovechar el soporte declarado de ambos idiomas para descripciones y variantes de la ficha.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye cuatro imagenes de muestra del epoch E6 sin matriz de evaluacion completa.

## Requisitos de hardware
- El LoRA es un adaptador de ~456 MB; el consumo de VRAM lo determina principalmente el checkpoint base AutismMix Pony (SDXL), no el adaptador.
- SDXL en precision fp16 requiere del orden de 8-12 GB de VRAM para resoluciones de 832x1216, aunque no se proporciona una medicion concreta en la informacion disponible.
- Cabe en GPU de consumo como RTX 3090, RTX 4070 Ti, RTX 4080 y RTX 4090; en tarjetas de 8 GB puede ser necesario cuantizar o usar offload.
- GPU de centro de datos (A100, H100) sobran para tareas de generacion por lotes, aunque no son necesarias.
- Despliegue: `diffusers` (con `PeftModel`/`load_lora_weights`), ComfyUI, Automatic1111/Forge y otros frontends que carguen LoRA safetensors sobre SDXL.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Aviso del autor: no cargar estos pesos en Illustrious ni en MOSS; el repositorio solo contiene pesos para la linea AutismMix Pony.

## Comparativa con modelos similares

| Modelo | Base | Tamano del adaptador | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AiraLawrence-Lora (este) | AutismMix Pony (SDXL) | ~456 MB (E6) | SDXL, ejemplos a 832x1216 | Sin benchmarks; 4 imagenes de muestra | CreativeML OpenRAIL-M | Hugging Face, repositorio publico |
| Otros LoRA de personaje Pony | AutismMix Pony / Pony Diffusion | No disponible | SDXL | No disponible | Habitualmente OpenRAIL-M o similar | Hugging Face / Civitai |
| LoRA de personaje sobre SDXL base | SDXL | No disponible | SDXL | No disponible | CreativeML OpenRAIL-M | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables concretos identificados en la informacion proporcionada.

## Limitaciones y advertencias
- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra pertenecen a sus titulares.
- El repositorio solo contiene la linea AutismMix Pony; los archivos para WAI/Illustrious y MOSS-Image aun no estan disponibles y no deben cargarse estos pesos en esas bases.
- El archivo sin numerar `autism_pony/aira_lawrence.safetensors` es E7 y no es el recomendado; el autor recomienda E6 a escala 1.0.
- Al ser un LoRA entrenado con 61 imagenes, existe riesgo de sobreajuste y de reproducir poses o composiciones del dataset de entrenamiento; se recomienda variar prompts y semillas.
- No hay evaluacion sistematica publicada (solo 4 imagenes de muestra), por lo que la fidelidad y la generalizacion a escenas complejas no estan verificadas.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (clausulas de uso aceptable del modelo base); conviene revisarlas antes de cualquier uso comercial.
- Posibles sesgos heredados del checkpoint base y de los dataset de anime de la comunidad Pony.
- No apto para tareas de texto, codigo o razonamiento; su unica funcion es la generacion de imagen con difusion.
- La generacion de imagenes puede producir artefactos en manos, texto dentro de la imagen y detalles del vestuario si el prompt no describe la indumentaria de forma explicita.

## Enlaces
- Hugging Face: https://huggingface.co/abbuibuibui/AiraLawrence-Lora
- README en chino: https://huggingface.co/abbuibuibui/AiraLawrence-Lora/blob/main/README_zh.md
- Carpeta de pesos AutismMix Pony: https://huggingface.co/abbuibuibui/AiraLawrence-Lora/tree/main/autism_pony
- Archivo recomendado (E6): https://huggingface.co/abbuibuibui/AiraLawrence-Lora/blob/main/autism_pony/aira_lawrence-000006.safetensors
- Imagenes de muestra: https://huggingface.co/abbuibuibui/AiraLawrence-Lora/tree/main/showcase_autism_pony
