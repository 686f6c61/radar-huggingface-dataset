# danelcsb/Molmo3-4B-mixed-int8

## Resumen

Molmo3-4B-mixed-int8 es un checkpoint experimental derivado de allenai/Molmo3-4B, el modelo multimodal image-text-to-text de Ai2 (Allen Institute for AI). Lo publica el usuario independiente danelcsb y su proposito no es reentrenar el modelo, sino ofrecer una version cuantizada en INT8 pensada para ejecutarse en Apple Silicon mediante MLX. La arquitectura y el procesador del modelo original se mantienen sin cambios.

La particularidad tecnica es una cuantizacion mixta: 217 proyecciones lineales del decodificador de texto y el embedding de texto se almacenan en INT8 por grupos de 32, mientras que los bloques 6, 14, 16, 34 y 35 del decodificador, los componentes de vision y el LM head conservan pesos BF16. El payload empaquetado ocupa 7,065 GB, aproximadamente un 27,6 % menos que los 9,752 GB del baseline BF16, aunque esa cifra es de almacenamiento y no de memoria pico en ejecucion.

El checkpoint es relevante para desarrolladores que quieran probar modelos multimodales de Ai2 en Macs con memoria unificada, pero conviene tratarlo como material experimental: los shards usan un layout empaquetado propio, no cargan con `from_pretrained` estandar y no incluyen runtime CUDA. El numero real de parametros en safetensors es de 2.749.538.816, inferior a los 4B que sugiere el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Molmo3 de Ai2), checkpoint cuantizado mixto INT8/BF16 |
| Parametros totales | 2.749.538.816 (segun safetensors) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 por grupos (group size 32) en 217 proyecciones lineales del decodificador de texto y en el embedding de texto; BF16 en bloques 6, 14, 16, 34 y 35, componentes de vision y LM head |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con layout empaquetado propio (libreria mlx); no cargable con `from_pretrained` estandar |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base allenai/Molmo3-4B (revision `59552be9728184f8ed4a852100119619032ee864`), un modelo multimodal de tipo image-text-to-text. La model card no detalla la arquitectura interna del modelo original ni los datos de entrenamiento, por lo que no se dispone de informacion sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion de este checkpoint es exclusivamente de compresion: se aplica cuantizacion INT8 por grupos de 32 a 217 proyecciones lineales del decodificador de texto y al embedding de texto, dejando en BF16 los bloques 6, 14, 16, 34 y 35, los componentes de vision y el LM head. Esa mezcla busca preservar la fidelidad en capas sensibles y en la salida mientras reduce el almacenamiento. Los shards se empaquetan en un layout propio y el autor publica un loader especifico (`molmo3_mixed_int8_release`) que no requiere el checkpoint BF16 original ni `trust_remote_code=True`.

## Capacidades

- Generacion de texto conversacional a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento de imagenes y video: la model card menciona componentes de vision y hace referencia a "image/video grounding" al advertir sobre la paridad con BF16.
- Plantilla de chat compatible con `apply_chat_template` del procesador.
- Generacion determinista (greedy) soportada en el ejemplo oficial.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado multimodal en Mac: cargar el checkpoint con el loader incluido y el runtime MLX permite experimentar con preguntas sobre imagenes en Apple Silicon sin GPU dedicada, aprovechando la memoria unificada.
- Evaluacion de fidelidad de cuantizacion: el autor incluye un modo benchmark (`enable_benchmark_runtime`) y verificaciones de acuerdo exacto greedy frente a BF16, util para medir el impacto de la cuantizacion mixta antes de adoptarla.
- Investigacion sobre compresion de modelos multimodales: la combinacion INT8 por grupos con capas selectivas en BF16 sirve como caso de estudio reproducible de que capas toleran cuantizacion y cuales no.
- Asistentes de descripcion de imagenes en local: el pipeline image-text-to-text permite generar descripciones o responder preguntas sobre capturas y fotografias sin enviar datos a la nube.
- Docencia y demos de vision-lenguaje: al ser un checkpoint pequeno en almacenamiento (7,1 GB de repo), es viable para talleres donde el alumnado ejecuta el modelo en su propio portatil Mac.
- Validacion previa a despliegue: usar este checkpoint para comparar respuestas frente al BF16 original y decidir si la perdida de fidelidad es aceptable antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una verificacion de fidelidad: acuerdo exacto en modo greedy con BF16 sobre prompts seleccionados, que el propio autor califica como comprobacion de fidelidad y no como puntuacion de precision en tareas. Tambien advierte que el acuerdo en texto no garantiza paridad en el anclaje de imagen o video. El unico dato cuantitativo es de almacenamiento: 7,065 GB empaquetados frente a 9,752 GB del baseline BF16 (27,6 % menos).

## Requisitos de hardware

- Entorno objetivo: Apple Silicon con MLX; el autor no incluye runtime CUDA.
- VRAM/memoria: no disponible como cifra de memoria pico; el autor insiste en que los 7,065 GB son almacenamiento, no consumo en ejecucion. Al mantener en BF16 los bloques 6, 14, 16, 34 y 35, la vision y el LM head, el consumo real superara el tamano empaquetado.
- GPU recomendadas: no disponible. El checkpoint esta disenado para Macs; no se documenta soporte en A100, H100 ni RTX 4090.
- Consumer GPU: no consta compatibilidad con GPUs de consumo tipo RTX 4090; el objetivo declarado es Apple Silicon.
- Despliegue: loader propio `molmo3_mixed_int8_release` con `load_mixed_int8`, MLX, PyTorch 2.10.0, torchvision 0.25.0, accelerate y safetensors; requiere compilar `molmo3_int4_prefill.c` como libreria dinamica con Accelerate. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo fija `torch.set_num_threads(6)` y genera 32 tokens, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Entorno |
|---|---|---|---|---|---|
| danelcsb/Molmo3-4B-mixed-int8 | 2.749.538.816 (safetensors) | no disponible | INT8 mixto + BF16 | apache-2.0 | Apple Silicon / MLX |
| allenai/Molmo3-4B (base) | no disponible en la informacion | no disponible | BF16 | apache-2.0 (heredada) | no disponible |
| Otras alternativas multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base BF16: mismo pipeline y procesador, con un 27,6 % menos de almacenamiento en el checkpoint cuantizado. No se dispone de datos para comparar con otros modelos de la categoria.

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor lo etiqueta como tal; no hay garantias de estabilidad ni de soporte.
- Carga no estandar: los shards usan un layout empaquetado propio y no funcionan con `from_pretrained` convencional; hay que usar el loader incluido y revisar el codigo antes de ejecutarlo.
- Sin runtime CUDA: no es desplegable en GPUs NVIDIA tal cual.
- Fidelidad parcial: el acuerdo exacto greedy con BF16 se midio solo en prompts seleccionados y no constituye una metrica de precision en tareas; la paridad en grounding de imagen y video no esta establecida.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion puede amplificarlo y no se ha medido su impacto.
- Sesgos: no documentados en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: no se publica la longitud de contexto, lo que impide planificar cargas de trabajo con entradas largas.
- Uso comercial: la licencia apache-2.0 lo permite, pero conviene verificar las condiciones del modelo base de Ai2 y el estado experimental del checkpoint antes de usarlo en produccion.
- Reputacion del autor: 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.
- Fecha de creacion: el repositorio figura creado el 2026-12-10, dato a tener en cuenta al evaluar su vigencia.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/danelcsb/Molmo3-4B-mixed-int8
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Model card de Ai2 (uso previsto y limitaciones): https://huggingface.co/allenai/Molmo3-4B
- Notas de rendimiento del autor: PERFORMANCE.md incluido en el repositorio del checkpoint
- Transformers (commit requerido por el loader): https://github.com/huggingface/transformers/commit/08641c5b43aff7e606734299c606e3a62171bc5f
- Papers, blogs, repos o demos adicionales: no disponibles en la informacion proporcionada.
