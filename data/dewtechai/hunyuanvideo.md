# DewTechAI/HunyuanVideo

## Resumen
HunyuanVideo es un modelo fundacional de generacion de video a partir de texto (text-to-video) desarrollado por Tencent Hunyuan y distribuido en este repositorio por el usuario DewTechAI. Se plantea como el marco sistematico de entrenamiento de un modelo generativo de video de gran escala, con pesos publicados y codigo de inferencia en PyTorch. El modelo nace para cerrar la brecha entre los modelos propietarios de generacion de video y el ecosistema abierto, compitiendo segun sus autores con Runway Gen-3, Luma 1.6 y los tres mejores modelos chinos de generacion de video bajo evaluacion humana profesional.

La arquitectura es un modelo generativo de difusion sobre un espacio latente comprimido espacio-temporalmente mediante un VAE 3D causal. Integra un codificador de texto basado en un MLLM de gran escala, un diseno de Transformer con atencion completa que combina doble flujo (video y texto procesados por separado) y flujo unico (tokens concatenados) y un mecanismo de reescritura de prompts. Con mas de 13.000 millones de parametros, se presenta como el modelo abierto de video generativo mas grande en el momento de su publicacion.

El repositorio ocupa 39,8 GB y expone pesos en PyTorch (incluida version FP8). La licencia es la Tencent Hunyuan Community License, no una licencia abierta estandar, lo que condiciona su uso comercial. Este despliegue concreto (DewTechAI/HunyuanVideo) registra 0 descargas y 0 likes, por lo que debe entenderse como una copia o redistribucion, no como el repositorio oficial de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo de difusion con atencion completa, diseno dual-stream a single-stream, sobre espacio latente de VAE 3D causal |
| Parametros totales | Mas de 13.000 millones (13B+) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (generacion de video; no se publica ventana de tokens) |
| Tipos de cuantizacion | Pesos FP8 disponibles oficialmente; no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hunyuan Community License (id: tencent-hunyuan-community) |
| Formato de pesos | PyTorch (.pt); sin version GGUF ni safetensors documentada en la informacion disponible |

## Arquitectura y entrenamiento
HunyuanVideo opera sobre un espacio latente comprimido de forma espacio-temporal mediante un VAE 3D causal. Los prompts de texto se codifican con un codificador de lenguaje de gran escala (MLLM) que actua como condicion, y el modelo generativo recibe ruido gaussiano junto con esas condiciones para producir un latente de salida que el decodificador del VAE 3D transforma en imagenes o video. El nucleo es un Transformer con atencion completa que unifica generacion de imagen y video: en la fase dual-stream, los tokens de video y de texto pasan independientemente por varios bloques Transformer, de modo que cada modalidad aprende sus propias modulaciones sin interferencia; en la fase single-stream, los tokens de video y texto se concatenan y se procesan conjuntamente por los bloques siguientes para obtener informacion multimodal.

El entrenamiento se describe como un marco sistematico que incluye curacion de datos, entrenamiento conjunto de imagen y video e infraestructura eficiente para escalar a gran escala. El articulo destaca que se escalo tanto la arquitectura como el conjunto de datos hasta superar los 13.000 millones de parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, datos que figuran como no disponibles. Entre las innovaciones tecnicas documentadas estan el codificador de texto tipo MLLM, el VAE 3D causal, la reescritura de prompts y la inferencia paralela en multiples GPU con xDiT, ademas de la publicacion de pesos FP8 para reducir el consumo de memoria de GPU.

## Capacidades
- Generacion de video a partir de texto (pipeline text-to-video) con alta calidad visual, diversidad de movimiento, alineacion texto-video y estabilidad de generacion, segun la evaluacion humana reportada por los autores.
- Generacion unificada de imagen y video gracias a la arquitectura compartida.
- Reescritura de prompts (prompt rewrite) para mejorar la fidelidad de la generacion.
- Inferencia en una sola GPU y paralelizacion de secuencia en multiples GPU mediante xDiT.
- Inferencia con pesos cuantizados en FP8 para ahorro de memoria.
- Integracion con Diffusers y ComfyUI, y demo web en Gradio.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Prototipado creativo y publicidad: generar clips a partir de prompts descriptivos para explorar conceptos de anuncio antes de rodar; el modelo esta pensado para calidad visual alta y alineacion texto-video.
- Previsualizacion de guiones y storyboards: convertir descripciones textuales de escenas en video para validar encuadres y movimiento con productores y guionistas.
- Generacion de material para videojuegos y animacion: crear clips de fondo o secuencias de ambiente a partir de texto, aprovechando la generacion unificada de imagen y video.
- Investigacion academica sobre generacion de video: usar los pesos y el codigo de inferencia para reproducir y extender el marco de entrenamiento descrito en el articulo.
- Reescritura y enriquecimiento de prompts en pipelines creativos: emplear la funcionalidad de prompt rewrite para transformar instrucciones breves en descripciones detalladas antes de la difusion.
- Despliegue en herramientas de diseno como ComfyUI: integrar el modelo como nodo generativo en flujos de trabajo de artistas e ilustradores.
- Generacion a escala en multiples GPU: procesar lotes de video en servidores con segmentacion de secuencia mediante xDiT para reducir el tiempo de inferencia.

## Benchmarks y rendimiento
La model card reporta una evaluacion humana profesional en la que HunyuanVideo supera a Runway Gen-3, Luma 1.6 y tres de los mejores modelos chinos de generacion de video. No se proporcionan cifras numericas de benchmarks automaticos (como MMLU, HumanEval u otros) en la informacion disponible.

| Evaluacion | Resultado |
|---|---|
| Evaluacion humana profesional frente a Runway Gen-3, Luma 1.6 y 3 modelos chinos | Segun los autores, HunyuanVideo queda por delante; sin cifras publicadas en la informacion disponible |
| Benchmarks automaticos cuantitativos | No disponible |

## Requisitos de hardware
- Modelo de mas de 13.000 millones de parametros: la inferencia en precision completa exige memoria de GPU elevada; la publicacion de pesos FP8 se presenta expresamente para reducir el consumo de memoria.
- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 39,8 GB, orientativo del almacenamiento de pesos y no de la VRAM necesaria.
- GPU recomendadas: no disponible. El soporte de inferencia en una sola GPU y el paralelismo multi-GPU con xDiT sugieren GPUs de datacenter para produccion y GPUs de gama alta para experimentacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia por linea de comandos en PyTorch, servidor Gradio, Diffusers, ComfyUI, xDiT para inferencia paralela multi-GPU y pesos FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Generacion | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| HunyuanVideo | 13B+ | Texto a video, imagen | Tencent Hunyuan Community License | Pesos y codigo publicados | Superior segun evaluacion humana reportada |
| Runway Gen-3 | No disponible | Texto a video | Propietaria | Servicio cerrado | Referencia comparativa superada por HunyuanVideo segun los autores |
| Luma 1.6 | No disponible | Texto a video | Propietaria | Servicio cerrado | Referencia comparativa superada por HunyuanVideo segun los autores |
| Modelos chinos de video generativo (3) | No disponible | Texto a video | No disponible | No disponible | Referencia comparativa superada por HunyuanVideo segun los autores |

## Limitaciones y advertencias
- La licencia Tencent Hunyuan Community License no es una licencia abierta estandar: el uso comercial y la redistribucion estan sujetos a condiciones especificas que deben revisarse en el archivo LICENSE antes de su explotacion en produccion.
- Este repositorio (DewTechAI/HunyuanVideo) registra 0 descargas y 0 likes; conviene verificar su correspondencia con los pesos oficiales de Tencent antes de usarlo.
- Riesgo de alucinacion y de deriva semantica respecto al prompt: la model card no publica tasas de fallo ni metricas cuantitativas de fidelidad.
- No se documentan sesgos conocidos ni idiomas soportados; el comportamiento multilingue de los prompts es desconocido.
- No se publican numero de tokens de entrenamiento, composicion del dataset ni alineacion con RLHF o DPO, lo que limita la evaluacion de riesgos de contenido.
- El tamano del modelo (13B+) implica requisitos de hardware muy elevados; el despliegue en GPU de consumo no esta documentado.
- Al ser un modelo generativo de video, las salidas pueden contener artefactos de movimiento, incoherencias temporales o violaciones de derechos de imagen; la licencia impone obligaciones sobre el contenido generado que deben consultarse.
- El contenido generado en entornos comerciales debe revisarse por posibles restricciones de uso y de atribucion de la comunidad Hunyuan.

## Enlaces
- Hugging Face: https://huggingface.co/DewTechAI/HunyuanVideo
- Articulo de HunyuanVideo: https://arxiv.org/abs/2412.03603
- Articulo adicional referenciado (arxiv:2405.07719): https://arxiv.org/abs/2405.07719
- Pagina del proyecto: https://aivideo.hunyuan.tencent.com
- Repositorio GitHub oficial: https://github.com/Tencent/HunyuanVideo
- Pesos FP8: https://huggingface.co/tencent/HunyuanVideo/blob/main/hunyuan-video-t2v-720p/transformers/mp_rank_00_model_states_fp8.pt
- Diffusers (pipeline HunyuanVideo): https://huggingface.co/docs/diffusers/main/api/pipelines/hunyuan_video
- xDiT (inferencia paralela): https://github.com/xdit-project/xDiT
- Penguin Video Benchmark: https://github.com/Tencent/HunyuanVideo/blob/main/assets/PenguinVideoBenchmark.csv
- HunyuanVideo Image-to-Video: https://github.com/Tencent/HunyuanVideo-I2V
