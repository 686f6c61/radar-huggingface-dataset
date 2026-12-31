# amesianx/Qwen-Image-Edit-Rapid-AIO

## Resumen

Qwen-Image-Edit-Rapid-AIO es un modelo de difusion para edicion y generacion de imagenes (text-to-image e image-to-image) publicado por el usuario amesianx en Hugging Face. Se trata de una fusion (merge) todo-en-uno del modelo base Qwen/Qwen-Image-Edit-2511 junto con aceleradores, VAE, CLIP y diversos LoRAs, empaquetada especificamente para ComfyUI con el objetivo de simplificar y acelerar la inferencia: el autor indica que basta un nodo "Load Checkpoint" con 1 de CFG y 4 pasos de muestreo.

El proyecto ha pasado por mas de 23 iteraciones (v1 a v23), en las que el autor ha ido combinando LoRAs de aceleracion (Lightning, flow-matching), LoRAs de realismo y correccion de piel, y LoRAs especificos para contenido NSFW y SFW, separados desde la version v5. El autor senala que v19 es la mejor version para consistencia en ediciones y v23 la mejor para adherencia al prompt, y anuncia que el proyecto ha llegado a su pico y reduce las actualizaciones.

Es relevante ahora porque ofrece una via rapida de desplegar Qwen-Image-Edit en ComfyUI sin tener que ensamblar manualmente VAE, CLIP, aceleradores y LoRAs, con versiones especializadas SFW y NSFW y precision FP8 para reducir requisitos de memoria. El repositorio tiene un tamano total de 1550,2 GB, coherente con el almacenamiento de multiples versiones del modelo y de sus variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion basado en Qwen-Image-Edit-2511 (merge con aceleradores, VAE, CLIP y LoRAs); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | FP8 (precision de los pesos publicados); se menciona carga de LoRAs en BF16/FP32 durante la fusion |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | Checkpoint para ComfyUI (formato de carga mediante nodo "Load Checkpoint"); no se detalla si es safetensors |

## Arquitectura y entrenamiento

El modelo es una fusion de Qwen/Qwen-Image-Edit-2511 con un conjunto de componentes auxiliares: VAE, CLIP, LoRAs de aceleracion (Lightning v2.0, aceleradores de Qwen Image Edit y de Qwen base con mezclas de 4 y 8 pasos) y LoRAs de estilo y contenido (realismo, correccion de piel, "Rebalancing", "Smartphone Photoreal", "InSubject", MeiTu, Edit-R1 y LoRAs NSFW como SNOFS, qwen4play y otros). El autor documenta que en v8 se cargo en BF16 para fundir LoRAs en FP32 y luego escalar a FP8 para el guardado, lo que segun el reduce artefactos de rejilla y mejora la calidad.

No se dispone de datos sobre el numero de tokens, composicion del dataset, ni procesos de RLHF/DPO del modelo base. Las innovaciones destacables documentadas por el autor son la integracion en un unico checkpoint de todos los componentes necesarios, la separacion de variantes SFW y NSFW a partir de v5 para evitar interferencias, y el ajuste de schedulers y samplers recomendados por version (por ejemplo, sa_solver/beta en v1-v3, euler_a/beta en v8-v9, er_sde/beta desde v13 y euler/beta en v11). El autor tambien distribuye una version modificada del nodo TextEncodeQwenImageEditPlus que corrige problemas de escalado, recorte y zoom, y que admite hasta 4 imagenes de entrada.

## Capacidades

- Generacion de imagenes texto-a-imagen (t2i): el nodo de entrada admite prompt sin imagenes para generar desde cero.
- Edicion de imagenes (i2i): edicion guiada por prompt con hasta 4 imagenes de entrada mediante el nodo TextEncodeQwenImageEditPlus.
- Inferencia acelerada: 1 de CFG y 4 pasos de muestreo con los aceleradores integrados.
- Variantes especializadas: versiones SFW y NSFW separadas desde v5, con versiones "Lite" (v9) sin LoRAs de realismo para estilos como anime o dibujo.
- Control de estilo y realismo mediante LoRAs integrados (correccion de piel, "Smartphone Photoreal", "Rebalancing", "InSubject").
- Compatibilidad con ComfyUI como libreria y flujo de trabajo principal.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni vision general; el modelo es exclusivamente de imagen.

## Casos de uso

- Edicion rapida de imagenes en ComfyUI: cargar el checkpoint con un nodo "Load Checkpoint", usar el nodo TextEncodeQwenImageEditPlus con la imagen original y un prompt, y muestrear en 4 pasos con 1 de CFG. Adecuado para iterar rapidamente sobre cambios de estilo o contenido.
- Generacion texto-a-imagen en produccion de contenido visual: proporcionar solo prompt sin imagenes de entrada para crear ilustraciones o fotografia sintetica con los schedulers recomendados (euler/beta o er_sde/beta).
- Prototipado de pipelines de edicion por lotes: al estar empaquetados VAE, CLIP y aceleradores en un unico archivo, se simplifica la automatizacion en scripts de ComfyUI sin orquestar multiples ficheros.
- Correccion de retratos y realismo fotografico: las variantes SFW integran LoRAs de correccion de piel y "Smartphone Photoreal", utiles para retoque guiado por prompt en imagenes de persona.
- Preservacion de identidad o personaje entre generaciones: el LoRA "InSubject" incorporado desde v14.1 busca mejorar la consistencia de personajes en sucesivas ediciones.
- Creacion de contenido para adultos controlado: las variantes NSFW dedicadas (v5.3 en adelante) permiten cubrir ese caso de uso con LoRAs especificos sin mezclarlo con el flujo SFW, siempre que se respeten las politicas aplicables.
- Reduccion de coste de inferencia en GPU de gama media: los pesos FP8 y el muestreo en 4 pasos rebajan la memoria y el tiempo por imagen frente a un flujo sin aceleradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numerica; el autor indica precision FP8, lo que reduce la huella frente a BF16/FP32. El tamano del repositorio (1550,2 GB) corresponde a multiples variantes guardadas, no a la memoria necesaria para una sola.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada de forma explicita en la informacion disponible; la precision FP8 sugiere GPUs con soporte de FP8 o de cuantizacion equivalente, pero el autor no lo detalla.
- Opciones de despliegue: ComfyUI mediante nodo "Load Checkpoint" y nodo TextEncodeQwenImageEditPlus; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables a este modelo de difusion).
- Latencia y throughput: el autor recomienda 4 pasos de muestreo con 1 de CFG, lo que implica un coste por imagen mucho menor que el flujo estandar de difusion, pero no publica tiempos concretos.

## Comparativa con modelos similares

| Modelo | Base | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-Edit-Rapid-AIO (amesianx) | Qwen-Image-Edit-2511 | apache-2.0 | Merge todo-en-uno con aceleradores y LoRAs para ComfyUI | Hugging Face, ComfyUI |
| Qwen/Qwen-Image-Edit-2511 | Qwen-Image-Edit | no disponible en esta ficha | Modelo base de edicion de imagenes | Hugging Face (referenciado como base) |
| valiantcat/Qwen-Image-Edit-MeiTu | Qwen-Image-Edit | no disponible en esta ficha | Variante editada, integrada como LoRA en v6-v7 y v10 | Hugging Face (referenciado por el autor) |
| chestnutlzj/Edit-R1-Qwen-Image-2509 | Qwen-Image-Edit-2509 | no disponible en esta ficha | Variante tipo R1 de edicion, integrada como LoRA en v6-v7 | Hugging Face (referenciado por el autor) |

La comparativa con metricas cuantitativas no esta disponible; el autor solo documenta diferencias cualitativas entre sus propias versiones (v19 mejor para consistencia, v23 mejor para adherencia al prompt).

## Limitaciones y advertencias

- Contenido para adultos: el repositorio incluye variantes NSFW (`not-for-all-adversaries` en las etiquetas, es decir, `not-for-all-adversaries`/restriccion de audiencia). Es responsabilidad del usuario aplicar filtros y cumplir la normativa aplicable en su territorio.
- Riesgo de alucinacion y artefactos visuales: el autor documenta problemas recurrentes como el aspecto "plastico" en las imagenes generadas, lineas de rejilla (gridlines) y degradacion de consistencia de personajes segun la combinacion de LoRAs.
- Inestabilidad entre versiones: la model card advierte explicitamente de que v6 fue una fusion rota y de que versiones posteriores sufrieron degradaciones por LoRAs de realismo; conviene fijar una version concreta en produccion.
- Problemas conocidos de escalado, recorte y zoom con el nodo TextEncodeQwenImageEditPlus original; el autor recomienda su version modificada ("v2") distribuida en Files.
- Recomendaciones de sampler y scheduler dependientes de la version y del caso SFW/NSFW; un uso incorrecto puede empeorar la calidad.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento del prompt en castellano u otros idiomas distintos del ingles sin pruebas.
- Licencia apache-2.0: permisiva para uso comercial, pero el modelo base y los LoRAs integrados pueden tener condiciones propias que el autor no detalla en la model card.
- El repositorio es muy pesado (1550,2 GB) y contiene multiples variantes; conviene descargar solo la version y variante necesarias.
- El autor anuncia que reduce las actualizaciones del proyecto, por lo que no debe esperarse soporte ni mejoras continuas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amesianx/Qwen-Image-Edit-Rapid-AIO
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Variante MeiTu referenciada por el autor: https://huggingface.co/valiantcat/Qwen-Image-Edit-MeiTu
- Variante Edit-R1-Qwen-Image-2509 referenciada por el autor: https://huggingface.co/chestnutlzj/Edit-R1-Qwen-Image-2509
- Imagen de ejemplo en la model card: https://cdn-uploads.huggingface.co/production/uploads/631be8402ea8535ea48abbc6/ynDNK35eRLlUjha75fYHH.png
