# Bartholomheow/flux2-klein-4b-rpg-spritesheet-edit-v2

## Resumen

`flux2-klein-4b-rpg-spritesheet-edit-v2` es un LoRA de edicion de imagen publicado por el usuario Bartholomheow sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Su funcion es convertir un unico sprite pixel-art de personaje RPG (desarmado y de frente) en una hoja de sprites animada completa de 4×4, organizada en cuatro filas de vistas (espalda, izquierda, frente, derecha) con cuatro fotogramas por fila. La condicion de edicion se realiza mediante el condicionamiento nativo `ReferenceLatent` de FLUX.2, no mediante un simple img2img con denoise.

El LoRA se ha entrenado con activos de licencia comercial limpia (CC0, CC-BY y OGA-BY, sin clausulas NC, SA ni GPL) y conserva estilos muy distintos sin forzar las proporciones del conjunto LPC: chibi RPG, anime 64×64 (estilo MiaoMiaoPixel), armaduras pesadas y personajes no humanos o de ciencia ficcion. El repositorio ocupa 0,2 GB e incluye dos workflows de ComfyUI construidos solo con nodos nativos, ademas de la recomendacion de aplicar PixelOE para recuperar la rejilla de pixeles nativa tras la generacion.

Es relevante ahora porque automatiza una tarea tradicionalmente manual en produccion de videojuegos indie (la creacion de hojas de animacion coherentes en las cuatro direcciones) sobre un modelo base de 4B con licencia Apache 2.0, lo que permite integrarlo en pipelines comerciales sin restricciones de licencia de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de edicion sobre un modelo de difusion FLUX.2 (base `FLUX.2-klein-base-4B`) |
| Parametros totales | No disponible para el LoRA; el modelo base se denomina 4B (4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); el prompt de texto se procesa con el codificador `qwen_3_4b` |
| Tipos de cuantizacion | No disponible para el LoRA; el modelo base se distribuye en fp8 (`flux-2-klein-base-4b-fp8.safetensors`) |
| Idiomas soportados | No disponible (el prompt de entrenamiento y los ejemplos estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`lpc_flux2_4x4_edit_v2_s3750.safetensors`), rango 64, alpha 64 |

## Arquitectura y entrenamiento

El LoRA se aplica sobre `FLUX.2-klein-base-4B`, un modelo de difusion de la familia FLUX.2 de Black Forest Labs. La edicion se controla con `ReferenceLatent`: la imagen de referencia de 512×512 (un sprite de 64×64 escalado 8× con interpolacion nearest-exact sobre fondo `#808080`) se codifica con el VAE y se conecta tanto a la condicion positiva como a la negativa. El LoRA tiene rango 64 y alpha 64, y se invoca con la palabra activadora `lpcsheet`.

El entrenamiento se realizo exclusivamente con activos de licencia comercial limpia (CC0, CC-BY, OGA-BY), sin componentes NC, SA ni GPL, lo que permite su uso comercial bajo la licencia Apache 2.0 del modelo base. El autor documenta cuatro acciones entrenadas (walk, run, spellcast y jump) con prompts exactos, y recomienda usar el modelo base `FLUX.2-klein-base-4B` en lugar de la variante destilada de 4 pasos `FLUX.2-klein-4B`. No se especifican en la informacion disponible el numero de imagenes de entrenamiento, el numero de pasos totales ni la composicion exacta del dataset.

## Capacidades

- Edicion imagen-a-imagen: transforma un sprite pixel-art de entrada en una hoja de sprites 4×4 alineada.
- Generacion de animaciones en cuatro acciones entrenadas: caminar (walk), correr (run), lanzar hechizo (spellcast) y saltar (jump).
- Consistencia de vistas: produce las cuatro filas (espalda, izquierda, frente, derecha) con cuatro fotogramas por fila.
- Preservacion de estilo: mantiene proporciones chibi RPG, anime 64×64 (MiaoMiaoPixel), armaduras pesadas y personajes no humanos o de ciencia ficcion sin imponer proporciones LPC.
- Flujo texto-a-hoja en dos etapas: un workflow permite generar primero un heroe frontal desde texto (LoRA a fuerza 0,5) y despues convertirlo en hoja 4×4 (LoRA a fuerza 1,0).
- Integracion con ComfyUI mediante dos workflows incluidos, construidos solo con nodos nativos.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni audio: es un modelo exclusivamente de imagen.

## Casos de uso

- Produccion de hojas de sprites para RPG indie: a partir de un sprite frontal unico se obtiene una hoja 4×4 con las cuatro direcciones y cuatro fotogramas, reduciendo el trabajo manual de animacion pixel-art en pipelines de juego 2D.
- Prototipado rapido de personajes: en las primeras fases de diseno se generan variantes de un personaje (paladin, robot, bruja) y se evalua su animacion antes de invertir en arte final.
- Pipeline texto-a-personaje completo: usando el workflow de dos etapas, un prompt de texto genera un heroe frontal y, sin salir de ComfyUI, se convierte en hoja animada, lo que sirve para generar assets de relleno o placeholders.
- Integracion en ComfyUI para artistas tecnicos: los workflows incluidos permiten cargar sprites de 64×64 o 512×512 y producir hojas 1024×1024 con ajustes fijos (20 pasos, CFG 4,0, sampler euler, `Flux2Scheduler`).
- Limpieza de pixeles con PixelOE: tras la generacion a 1024×1024 se aplica PixelOE (`thickness=0`, `mode=k_centroid`) con `pixel_size=4` para obtener 256×256 nativos (64×64 por fotograma) o `pixel_size=2` para 512×512 (128×128 por fotograma), lo que devuelve la rejilla de pixel-art limpia.
- Generacion de assets para juegos con requisitos de licencia estricta: al estar entrenado solo con activos CC0/CC-BY/OGA-BY y sobre un base Apache 2.0, es adecuado para estudios que necesitan trazabilidad de licencias comerciales.
- Exploracion de estilos no humanos: el modelo conserva robots, armaduras y personajes sci-fi, util para juegos con estetica retro-futurista o de fantasia oscura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 4B y se distribuye en fp8 (`flux-2-klein-base-4b-fp8.safetensors`), por lo que la inferencia requiere cargar el UNET fp8, el codificador de texto `qwen_3_4b-fp8.safetensors` y el VAE `flux2-vae.safetensors`.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el uso de fp8 sugiere que puede ejecutarse en GPU de gama alta con suficiente VRAM, pero no se confirma en la documentacion.
- Opciones de despliegue: ComfyUI (flujo principal documentado, con nodos nativos) y la libreria `diffusers` (el repositorio se etiqueta con `library_name: diffusers`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles. Los ajustes recomendados son 20 pasos con `Flux2Scheduler`, CFG 4,0 y sampler euler a 1024×1024 en la etapa 2, y 512×512 en la etapa 1 opcional.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flux2-klein-4b-rpg-spritesheet-edit-v2` (este) | LoRA de edicion sobre FLUX.2-klein-base-4B | Base 4B; LoRA rango 64 | Salida 1024×1024, referencia 512×512 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `black-forest-labs/FLUX.2-klein-base-4B` | Modelo base de difusion | 4B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base referenciado) |
| `black-forest-labs/FLUX.2-klein-4B` | Variante destilada de 4 pasos | 4B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face; el autor recomienda NO usarla con este LoRA |

No se dispone de datos de benchmarks ni de otros LoRA comparables de hojas de sprites en la informacion proporcionada.

## Limitaciones y advertencias

- El LoRA esta entrenado para cuatro acciones concretas (walk, run, spellcast, jump); otras animaciones (ataque, muerte, idle) no estan documentadas y su calidad no esta garantizada.
- Requiere usar el modelo base `FLUX.2-klein-base-4B`, no la variante destilada `FLUX.2-klein-4B`; usar la variante incorrecta degrada el resultado.
- La salida nativa es 1024×1024 y no es pixel-perfect; es necesario aplicar PixelOE (u otro postprocesado) para recuperar la rejilla de pixeles, con `pixel_size=4` o `pixel_size=2` segun el detalle deseado.
- El prompt de entrenamiento y los ejemplos estan en ingles; no hay datos sobre rendimiento con prompts en castellano.
- El modelo de entrada debe ser un sprite frontal desarmado; no se documenta el comportamiento con personajes armados, vistas no frontales o sprites de gran tamano.
- No se han publicado datos de sesgos, tasa de alucinacion ni evaluaciones cuantitativas; el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.
- Aunque la licencia del LoRA y del base es Apache 2.0 y el entrenamiento usa activos comercialmente limpios, el autor no detalla la composicion exacta del dataset, por lo que la trazabilidad completa de los datos no es verificable desde la informacion disponible.
- El condicionamiento `ReferenceLatent` debe conectarse tanto a la condicion positiva como a la negativa; omitir esto en un flujo personalizado puede degradar la fidelidad al sprite de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/Bartholomheow/flux2-klein-4b-rpg-spritesheet-edit-v2
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Workflow ComfyUI (edicion): `workflows/flux2_klein_4x4_spritesheet_edit.json` (en el repositorio)
- Workflow ComfyUI (texto a hoja en dos etapas): `workflows/flux2_klein_4x4_spritesheet_text2sheet_2stage.json` (en el repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
