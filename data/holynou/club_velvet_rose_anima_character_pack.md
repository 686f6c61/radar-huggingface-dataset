# Holynou/Club_Velvet_Rose_Anima_Character_Pack

## Resumen

Club Velvet Rose — Anima Character Pack es un LoRA experimental de personaje y estilo para el modelo base Anima Base v1.0 (circlestone-labs/Anima), publicado por el usuario Holynou en Hugging Face. Su objetivo original era reproducir el estilo visual del videojuego Club Velvet Rose de Lesson of Passion, aunque durante el entrenamiento aprendio tambien a reproducir varios personajes individuales sin palabras de activacion (trigger words) dedicadas.

Se trata de un adaptador de bajo rango (rank 64, alpha 48) entrenado sobre 132 imagenes con el optimizador CAME y el planificador Rex Annealing Warm Restarts. El checkpoint publicado corresponde a la epoca 37 de 40, elegida como compromiso entre fidelidad de personaje y estabilidad visual. El autor reconoce que no alcanzo su estandar personal de calidad y lo comparte como material experimental.

El modelo es relevante dentro del ecosistema de generacion de imagenes 3D estilizadas para ComfyUI y Stable Diffusion WebUI Forge, aunque su licencia no comercial y las limitaciones declaradas (distorsion facial, sobreajuste leve, inconsistencia en ciertos personajes) lo restringen a experimentacion y prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Anima Base v1.0, modelo de difusion text-to-image |
| Parametros totales | No disponible (rank de red 64, alpha 48; tamano del repo 0.3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No disponible (prompts en texto; el modelo card no declara idiomas) |
| Licencia | circlestone-labs-non-commercial-license (no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 48 aplicado sobre el modelo base Anima Base v1.0 de circlestone-labs. El entrenamiento se realizo con el optimizador CAME y el planificador de tasa de aprendizaje Rex Annealing Warm Restarts, sobre un conjunto de 132 imagenes extraidas del videojuego Club Velvet Rose (version Flash original de Lesson of Passion). La version de entrenamiento publicada es la V3, con checkpoint final en la epoca 37 de 40.

No se dispone de informacion sobre el numero total de tokens, composicion detallada del dataset ni tecnicas adicionales como RLHF o DPO, que no aplican a un LoRA de difusion. El autor indica que el LoRA aprendio a asociar combinaciones de etiquetas descriptivas con personajes concretos (Zara, Teri, Alex, Veronica, Natasha y Miranda) sin necesidad de trigger words, aunque la fidelidad depende fuertemente de las etiquetas empleadas. Las imagenes de ejemplo originales incluyen metadatos de generacion embebidos.

## Capacidades

- Generacion de imagenes text-to-image en estilo 3D renderizado mediante la etiqueta `3d` en el prompt positivo.
- Reproduccion de seis personajes del juego (Zara, Teri, Alex, Veronica, Natasha, Miranda) mediante combinaciones especificas de etiquetas descriptivas, sin trigger words dedicadas.
- Adaptacion como modelo de estilo general: el autor sugiere mover `3d` al prompt negativo y anadir etiquetas de artista o estilo para cambiar la estetica.
- Integracion con ComfyUI y Stable Diffusion WebUI Forge.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo de generacion de imagenes.
- No dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Prototipado de personajes para proyectos derivados de Club Velvet Rose: el LoRA reproduce los rasgos de Zara, Teri, Alex, Veronica, Natasha y Miranda a partir de combinaciones de etiquetas, util para previsualizaciones de fan art o material de referencia.
- Generacion de ilustraciones con estetica 3D coherente con el juego original: anadiendo `3d` al prompt positivo se obtiene el estilo renderizado de la obra, adecuado para banners, portadas o moodboards.
- Flujos de trabajo en ComfyUI: el LoRA se puede encadenar con nodos de ADetailer y img2img para corregir rostros, tal como recomienda el autor, integrándose en pipelines de generacion por lotes.
- Experimentacion con estilos alternativos: mover `3d` al prompt negativo y anadir etiquetas de artista permite usarlo como base estilistica general en proyectos artisticos exploratorios.
- Investigacion sobre LoRA sin trigger words: el caso ilustra como un adaptador puede aprender asociaciones implicitas de personaje a partir de etiquetas descriptivas, util para estudios sobre representacion en modelos de difusion.
- Docencia y demostraciones de ajuste fino de LoRA: con 132 imagenes y configuracion documentada (rank 64, alpha 48, CAME, Rex Annealing), sirve como ejemplo reproducible de entrenamiento de adaptadores de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; el LoRA pesa aproximadamente 0.3 GB y se suma a la VRAM requerida por el modelo base Anima Base v1.0, cuyo consumo no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion; el autor no indica requisitos de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; depende del modelo base Anima, no documentado en esta ficha.
- Opciones de despliegue: ComfyUI y Stable Diffusion WebUI Forge son los entornos soportados explicitamente por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Club Velvet Rose — Anima Character Pack | LoRA de personaje/estilo | Anima Base v1.0 | circlestone-labs-non-commercial-license | Hugging Face (Holynou) |
| No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros LoRA de personaje comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Distorsion facial e inconsistencia en los rasgos de la cara; el autor recomienda encarecidamente usar ADetailer con un detector facial dedicado y un flujo img2img con "Skip img2img".
- Sobreajuste leve en el checkpoint publicado (epoca 37); checkpoints posteriores mostraban signos mas notables de sobreajuste.
- Natasha y Miranda son menos consistentes que el resto de personajes.
- El tatuaje y el vestuario caracteristicos de Natasha no se reproducen de forma fiable.
- Generar personajes sin mascara puede producir resultados inconsistentes, ya que la mayoria de imagenes de entrenamiento mostraban mascaras y estas se consideran parte de su apariencia central.
- La fidelidad de los personajes depende fuertemente de las etiquetas descriptivas empleadas; no existen trigger words dedicadas.
- Licencia no comercial (circlestone-labs-non-commercial-license): no se permite uso comercial sin autorizacion; revisar el enlace de licencia del modelo base.
- El autor reconoce que el modelo no alcanzo su estandar personal de calidad; debe tratarse como material experimental.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio del juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Holynou/Club_Velvet_Rose_Anima_Character_Pack
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Licencia del modelo base: https://huggingface.co/circlestone-labs/Anima/blob/main/LICENSE.md
- Imagen de ejemplo Zara: https://huggingface.co/Holynou/Club_Velvet_Rose_Anima_Character_Pack/resolve/main/examples/00057-2816916361.png
- Imagen de ejemplo Teri: https://huggingface.co/Holynou/Club_Velvet_Rose_Anima_Character_Pack/resolve/main/examples/00021-685007482.png
- Imagen de ejemplo Alex: https://huggingface.co/Holynou/Club_Velvet_Rose_Anima_Character_Pack/resolve/main/examples/00060-2169005544.png
- Imagen de ejemplo Veronica: https://huggingface.co/Holynou/Club_Velvet_Rose_Anima_Character_Pack/resolve/main/examples/00061-3811281609.png
- Imagen de ejemplo Natasha: https://huggingface.co/Holynou/Club_Velvet_Rose_Anima_Character_Pack/resolve/main/examples/00022-770457054.png
