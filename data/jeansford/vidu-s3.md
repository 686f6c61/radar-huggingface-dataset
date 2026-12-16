# Jeansford/Vidu-S3

## Resumen

Vidu S3 es un sistema de generacion y edicion de video en tiempo real desarrollado por Shengshu AI (marca Vidu), distribuido en Hugging Face bajo el identificador Jeansford/Vidu-S3. Incluye dos tareas diferenciadas: Avatar, que genera un personaje interactivo con sincronizacion labial y movimiento corporal a partir de una imagen inicial y audio o texto de direccion, y Editing, que transforma video en directo o grabado en tiempo real mediante prompts de texto y/o imagenes de referencia. Ambas tareas disponen de dos variantes de backbone (Pro y Mini) que comparten un refinador especifico de tarea.

El sistema esta pensado para inferencia en tiempo real a 1080p sobre varias GPU de consumo, asi como para inferencia offline. Los backbones Pro emplean arquitecturas MoE (133B totales / 24B activos en Avatar Pro; 125B / 16B activos en Editing Pro), mientras que los Mini son densos (19B y 12.8B respectivamente). El repositorio ocupa 820,6 GB e incluye pesos cuantizados (W4A8 calibrado para Pro, INT8 para Mini), decodificador LightVAE, Audio VAE y manifiestos de exportacion.

Su relevancia actual radica en que combina generacion de video de alta fidelidad con latencia de streaming en hardware consumer, algo poco comun en modelos de esta escala, y lo hace con licencia comunitaria propia que restringe el uso comercial sin acuerdo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbones MoE (Pro) y densos (Mini) con refinador compartido por tarea; pipeline image-to-video / video-to-video |
| Parametros totales | Avatar Pro: 133B; Avatar Mini: 19B; Editing Pro: 125B; Editing Mini: 12.8B; refinador Avatar: 13B; refinador Editing: 6B |
| Parametros activos | Avatar Pro: 24B; Editing Pro: 16B (Mini son densos, sin parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 calibrado (Pro); INT8 (Mini y refinadores) |
| Idiomas soportados | No disponible (el modelo es multimodal audio/video; la model card no detalla idiomas de texto) |
| Licencia | Vidu S3 Community Model License Agreement (license: other) |
| Formato de pesos | safetensors, organizados en shards con manifest de exportacion e indice de shards |

## Arquitectura y entrenamiento

Vidu S3 se organiza en dos pipelines de tarea (Avatar y Editing), cada uno con un backbone Pro (MoE) y un backbone Mini (denso) que comparten un refinador especifico de tarea. El refinador de Avatar es de 13B en INT8 y el de Editing de 6B en INT8. Los backbones Pro usan cuantizacion W4A8 calibrada, mientras que los Mini usan INT8. Todos los modelos emplean un decodificador LightVAE incluido en el repositorio, junto con el codificador de texto T5Gemma (upstream) y el codificador de video Wan. Avatar anade ademas un Audio VAE propio y el codificador de voz wav2vec2 de Meta.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovaciones tecnicas destacables, el sistema soporta streaming a 1080p en tiempo real sobre varias GPU de consumo, inferencia offline con timelines de prompt y cambios de imagenes de referencia en momentos especificos de la sesion. El componente S3-Director, mencionado en la model card, genera discurso de conduccion y prompt de video para Avatar, y prompts de edicion para Editing a partir de texto y/o imagenes de referencia.

## Capacidades

- Generacion de video de avatar con sincronizacion labial y movimiento corporal a partir de una imagen inicial y audio de conduccion.
- Edicion de video en tiempo real (video-to-video) guiada por texto, una o dos imagenes de referencia, o ambas.
- Generacion audio-to-video: el avatar responde a audio de entrada sincronizando labios y cuerpo.
- Generacion image-to-video: primer fotograma o retrato inicial como punto de partida.
- Streaming en tiempo real a 1080p sobre varias GPU de consumo.
- Inferencia offline con prompt de video o timeline de prompts y activacion programada de imagenes de referencia.
- Reemplazo de imagenes de referencia durante una sesion en directo (Editing).
- Direccion interactiva del personaje por voz o texto (Avatar).
- Componente S3-Director para generar prompts de conduccion y de edicion.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes LLM.

## Casos de uso

- Avatares interactivos para atencion al cliente: el modelo mantiene un personaje con lip sync y movimiento corporal sincronizado con la voz del cliente o del agente, permitiendo sesiones en directo con direccion hablada o escrita.
- Presentadores virtuales para formacion y e-learning: se parte de un retrato inicial y audio de conduccion para generar videos de instructor con movimiento natural, y se pueden anadir imagenes de referencia durante la sesion para cambiar vestuario o elementos.
- Edicion de video en directo para creacion de contenido: con Editing, el creador transforma su camara en tiempo real cambiando apariencia, props o entorno mediante prompts de texto e imagenes de referencia, manteniendo el movimiento de la fuente.
- Postproduccion de video grabado: la variante offline de Editing permite procesar un video fuente con prompt de edicion e imagenes de referencia para modificar vestuario, objetos o escenarios sin regrabar.
- Doblaje y localizacion de video: Avatar puede sincronizar los labios de un personaje con una pista de audio nueva, util para doblar contenido manteniendo coherencia visual.
- Prototipado rapido de escenas para cine o publicidad: generacion image-to-video a partir de un primer fotograma y timeline de prompts para previsualizar planos antes de rodar.
- Demos interactivas en web o eventos: streaming 1080p en tiempo real con GPU de consumo permite desplegar avatares reactivos en ferias, kioscos o experiencias web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 820,6 GB e incluye los cuatro backbones, dos refinadores y VAE; la descarga selectiva por variante (Pro o Mini) reduce el espacio necesario. Los pesos Pro en W4A8 y los Mini en INT8 implican requisitos de VRAM proporcionales al backbone cargado, pero la model card no publica cifras concretas.
- GPU recomendadas: la model card indica que ambos modelos pueden hacer streaming 1080p en tiempo real sobre "varias GPU de consumo", sin especificar modelos. No se detallan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun la model card, para streaming 1080p en tiempo real, aunque requiere varias GPU de consumo.
- Opciones de despliegue: inferencia via el paquete `vidu-s3` (libreria propia), Studio para modo interactivo y CLI offline del repositorio GitHub de Shengshu AI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Licencia restrictiva: Vidu S3 Community Model License Agreement (license: other); el uso comercial puede requerir acuerdo adicional. Revisar el texto completo en el enlace de licencia antes de desplegar en produccion.
- Acceso controlado: la descarga de pesos requiere iniciar sesion en Hugging Face con una cuenta autorizada para acceder a Vidu S3.
- Dependencia de T5Gemma: la inferencia requiere aceptar los terminos de acceso de google/t5gemma-9b-9b-prefixlm-it, lo que anade una restriccion adicional de uso.
- Idiomas soportados no documentados: no se especifica que idiomas cubre el texto de prompts ni el audio de conduccion.
- Longitud de contexto no disponible: no se puede evaluar el limite de duracion de sesion o de prompt.
- Riesgo de alucinacion visual: como modelo generativo de video, puede producir artefactos, inconsistencias de identidad o movimientos no fieles a la fuente; no se documentan metricas de fidelidad.
- Sesgos: no se documentan sesgos conocidos en la model card; al generar rostros y cuerpos, son previsibles sesgos demograficos no cuantificados.
- Requisitos de hardware no cuantificados: aunque se afirma streaming 1080p en GPU de consumo, no se publican cifras de VRAM, latencia ni throughput, lo que dificulta planificar despliegues.
- Repositorio de gran tamano (820,6 GB): la descarga completa es costosa; conviene usar descarga selectiva por variante.
- Sin datos de benchmarks: no hay evidencia publicada en la informacion disponible para comparar calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Jeansford/Vidu-S3
- Repositorio de pesos (GensPI/Vidu-S3): https://huggingface.co/GensPI/Vidu-S3/tree/main
- Licencia: https://huggingface.co/GensPI/Vidu-S3/blob/main/LICENSE
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.05429
- Codigo de inferencia (GitHub): https://github.com/shengshu-ai/Vidu-S3
- ModelScope: https://modelscope.cn/models/GensPI/Vidu-S3
- Web de Avatar: https://www.vidu.com/vidu-stream/avatar
- Web de Editing: https://www.vidu.com/vidu-stream/editing
- Documentacion API Avatar: https://platform.vidu.com/vidu-stream/doc/s2-avatar/realtime/quick-start
- Documentacion API Editing: https://platform.vidu.com/vidu-stream/doc/s2-editing/quick-start
- Terminos de acceso de T5Gemma: https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
- Referencias arXiv adicionales citadas en tags: arxiv:2609.11638, arxiv:2607.03118
