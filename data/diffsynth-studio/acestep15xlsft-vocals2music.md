# DiffSynth-Studio/acestep15xlsft-vocals2music

## Resumen

`acestep15xlsft-vocals2music` es un modelo Template de la familia ACE-Step, publicado por DiffSynth-Studio, que genera musica de acompanamiento (instrumental) a partir de una pista de voz a capela (vocals), opcionalmente guiada por letra, prompt textual, duracion, BPM y tonalidad. No es un modelo autonomo: se ejecuta dentro del ecosistema DiffSynth-Studio, cargando el modelo base `ACE-Step/acestep-v15-xl-sft` (difusion de audio) junto con sus codificadores de texto (Qwen3-Embedding-0.6B) y su VAE de audio, y el modulo Template objeto de esta ficha.

El peso principal del modelo base ronda los 210 millones de parametros segun los metadatos del Hub, y el repositorio ocupa 0,5 GB. Su relevancia practica es acotada pero concreta: automatiza la produccion de arreglos musicales para voces ya grabadas, un flujo habitual en demos, maquetas y catalogos de audio.

La version actual esta explicitamente limitada a audio con un pulso estable y marcadamente ritmico, lo que condiciona tanto los casos de uso como los resultados esperables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de audio tipo Template sobre ACE-Step-v1.5-XL-sft (pipeline AceStepPipeline + TemplatePipeline) con codificador de texto Qwen3-Embedding-0.6B y VAE de audio |
| Parametros totales | 210.454.528 (metadatos del Hub, pesos completos); el modelo base ACE-Step-v1.5-XL-sft se carga aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en `bfloat16`) |
| Idiomas soportados | No disponible (el ejemplo de la model card usa letras en chino; existe un parametro `vocal_language` con valor `zh`) |
| Licencia | `other` (licencia personalizada; no se detalla en la model card) |
| Formato de pesos | safetensors (repo de 0,5 GB); requiere ademas los safetensors del modelo base y del VAE |

## Arquitectura y entrenamiento

El modelo es un Template de difusion: en lugar de generar audio desde ruido puro, toma un audio acondicionante (la pista de voz a capela, con su `scale`) y, junto con la letra con etiquetas de estructura tipo `[Verse 1]`, `[Pre-Chorus]`, `[Chorus]` o `[Bridge]`, un prompt de texto, duracion, BPM, `keyscale` y `timesignature`, genera el acompanamiento en el espacio latente del VAE de audio. El texto se codifica con Qwen3-Embedding-0.6B. El pipeline de referencia es `AceStepPipeline` combinado con `TemplatePipeline` de DiffSynth-Studio, y la model card recomienda cargar ademas el LoRA `DiffSynth-Studio/acestep15xlsft-lora-music` para mejorar los resultados.

El modelo fino se entrena a partir de `ACE-Step/acestep-v15-xl-sft`, cuya ficha vive en ModelScope. No se publican en la informacion disponible el numero de tokens, la composicion del dataset, la duracion del entrenamiento ni si se aplico RLHF o DPO; tampoco se detalla el metodo de entrenamiento del Template (loRA, adaptacion completa o destilacion). Los hiperparametros de inferencia expuestos en el ejemplo son `num_inference_steps=100`, `cfg_scale=1.0` y `shift=6`, lo que indica un muestreo con classifier-free guidance desactivado por defecto y un desplazamiento del flujo de ruido ajustable.

## Capacidades

- Generacion de musica instrumental de acompanamiento a partir de una pista de voz a capela.
- Acondicionamiento por letra con etiquetas de seccion (`[Verse]`, `[Chorus]`, `[Bridge]`, `[Pre-Chorus]`).
- Control de duracion (en segundos), BPM, tonalidad (`keyscale`, p. ej. `B minor`), compas (`timesignature`) e idioma vocal (`vocal_language`).
- Control de reproducibilidad mediante `seed`.
- Acondicionamiento adicional por prompt textual (p. ej. `"Music with clear vocals"`).
- Entrada de audio con nivel de peso configurable mediante `scale` en `template_inputs`.
- Capacidad multilingue: no confirmada; la model card no enumera idiomas y el ejemplo esta en chino.
- No dispone de tool calling, function calling, modo agente, vision, reconocimiento de voz ni razonamiento en texto.

## Casos de uso

- Maquetas y demos musicales: un compositor graba su voz a capela y el modelo genera un arreglo completo sincronizado con la metrica indicada por `bpm` y `timesignature`, reduciendo el tiempo hasta una primera version escuchable.
- Catalogacion de voces para librerias: dado un fondo de voces a capela con tempo estable, se genera un acompanamiento base homogeneo para cada pista, de modo que el catalogo resulte escuchable y comparable.
- Produccion de contenido en karaoke o playback: grabaciones vocales sin instrumental de las que se quiere una base musical de relleno; el control de `duration` permite ajustar la longitud exacta al corte de video.
- Prototipado rapido de arreglos para A&R: comparar varias propuestas sobre la misma voz cambiando `keyscale`, `bpm` o el prompt de texto, y filtrar por `seed` para quedarse con las variantes mas utiles.
- Generacion de bandas sonoras de fondo para aplicaciones de audio interactivo: cada vez que un usuario registra una melodia cantada, el sistema produce una base instrumental para previsualizacion inmediata.
- Investigacion en generacion de audio condicionada por audio: sirve como referencia reproducible para estudiar la tecnica Template con entrada acondicionante y `scale`, y para comparar distintos `num_inference_steps` y `shift` en la calidad del arreglo.
- Flujos de datos sinteticos para entrenamiento: generar pares voz-instrumental emparejados para tareas de separacion, mezcla o alineacion, siempre que las voces de entrada tengan tempo estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El ejemplo oficial asume GPU NVIDIA con `torch_dtype=torch.bfloat16` y `device="cuda"`; no se publican requisitos de VRAM.
- El modulo Template ocupa 0,5 GB en disco (210,5 M de parametros). A ello se suman el modelo base ACE-Step-v1.5-XL-sft (DiT), el codificador Qwen3-Embedding-0.6B y el VAE de audio, que elevan de forma notable el consumo total de VRAM; la cifra exacta no esta disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el uso de `bfloat16`, GPUs con soporte nativo de bf16 (familia Ampere y posteriores) son las adecuadas; en hardware sin bf16 seria necesario forzar `float16`.
- Cabe en GPU de consumo: no se puede confirmar con los datos disponibles, ya que depende de la VRAM requerida por el modelo base, no incluida en la ficha.
- Opciones de despliegue: el unico camino documentado es DiffSynth-Studio (`pip install -e .` sobre el repositorio de GitHub), cargando los pesos via `modelscope` o el Hub. No se documentan conversiones a GGUF, Ollama, vLLM ni TGI para un modelo de difusion de audio.
- Latencia y throughput: no disponibles. En el ejemplo se ejecutan 100 pasos de inferencia con `cfg_scale=1.0` para 160 segundos de audio; el tiempo real depende de la GPU y no se reporta.

## Comparativa con modelos similares

No disponible. La model card no menciona modelos alternativos de generacion de acompanamiento a partir de voz, y no hay benchmarks publicados en la informacion proporcionada para establecer comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffSynth-Studio/acestep15xlsft-vocals2music | 210,5 M (modulo Template) + modelo base ACE-Step-v1.5-XL-sft | No disponible | No disponible | other | Hub de Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Restriccion funcional explicita de la model card: solo funciona con audio de entrada que tenga un pulso estable y un ritmo marcado; voces libres, rubato o sin percusión clara quedan fuera del alcance declarado.
- El parametro `vocal_language` existe en el codigo de ejemplo, pero la ficha no documenta que idiomas estan soportados; el unico caso verificado es `zh`.
- No es un modelo autonomo: requiere el modelo base `ACE-Step/acestep-v15-xl-sft`, Qwen3-Embedding-0.6B y el VAE. Cualquier cambio de version en esos componentes puede romper la reproducibilidad.
- Licencia `other` sin texto explicito en la model card: antes de un uso comercial hay que consultar los terminos de la ficha en el Hub y los del modelo base y del codificador Qwen3-Embedding.
- Riesgo de alucinacion en el sentido de artefactos de audio (desajustes ritmicos, instrumentacion incoherente con la letra o con la estructura marcada); el modelo no dispone de mecanismo de verificacion de la salida.
- El repo es reciente (creado el 2026-12-29) y sin senales de adopcion (0 descargas, 0 likes), por lo que no hay evidencia publica de estabilidad en produccion.
- El elevado numero de pasos por defecto (100) implica coste de inferencia alto y conviene ajustarlo antes de desplegar en un flujo interactivo.
- No se documenta el metodo de entrenamiento ni el dataset, lo que impide evaluar sesgos de estilo o instrumentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DiffSynth-Studio/acestep15xlsft-vocals2music
- Modelo base (ModelScope): https://modelscope.cn/models/ACE-Step/acestep-v15-xl-sft
- LoRA recomendado: https://huggingface.co/DiffSynth-Studio/acestep15xlsft-lora-music
- Repositorio de codigo DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
