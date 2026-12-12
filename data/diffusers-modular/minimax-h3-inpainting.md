# diffusers-modular/minimax-h3-inpainting

## Resumen

MiniMax-H3 Inpainting es un conjunto de bloques modulares para la librería Diffusers que habilita la edición de vídeo y audio mediante máscaras sobre el modelo base MiniMax-H3. Lo publica el espacio de Hugging Face `diffusers-modular`, un adaptador (no un modelo independiente) que se apoya en MiniMaxAI/MiniMax-H3 y lo extiende con capacidad de *inpainting* espacio-temporal y de audio. Resuelve un problema concreto: repintar selectivamente regiones de un clip preservando intactos el resto de píxeles, la cámara y la banda sonora original.

La innovación clave es el control del timestep por fila. MiniMax-H3 denoisa una secuencia empaquetada donde cada fila lleva su propio timestep, lo que permite marcar filas como "preservar" (timestep cercano a 1.0, contenido limpio de la fuente) frente a filas "repintar" (timestep del schedule). Esto convierte el inpainting en una operación nativa del modelo en lugar de un truco fuera de distribución. El adaptador se distribuye como código modular con `trust_remote_code`, licencia Apache 2.0 y pesos derivados del modelo base.

Es relevante ahora porque traslada a Diffusers flujos que antes solo existían como workflows de ComfyUI (creados por Ablejones, Nekodificador y drozbay), y porque cubre simultáneamente vídeo y audio, algo poco común en herramientas de edición generativa. El repositorio no contiene pesos propios (0.0 GB): es un adaptador de bloques sobre el checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloques modulares Diffusers sobre transformer de difusión (MiniMax-H3); VAE con compresión 16x y agrupación causal por chunks |
| Parametros totales | no disponible (adaptador; depende de MiniMaxAI/MiniMax-H3) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; clips de 5 a 15 s por pasada |
| Tipos de cuantizacion | no disponible; el ejemplo usa `torch.bfloat16` |
| Idiomas soportados | no disponible (el prompt de ejemplo está en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; bloques de código cargados con `trust_remote_code`; pesos del modelo base en su repo) |

## Arquitectura y entrenamiento

El adaptador no entrena un modelo nuevo: reutiliza el checkpoint MiniMax-H3 y añade lógica de enmascarado sobre su proceso de denoising. MiniMax-H3 denoisa una única secuencia empaquetada en la que cada fila (token) lleva asociado su propio timestep. Ese diseño, pensado originalmente para anclas de keyframe, permite asignar timesteps distintos a subconjuntos de filas y obtener inpainting de forma natural. Las filas con máscara `1` siguen el schedule normal; las filas con máscara `0` se fijan a `max(t, 0.999)` en vídeo y `1.0` en audio, presentando contenido limpio de la fuente como condicionamiento, una distribución que el checkpoint ya conoce.

La máscara se proyecta sobre tres rejillas distintas mediante `pixel_mask_to_row_mask` y `audio_mask_to_row_mask`, con reducción por máximo: la rejilla espacial (compresión 16x del VAE más patch 2x2 del transformer, de modo que un token cubre un patch latente 2x2), la temporal (agrupación causal del VAE con patrón `(1, 4, 4, 4, 4)` que se repite cada 17 fotogramas) y la de audio (40 latentes por segundo, no 24 fotogramas por segundo). Alinear mal cualquiera de las tres produce desincronización o artefactos silenciosos. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Inpainting de vídeo con máscara por píxel: repinta regiones marcadas y preserva exactamente las latentes no marcadas.
- Inpainting de audio: preserva o regenera la banda sonora según `audio_mask`, manteniendo la sincronización labial con el audio original.
- Condicionamiento por imagen de referencia (`MiniMaxH3ImageReference`): sustituye un sujeto del clip a partir de una foto, manteniendo cámara, fondo e iluminación.
- Edición de vídeo a vídeo con prompt textual por plano; el enmascarado relaja la exigencia del prompt pero no la elimina.
- Variante `MiniMaxH3Ref2VAInpaintGeneratorBlocks` sin text-encoder, para despliegues partidos que reciben `prompt_embeds` y `text_token_tags`.
- Reemplazo de fondo combinable con mattes externos (el ejemplo usa el matte LTX-2.5 Alpha-Gen) y armonización de iluminación del sujeto.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de vídeo/audio, no un LLM.

## Casos de uso

- Sustitución de sujetos en postproducción: se enmascara el animal o persona y se aporta una foto de referencia; el modelo lo inserta respetando el movimiento de cámara y la nieve o el bosque originales, útil para planos que no se pueden rodar de nuevo.
- Reemplazo de fondos con matte: se aplica un matte de segmentación (por ejemplo, LTX-2.5 Alpha-Gen), se enmascara el fondo y se pide un nuevo entorno; el sujeto conserva su iluminación gracias a la armonización.
- Limpieza de objetos no deseados en planos rodados: con la partición `t2va` y prompt, se eliminan elementos de la escena sin necesidad de referencia, útil para continuidad entre tomas.
- Doblaje y resincronización labial: conservando la banda sonora original, el modelo anima la boca del sujeto a las palabras ya presentes en el audio, lo que sirve para localización de contenido.
- Edición publicitaria iterativa: al costar la operación según el lienzo del recorte (`crop.py`) y no según el área cambiada, se puede iterar sobre una región pequeña con presupuesto de memoria acotado.
- Corrección de continuidad en series o vídeo corporativo: repintar un objeto que cambia de posición entre fotogramas sin alterar el resto del clip ni el audio.
- Prototipado de efectos en pipelines de Diffusers: al ser bloques modulares, se integra en scripts Python existentes con `ModularPipelineBlocks` en lugar de requerir un editor visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas cualitativas: el decodificador de vídeo, una pila de atención de 36 capas, propaga cambios fuera de la máscara con un halo medido de 5,5/255 a 8 px, 1,2/255 a 32 px y despreciable a 128 px. El ejemplo de la model card usa 28 pasos de inferencia y una pasada de 6 pasos para una sustitución de sujeto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el ejemplo carga los componentes en `bfloat16` sobre `cuda`. El coste de memoria lo determina el lienzo del recorte (`crop.py`), no la fracción de fotograma que cambia.
- GPU recomendadas: no disponible. El ejemplo no especifica modelo de GPU; por el uso de `bfloat16` y atención de 36 capas se orienta a GPUs de centro de datos (A100, H100) o a consumer de gama alta con suficiente VRAM.
- ¿Cabe en GPU consumer? No confirmado. El recorte al sujeto es la palanca de memoria documentada, lo que sugiere que en consumer puede ser viable con recortes pequeños.
- Opciones de despliegue: Diffusers con `ModularPipelineBlocks.from_pretrained(..., trust_remote_code=True)` e `init_pipeline("MiniMaxAI/MiniMax-H3")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles. La model card solo indica clips de 5 a 15 s por pasada y que clips más largos deben procesarse por segmentos.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / duración | Audio nativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 Inpainting (este) | Adaptador de inpainting vídeo+audio sobre MiniMax-H3 | 5-15 s por pasada | Sí, con máscara de audio | Apache 2.0 | Hugging Face, Diffusers modular |
| MiniMaxAI/MiniMax-H3 | Modelo base de generación vídeo+audio | no disponible | Sí | no disponible en la información | Hugging Face |
| LTX-2.5 Alpha-Gen (matte) | Modelo de segmentación/matte para vídeo | no disponible | No aplica | no disponible en la información | Hugging Face (Lightricks) |

La comparación con alternativas de inpainting de vídeo de propósito general no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El decodificador no es perfectamente local: aunque las latentes preservadas se mantienen exactas, los píxeles decodificados cambian hasta 5,5/255 dentro de 8 px del borde de la máscara; confinar el pegado a la máscara descarta ese halo.
- Las máscaras suavizadas (feathered) dejan filas en timesteps intermedios con mezcla de fuente y repintado, lo que produce una banda visible al ampliar y fundir con un plano nítido; se recomienda máscara dura y generar al tamaño del plano.
- La geometría de la máscara condiciona el prompt: una caja ajustada a un cuadrúpedo impide generar una persona de pie; hay que ampliar la máscara más allá del contorno al sustituir sujetos.
- El prompt por plano es obligatorio; el enmascarado lo relaja pero no lo elimina.
- La variante `ref2va` exige al menos una imagen de referencia; el borrado de objetos solo con prompt corresponde a la partición `t2va`.
- Duración limitada a 5-15 s por pasada; clips más largos requieren inpainting por segmentos con riesgo de discontinuidad entre ellos.
- El adaptador requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar antes de usarlo en producción.
- No hay información sobre sesgos, tasas de alucinación visual ni cobertura idiomática del prompt.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial depende también de la licencia del modelo base MiniMax-H3, no detallada en la información disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/diffusers-modular/minimax-h3-inpainting
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Matte de referencia citado en la model card: https://huggingface.co/Lightricks/LTX-2.5-22b-IC-LoRA-Alpha-Gen
- Diffusers (librería): no se proporciona enlace en la información disponible
- Papers, blogs y demos: no disponibles en la información proporcionada
