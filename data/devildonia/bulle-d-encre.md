# DeVilDoNia/Bulle-d-Encre

## Resumen

Bulle d'Encre es un checkpoint de generacion texto-a-imagen de un solo archivo para ComfyUI, construido sobre la familia MOSS-Image de OpenMOSS-Team. Lo desarrolla el usuario DeVilDoNia (firma HaDeS) como una vista previa de un futuro finetune completo, combinando los modelos MOSS-Image-SFT y MOSS-Image-Base mediante merges con LoRAs de estilo propios integrados. Su objetivo es producir ilustracion con estetica de comic europeo (entintado y color) con alma anime, incluyendo paginas con vinetas y bocadillos, y texto legible dentro de la imagen, que es una de las fortalezas de MOSS-Image.

El modelo se distribuye como archivo unico safetensors que contiene exclusivamente el modelo de difusion: no incluye el codificador de texto MOSS ni el VAE, que deben cargarse por separado. La version actual es Preview 2 (30 de noviembre de 2026), con una receta basada en dos LoRAs de estilo aplicadas sobre cada modelo base, con ajustes medidos sobre 352 imagenes. Existe tambien una Preview 1 (19 de noviembre de 2026) que se mantiene sin cambios.

Es relevante ahora porque demuestra el potencial de la arquitectura MOSS-Image para generar texto legible y maquetacion de comic, un caso historicamente debil en modelos de difusion. No obstante, se trata de una vista previa temprana, no de un modelo final, y su dataset de entrenamiento es reducido en comparacion con el finetune completo que el autor tiene en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image) basado en MOSS-Image; no disponible el detalle interno |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); el codificador de texto asociado es qwen3.5_9b |
| Tipos de cuantizacion | BF16 e int8 ConvRot |
| Idiomas soportados | no disponible (el texto generado en imagen es predominantemente latino, segun ejemplos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (archivo unico, single-file) |

## Arquitectura y entrenamiento

Bulle d'Encre es un checkpoint de difusion para generacion de imagenes condicionada por texto, derivado de MOSS-Image. No se dispone de informacion detallada sobre el backbone interno (tipo de transformer de difusion, mecanismo de atencion o numero de parametros) en la informacion proporcionada. El pipeline declarado es text-to-image y la libreria es diffusion-single-file, pensada para cargarse directamente en ComfyUI mediante Load Diffusion Model.

El entrenamiento consiste en merges de MOSS-Image-SFT y MOSS-Image-Base con LoRAs de estilo del autor integradas en los pesos, sin necesidad de cargar LoRAs adicionales en tiempo de inferencia. La Preview 2 emplea una receta con dos LoRAs de estilo, una sobre cada modelo base, con hiperparametros medidos sobre 352 imagenes en una RTX 5090 a 1472 x 1920. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; al tratarse de un modelo de difusion, estos conceptos no aplican del mismo modo. El autor indica que el finetune completo, con un dataset mucho mayor, esta en curso.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica de comic europeo, entintado y color, con influencia anime.
- Creacion de paginas de comic con vinetas multiples y bocadillos de dialogo.
- Generacion de texto legible dentro de la imagen, aprovechando la fortaleza de MOSS-Image en este aspecto.
- Estilos variados demostrados: poster vintage de viaje, grabado en blanco y negro, tarjeta Art Nouveau, collage de papel recortado, lamina botanica al cobre, ilustracion isometrica de edificios.
- Composicion de escenas complejas: multitud, interiores, arquitectura en corte, escenas de ciencia ficcion.
- No dispone de tool calling ni function calling (es un modelo de imagen, no de lenguaje).
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No se documentan capacidades multilingues en el texto generado; los ejemplos muestran texto en latin (frances, italiano, ingles).

## Casos de uso

- Creacion de paginas de comic y novela grafica: el modelo puede generar vinetas multiples con bocadillos y texto legible en una sola pasada, lo que lo hace adecuado para prototipado rapido de guiones graficos y maquetas editoriales.
- Ilustracion editorial y portadas: su estetica de entintado europeo con color permite generar portadas de revista, carteles y posters con texto integrado (por ejemplo, "RIVIERA ITALIANA" o "FLORA MECHANICA") sin postproduccion tipografica.
- Diseno de carteles vintage y material promocional: los ejemplos de poster de viaje y tarjetas Art Nouveau demuestran su utilidad para piezas de marketing con estetica retro.
- Storyboarding para animacion y cine: la capacidad de mantener consistencia de estilo y generar escenas narrativas (una mujer abriendo el abrigo para mostrar un oceano, una expedicion al desierto) lo hace util para previsualizacion de secuencias.
- Ilustracion de libros infantiles y juveniles: escenas con personajes (un revisor de tren y un zorro con bufanda verde) y composiciones calidas encajan con publicacion editorial.
- Generacion de arte conceptual para videojuegos: interiores isometricos en corte, naves espaciales en gravedad cero y escenas de epoca permiten explorar direccion de arte.
- Creacion de laminas decorativas y prints: el estilo de grabado y lamina botanica al cobre es adecuado para productos de impresion bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que los ajustes se midieron sobre 352 imagenes con MOSS Text Check para evaluar el texto dibujado, pero no se proporcionan metricas numericas (FID, CLIP score, precision de texto, etc.) ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo BF16 pesa 10,16 GB (9,47 GiB); el int8 ConvRot pesa 5,41 GB (5,04 GiB). A esto hay que sumar el codificador de texto qwen3.5_9b int8 y el VAE flux2, que incrementan notablemente el consumo total.
- GPU recomendadas: el autor realizo las pruebas en una RTX 5090. Para BF16 se recomienda una GPU con al menos 24 GB de VRAM (RTX 4090, RTX 5090, A100, H100). La version int8 ConvRot reduce el peso del modelo de difusion y puede facilitar su uso en GPUs de 16-24 GB, aunque el codificador de texto de 9B sigue siendo exigente.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 5090 con la version int8; en BF16 es ajustado en 24 GB y depende del codificador de texto y del VAE.
- Opciones de despliegue: ComfyUI (Load Diffusion Model o MOSS Loader de la HaDeS MOSS Suite), con el codificador de texto qwen3.5_9b_int8_convrot y el VAE flux2-vae de Comfy-Org/MOSS-Image. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de este tipo.
- Latencia y throughput estimados: no disponibles. El autor usa 15 pasos (20 para escenas cargadas) con sampler Euler y scheduler simple, CFG 3,5 y flow shift 7, pero no publica tiempos por imagen.

## Comparativa con modelos similares

No se dispone de datos cuantitativos de benchmarks para comparar con alternativas. A continuacion se comparan caracteristicas cualitativas con modelos de la misma categoria (generacion texto-a-imagen con enfasis en texto legible y comic):

| Modelo | Parametros | Contexto | Texto legible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bulle d'Encre (Preview 2) | no disponible | no aplica | Si, destacado | apache-2.0 | Hugging Face, ComfyUI |
| MOSS-Image-Base / SFT (OpenMOSS-Team) | no disponible | no aplica | Si, base del anterior | no disponible en la informacion | Hugging Face |
| Modelos de difusion tipo Flux / SDXL con LoRAs de comic | no disponible | no aplica | Limitado, requiere LoRA o postproceso | variable | amplia |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas concretas; se indica "no disponible".

## Limitaciones y advertencias

- Es una vista previa temprana, no un modelo final: el autor advierte que muestra hacia donde va el proyecto, no el resultado terminado.
- El dataset de entrenamiento es reducido; el finetune completo con un dataset mucho mayor esta en curso.
- No incluye el codificador de texto MOSS ni el VAE; requiere cargarlos por separado desde Comfy-Org/MOSS-Image, lo que anade complejidad de despliegue.
- Los resultados pueden variar con una configuracion distinta de ComfyUI (otros custom nodes, atencion), especialmente a 15 pasos; el autor lo atribuye al setup, no al modelo.
- Las imagenes de muestra son intentos unicos con la misma semilla (1200), no una tasa de exito medida; no deben interpretarse como rendimiento garantizado.
- Riesgo de alucinacion visual: errores en anatomia, manos y texto en escenas cargadas; el autor recomienda prompt negativo y 20 pasos para escenas complejas.
- Contenido marcado como not-for-all-audiences; puede generar material no apto para todos los publicos.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de MOSS-Image, hereda los sesgos de sus datos de entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base MOSS-Image y del codificador de texto qwen3.5_9b, cuyas licencias no se detallan aqui.
- El texto generado en imagen se limita a caracteres latinos segun los ejemplos; no se documenta soporte para otros alfabetos.

## Enlaces

- Hugging Face: https://huggingface.co/DeVilDoNia/Bulle-d-Encre
- Modelo base MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Codificador de texto y VAE (Comfy-Org): https://huggingface.co/Comfy-Org/MOSS-Image
- Repositorio HaDeS MOSS Suite: https://github.com/Devildonia/HaDeS-MOSS-Suite
- Manifiesto de ajustes de Preview 2: assets/preview2/manifest.json (dentro del repositorio de Hugging Face)
