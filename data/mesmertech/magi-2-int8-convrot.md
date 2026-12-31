# mesmertech/MAGI-2-INT8-ConvRot

## Resumen
MAGI-2 INT8 ConvRot es una cuantizacion no oficial en INT8 del modelo de generacion de video y audio MAGI-2, desarrollado originalmente por Sand AI. La publica el usuario mesmertech en Hugging Face como un checkpoint modificado del transformer, con pesos cuantizados a 8 bits y sus escalas de cuantizacion, disenado para reducir el peso en disco de una arquitectura de mezcla de expertos (MoE) de gran escala. El modelo base tiene 482.942.210.344 parametros de pesos completos segun los metadatos del Hub, y el repositorio ocupa 486,0 GB; el transformer convertido pesa 485,84 GB (452,48 GiB) en disco.

La relevancia de esta publicacion radica en que permite ejecutar un modelo text-to-video e image-to-video de casi 483.000 millones de parametros en hardware de estacion de trabajo y centros de datos con GPU de 96 GB, algo inviable con los pesos en BF16. La model card documenta ejecuciones reales en una RTX PRO 6000 Blackwell de 96 GB a 1280 x 720, 12,5 fps y 16 pasos, con tiempos totales de entre 39 y 52 minutos por clip de 5 a 10 segundos. El modelo genera video con audio estereo y se integra en ComfyUI mediante un cargador en streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); transformer de difusion para video y audio (pipeline text-to-video) |
| Parametros totales | 482.942.210.344 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (8 bits), variante ConvRot |
| Idiomas soportados | no disponibles |
| Licencia | MAGI Model Community License Agreement v1.0 (licencia "other", solo uso no comercial) |
| Formato de pesos | safetensors (shards con pesos cuantizados y escalas; indices de pesos convertidos) |

## Arquitectura y entrenamiento
MAGI-2 es un modelo de difusion para generacion de video con audio, construido sobre una arquitectura de mezcla de expertos (MoE) segun las etiquetas del repositorio. El checkpoint aqui publicado no entrena un modelo nuevo: es una conversion no oficial de los pesos del transformer de Sand AI, en la que los tensores se cuantizan a INT8 mediante la tecnica denominada ConvRot y se acompanan de sus escalas. Los shards safetensors contienen tanto los pesos cuantizados como las escalas, y los indices de pesos describen los tensores convertidos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

El pipeline completo combina el transformer de MAGI-2 con un codificador de texto externo: la mayoria de las ejecuciones documentadas usan Qwen3.5-27B en BF16, y dos de ellas (Rain courtyard duel y Tango) usan una version Q4_K_M GGUF de 16,74 GB del mismo codificador. La generacion se describe en 16 pasos de denoising, lo que sugiere un muestreador de difusion estandar con pocos pasos. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de video a partir de texto (text-to-video) con resoluciones de al menos 1280 x 720 y tasas de 12,5 fps en las ejecuciones documentadas.
- Generacion de imagen a video (image-to-video), con flujos de trabajo especificos en el wrapper de ComfyUI.
- Generacion de audio estereo junto con el video en una sola pasada.
- Duraciones de clip documentadas de 5,2 s y 10,0 s, con 16 pasos de denoising.
- Integracion con ComfyUI mediante un cargador en streaming (ComfyUI-MAGI2Wrapper), que permite cargar un transformer de 485,84 GB sin mantenerlo completo en memoria.
- Condicionamiento por codificador de texto externo, configurable entre Qwen3.5-27B en BF16 y en Q4_K_M GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingues; el pipeline es exclusivamente text-to-video e image-to-video.

## Casos de uso
- Prototipado de escenas cinematograficas: generar clips de 5 a 10 segundos a 1280 x 720 y 12,5 fps con audio estereo para previsualizar planos antes de rodaje; la ventana de 10 s y el audio integrado permiten evaluar ritmo y sonido sin pipeline adicional.
- Creacion de anuncios y piezas para redes sociales: producir clips verticales u horizontales a partir de prompts de texto en un flujo ComfyUI, con la ventaja de que el audio estereo sale del mismo modelo y no requiere sincronizacion posterior.
- Postproduccion con image-to-video: animar fotogramas clave (stills, concept art, renders 3D) mediante el workflow i2v, manteniendo coherencia con la imagen de partida.
- Investigacion sobre cuantizacion de modelos MoE de gran escala: el checkpoint sirve para estudiar el impacto de INT8 ConvRot frente a BF16 en calidad de video y consumo de memoria, usando como referencia los parametros publicados en la model card.
- Evaluacion de hardware de estacion de trabajo: los benchmarks publicados en el wrapper (RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell 96 GB) permiten comparar tiempos de denoising con distintas configuraciones de cache y decidir si un equipo es apto para produccion interna no comercial.
- Generacion de material audiovisual para docencia y proyectos sin animo de lucro: la licencia permite uso no comercial, por lo que el modelo encaja en universidades, laboratorios de investigacion y proyectos educativos que no presten inferencia a terceros.
- Pruebas de integracion en ComfyUI: validar el cargador en streaming y los flujos t2v e i2v antes de escalar a un despliegue con pesos BF16 o con mayor presupuesto de memoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas de calidad de video como FVD o CLIPSim). Los unicos datos de rendimiento son tiempos de ejecucion medidos en hardware concreto, extraidos de la model card:

| Clip | Duracion | Resolucion y fps | Pasos | Hardware | Tiempo total | Denoising |
|---|---|---|---|---|---|---|
| Crossfire | 10,0 s | 1280 x 720, 12,5 fps | 16 | RTX PRO 6000 Blackwell 96 GB | 51m 35s | 50m 46s |
| Vaultbreak | 10,0 s | 1280 x 720, 12,5 fps | 16 | RTX PRO 6000 Blackwell 96 GB | 47m 30s | 46m 39s |
| Neon Rush | 5,2 s | 1280 x 720, 12,5 fps | 16 | RTX PRO 6000 Blackwell 96 GB | 40m 42s | 39m 56s |
| Freight | 5,2 s | 1280 x 720, 12,5 fps | 16 | RTX PRO 6000 Blackwell 96 GB | 39m 24s | 38m 37s |

Todas estas ejecuciones usaron el transformer INT8 ConvRot y Qwen3.5-27B BF16 como codificador de texto. Los tiempos excluyen la cola de ComfyUI. No se han publicado datos de latencia o throughput para otras cuantizaciones en esta ficha, aunque el repositorio del wrapper enlaza benchmarks para RTX 4090 y RTX 5090 con ajustes de cache menores.

## Requisitos de hardware
- VRAM estimada: el transformer convertido pesa 485,84 GB (452,48 GiB) en disco; el repositorio completo ocupa 486,0 GB. Con semejante volumen, no cabe en una sola GPU de consumo ni en una H100 de 80 GB sin estrategias de streaming u offload.
- GPU documentadas para ejecucion real: RTX PRO 6000 Blackwell de 96 GB, con la que se generaron los clips de la model card (39 a 52 minutos por clip de 5,2 a 10 s).
- GPU de consumo: el wrapper enlaza benchmarks para RTX 4090 y RTX 5090, pero no se especifica si el transformer cabe completo en ellas ni los tiempos obtenidos; con ajustes de cache menores, la inferencia se plantea como streaming de pesos.
- Opciones de despliegue: ComfyUI mediante ComfyUI-MAGI2Wrapper (cargador en streaming, workflows t2v e i2v), con descargador integrado para el codificador de texto (opcion `--text-encoder q4_k_m` para Qwen3.5-27B Q4_K_M GGUF de 16,74 GB). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Memoria adicional: hay que sumar el codificador de texto, Qwen3.5-27B en BF16 o en Q4_K_M GGUF (16,74 GB), mas las activaciones del pipeline de difusion.
- Latencia: 39m 24s a 51m 35s por clip en RTX PRO 6000 Blackwell 96 GB, con 38m 37s a 50m 46s dedicados al denoising; el throughput se situa en torno a un clip de 5 a 10 segundos por menos de una hora en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 INT8 ConvRot (este) | 482.942.210.344 | clips de 5,2 a 10,0 s documentados | INT8 ConvRot | MAGI Model Community License v1.0, solo no comercial | Hugging Face, repo de 486,0 GB |
| MAGI-2 (sand-ai/MAGI-2, original) | 482.942.210.344 | no disponible en esta ficha | BF16 presumiblemente (no confirmado) | MAGI Model Community License v1.0 | Hugging Face, repo base |
| Otras cuantizaciones de MAGI-2 | no disponible | no disponible | no disponible | MAGI Model Community License v1.0 | Mencionadas en la web de MesmerTools, sin detalle |

No hay datos suficientes en la informacion proporcionada para comparar con modelos de video-audio de otros fabricantes (parametros, calidad o tiempos); se indica "no disponible" para esas comparaciones.

## Limitaciones y advertencias
- Licencia restrictiva: uso exclusivamente no comercial bajo la MAGI Model Community License Agreement v1.0. El uso comercial del modelo o de sus salidas, incluido el uso por o para una organizacion con animo de lucro, y la prestacion de inferencia alojada a terceros aunque sea gratuita, requieren una licencia escrita separada de Sand AI (opensource@sand.ai).
- La seccion V.2 prohibe usar el modelo o sus salidas para desarrollar o mejorar otros modelos de IA sin autorizacion previa por escrito; la excepcion cubre derivados no comerciales basados en pesos de MAGI-2.
- La redistribucion solo se permite conforme a la seccion IV: conservar la licencia, el aviso (NOTICE) y la atribucion, identificar modificaciones e informar a los destinatarios de las mismas restricciones.
- Es una modificacion no oficial: los pesos cuantizados no estan respaldados por Sand AI y las referencias al autor original no implican aval. La calidad frente a BF16 no esta cuantificada en la informacion disponible.
- Riesgo de alucinacion y artefactos visuales o de audio: no hay datos publicados de evaluacion de calidad, por lo que la fidelidad al prompt no esta medida.
- Requisitos de memoria extremos: 485,84 GB de transformer mas el codificador de texto; no es viable en GPU de consumo sin streaming y una sola GPU de 80 GB no basta para mantener los pesos residentes.
- Tiempos de generacion muy altos (39 a 52 minutos por clip en RTX PRO 6000 Blackwell 96 GB), poco compatibles con flujos interactivos.
- Idiomas soportados no disponibles; no se especifica el comportamiento multilingue del condicionamiento por prompt.
- No se documenta soporte para tool calling, agentes ni otras capacidades de texto; el modelo esta orientado a generacion de video y audio.
- Fecha de creacion del repositorio: 28 de diciembre de 2026; con 0 descargas y 13 likes, el ecosistema de terceros que lo valide es minimo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mesmertech/MAGI-2-INT8-ConvRot
- Modelo base: https://huggingface.co/sand-ai/MAGI-2 (revision citada: https://huggingface.co/sand-ai/MAGI-2/tree/43a3c128df8df62625dde2742306ce401c3cef34)
- Galeria de ejemplos y filtros por cuantizacion, fps y GPU: https://mesmer.tools/blog/magi-2
- Clip Neon Rush (INT8 ConvRot): https://mesmer.tools/blog/magi-2#clip-neonrush
- Wrapper de ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Workflow text-to-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/t2v.json
- Workflow image-to-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/i2v.json
- Benchmarks RTX 4090 y RTX 5090: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/BENCHMARKS.md
- Codificador de texto Qwen3.5-27B Q4_K_M GGUF: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF/blob/main/Qwen3.5-27B-Q4_K_M.gguf
- Workflows de ejemplo de la model card: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/media/crossfire-workflow.json , https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/media/vaultbreak-workflow.json , https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/media/neonrush-workflow.json , https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/media/freight-workflow.json
- Clips MP4 de ejemplo: https://huggingface.co/mesmertech/MAGI-2-INT8-ConvRot/resolve/main/examples/crossfire.mp4 , https://huggingface.co/mesmertech/MAGI-2-INT8-ConvRot/resolve/main/examples/vaultbreak.mp4 , https://huggingface.co/mesmertech/MAGI-2-INT8-ConvRot/resolve/main/examples/neonrush.mp4 , https://huggingface.co/mesmertech/MAGI-2-INT8-ConvRot/resolve/main/examples/freight.mp4
- Contacto de licencias comerciales: opensource@sand.ai
