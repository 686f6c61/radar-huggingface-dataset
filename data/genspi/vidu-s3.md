# GensPI/Vidu-S3

## Resumen
Vidu S3 es un sistema de generacion y edicion de video en tiempo real desarrollado por GensPI, distribuido en Hugging Face con acceso restringido. Incluye dos tareas diferenciadas: Avatar, que genera un personaje interactivo con sincronizacion labial y movimiento corporal a partir de audio y direcciones habladas o escritas, y Editing, que transforma un flujo de camara o video grabado en tiempo real guiado por texto e imagenes de referencia. Ambos modelos pueden ejecutarse tambien en modo offline.

La familia se organiza en cuatro backbones: Avatar Pro (MoE de 133B parametros totales y 24B activos), Avatar Mini (denso de 19B), Editing Pro (MoE de 125B totales y 16B activos) y Editing Mini (denso de 12.8B). Cada tarea comparte un refiner especifico: 13B INT8 para Avatar y 6B INT8 para Editing. Los modelos Pro se exportan con cuantizacion calibrada W4A8 y los Mini en INT8.

El interes actual radica en que propone generacion de video 1080p en streaming sobre varias GPU de consumo, algo poco habitual en modelos de esta escala, y publica un informe tecnico en arXiv con el setup de inferencia. El repositorio ocupa 820,6 GB y la licencia es un acuerdo comunitario propio que requiere aceptacion previa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Backbones MoE (Pro) y densos (Mini) con refinador compartido por tarea; VAE ligero (LightVAE), codificador de texto T5Gemma, codificador de video Wan, Audio VAE y codificador de voz wav2vec2 de Meta |
| Parametros totales | Avatar Pro: 133B; Avatar Mini: 19B; Editing Pro: 125B; Editing Mini: 12.8B; refinadores: 13B (Avatar) y 6B (Editing) |
| Parametros activos | Avatar Pro: 24B; Editing Pro: 16B (los Mini son densos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 calibrada (Pro) e INT8 (Mini y refinadores) |
| Idiomas soportados | no disponible |
| Licencia | vidu-s3-community-model-license-agreement (acceso restringido) |
| Formato de pesos | safetensors, con configuracion, manifiesto de exportacion, indice de shards y shards de pesos |

## Arquitectura y entrenamiento
Vidu S3 combina backbones de tipo MoE en la variante Pro (133B/24B activos en Avatar y 125B/16B activos en Editing) con backbones densos en la variante Mini (19B y 12.8B). Cada tarea dispone de un refinador compartido entre Pro y Mini, lo que reduce el coste de almacenamiento y despliegue al servir ambas variantes de una misma tarea. El pipeline incorpora un decodificador LightVAE propio, el codificador de texto T5Gemma, el codificador de video Wan, un Audio VAE para la rama de audio y el codificador de voz wav2vec2 de Meta para la sincronizacion labial en Avatar.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacada es la capacidad de streaming a 1080p en tiempo real sobre varias GPU de consumo, junto con la posibilidad de sustituir imagenes de referencia durante la sesion y de aplicar referencias en instantes concretos mediante lineas temporales de prompt en modo offline. El informe tecnico en arXiv describe el setup de inferencia.

## Capacidades
- Generacion de video de avatar con sincronizacion labial y movimiento corporal a partir de audio conductor y prompt de video.
- Edicion de video en tiempo real (video-to-video) guiada por texto, una o dos imagenes de referencia, o ambas.
- Generacion image-to-video a partir de un primer fotograma por defecto o subido.
- Soporte de audio-to-video mediante el Audio VAE y el codificador wav2vec2.
- Interaccion en tiempo real: direcciones habladas o escritas durante la sesion y adicion o reemplazo de imagenes de referencia en caliente.
- Inferencia offline con prompt o linea temporal de prompts y referencias que entran en vigor en instantes especificados.
- S3-Director como componente auxiliar que aporta voz conductora y prompt de video para Avatar, o genera el prompt de edicion a partir de texto e imagenes.
- Salida en 1080p en streaming sobre multiples GPU de consumo.
- Soporte multilingue: no disponible.

## Casos de uso
- Atencion al cliente con avatar interactivo: el modelo genera un personaje con sincronizacion labial y movimiento corporal alimentado por la voz del agente o por TTS, permitiendo conversaciones en tiempo real con un rostro consistente durante toda la sesion.
- Creacion de contenido para redes sociales: a partir de un retrato inicial y un guion de audio se produce video de avatar 1080p sin necesidad de rodaje, con posibilidad de anadir imagenes de referencia durante la generacion.
- Edicion de video en directo para retransmisiones: Editing transforma la senal de camara en tiempo real cambiando vestuario, atrezzo o entorno mediante texto e imagenes de referencia, manteniendo el movimiento de la fuente.
- Postproduccion de video grabado: el modo offline permite aplicar un prompt o una linea temporal de prompts con referencias que entran en vigor en instantes concretos, util para cambios de vestuario o efectos por planos.
- Prototipado de avatares virtuales para educacion o formacion: Avatar Mini (19B denso, INT8) permite desplegar un personaje que explica contenidos sincronizado con audio en hardware mas modesto que la variante Pro.
- Efectos visuales en pipelines de produccion audiovisual: Editing Pro (125B/16B activos, W4A8) puede sustituir objetos o fondos siguiendo el movimiento del video original, integrándose en flujos de VFX donde se requiera coherencia temporal.
- Demos interactivas y experiencias de marca: la capacidad de reemplazar imagenes de referencia durante la sesion permite cambiar el aspecto del personaje o del entorno sin reiniciar la generacion, util en escaparates o instalaciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El repositorio completo ocupa 820,6 GB; los backbones Pro en W4A8 y los Mini en INT8 reducen el peso respecto a precision completa, pero no se publican cifras de VRAM por checkpoint.
- GPU recomendadas: la model card indica que ambos modelos pueden emitir video 1080p en tiempo real sobre varias GPU de consumo; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: si, segun la model card, mediante despliegue multi-GPU; no se detalla que tarjetas exactas.
- Opciones de despliegue: Studio y CLI offline del repositorio de GitHub (shengshu-ai/Vidu-S3); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card afirma streaming 1080p en tiempo real y remite al informe tecnico para el setup de inferencia.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, dentro de la propia familia Vidu S3 las alternativas son:

| Modelo | Backbone | Parametros | Cuantizacion | Refinador |
|---|---|---|---|---|
| Avatar Pro | MoE | 133B totales / 24B activos | W4A8 calibrada | 13B INT8 |
| Avatar Mini | Denso | 19B | INT8 | 13B INT8 |
| Editing Pro | MoE | 125B totales / 16B activos | W4A8 calibrada | 6B INT8 |
| Editing Mini | Denso | 12.8B | INT8 | 6B INT8 |

## Limitaciones y advertencias
- Acceso restringido: es necesario iniciar sesion en Hugging Face con una cuenta autorizada para acceder a los pesos.
- Dependencia de T5Gemma: la inferencia requiere aceptar los terminos de acceso de google/t5gemma-9b-9b-prefixlm-it, lo que anade una restriccion adicional al despliegue.
- Licencia propia: vidu-s3-community-model-license-agreement; deben revisarse las condiciones de uso comercial antes de integrarlo en produccion.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion visual: no se documenta en la informacion disponible; en modelos generativos de video existe riesgo de artefactos y deriva temporal, pero no hay datos especificos del autor.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingue en las direcciones habladas o escritas.
- Longitud de contexto: no disponible.
- Requisitos de hardware: el tamano del repositorio (820,6 GB) y la necesidad de multiples GPU para streaming 1080p en tiempo real implican un coste de infraestructura elevado.
- Enlaces pendientes: el enlace a ModelScope figura como pendiente en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/GensPI/Vidu-S3
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.05429
- Codigo de inferencia (GitHub): https://github.com/shengshu-ai/Vidu-S3
- ModelScope (pendiente): https://modelscope.cn/models/GensPI/Vidu-S3
- Web de Avatar: https://www.vidu.com/vidu-stream/avatar
- Web de Editing: https://www.vidu.com/vidu-stream/editing
- Documentacion API de Avatar: https://platform.vidu.com/vidu-stream/doc/s2-avatar/realtime/quick-start
- Documentacion API de Editing: https://platform.vidu.com/vidu-stream/doc/s2-editing/quick-start
- Licencia: https://huggingface.co/GensPI/Vidu-S3/blob/main/LICENSE
- Archivos y versiones: https://huggingface.co/GensPI/Vidu-S3/tree/main
- Terminos de acceso de T5Gemma: https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
- Referencias arXiv adicionales citadas en tags: arxiv:2609.11638 y arxiv:2607.03118
