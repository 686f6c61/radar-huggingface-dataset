# duongve/MossYume

## Resumen

MossYume es un modelo de generacion de imagenes texto-a-imagen desarrollado por el usuario independiente duongve como un fine-tune de MOSS-Image-Base, el modelo fundacional de generacion de imagenes de OpenMOSS-Team. El objetivo declarado del proyecto es corregir las inconsistencias anatomicas y la distribucion irregular de pesos del modelo base original, ofreciendo una alternativa mas estable tanto para estilos anime como realistas. El proyecto es un experimento comunitario sin vinculacion con laboratorios o empresas de investigacion.

La version v0.1 se entreno sobre 20 millones de imagenes seleccionadas manualmente, sin imagenes generadas por IA ni destilacion de modelos, manteniendo una proporcion equilibrada 1:1 entre anime y realismo, y con entrenamiento a resoluciones dinamicas entre 1024 y 2048 pixeles. La version v0.2 reutiliza el mismo dataset pero anade prompting basado en layout y JSON, incorporando ademas una metodologia de "sanado" (healing) inspirada en el trabajo de KBlueLeaf sobre MOSS-Image-heal, modificada para evitar el olvido catastrofico y permitir aprender conocimiento nuevo.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado como checkpoint base limpio, sin SFT, lo que lo hace adecuado para entrenamiento posterior o creacion de LoRAs. Su soporte nativo de hasta 2048x2048 y su comprension profunda de etiquetas Danbooru lo orientan claramente al ecosistema de generacion de ilustracion anime y realista de alta resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (backbone MOSS-Image-Base fine-tuneado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; encoder de texto Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles por las etiquetas Danbooru) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 45,4 GB; probablemente safetensors/diffusers) |

## Arquitectura y entrenamiento

MossYume es un fine-tune del backbone de MOSS-Image-Base, un modelo de generacion de imagenes de OpenMOSS-Team. La arquitectura combina tres componentes: un text encoder Qwen3.5-9B preentrenado, un VAE Flux.2 preentrenado y el backbone de imagen MOSS-Image-Base fine-tuneado. El entrenamiento de la v0.1 se realizo sobre 20 millones de imagenes curadas manualmente, sin imagenes sinteticas ni destilacion, con una distribucion equilibrada 1:1 entre anime y realismo y resoluciones dinamicas entre 1024 y 2048 pixeles. Las fuentes de datos anime incluyen Danbooru (actualizado hasta el 4 de septiembre de 2026), e621, Gelbooru, Pixiv y Konachan, con otros datasets actualizados al menos hasta el 30 de julio de 2026.

La v0.2 mantiene el mismo dataset pero incorpora prompting basado en layout y JSON para facilitar el control de la composicion. Ademas aplica una metodologia propia de "healing" (sanado) inspirada en KBlueLeaf/MOSS-Image-heal, modificada para estabilizar el modelo, evitar el olvido catastrofico y permitir la adquisicion de conocimiento nuevo. El resultado es un checkpoint base limpio, sin SFT, pensado como punto de partida para ajuste posterior o LoRAs. No se detalla el numero de tokens de entrenamiento ni el uso de RLHF/DPO, dado que es un modelo de difusion y no un modelo de lenguaje.

## Capacidades

- Generacion de imagenes texto-a-imagen de alta calidad con lineas nitidas, colores vibrantes y sombreado suave.
- Generacion de ilustracion anime con comprension profunda de etiquetas Danbooru y conceptos de personajes.
- Generacion fotorrealista, gracias al entrenamiento equilibrado 1:1 entre anime y realismo.
- Soporte nativo de alta resolucion hasta 2048x2048.
- Renderizado detallado de accesorios complejos, texturas de tela, peinados y fondos.
- Control de composicion mediante prompting de layout y JSON (v0.2).
- Base limpia sin SFT, apta para fine-tuning posterior y creacion de LoRAs.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Generacion de ilustracion anime para produccion editorial: el modelo entiende etiquetas Danbooru y conceptos de personajes, lo que permite generar ilustraciones coherentes a partir de prompts detallados para portadas, articulos o merchandising.
- Creacion de arte conceptual fotorrealista: gracias al entrenamiento 1:1 con datos realistas, puede emplearse para bocetos de entornos, productos o escenarios con acabado fotografico.
- Generacion a alta resolucion para impresion: el soporte nativo de 2048x2048 permite producir imagenes listas para formatos de impresion sin reescalado posterior.
- Entrenamiento de LoRAs de personajes o estilos: al ser un checkpoint base sin SFT, es un punto de partida idoneo para que la comunidad entrene adaptadores especificos sobre el.
- Control de composicion mediante layout JSON: en pipelines de generacion por lotes, el prompting estructurado de la v0.2 facilita posicionar elementos de forma reproducible.
- Prototipado rapido en ComfyUI: el modelo esta etiquetado para ComfyUI, lo que permite integrarlo en flujos de trabajo nodales para iterar sobre variaciones de estilo y composicion.
- Generacion de assets para videojuegos o narrativa visual: la comprension de personajes y accesorios complejos ayuda a mantener consistencia en ilustraciones de fichas de personaje y escenarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 45,4 GB, lo que sugiere pesos de gran tamano y requisitos de VRAM elevados para inferencia a resolucion completa.
- GPU recomendadas: no disponible. Por el tamano del repo y el soporte de 2048x2048, se requiere previsiblemente hardware de gama alta (A100, H100 o RTX 4090) para inferencia comoda, aunque no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del checkpoint hace poco probable su ejecucion en GPUs de gama media sin cuantizacion, dato no disponible.
- Opciones de despliegue: ComfyUI (soporte explicito por etiqueta); otras opciones como vLLM, llama.cpp, Ollama o TGI no son aplicables a un modelo de difusion y no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MossYume | no disponible | hasta 2048x2048 | Apache 2.0 | Hugging Face (duongve/MossYume) |
| MOSS-Image-Base | no disponible | no disponible | no disponible | Hugging Face (OpenMOSS-Team/MOSS-Image-Base) |
| MOSS-Image-heal | no disponible | no disponible | no disponible | Hugging Face (KBlueLeaf/MOSS-Image-heal) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. Otras alternativas del mismo segmento (por ejemplo, modelos de difusion para anime como los basados en SDXL o Illustrious) no se documentan en la informacion disponible.

## Limitaciones y advertencias

- Proyecto comunitario independiente: no cuenta con el respaldo de un laboratorio o empresa, lo que implica menor garantia de mantenimiento y soporte.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir anatomia incorrecta, artefactos o incoherencias, aunque el fine-tune busca mitigar las del modelo base.
- Sesgos de datos: el entrenamiento con Danbooru, e621, Gelbooru, Pixiv y Konachan puede heredar sesgos de estilo, demografia y contenido de esas plataformas.
- Idioma: no se documentan idiomas soportados; la dependencia de etiquetas Danbooru sugiere que los prompts en ingles funcionan mejor.
- Sin SFT: al ser un checkpoint base limpio, puede requerir ajuste o LoRAs para alcanzar resultados pulidos en dominios concretos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias y condiciones de los datasets de origen y del modelo base.
- Cuantizaciones y formatos de pesos no documentados: la integracion en pipelines distintos de ComfyUI puede requerir conversion manual.
- No se documentan resultados de benchmarks, por lo que la calidad relativa frente a alternativas no esta cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duongve/MossYume
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Referencia de healing (KBlueLeaf): https://huggingface.co/KBlueLeaf/MOSS-Image-heal
- Perfil de narugo1992 (dataset Danbooru): https://huggingface.co/narugo
- Perfil de OpenMOSS-Team: https://huggingface.co/OpenMOSS-Team
- Perfil de Neta.art: https://huggingface.co/neta-art
