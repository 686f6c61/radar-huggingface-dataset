# dannywb/krea2-pixel-art-tibia-sprites-lora

## Resumen
Suite de adaptadores LoRA para el modelo de difusion `krea/Krea-2-Turbo` disenada por el usuario `dannywb` para generar spritesheets de pixel art animados con proyeccion oblicua de 45 grados, en el estilo clasico de juegos 2D top-down como Tibia. El paquete incluye 11 adaptadores LoRA organizados en familias (bipedos, monstruos, cuadrupedos, aranas, dragones, criaturas pequenas de 32x32) que producen hojas de 36 fotogramas: 4 direcciones (South, West, East, North) por 9 columnas (1 idle + 8 de ciclo de caminado).

Cada hoja se entrega con fondo RGBA transparente, contornos exteriores negros de 1 px y paletas bloqueadas (por defecto 32 colores, con opciones como Endesga 32, PICO-8, Sweetie 16 o Game Boy 4). El autor proporciona ademas un estudio web y CLI (`tibia_sprites_studio.py`) que automatiza la extraccion de rejilla de pixeles, la transposicion diagonal exacta `x <-> y` para derivar East/West de South/North, y el intercambio en caliente de LoRAs de fase 2 para animar el ciclo de 8 fotogramas.

Es relevante porque resuelve un cuello de botella tipico de la generacion de assets 2D: mantener coherencia geometrica y de paleta entre direcciones y fotogramas de animacion, algo que los modelos text-to-image genericos no garantizan sin post-procesado. El repo ocupa 4,7 GB en Hugging Face y esta pensado para GPUs NVIDIA de 16-24 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo de difusion `krea/Krea-2-Turbo` |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (pipeline text-to-image) |
| Tipos de cuantizacion | no disponible; el autor menciona ejecucion en FP8 nativo (~12,6 GB VRAM) en GPUs RTX 4090/5090/L40S/H100 y BF16 en A100/RTX 3090 |
| Idiomas soportados | en (ingles) |
| Licencia | krea-2-community-license (licencia comunitaria de Krea-2) |
| Formato de pesos | safetensors (adaptadores LoRA en `weights/`) |
| Tamano del repo | 4,7 GB |
| Modelo base | krea/Krea-2-Turbo |
| Libreria | diffusers |
| Pipeline | text-to-image |
| Resolucion de salida | 64x64 por celda (576x256 la hoja de 36 fotogramas) y 32x32 (288x128) para `small_critters32` |

## Arquitectura y entrenamiento
Los adaptadores son LoRAs de bajo rango aplicados sobre el modelo de difusion `krea/Krea-2-Turbo` mediante la libreria `diffusers`. El sistema se divide en dos etapas: una fase 1 ("turnaround") que genera vistas en 2 direcciones (South y North) con un LoRA especifico por familia, y una fase 2 ("8-frame walk") que aplica un segundo LoRA para animar el ciclo de caminado de 8 fotogramas. Para la familia `big_hero` se combinan dos LoRAs de fase 1 con pesos 0,40 y 0,70. La familia `small_critters32` usa un unico LoRA de fase 1 que produce los 36 fotogramas en una sola pasada, sin fase 2.

El pipeline aprovecha una propiedad geometrica de la proyeccion oblicua de 45 grados: East es la transposicion diagonal `x <-> y` de South, y West la de North. Por eso solo se generan dos direcciones y las otras dos se derivan por transposicion, reduciendo el computo a la mitad y garantizando simetria geometrica. El estudio incluido extrae la rejilla de pixeles a 8x, elimina el fondo de forma topologica (preservando brillos metalicos y huecos encerrados) y cuantiza a paletas fijas de 32 colores o menos. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades
- Generacion text-to-image de sprites de pixel art con proyeccion oblicua de 45 grados estilo Tibia.
- Produccion de hojas de 36 fotogramas: 4 direcciones x (1 idle + 8 de caminado), con fondo RGBA transparente.
- Familias especializadas: `player_bipeds`, `big_hero`, `biped_monsters`, `quadrupeds`, `spiders_insects`, `dragons_exotics` y `small_critters32`.
- Coherencia de paleta mediante bloqueo a 32 colores o paletas predefinidas (Endesga 32, Dark Fantasy RPG 32, PICO-8, Sweetie 16, Game Boy 4) y paletas hex personalizadas.
- Contornos exteriores negros de 1 px (`#000000`) preservados tras la cuantizacion.
- Derivacion exacta de East y West por transposicion diagonal `x <-> y` de South y North.
- Intercambio en caliente de LoRAs de fase 2 en menos de 50 ms sin recargar el modelo base.
- Soporte de conceptos cross-genre: fantasia medieval, mechs sci-fi, cyberpunk, horror, steampunk, naturaleza y surrealismo.
- No se menciona soporte de tool calling, agentes, vision, audio ni modo de razonamiento (es un pipeline text-to-image).

## Casos de uso
- Produccion de assets para RPG 2D: generar spritesheets completos de 36 fotogramas para personajes jugables y NPCs con las cuatro direcciones listas para importar en motores como Godot, Unity o Tiled, gracias a la salida RGBA transparente y a la rejilla fija de 64x64.
- Prototipado rapido de enemigos y jefes: usar las familias `biped_monsters`, `quadrupeds`, `spiders_insects` y `dragons_exotics` para poblar un juego con variedad de criaturas sin encargar arte manual, manteniendo el estilo visual coherente.
- Iteracion de direccion artistica: el bloqueo de paleta (Endesga 32, PICO-8, Sweetie 16, Game Boy 4) permite adaptar el mismo sprite a distintas esteticas retro con un solo parametro, util para comparar estilos antes de fijar la biblia de arte.
- Generacion de mascotas y criaturas de 32x32: la familia `small_critters32` produce la hoja completa de 36 fotogramas en una sola pasada (288x128), adecuada para pets, insectos y objetos animados de juegos con resolucion baja.
- Creacion de contenido para game jams: el estudio web y el CLI reducen el flujo a introducir un prompt y elegir familia y paleta, permitiendo generar docenas de sprites en pocas horas con una GPU consumer de 16-24 GB.
- Assets cross-genre para mods y packs tematicos: los prompts admiten conceptos de sci-fi, cyberpunk o steampunk manteniendo la perspectiva oblicua y los contornos de 1 px, util para packs de mods de juegos existentes con estetica Tibia.
- Automatizacion en pipelines de CI/CD de contenido: el CLI `inference.py` puede invocarse por lotes para regenerar spritesheets tras cambios de prompt o paleta, integrandose en un pipeline de build de assets.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 12,6 GB en FP8 nativo con GQA rapido (RTX 4090/5090/L40S/H100); en BF16 para A100 y RTX 3090.
- GPU recomendadas: NVIDIA CUDA con 16-24 GB o mas de VRAM (RTX 4090, RTX 5090, L40S, H100, A100, RTX 3090).
- Cabe en GPU consumer: si, en RTX 4090 y RTX 5090 con FP8 nativo; en RTX 3090 en BF16.
- Opciones de despliegue: pipeline `diffusers` con `krea/Krea-2-Turbo` como base; el autor incluye estudio web (`studio/tibia_sprites_studio.py`) y CLI (`inference.py`).
- Latencia y throughput: no disponibles; el autor indica que el intercambio de adaptadores de fase 2 se realiza en menos de 50 ms sin recargar el modelo base.
- Requisito adicional: aceptar la licencia comunitaria en `krea/Krea-2-Turbo` y autenticarse con `huggingface-cli login`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dannywb/krea2-pixel-art-tibia-sprites-lora | LoRA sobre Krea-2-Turbo (text-to-image) | no disponible | no disponible | krea-2-community-license | Hugging Face, 0 descargas, 0 likes |
| krea/Krea-2-Turbo | Modelo base de difusion | no disponible | no disponible | krea-2-community-license | Hugging Face (requiere aceptar licencia) |
| Alternativas de pixel art LoRA para SDXL/SD1.5 | LoRA sobre modelos de difusion | no disponible | no disponible | variables | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros LoRAs de pixel art en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta entrenado exclusivamente en ingles (`language: en`); los prompts en otros idiomas no estan soportados oficialmente.
- La licencia `krea-2-community-license` es una licencia comunitaria con condiciones especificas; es necesario revisar el PDF enlazado antes de cualquier uso comercial.
- Requiere aceptar la licencia y autenticarse en Hugging Face para descargar el modelo base `krea/Krea-2-Turbo`.
- El repo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia publica de validacion por la comunidad.
- No se han publicado benchmarks ni evaluaciones cuantitativas de calidad de los sprites generados.
- El pipeline depende de un post-procesado especifico (extraccion de rejilla 8x, transposicion diagonal y cuantizacion); usar el LoRA con un cargador generico de imagenes no reproduce el resultado esperado.
- La generacion de animaciones coherentes depende de la combinacion de dos LoRAs (fase 1 y fase 2) y del intercambio en caliente; no se documentan tasas de exito ni de fallo.
- Riesgo de alucinacion visual y de artefactos en los sprites no cuantificado en la informacion disponible.
- El requisito de 16-24 GB de VRAM excluye GPUs consumer de gama media-baja.

## Enlaces
- Hugging Face: https://huggingface.co/dannywb/krea2-pixel-art-tibia-sprites-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia comunitaria Krea-2: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Contador de visitas de la model card: https://hits.sh/huggingface.co/dannywb/krea2-pixel-art-tibia-sprites-lora/
