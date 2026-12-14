# elismasilva/ltx2.3_video_custom_blocks

## Resumen

LTX 2.3 Video custom modular blocks es un repositorio de bloques modulares para Diffusers, publicado por el usuario elismasilva, que implementa flujos de generacion conjunta de video y audio sobre el modelo base OzzyGT/LTX-2.3-Distilled-1.1. No se trata de un modelo con pesos propios, sino de codigo de orquestacion: define las etapas de un pipeline de difusion (codificacion de texto, conectores, codificadores de imagen y audio, preparacion de latentes, denoising conjunto, recorte y decodificacion) y las expone mediante la API de Modular Diffusers. El repositorio contiene exclusivamente codigo; los pesos, los medios de entrada y el DDO (presumiblemente un objeto de configuracion de despliegue) se distribuyen por separado.

El problema que resuelve es la rigidez de los pipelines monoliticos de text-to-video e image-to-video: aqui las condiciones se modelan como registros explicitos (condiciones de imagen con frame y fuerza, condiciones de audio con inicio y fin en la linea temporal), lo que permite combinar prompt, imagen y audio en distintas modalidades sin reescribir el pipeline. El manifiesto selecciona un flujo destilado de ocho pasos (`LTX2VideoDistilledBlocks`), y la clase base `LTX2VideoBlocks` queda exportada para configurar recetas no destiladas.

La relevancia es doble: por un lado, demuestra el patron de Modular Diffusers aplicado a generacion audiovisual conjunta; por otro, sirve como referencia de ingenieria para ejecutar un modelo de video de gran tamano en GPUs de 8 GiB mediante carga por etapas y offloading. La licencia es Apache 2.0 y la libreria declarada es diffusers 0.41.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion modular sobre transformer de video/audio (LTX-2.3); pipeline de bloques con denoising conjunto de video y audio |
| Parametros totales | no disponible (el repositorio no contiene pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la ventana temporal nominal es de 121 frames a 24 fps (aproximadamente 5 segundos) |
| Tipos de cuantizacion | no disponible como listado oficial; se menciona conversion FP8 opcional de feed-forward como experimento acotado, con la matematica de cuantizacion delegada en TorchAO/Diffusers |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | no aplica (repositorio solo de codigo); los pesos se cargan desde el checkpoint base en formato Diffusers |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es una capa de composicion sobre el checkpoint destilado LTX-2.3-Distilled-1.1. El flujo destilado se compone de diez etapas de nivel superior: validacion de entradas, codificacion de texto sin logits de LM-head, conectores que adaptan los embeddings de texto a las condiciones de video y audio, codificador de video para anclajes opcionales de imagen o video, codificador de audio para condiciones de audio en la linea temporal, codificador de referencias para IC-LoRA compatibles, preparacion de latentes, mascaras, timesteps y coordenadas posicionales, denoising conjunto con guiders y schedulers separados para video y audio, recorte de tokens de referencia antes de decodificar, y decodificacion a frames y formas de onda.

Cada etapa puede extraerse de `blocks.sub_blocks` e inicializarse por separado para ejecucion sensible a memoria. El transformer local conserva las claves del checkpoint e incluye funciones opcionales de ejecucion: chunking de activaciones, modulacion local por fase, timesteps compactos, reutilizacion de residuales y RoPE, y callbacks de computo experimentales. Estas funciones no se activan silenciosamente al cargar desde el Hub. La reutilizacion de conversion FP8 en feed-forward se describe como un experimento de computo acotado, no como soporte generico de FP8. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio generado de forma conjunta.
- Generacion de video guiada por imagen (image-to-video) mediante condiciones de imagen con frame de anclaje y fuerza configurables.
- Generacion de video condicionada por audio (audio-to-video): se suministra una forma de onda y el modelo sincroniza el video con ella.
- Condicionamiento conjunto de imagen y audio sobre el mismo prompt.
- Generacion de audio asociada al video, decodificada mediante un VAE de audio y un vocoder dedicado.
- Soporte de referencias IC-LoRA opcionales a traves del codificador de referencias.
- Control fino del proceso de inferencia: pasos, dimensiones, numero de frames, frame rate, semilla y guiders separados para video y audio.
- Ejecucion por etapas con extraccion de sub-bloques para entornos con memoria limitada.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Prototipado de generacion audiovisual conjunta: un equipo de investigacion puede montar un pipeline text-to-video con audio sincronizado en ocho pasos de inferencia, usando el flujo destilado como linea base reproducible con semilla fija.
- Animacion de imagenes fijas para previsualizacion de storyboards: se parte de un fotograma clave como condicion de imagen en el frame 0 con fuerza 1.0 y se genera una secuencia de 121 frames a 24 fps para evaluar continuidad visual.
- Doblaje y sincronizacion labial aproximada: se carga una pista de voz resampleada a la tasa del VAE de audio y se condiciona el video con una ventana temporal concreta (inicio y fin), util para generar planos de un interprete que canta o habla en sincronia.
- Generacion de clips musicales cortos: el condicionamiento por audio permite alinear el movimiento visual con una pista musical de hasta cinco segundos, adecuado para maquetas de videoclip.
- Experimentacion con Modular Diffusers: el repositorio sirve como plantilla para construir pipelines propios sustituyendo o reordenando sub-bloques, con condiciones modeladas como registros en lugar de argumentos monoliticos.
- Despliegue en hardware modesto: mediante carga por etapas y offloading se puede ejecutar en una GPU de 8 GiB, lo que habilita pruebas en estaciones de trabajo con RTX 3060 Ti, 3070 o 4060 Ti en lugar de exigir un cluster.
- Investigacion sobre control de condiciones: la separacion entre codificador de video, codificador de audio y codificador de referencias facilita ablaciones sobre que modalidad guia la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad visual, FVD, sincronizacion audio-video ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. La model card menciona explicitamente el caso de una GPU de 8 GiB, que requiere carga por etapas y offloading de componentes en lugar de mover el pipeline completo a CUDA.
- El ejemplo minimo de pipeline completo asume memoria suficiente para todos los componentes simultaneamente: text encoder, tokenizer, conectores, transformer, VAE de video, VAE de audio, vocoder y scheduler en bfloat16, con el vocoder en float32.
- GPU recomendadas: no se enumeran modelos concretos. Por el perfil de memoria descrito, una GPU de 24 GiB o mas permite el pipeline completo sin offloading; una GPU de 8 GiB solo es viable con ejecucion por etapas.
- Cabe en GPU de consumo: si, segun la model card, en tarjetas de 8 GiB con la estrategia de carga escalonada. No se garantiza latencia ni throughput.
- Opciones de despliegue: Diffusers 0.41.0 con ModularPipelineBlocks y `trust_remote_code=True`; se desaconseja inyectar forks historicos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles. El flujo destilado usa ocho pasos de inferencia, lo que reduce el coste frente a recetas no destiladas, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de parametros, contexto ni rendimiento de modelos alternativos, y este repositorio es una capa de codigo sobre un checkpoint concreto, por lo que una comparacion rigurosa exigiria especificaciones del modelo base y de sus competidores que no se han suministrado.

## Limitaciones y advertencias

- El repositorio contiene solo codigo: no incluye pesos, medios de entrada ni DDO, que deben obtenerse por separado. No es un modelo autonomo.
- Requiere `trust_remote_code=True` para cargar los bloques, lo que implica ejecutar codigo del autor; conviene fijar una revision concreta (commit revisado) para reproducibilidad y seguridad.
- Dependencia estricta de diffusers 0.41.0 y de un entorno Torch/Transformers compatible con el checkpoint; inyectar forks historicos puede romper el pipeline.
- La linea temporal de audio es unica y compartida por todo el lote de salida: no se implementa audio independiente por prompt.
- El flujo destilado esta pensado para el checkpoint LTX-2.3-Distilled-1.1; la clase base requiere configurar los guiders explicitamente y los valores por defecto neutros no seleccionan una receta especifica de checkpoint.
- Las funciones de chunking de activaciones, modulacion por fase, timesteps compactos y callbacks de computo son opcionales y no se activan al cargar desde el Hub; el soporte FP8 es experimental y acotado, no un soporte generico.
- Riesgo de alucinacion visual y de desalineacion entre audio y video no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad en produccion.
- Sesgos conocidos: no documentados. Al depender de un checkpoint de difusion de video, es esperable heredar los sesgos de sus datos de entrenamiento, pero no se aporta informacion al respecto.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingue de los prompts.
- Uso comercial: la licencia del repositorio es Apache 2.0, pero la del checkpoint base debe verificarse por separado antes de un despliegue comercial.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion externa del codigo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/elismasilva/ltx2.3_video_custom_blocks
- Modelo base: https://huggingface.co/OzzyGT/LTX-2.3-Distilled-1.1
- Documentacion de Modular Diffusers: https://huggingface.co/docs/diffusers/main/en/modular_diffusers/overview
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos.
