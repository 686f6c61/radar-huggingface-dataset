# meshackdapaz/bongo-ltx-2-3

## Resumen

LTX-2.3 es un modelo fundacional de generación conjunta de audio y vídeo desarrollado por Lightricks, presentado como una actualización significativa del modelo LTX-2. Se trata de un modelo basado en arquitectura DiT (Diffusion Transformer) que genera vídeo y audio sincronizados dentro de un único modelo, a diferencia de los pipelines habituales que encadenan un generador de vídeo con un generador de audio independiente. El repositorio `meshackdapaz/bongo-ltx-2-3` es una redistribución de los pesos oficiales de LTX-2.3 bajo la librería diffusers, con un tamano de repositorio de 156 GB.

El modelo se distribuye en varias variantes: el checkpoint completo `ltx-2.3-22b-dev` (22 mil millones de parámetros, entrenable en bf16), una versión destilada de 8 pasos con CFG=1, una versión destilada 1.1 con estética y audio mejorados, LoRAs destiladas aplicables al modelo completo, y varios upscalers espaciales (x1.5 y x2) y temporales (x2) para pipelines multietapa. La relevancia actual del modelo reside en su enfoque de ejecución local con pesos abiertos y su capacidad de generar audio y vídeo sincronizados de forma nativa.

La licencia es la LTX-2 Community License Agreement, que permite el uso de los modelos completos, destilados, upscalers y derivados bajo los términos recogidos en el repositorio oficial de Lightricks. El modelo declara soporte para nueve idiomas (inglés, alemán, español, francés, japonés, coreano, chino, italiano y portugués), aunque la model card oficial especifica únicamente inglés como idioma de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para audio y vídeo conjuntos |
| Parametros totales | 22B (variante dev) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en bf16; versiones destiladas de 8 pasos) |
| Idiomas soportados | en, de, es, fr, ja, ko, zh, it, pt (segun tags); la model card oficial indica solo inglés |
| Licencia | ltx-2-community-license-agreement |
| Formato de pesos | safetensors / diffusers (repo de 156 GB) |

## Arquitectura y entrenamiento

LTX-2.3 emplea una arquitectura DiT (Diffusion Transformer) disenada para generar vídeo y audio sincronizados dentro de un mismo modelo. El sistema se organiza como un monorepo con paquetes diferenciados: `ltx-core` para la definición del modelo, `ltx-pipelines` para los pipelines de inferencia y `ltx-trainer` para las capacidades de entrenamiento. El código se ha probado con Python >= 3.12, CUDA > 12.7 y PyTorch ~= 2.7.

El modelo se distribuye en variantes que cubren distintos compromisos entre calidad y coste computacional. La versión completa (`ltx-2.3-22b-dev`) es flexible y entrenable en bf16. Las versiones destiladas (`ltx-2.3-22b-distilled` y `ltx-2.3-22b-distilled-1.1`) reducen la inferencia a 8 pasos con CFG=1, y la 1.1 introduce una experiencia estética distinta y audio mejorado respecto a la 1.0. Además, se publican LoRAs destiladas (`ltx-2.3-22b-distilled-lora-384` y su variante 1.1) aplicables al modelo completo, y upscalers espaciales (x1.5 y x2) y temporales (x2) para pipelines multietapa orientados a mayor resolución y mayor FPS. El modelo base (dev) es completamente entrenable, y el entrenamiento de LoRAs para movimiento, estilo o likeness (sonido y apariencia) puede completarse en menos de una hora en muchos entornos. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video), texto (text-to-video), vídeo (video-to-video) y combinaciones imagen-texto (image-text-to-video).
- Generación de audio a partir de texto, vídeo y audio (text-to-audio, video-to-audio, audio-to-audio).
- Generación conjunta de audio y vídeo sincronizados: text-to-audio-video, image-to-audio-video, image-text-to-audio-video.
- Generación de audio y vídeo en un único modelo, sin necesidad de encadenar generadores separados.
- Upscaling espacial (x1.5 y x2) y temporal (x2) mediante modelos auxiliares para pipelines multietapa.
- Soporte de entrenamiento y fine-tuning del modelo base, incluida la creación de LoRAs e IC-LoRAs.
- Soporte multilingüe declarado en los tags (nueve idiomas), aunque la model card oficial indica inglés como idioma de desarrollo.
- No se menciona soporte de tool calling, function calling ni razonamiento agéntico multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Generación de vídeo publicitario con audio sincronizado: el modelo produce vídeo y audio en una sola pasada, lo que simplifica la creación de clips cortos con locución o efectos de sonido coherentes sin encadenar pipelines separados.
- Doblaje y localización de vídeo: mediante video-to-audio y audio-to-audio se puede regenerar la pista de audio de un clip existente, útil para adaptar contenido a distintos idiomas o estilos.
- Prototipado rápido de storyboards animados: a partir de una imagen fija (image-to-video) se generan secuencias animadas con audio, adecuado para previsualizar escenas antes de producción final.
- Postproducción y restauración: los upscalers espaciales x1.5 y x2 y el temporal x2 permiten aumentar resolución y FPS de material generado o existente en pipelines multietapa.
- Creación de contenido para redes sociales: text-to-audio-video permite generar clips completos con sonido a partir de una descripción textual, reduciendo el número de herramientas implicadas.
- Investigación en generación audiovisual conjunta: al ser un modelo DiT entrenable con pesos abiertos, sirve como base para experimentos de alineación audio-vídeo y fine-tuning con LoRAs en menos de una hora en muchos entornos.
- Generación de efectos de sonido y ambientes: text-to-audio permite producir pistas de audio sin necesidad de generar vídeo, útil para bibliotecas de sonido o videojuegos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint completo tiene 22B parámetros en bf16, lo que implica un peso en memoria del orden de decenas de GB solo para los pesos, antes de activaciones y latentes de vídeo/audio.
- GPU recomendadas: no especificadas en la información disponible. El código requiere CUDA > 12.7 y PyTorch ~= 2.7, lo que orienta a GPUs de datacenter recientes (A100, H100) o GPUs consumer de gama alta con suficiente VRAM.
- Cabe en consumer GPU: no confirmado en la información disponible. Las variantes destiladas de 8 pasos reducen el coste de inferencia, pero el tamano de 22B sugiere que se requiere cuantización o GPUs de gama alta.
- Opciones de despliegue: ComfyUI mediante los nodos LTXVideo integrados en el ComfyUI Manager; codebase PyTorch oficial (`ltx-pipelines`); soporte en Diffusers anunciado como "coming soon"; API Playground en la nube de Lightricks.
- Latencia y throughput estimados: no disponibles. Las versiones destiladas reducen la inferencia a 8 pasos con CFG=1, lo que disminuye el coste frente al modelo completo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, LTX-2.3 se posiciona frente a otros modelos de generación de vídeo con pesos abiertos por su capacidad de generar audio y vídeo sincronizados en un único modelo DiT, característica que no todos los generadores de vídeo abiertos ofrecen de forma nativa.

| Modelo | Parametros | Contexto | Audio nativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.3 (este) | 22B | no disponible | Sí (conjunto) | LTX-2 Community License | Pesos abiertos en HF |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no está disenado ni es capaz de proporcionar información factual.
- Como modelo estadístico, puede amplificar sesgos sociales existentes.
- Puede fallar al generar vídeos que coincidan perfectamente con las indicaciones del prompt.
- El seguimiento de instrucciones depende en gran medida del estilo de prompting empleado.
- Puede generar contenido inapropiado u ofensivo.
- Cuando se genera audio sin habla, la calidad del audio puede ser inferior.
- La licencia LTX-2 Community License Agreement impone condiciones específicas para uso comercial; es necesario revisar el texto completo antes de desplegar en producción.
- La model card oficial indica inglés como idioma de desarrollo, pese a que los tags declaran nueve idiomas; conviene validar el rendimiento multilingüe antes de usarlo en producción.
- Restricciones de resolución: ancho y alto deben ser divisibles por 32, y el número de fotogramas debe ser divisible por 8 + 1; en caso contrario, la entrada debe rellenarse con -1 y recortarse.
- El soporte en Diffusers está anunciado como "coming soon", por lo que la integración vía esa librería puede no estar completa.
- El repositorio redistribuido (`meshackdapaz/bongo-ltx-2-3`) tiene 46 descargas y 0 likes en el momento de la consulta; se recomienda contrastar con los pesos oficiales de Lightricks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/meshackdapaz/bongo-ltx-2-3
- Modelo oficial LTX-2: https://huggingface.co/Lightricks/LTX-2
- Paper: https://huggingface.co/papers/2601.03233
- Repositorio de código: https://github.com/Lightricks/LTX-2
- Licencia: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Demo (playground i2v): https://app.ltx.studio/ltx-2-playground/i2v
- API Playground: https://console.ltx.video/playground/
- Documentación de integración con ComfyUI: https://docs.ltx.video/open-source-model/integration-tools/comfy-ui
- Guía de prompting: https://ltx.video/blog/how-to-prompt-for-ltx-2
- README del trainer: https://github.com/Lightricks/LTX-2/blob/main/packages/ltx-trainer/README.md
- README de pipelines: https://github.com/Lightricks/LTX-2/blob/main/packages/ltx-pipelines/README.md
- Documentación de Diffusers: https://huggingface.co/docs/diffusers/main/en/index
