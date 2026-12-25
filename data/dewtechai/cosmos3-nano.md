# DewTechAI/Cosmos3-Nano

## Resumen

Cosmos3-Nano es un modelo fundacional omnimodal para Physical AI desarrollado por NVIDIA, publicado el 31 de mayo de 2026 bajo la colección Cosmos3. A diferencia de un LLM convencional, genera y comprende de forma conjunta texto, imagen, vídeo, audio y trayectorias de acción, sirviendo como bloque base para robótica, conducción autónoma y entornos de fábrica o smart space.

La arquitectura se basa en un Mixture-of-Transformers (MoT) con dos torres complementarias: una torre autorregresiva que decodifica texto token a token y una torre de difusión que sintetiza las modalidades continuas (imagen, vídeo, audio y acción) mediante denoising iterativo. El modelo tiene 16B parámetros entrenables, ventana de texto de 4096 tokens y entradas de vídeo de hasta 5 fotogramas en resoluciones de 256p, 480p y 720p.

Su relevancia actual radica en que unifica en un solo checkpoit la comprensión del mundo físico y la generación multimodal, con soporte declarado para vLLM, vLLM-Omni, SGLang, SGLang-Diffusion y Diffusers, y con licencia OpenMDW 1.1 que permite uso comercial y no comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Transformers (MoT): torre autorregresiva + torre de difusión |
| Parametros totales | 16B (parámetros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens de texto; vídeo hasta 5 fotogramas; audio hasta 0,5 s; acción 16-400 fotogramas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw1.1-license), uso comercial y no comercial |
| Formato de pesos | safetensors (tamaño del repo: 35,0 GB) |

## Arquitectura y entrenamiento

Cosmos3-Nano emplea un Mixture-of-Transformers con dos torres: una autorregresiva para tokens discretos (texto mediante decodificación next-token estándar) y una de difusión para modalidades continuas, que se sintetizan por denoising iterativo. Este diseño permite modelar modalidades heterogéneas en un único marco preservando el mecanismo de generación más adecuado para cada una. La entrada de acción es una matriz 2D (T, D) con dimensión dependiente de la encarnación, y el modelo acepta un conjunto cerrado de embodimentes: cámara general (9D), vehículo autónomo (9D), movimiento egocéntrico (57D), brazo Franka Panda simple con gripper RobotiQ (10D), doble Franka Panda (20D), Agibot (29D), UR (10D), Google robot (10D), WidowX 250 (10D) y UMI (9D).

Los detalles concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se han publicado en la información disponible. El modelo se desarrolló sobre el Cosmos Framework de NVIDIA y su white paper técnico está enlazado en la model card. Las entradas de vídeo admiten 256p, 480p y 720p en proporciones 16:9, 4:3, 1:1, 3:4 y 9:16, color RGB de 8 bits por canal en sRGB (no se admite escala de grises); el audio muxeado en MP4 debe ser estéreo a 48 kHz, y la salida de audio se codifica en AAC estéreo a 48 kHz dentro del MP4.

## Capacidades

- Generación de texto autorregresiva con ventana de 4096 tokens.
- Generación de imagen en 256p, 480p y 720p con cinco relaciones de aspecto (salida JPG).
- Generación de vídeo MP4 de hasta 5 fotogramas de entrada, con resolución, tasa de fotogramas y duración especificadas en la petición.
- Generación de audio AAC estéreo a 48 kHz muxeado en el vídeo.
- Generación y razonamiento sobre trayectorias de acción (salida JSON 1D) para embodimentes robóticos y de conducción.
- Comprensión multimodal combinada de texto, imagen, vídeo (con o sin audio) y acción.
- Simulación del mundo y predicción de futuros en escenarios físicos.
- Soporte de despliegue con vLLM, vLLM-Omni, SGLang, SGLang-Diffusion y Diffusers.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de datos sintéticos para entrenamiento de políticas robóticas: a partir de una instrucción de texto y una trayectoria de acción, el modelo produce vídeo y acción coherentes que amplían datasets escasos de manipulación con Franka Panda o WidowX 250.
- Simulación de conducción autónoma: dado un clip corto de vídeo y una trayectoria 9D de vehículo, genera futuros hipotéticos con audio y vídeo para validar percepciones y planificadores antes de pruebas en pista.
- Aumento de datos con audio para humanoides y robots egocéntricos: el modelo sintetiza vídeo con audio AAC estéreo sincronizado, útil para entrenar modelos de percepción auditiva en tareas de manipulación (egocentric 57D, Agibot 29D).
- Evaluación de políticas en entornos de fábrica: el modelo puede generar rollouts visuales de un brazo UR o Google robot a partir de una trayectoria de control, permitiendo análisis de fallos sin hardware físico.
- Prerregistro de vídeo y audio en pipelines de vídeo generativo: integrado vía Diffusers o SGLang-Diffusion, se usa para producir clips 720p con audio estéreo muxeado en un único MP4.
- Investigación en world models: como bloque base para estudiar comprensión del mundo físico, predicción de futuros y razonamiento de acciones en un único modelo de 16B.
- Prototipado de interfaces multimodal: generación de imagen 720p con proporciones 9:16 o 4:3 a partir de texto, para demos de productos que requieren salida visual de alta resolución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repo ocupa 35,0 GB en safetensors, pero el autor advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM, vLLM-Omni, SGLang, SGLang-Diffusion, Diffusers y la librería cosmos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (world models omnimodales con generación de texto, imagen, vídeo, audio y acción). La model card enlaza a la colección Cosmos3 de NVIDIA, que incluye otras variantes de la familia, pero sus especificaciones no están detalladas en los datos disponibles.

## Limitaciones y advertencias

- La model card está truncada en la información proporcionada; faltan secciones habituales de entrenamiento, evaluación y ética.
- El número de parámetros (16B) se declara como "parámetros entrenables", sin desglose de parámetros activos ni confirmación de si es MoE.
- El alcance del recuento de parámetros no está verificado; no deben inferirse pesos ni VRAM a partir del tamaño del repo (35,0 GB).
- Restricciones de entrada estrictas: vídeo máximo de 5 fotogramas, audio de entrada máximo de 0,5 s, texto de 4096 tokens y acción limitada a 16-400 fotogramas y a los embodimentes listados.
- No se admite entrada en escala de grises; las imágenes y vídeos deben ser RGB de 8 bits en sRGB.
- Idiomas soportados no disponibles, por lo que no se puede garantizar calidad multilingüe.
- Riesgo de alucinación y sesgos: no disponibles; al ser un modelo generativo de vídeo y acción, los resultados sintéticos pueden contener artefactos físicamente inconsistentes.
- Licencia OpenMDW 1.1: permite uso comercial y no comercial según la model card, pero conviene revisar el texto completo de la licencia antes de producción.
- El modelo se publicó el 31 de mayo de 2026 y el repo de Hugging Face asociado (DewTechAI/Cosmos3-Nano) tiene 0 descargas y 0 likes, por lo que su validación comunitaria es nula en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/DewTechAI/Cosmos3-Nano
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Código: https://github.com/nvidia/cosmos
- White paper: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Website: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Cosmos Framework: https://github.com/nvidia/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
