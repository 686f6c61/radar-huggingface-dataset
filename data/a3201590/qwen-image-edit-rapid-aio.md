# a3201590/Qwen-Image-Edit-Rapid-AIO

## Resumen

Qwen-Image-Edit-Rapid-AIO es un checkpoint fusionado para ComfyUI construido sobre Qwen/Qwen-Image-Edit-2511, el modelo de edicion de imagen de Alibaba Qwen. Lo publica el usuario a3201590 y su proposito es empaquetar en un unico archivo los aceleradores (Lightning/LCM), el VAE y el CLIP necesarios para ejecutar Qwen Image Edit y generacion texto-a-imagen en muy pocos pasos (1 CFG, 4 pasos) sin tener que encadenar nodos ni descargar componentes por separado.

El proyecto ha pasado por mas de 23 iteraciones, documentadas version a version en la model card, en las que el autor ha ido ajustando la mezcla de LoRAs de aceleracion, realismo, correccion de piel y contenido NSFW. Las versiones v5 en adelante separan los pesos en variantes SFW y NSFW, y a partir de v15 la base pasa a ser Qwen-Image-Edit-2511. El autor declara el proyecto practicamente cerrado por considerar que ha alcanzado su techo frente a la llegada de nuevos modelos de edicion.

Es relevante para quien quiera un flujo de edicion de imagen rapido y de baja latencia en ComfyUI con pesos en FP8, a costa de asumir un repositorio de gran tamano (1,55 TB) y una documentacion de calidad muy variable. No es un modelo entrenado desde cero: es una fusion de pesos y LoRAs sobre un modelo base ajeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (difusion sobre base Qwen-Image-Edit-2511; detalles del backbone no documentados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; sin ventana de texto documentada) |
| Tipos de cuantizacion | FP8 (precision de guardado declarada); carga de LoRAs en BF16/FP32 durante la fusion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint para ComfyUI (Load Checkpoint); no se especifica safetensors ni GGUF |
| Modelo base | Qwen/Qwen-Image-Edit-2511 (finetune/fusion) |
| Pasos de inferencia recomendados | 1 CFG, 4 pasos (hasta 8 segun version) |
| Samplers recomendados | er_sde/beta, euler/beta, lcm/normal, sa_solver (varia por version) |
| Tamano del repositorio | 1550,2 GB |

## Arquitectura y entrenamiento

No hay informacion tecnica sobre la arquitectura interna en la model card: no se detallan numero de parametros, capas, tipo de transformer de difusion ni composicion del dataset de entrenamiento. Lo que si se documenta es el proceso de construccion: el autor parte de Qwen-Image-Edit-2511 (y en versiones anteriores de Qwen-Image-Edit-2509) y le aplica fusiones sucesivas con LoRAs de aceleracion (Lightning v2.0 y variantes LCM), LoRAs de realismo y "smartphone photoreal", LoRAs de reequilibrado, correccion de piel, consistencia de personaje ("InSubject") y un conjunto variable de LoRAs NSFW (snofs, qwen4play, Meta4, "Qwen Image NSFW Adv." de fok3827).

La innovacion practica es el empaquetado "all in one": VAE, CLIP y aceleradores en un solo checkpoint, de modo que el usuario solo necesita un nodo Load Checkpoint y el nodo TextEncodeQwenImageEditPlus (con version propia corregida que admite hasta 4 imagenes de entrada y resuelve problemas de escalado y recorte). A partir de v8 el autor carga LoRAs en FP32 sobre BF16 y reduce a FP8 al guardar, lo que segun su documentacion reduce artefactos de rejilla. No se menciona RLHF, DPO ni entrenamiento adicional mas alla de las fusiones.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) sin imagen de entrada.
- Edicion de imagen guiada por instrucciones (image-to-image) con hasta 4 imagenes de entrada mediante el nodo TextEncodeQwenImageEditPlus.
- Inferencia rapida en 4 pasos con CFG 1, gracias a los aceleradores integrados.
- Variantes especializadas SFW y NSFW separadas desde v5.
- Control de consistencia de personaje entre generaciones (LoRA InSubject desde v14.1).
- Ajuste de estetica fotorrealista frente al aspecto "plastico" mediante LoRAs de realismo y correccion de piel.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision comprensiva ni audio: es exclusivamente un modelo generativo de imagen.

## Casos de uso

- Edicion por lotes en produccion grafica: con 4 pasos y CFG 1, el coste por imagen es bajo y permite procesar catalogos de producto aplicando instrucciones de edicion uniformes sobre cada foto.
- Retoque fotografico asistido: el nodo TextEncodeQwenImageEditPlus admite varias imagenes de referencia, util para sustituir fondos o corregir iluminacion manteniendo la identidad del sujeto.
- Generacion de ilustraciones para prototipado: el modo text-to-image puro (sin imagenes de entrada) sirve para explorar conceptos visuales rapidamente en ComfyUI.
- Consistencia de personaje en series: la LoRA InSubject de v14.1 en adelante esta pensada para mantener rasgos del mismo personaje entre imagenes, aplicable a storyboards y comics.
- Flujos de trabajo en ComfyUI sin gestion de dependencias: al integrar VAE, CLIP y aceleradores en un checkpoint, simplifica el despliegue en equipos donde no se quiere administrar multiples archivos.
- Experimentacion en investigacion de difusion: sirve como caso de estudio de fusion de LoRAs y de compensacion entre adherencia al prompt y consistencia (el autor indica que v19 prioriza consistencia y v23 adherencia al prompt).
- Contenido para adultos con control de variante: las versiones NSFW separadas permiten desplegar solo la variante adecuada al caso, aunque con las advertencias legales y de moderacion correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, etc.) ni comparaciones cuantitativas con otros modelos; solo valoraciones cualitativas del autor sobre que versiones funcionan mejor con cada sampler y numero de pasos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con pesos en FP8 y el tamano del repositorio (1,55 TB, que incluye todas las versiones), cada checkpoint individual debe evaluarse por separado; no se publican cifras.
- GPU recomendadas: no disponible. No se indica ninguna GPU concreta en la model card.
- Compatibilidad con GPU de consumo: no confirmada. El uso de FP8 y 4 pasos sugiere que puede ejecutarse en GPUs de consumo modernas, pero el autor no lo verifica.
- Despliegue: exclusivamente ComfyUI mediante nodo Load Checkpoint y TextEncodeQwenImageEditPlus (version v2 propia para escalado correcto).
- Latencia y throughput: no disponibles. Solo se indica el regimen de 1 CFG y 4 pasos, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Base | Pasos tipicos | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-Image-Edit-Rapid-AIO | Qwen-Image-Edit-2511 | 4 (1 CFG) | Apache 2.0 | Hugging Face, ComfyUI | Fusion all-in-one con LoRAs; sin benchmarks |
| Qwen/Qwen-Image-Edit-2511 | Propio | no disponible | no disponible en la informacion | Hugging Face | Modelo base oficial; requiere componentes separados |
| Qwen-Image-Edit-2509 | Propio | no disponible | no disponible en la informacion | Hugging Face | Base de las primeras versiones de este proyecto |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo original: es una fusion de pesos y LoRAs de terceros sobre Qwen-Image-Edit-2511; la calidad depende de la del base y de la mezcla, sin garantias tecnicas documentadas.
- La model card es un diario de versiones, no una ficha tecnica: carece de parametros, arquitectura, benchmarks y requisitos de hardware verificables.
- El repositorio ocupa 1,55 TB e incluye variantes SFW y NSFW; es facil descargar la version equivocada o un merge defectuoso (el propio autor califica v6 como "broken merge").
- Riesgo de artefactos: el autor documenta problemas recurrentes de rejilla, aspecto "plastico" y degradacion por LoRAs de realismo en varias versiones.
- Contenido NSFW: el modelo esta etiquetado como "not-for-all-audiences" y las variantes para adultos pueden generar material sensible; requiere moderacion y cumplimiento legal en produccion.
- Idiomas y sesgos: no se documenta el soporte multilingue ni sesgos conocidos; al ser un modelo de imagen, los sesgos de representacion del base no estan evaluados aqui.
- Licencia Apache 2.0 declarada, pero la procedencia y licencia de las LoRAs fusionadas no se detalla, lo que puede afectar al uso comercial.
- El autor anuncia que deja de publicar actualizaciones, por lo que no habra correcciones futuras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a3201590/Qwen-Image-Edit-Rapid-AIO
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Modelo base anterior citado: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- LoRA NSFW citada: https://huggingface.co/fok3827 (referencia "Qwen Image NSFW Adv.")
- LoRA MeiTu citada: https://huggingface.co/valiantcat/Qwen-Image-Edit-MeiTu
- LoRA Edit-R1 citada: https://huggingface.co/chestnutlzj/Edit-R1-Qwen-Image-Edit-2509
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
