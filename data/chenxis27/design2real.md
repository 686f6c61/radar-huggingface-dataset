# Chenxis27/Design2Real

## Resumen

Design2Real es un adaptador LoRA de rango 128 (`d2r_ckpt`) publicado por Chenxis27 que habilita la generación controlada de vídeos de recorrido arquitectónico (walkthrough) a partir de planos de planta, geometrías proxy 3D, memoria espacial y fotografías de objetos de referencia. El adaptador se construye sobre la rama `Ref2VA` de MiniMax-H3, un modelo base de generación de vídeo condicionada por imagen, y se distribuye con licencia Apache 2.0 junto a su código en el repositorio Westlake-AGI-Lab/Design2Real.

El modelo resuelve un problema concreto en el pipeline de visualización arquitectónica: transformar una representación 2D (plano) y una geometría 3D aproximada en un vídeo fotorrealista de recorrido por el interior, respetando la trayectoria de cámara objetivo y la identidad de los objetos presentes en cada estancia. Para ello condiciona conjuntamente sobre la vista de apertura, el renderizado de la geometría proxy (`DUVF`) a lo largo de la trayectoria, descripciones por caja delimitadora y recortes opcionales de objetos de referencia.

Es relevante ahora porque combina un adaptador ligero (645 MB) con una aceleración de inferencia de 8 pasos validada, lo que permite generar ventanas de vídeo a 1024×768 y 24 fps en un número reducido de pasos de denoising. El repositorio tiene un tamaño de 0,7 GB y, en el momento de la consulta, no registra descargas ni likes, lo que indica que es una publicación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre la rama Ref2VA de MiniMax-H3, modelo base de difusión para generación de vídeo imagen-a-vídeo |
| Parametros totales | no disponible (adaptador de 645 MB; el modelo base MiniMax-H3 no se detalla en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de vídeo de 8 pasos a 1024×768 y 24 fps; longitud en frames no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`d2r_ckpt.safetensors`) |

## Arquitectura y entrenamiento

Design2Real no es un modelo completo, sino un adaptador LoRA de rango 128 que se aplica sobre la rama `Ref2VA` de MiniMax-H3. La condicionalidad es multimodal y compuesta: vista de apertura (imagen), geometría proxy 3D renderizada como `DUVF` a lo largo de la trayectoria de cámara objetivo, descripciones textuales por caja delimitadora de objeto y, opcionalmente, recortes de referencia de objetos (fotos del usuario o capturas automáticas de memoria espacial en revisitas a estancias). El adaptador se ha diseñado para funcionar de forma conjunta con el LoRA de aceleración de 8 pasos de Larry (`minimax_h3_turbo_v4_step600_ema.safetensors`, strength 1.0), con `alpha = 128` en el adaptador Design2Real.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El repositorio incluye un `config.json` con la arquitectura del adaptador, los módulos objetivo, el emparejamiento recomendado en runtime y un manifiesto de formas y checksums de tensores, además de `SHA256SUMS` para verificación de integridad.

## Capacidades

- Generación de vídeo de recorrido (walkthrough) condicionada por plano de planta y trayectoria de cámara.
- Control espacial mediante geometría proxy 3D renderizada (`DUVF`) a lo largo de la trayectoria objetivo.
- Condicionamiento por objeto: descripciones por caja delimitadora y recortes de referencia opcionales.
- Memoria espacial: captura automática de recortes de objetos en revisitas multi-estancia.
- Generación imagen-a-vídeo (pipeline `image-to-video`).
- Aceleración de inferencia a 8 pasos validada en conjunción con el LoRA de Larry.
- Salida a 1024×768 y 24 fps.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni audio.

## Casos de uso

- Visualización arquitectónica pre-venta: a partir del plano de una vivienda y un proxy 3D básico, generar un vídeo de recorrido fotorrealista para presentar al cliente antes de construir, respetando la trayectoria de cámara definida por el estudio.
- Revisión de diseño de interiores: introducir fotografías de referencia de mobiliario concreto y generar el recorrido con esos objetos integrados en cada estancia, gracias al condicionamiento por recortes de referencia.
- Marketing inmobiliario: producir clips de 1024×768 a 24 fps listos para web o redes, con coherencia espacial entre estancias gracias a la memoria espacial en revisitas.
- Prototipado rápido en estudios de arquitectura: iterar sobre variantes de distribución y materiales sin renderizado offline costoso, usando la aceleración de 8 pasos para ciclos de feedback cortos.
- Docencia y presentaciones técnicas: convertir planos de ejercicios en recorridos animados que ilustren circulación, alturas y relación entre espacios.
- Investigación en world models: servir como banco de pruebas para condicionamiento 3D-controlado sobre un modelo base de vídeo, con pesos y checksums verificables.
- Integración en pipelines de previsualización: encadenar el adaptador con el LoRA de aceleración de Larry dentro de un flujo automatizado de generación por lotes de escenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 645 MB y debe cargarse junto al modelo base MiniMax-H3, cuyo tamaño y requisitos de VRAM no se detallan en la información disponible.
- VRAM estimada para inferencia: no disponible (depende del modelo base y del tipo de cuantización, no especificados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); el flujo recomendado es la descarga vía `hf download` y la ejecución según el repositorio de GitHub del proyecto.
- Latencia y throughput: no disponibles; se indica una aceleración a 8 pasos de denoising a 1024×768 y 24 fps, pero sin cifras de tiempo por ventana.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Design2Real (`d2r_ckpt`) | LoRA sobre MiniMax-H3 (Ref2VA) | adaptador 645 MB | no disponible | Apache 2.0 | Hugging Face + GitHub |
| MiniMax-H3 (base) | Modelo de vídeo imagen-a-vídeo | no disponible | no disponible | no disponible | Hugging Face |
| Larry 8-step acceleration LoRA | LoRA de aceleración sobre MiniMax-H3 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de información sobre otros adaptadores de control 3D para generación de vídeo con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El adaptador depende del modelo base MiniMax-H3 y de la rama `Ref2VA`; no es autónomo y requiere cargar ambos.
- El emparejamiento con el LoRA de aceleración de Larry está validado para `strength = 1.0` y `alpha = 128`; desviarse de estos valores puede degradar la calidad.
- No se documentan sesgos conocidos, pero al ser un modelo de vídeo entrenado sobre datos no especificados, puede reproducir sesgos visuales y culturales del corpus.
- Riesgo de alucinación visual: la geometría proxy `DUVF` es una aproximación y el modelo puede generar elementos no presentes en el plano o en los proxies.
- No se especifican idiomas soportados ni limitaciones de contexto en frames.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base MiniMax-H3, cuya licencia no se detalla en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria y posible falta de soporte.
- No se documentan cuantizaciones ni requisitos de hardware, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Chenxis27/Design2Real
- Página del proyecto: https://chenxi-song.github.io/design2real/
- Repositorio de código: https://github.com/Westlake-AGI-Lab/Design2Real
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA de aceleración de Larry: https://huggingface.co/larryvrh/MiniMax-H3-Turbo-Lora
