# elismasilva/ltx2.3_image_custom_blocks

## Resumen

LTX 2 Image custom modular blocks es una coleccion de bloques modulares para la libreria Diffusers que extiende el modelo base `elismasilva/ltx2.3-image-base` con capacidad de image-to-image, ademas de un pipeline unificado `AutoBlocks` que combina text-to-image e img2img en una sola interfaz. Lo desarrolla el usuario elismasilva y se publica bajo licencia Apache 2.0. No es un modelo de pesos nuevos, sino una capa de orquestacion: los bloques definen el grafo de inferencia y delegan la carga de los componentes reales (text encoder, transformer, VAE, scheduler) en el modelo base.

El problema que resuelve es la rigidez de los pipelines de difusion tradicionales: en lugar de tener pipelines separados para text-to-image e image-to-image, el autor propone un unico pipeline modular que elige el flujo segun las entradas que recibe (solo prompt, o prompt mas imagen). Esto simplifica el codigo de aplicacion y permite reutilizar los mismos componentes y helpers matematicos del transformer de LTX2 (atencion, modulacion y utilidades rotatorias) sin duplicar logica.

Es relevante para desarrolladores que trabajan con Diffusers y quieren una via de integracion limpia para generacion y edicion de imagenes con la familia LTX 2, con control fino sobre sigmas, timesteps, guidance, PAG y parametros de conversion de imagen a latentes. El repositorio tiene 8 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto experimental de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion modular sobre transformer LTX 2 Image (bloques Diffusers); no se especifica el numero de capas ni dimension del transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; la ventana de texto depende del text encoder Gemma del modelo base) |
| Tipos de cuantizacion | no disponible (la model card solo muestra carga en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible para este repositorio (contiene bloques y codigo de pipeline); los pesos se cargan desde `elismasilva/ltx2.3-image-base` |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: define seis bloques modulares que componen el grafo de inferencia. `LTX2ImageTextEncoderStep` codifica los prompts en estados ocultos empaquetados por capa de Gemma; `LTX2ImageConnectorStep` adapta esos estados con los conectores de texto a imagen; `LTX2ImageVaeEncoderStep` codifica opcionalmente una imagen de entrada para img2img; `LTX2ImagePrepareLatentsStep` prepara latentes de un solo fotograma y timesteps FlowMatch; `LTX2ImageDenoiseStep` ejecuta el bucle de denoising de LTX 2 Image; y `LTX2ImageDecodeStep` decodifica latentes a imagen o devuelve la salida latente.

La model card indica que el transformer de imagen reutiliza los helpers de atencion, modulacion y rotatorios de LTX2, y que esas implementaciones matematicas compartidas no cambiaron en la fusion revisada del 2026-10-10 (comparando 7d047b180 con be07836d9). No se anaden logicas de keyframes de video ni DFR a esta ruta de un solo fotograma. No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resoluciones configurables, por ejemplo 704x1280 en los ejemplos de la model card.
- Edicion de imagenes (image-to-image) con control de `strength`, pensado para restauracion de detalle preservando la escena.
- Pipeline unificado que selecciona automaticamente el flujo segun las entradas: prompt solo activa text2image; prompt mas imagen activa image2image.
- Soporte de prompt embeds precalculados.
- Control de muestreo mediante `sigmas` o `timesteps` personalizados.
- Control de guidance con `guidance_scale` y `guidance_rescale`.
- Soporte de PAG (Perturbed-Attention Guidance) mediante `pag_scale` y `pag_applied_layers`.
- Controles de decodificacion VAE: `decode_timestep` y `decode_noise_scale`.
- Para img2img, control fino de la conversion imagen a latentes con `input_noise_sigma`, `input_sharpen`, `phase_cutoff`, `phase_transition_width` y `phase_pad_factor`.
- No se documentan capacidades de tool calling, agentes, vision mas alla de la propia imagen de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes para prototipado rapido: con una sola llamada al pipeline unificado se obtienen imagenes de 704x1280 en 28 pasos con `guidance_scale` 3.0, adecuado para iterar sobre conceptos visuales antes de pasar a produccion.
- Restauracion y mejora de imagenes existentes: usando img2img con `strength` bajo (0.20 en el ejemplo) y un prompt que pida preservar la escena, el modelo reanade detalle nítido sin alterar la composicion original.
- Integracion en aplicaciones Diffusers existentes: al ser bloques modulares, se pueden insertar en un `ModularPipeline` y sustituir o ampliar pasos concretos (por ejemplo, cambiar el scheduler o anadir un paso de postproceso) sin reescribir el pipeline completo.
- Experimentacion con guiado y muestreo: los parametros `sigmas`, `timesteps`, `guidance_rescale` y PAG permiten a investigadores comparar estrategias de guiado sobre el mismo modelo base sin tocar el codigo del transformer.
- Edicion controlada de imagen a latentes: los parametros `phase_cutoff`, `phase_transition_width`, `input_sharpen` e `input_noise_sigma` permiten ajustar como se convierte la imagen de entrada en latentes, util para tareas donde se necesita un control preciso de la fidelidad frente a la creatividad.
- Evaluacion y benchmarking de la familia LTX 2: el repositorio enlaza un directorio de benchmarks en GitHub, lo que facilita reproducir y comparar resultados de text-to-image e img2img con la misma configuracion de bloques.
- Docencia y ejemplos reproducibles: la estructura de seis bloques documentados y los ejemplos de carga con `load_components` sirven como referencia didactica de pipelines modulares en Diffusers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza un directorio externo de benchmarks (`https://github.com/DEVAIEXP/ddo-examples/tree/main/docs/benchmarks`) pero no incluye cifras en el propio repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card solo indica carga en `bfloat16` y `pipe.to("cuda")`.
- GPU recomendadas: no disponible. Al depender del transformer, VAE y text encoder de `elismasilva/ltx2.3-image-base`, los requisitos reales vienen determinados por ese modelo base, cuyas especificaciones no se detallan en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: Diffusers con `ModularPipeline` y `trust_remote_code=True`; se cargan los componentes `text_encoder`, `tokenizer`, `connectors`, `transformer`, `vae` y `scheduler` desde el modelo base. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusion de este tipo).
- Latencia y throughput: no disponibles. La model card advierte que las nuevas versiones de dependencias requieren aprobacion separada de CUDA y rendimiento, lo que sugiere que no hay cifras validadas publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento. Como referencia estructural, el modelo depende de `elismasilva/ltx2.3-image-base`, pero no se ofrecen especificaciones de ese base model para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio contiene bloques y codigo de pipeline, no pesos completos; sin el modelo base `elismasilva/ltx2.3-image-base` no es funcional.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor; conviene revisar el codigo antes de usarlo en produccion.
- Proyecto experimental con muy baja adopcion (8 descargas, 0 likes en el momento de la consulta) y sin benchmarks publicados en el repositorio.
- La model card advierte explicitamente que las prerelases experimentales y las cargas de trabajo seleccionadas no establecen soporte universal.
- No se documentan sesgos conocidos, tasas de alucinacion visual ni limitaciones de idioma; no disponible.
- Licencia Apache 2.0 permite uso comercial, pero al reutilizar componentes del modelo base conviene verificar la licencia de `elismasilva/ltx2.3-image-base` y de los componentes subyacentes (Gemma, VAE, transformer).
- Las nuevas versiones de dependencias requieren aprobacion separada de CUDA y rendimiento, lo que puede afectar a la reproducibilidad en produccion.
- No se anade logica de video (keyframes/DFR); el alcance es imagen de un solo fotograma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elismasilva/ltx2.3_image_custom_blocks
- Modelo base: https://huggingface.co/elismasilva/ltx2.3-image-base
- Documentacion de Modular Diffusers: https://huggingface.co/docs/diffusers/main/en/modular_diffusers/overview
- Indice de documentacion del repositorio: docs/README.md
- Flujos de usuario: docs/user/workflows.md
- Contratos para desarrolladores: docs/developer/contracts.md
- Instrucciones para agentes: AGENTS.md
- Benchmarks del modelo: https://github.com/DEVAIEXP/ddo-examples/tree/main/docs/benchmarks
