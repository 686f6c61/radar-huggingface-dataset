# hanzogak/Moss-Comradeship

## Resumen

Moss-Comradeship es un conjunto de variantes de modelos de difusion para generacion de imagenes de texto (text-to-image) publicado por el usuario hanzogak en Hugging Face. Esta orientado a la generacion de imagenes de estilo anime y se ha creado principalmente mediante tecnicas de model merging a partir de varios modelos base de la familia MOSS-Image (OpenMOSS-Team) junto con derivados como duongve/MossYume, akhaliq/MOSS-Image-SFT-4-steps y lodestones/MOSS-Image-Base-8-steps-dmd. El autor lo presenta como un trabajo de "vibe coding", es decir, ajustes y fusiones realizadas de forma empirica para mejorar el conocimiento de personajes de anime.

El repositorio agrupa multiples subvariantes: v1T1, v1T2, v1T2 Lite, v1T3, v1T3 Lite, v1T4, v1T5 y versiones "H" de tipo turbo (v1T1H, v1T2H, v1T3 LiteH, v1T5H), obtenidas fusionando dos Turbo LoRAs. Las variantes v1T2 se construyen mediante formula de diferencias de pesos ((MOSS-Image-SFT - MOSS-Image-Base) x -1 + v1T1) y las versiones Lite usan Karcher-merge a ratio 5:5.

Su relevancia es limitada y practica: es un explorador de merges para la comunidad de anime en ComfyUI, no un modelo con benchmarks publicados. El repositorio pesa 171,4 GB, lo que sugiere que contiene multiples checkpoints de gran tamano, y tiene un historial minimo (0 descargas, 1 like) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para text-to-image (no se detalla la familia concreta en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (no aplica a un modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (los custom nodes ComfyUI-MossYume-PromptWeight son GPLv3) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla de clasificarlo como un modelo text-to-image de la familia MOSS-Image. No se especifica si emplea UNet, DiT o un transformador de difusion multimodal, ni el numero de parametros, capas o dimensiones de embedding.

El proceso de construccion documentado es de fusion de pesos (model merging), no de entrenamiento desde cero. Se combinan al menos cinco modelos base: duongve/MossYume, OpenMOSS-Team/MOSS-Image-Base, OpenMOSS-Team/MOSS-Image-SFT, lodestones/MOSS-Image-Base-8-steps-dmd y akhaliq/MOSS-Image-SFT-4-steps. Las variantes se obtienen mediante:

- Modificacion de MossYume_v02 mediante "vibe coding" para v1T1.
- Formula de vectores de tarea para v1T2: (MOSS-Image-SFT - MOSS-Image-Base) x -1 + v1T1.
- Karcher-merge a ratio 5:5 para las versiones Lite (v1T2 Lite y v1T3 Lite).
- Ajuste adicional con MossYume_01 - MOSS-Image-Base escalado a -0.25 para v1T5.
- Fusion de dos Turbo LoRAs para las variantes "H" de tipo turbo.

El autor incluye dos custom nodes de ComfyUI (ComfyUI-MossYume-L32 y ComfyUI-MossYume-PromptWeight) que, segun la model card, "mejoran significativamente el conocimiento sobre personajes de anime". El segundo integra la funcionalidad "MOSS-Image Prompt Weight" de KJNodes y hereda su licencia GPLv3. Ambos nodos advierten de posibles problemas por haber sido creados con "vibe coding".

## Capacidades

- Generacion de imagenes de texto a imagen con enfasis en estilo anime.
- Mejora empirica del conocimiento de personajes de anime (segun el autor), potenciada por los custom nodes ComfyUI-MossYume-L32 y ComfyUI-MossYume-PromptWeight.
- Soporte de "artist tags" en el modo de codificacion de texto L32 de las variantes v1T2 y posteriores; segun la model card, los artist tags deben empezar por "@" y, si se omiten, la calidad del estilo generado empeora.
- Inferencia acelerada en las variantes "H" (turbo): CFG 1.0, sampler euler_ancestral o res_multistep, scheduler simple, 6 a 8 pasos.
- No se documentan capacidades de edicion de imagen, inpainting, vision, audio, tool calling o razonamiento multi-paso.

## Casos de uso

- Generacion de ilustraciones de personajes anime para proyectos personales: los modelos v1T1 y v1T2 incorporan ajustes orientados a mejorar el conocimiento de personajes, por lo que encajan en la creacion de fan art y bocetos estilizados.
- Prototipado rapido de imagenes en ComfyUI: las variantes "H" permiten generar con 6 a 8 pasos y CFG 1.0, lo que reduce el tiempo de iteracion en flujos de trabajo de diseno exploratorio.
- Experimentacion con model merging para investigadores aficionados: las formulas documentadas (vectores de tarea, Karcher-merge, fusion de Turbo LoRAs) sirven como receta reproducible para estudiar el efecto de las fusiones en modelos de difusion.
- Estilizado con artist tags controlado: la variante v1T2 en modo L32 permite dirigir el estilo mediante etiquetas "@" que referencian artistas, util para explorar variaciones estilisticas en produccion creativa.
- Desarrollo de extensiones para ComfyUI: los custom nodes incluidos (L32 y PromptWeight) pueden reutilizarse como base para integrar pesos de prompt en otros pipelines de generacion.
- Generacion de assets para proyectos de bajo presupuesto: al estar bajo licencia Apache 2.0, las imagenes generadas pueden incorporarse a proyectos comerciales sin restricciones copyleft derivadas de la licencia del modelo (con las cautelas habituales sobre derechos de imagen y marcas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano total del repositorio (171,4 GB) corresponde a multiples checkpoints acumulados, no a un unico modelo residente en VRAM.
- GPU recomendadas: no disponible.
- Uso en GPU de consumo: no disponible. Las variantes "H" (6-8 pasos) estan pensadas para reducir el coste de inferencia, pero no se especifican requisitos de VRAM.
- Opciones de despliegue: ComfyUI con los custom nodes incluidos en la carpeta `Comfy_custom_nodes`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion).
- Latencia y throughput estimados: no disponibles. El autor indica los parametros de muestreo para las variantes turbo (CFG 1.0, euler_ancestral o res_multistep, simple, 6-8 pasos) pero sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Moss-Comradeship (hanzogak) | Merge text-to-image anime | no disponible | no aplica | Apache 2.0 | Hugging Face, 0 descargas | Multiples variantes (v1T1 a v1T5 y versiones H turbo) |
| OpenMOSS-Team/MOSS-Image-Base | Text-to-image base | no disponible | no aplica | no disponible en la informacion | Hugging Face (modelo base) | Uno de los modelos de partida del merge |
| OpenMOSS-Team/MOSS-Image-SFT | Text-to-image SFT | no disponible | no aplica | no disponible en la informacion | Hugging Face (modelo base) | Empleado en la formula de vectores de tarea de v1T2 |
| duongve/MossYume | Text-to-image anime | no disponible | no aplica | no disponible en la informacion | Hugging Face (modelo base) | Base principal de Moss-Comradeship v1T1 |

No se dispone de datos de rendimiento comparativo (benchmarks, FID, CLIP score) en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor reconoce que las variantes v1T3 y v1T4, aunque mejoran la estetica respecto a v1T2, "todavia no son buenas".
- En v1T2, el uso sin artist tags produce una calidad de estilo pobre; los artist tags deben empezar por "@".
- Los custom nodes ComfyUI-MossYume-L32 y ComfyUI-MossYume-PromptWeight fueron creados mediante "vibe coding" y pueden contener errores segun el autor.
- ComfyUI-MossYume-PromptWeight esta sujeto a GPLv3 (licencia de KJNodes), lo que introduce obligaciones copyleft si se distribuye modificado.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, idiomas de los prompts soportados ni limites de contexto.
- El conocimiento de personajes de anime se mejora de forma empirica sin validacion cuantitativa publicada.
- El repositorio no tiene traccion (0 descargas, 1 like), por lo que no existe evidencia de comunidad que haya validado su calidad o estabilidad en produccion.
- Aunque la licencia del modelo es Apache 2.0, el uso comercial de imagenes generadas queda sujeto a las politicas de derechos de imagen y marcas aplicables en cada jurisdiccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanzogak/Moss-Comradeship
- Modelos base referenciados:
  - https://huggingface.co/duongve/MossYume
  - https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
  - https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
  - https://huggingface.co/lodestones/MOSS-Image-Base-8-steps-dmd
  - https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
