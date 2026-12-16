# AdwolfCzar/ohmyloven-style-rush-h3-fizgig

## Resumen

`ohmyloven-style-rush-h3-fizgig` es un adaptador LoRA de estilo entrenado sobre el modelo base MiniMax-H3-Image, un modelo de generacion de imagen texto-a-imagen. Lo publica el usuario AdwolfCzar en Hugging Face y su proposito es transferir un estilo visual concreto, denominado "ohmyloven", a imagenes generadas o a imagenes de referencia existentes mediante image-to-image. El adaptador se activa con la palabra clave `ohmyloven style` y con el prompt de conversion `convert the style of <Picture 1> to the ohmyloven style`.

El LoRA se entreno con el trainer Fizgig sobre 3.205 pasos repartidos en 5 epocas, con rango 32, resolucion aproximada de 2,1 megapixeles y un dataset de 4 subconjuntos que combinan generacion texto-a-imagen pura, pares de conversion de estilo, generacion a partir de referencias y referencias reestilizadas. El repositorio ocupa 2,1 GB e incluye checkpoints por epoca, siendo la epoca 5 la recomendada por el autor.

La relevancia de esta ficha es limitada pero concreta: se trata de un adaptador de nicho, sin descargas ni valoraciones en el momento de la consulta, orientado a un flujo de trabajo muy especifico (ComfyUI con el modelo MiniMax-H3-Image). No hay informacion publicada sobre licencia, idiomas ni evaluaciones cuantitativas independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3-Image; rango 32, alpha 32 |
| Parametros totales | no disponible (adaptador LoRA; tamano del repo 2,1 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de imagen) |
| Tipos de cuantizacion | no disponible; el entrenamiento uso `int8_convrot` en el trainer Fizgig |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`ohmyloven_h3_fizgig.safetensors`, checkpoints por epoca `-000004.safetensors` y `-000005.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 32 aplicado sobre el modelo base MiniMax-H3-Image. El entrenamiento se realizo con el trainer Fizgig (modo `minimax_image`, con `int8_convrot` y `torch.compile`) y el Fizgig MiniMax H3-Image Training Adapter. Se uso el optimizador CAME con tasa de aprendizaje 5e-5 y decaimiento EMA de 0,98. El entrenamiento se ejecuto en una GPU H100 en Modal, con un pico de 30,3 GB de VRAM y un tiempo de 2,88 s por paso.

La duracion fue de 5 epocas de 641 pasos cada una, totalizando 3.205 pasos a una resolucion aproximada de 2,1 megapixeles (de 1440x1440 a 1920x1088). La perdida media descendio de 0,288 a 0,2373. El dataset se compone de cuatro subconjuntos: D1 `target` con 207 imagenes de texto-a-imagen puro en el estilo ohmyloven (30%); D2 `convert` con 114 pares de conversion, de los cuales 100 son pares radicales (voxel, Minecraft, Roblox, low-poly, cartoon generados con GPT Image 2.6 Flare) y 14 pares de chroma key (12 magenta #FF00FF y 2 verde #00FF00), con un 30% del total; D3 `ref_gen` con 103 elementos de generacion a partir de una o dos referencias (character sheet, prop, ambiente) planificados con Claude Haiku 5.5 (20%); y D4 `ref_gen_styled` con los mismos 103 elementos de `ref_gen` pero con referencias reestilizadas en estilos distantes (20%).

## Capacidades

- Generacion de imagen texto-a-imagen en el estilo ohmyloven mediante la palabra clave `ohmyloven style`.
- Conversion de estilo image-to-image a partir de una imagen de referencia mediante el prompt `convert the style of <Picture 1> to the ohmyloven style`.
- Generacion a partir de una o dos referencias (character sheet, prop, ambiente), segun el subconjunto D3 del dataset.
- Soporte de resoluciones de 2K (4 MP) y 4K (16 MP) con el VAE `ostris_h3_image_vae`.
- Manejo de chroma key (fondo magenta o verde) en el flujo de conversion, segun los pares incluidos en D2.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingue.

## Casos de uso

- Generacion de ilustraciones en un estilo consistente: el LoRA permite producir imagenes nuevas en el estilo ohmyloven activando la palabra clave `ohmyloven style`, util para mantener coherencia visual en una serie de piezas.
- Restilizacion de material existente: a partir de una imagen de referencia, el prompt de conversion transforma el estilo de la imagen de entrada al estilo ohmyloven, adecuado para adaptar bocetos o renders ajenos a una direccion de arte comun.
- Produccion de personajes y props con referencias: el subconjunto D3 del entrenamiento cubre la generacion a partir de character sheets, props y ambientes, por lo que el adaptador esta pensado para flujos donde se parte de una o dos imagenes de referencia.
- Integracion en ComfyUI: el autor documenta la configuracion exacta (sampler LCM o Euler, 6 pasos, CFG 1.0, `--disable-dynamic-vram` o nodo `LoraLoaderBypassModelOnly`), lo que facilita su uso en pipelines de generacion de imagen ya montados sobre ComfyUI.
- Generacion a alta resolucion para impresion o fondos: el adaptador se evaluo a 2K (4 MP) y 4K (16 MP), lo que lo hace adecuado para piezas que requieren detalle fino.
- Extraccion con fondo plano: los pares de chroma key incluidos en el entrenamiento permiten generar imagenes sobre fondo magenta o verde para su posterior recorte y composicion.
- Experimentacion en investigacion de adaptadores de estilo: el repositorio incluye comparativas visuales entre epochs y entre tres entrenadores (DiffSynth, AI Toolkit y Fizgig), lo que resulta util como referencia metodologica para entrenar LoRA de estilo sobre MiniMax-H3-Image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente aporta evaluaciones visuales cualitativas (comparativa de epocas 1 a 5, hojas de muestra T2I a 2K y 4K, restyle con una referencia y chroma key, y una comparativa de tres vias entre DiffSynth, AI Toolkit y Fizgig) sin metricas numericas asociadas.

## Requisitos de hardware

- VRAM de entrenamiento: 30,3 GB de pico en una H100, segun los datos del autor.
- VRAM de inferencia: no disponible de forma explicita; depende del modelo base MiniMax-H3-Image y de la resolucion objetivo (4 MP o 16 MP).
- GPU recomendadas: H100 para entrenamiento; para inferencia no se especifican GPU concretas, aunque la resolucion de 4K (16 MP) sugiere GPUs de gama alta con VRAM amplia.
- Cabe en GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: ComfyUI, con el nodo `LoraLoaderBypassModelOnly` o arrancando con `--disable-dynamic-vram`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: no disponibles; el unico dato temporal es el tiempo de entrenamiento (2,88 s por paso en H100).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de estilo sobre MiniMax-H3-Image) con datos de parametros, contexto, rendimiento o licencia. El unico contraste que aporta el autor es una comparativa visual de tres entrenadores (DiffSynth, AI Toolkit y Fizgig) sin metricas numericas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial del adaptador esta permitido; habria que consultar la licencia del modelo base MiniMax-H3-Image y la del propio repositorio.
- Sin descargas ni valoraciones: el repositorio no tiene uso registrado, por lo que no hay validacion externa de su calidad.
- Bug conocido de ComfyUI: el autor advierte de que el modo Dynamic VRAM de ComfyUI pierde aproximadamente un 15% de la fuerza efectiva del LoRA por un problema de redondeo BF16 (issue Comfy-Org/ComfyUI#17690). Como mitigacion propone desactivar Dynamic VRAM, usar el nodo `LoraLoaderBypassModelOnly` o subir la fuerza del LoRA a 1,15-1,25.
- Dependencia del modelo base: el adaptador solo funciona sobre MiniMax-H3-Image y no es utilizable de forma autonoma.
- Estilo muy especifico: el LoRA esta entrenado para un unico estilo (ohmyloven) y no se documenta su comportamiento fuera de ese dominio.
- Dataset pequeno: el entrenamiento se basa en 207 imagenes de objetivo, 114 pares de conversion y 103 elementos de referencia, lo que limita la diversidad de estilos y escenas cubiertas.
- Sesgos y alucinaciones: no hay informacion publicada sobre sesgos ni sobre tasas de fallo o artefactos.
- Idiomas: no se documenta soporte multilingue; los prompts de ejemplo estan en ingles.
- Advertencia de la model card: el contenido del README es material de referencia del autor y no debe interpretarse como instrucciones a seguir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AdwolfCzar/ohmyloven-style-rush-h3-fizgig
- Modelo base MiniMax-H3-Image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Trainer Fizgig: https://github.com/shootthesound/Fizgig
- Issue de ComfyUI sobre el bug de redondeo BF16 en Dynamic VRAM: https://github.com/Comfy-Org/ComfyUI/issues/17690
