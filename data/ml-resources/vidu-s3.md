# ml-resources/Vidu-S3

## Resumen

Vidu S3 es una familia de modelos generativos de vídeo en tiempo real desarrollada por Shengshu AI (plataforma Vidu), distribuida a través del repositorio `ml-resources/Vidu-S3` en Hugging Face. El modelo resuelve dos tareas complementarias: generación de avatares interactivos con sincronización labial y movimiento corporal (Avatar), y edición de vídeo en directo guiada por texto o imágenes de referencia (Editing). Ambos permiten tanto streaming en tiempo real como inferencia offline.

La familia se organiza en cuatro backbones: Avatar Pro (MoE con 133B parámetros totales y 24B activos), Avatar Mini (denso de 19B), Editing Pro (MoE de 125B totales y 16B activos) y Editing Mini (denso de 12.8B). Cada tarea comparte un refiner específico (13B INT8 para Avatar, 6B INT8 para Editing). La propuesta diferencial es la emisión de vídeo 1080p en tiempo real sobre múltiples GPU de consumo, algo poco habitual en modelos de vídeo de esta escala.

El modelo se publica bajo la licencia comunitaria Vidu S3 Community Model License Agreement, con acceso restringido mediante solicitud en Hugging Face. El repositorio ocupa 820,6 GB, reflejando la inclusión de pesos cuantizados de los cuatro backbones, refiners y VAEs auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con variantes MoE (Pro) y densas (Mini); pipeline con text encoder T5Gemma, video encoder Wan, decoder LightVAE y Audio VAE |
| Parametros totales | Avatar Pro: 133B; Avatar Mini: 19B; Editing Pro: 125B; Editing Mini: 12.8B |
| Parametros activos | Avatar Pro: 24B; Editing Pro: 16B (Mini densos, sin activación selectiva) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pro: W4A8 calibrado; Mini: INT8; refiners: INT8 |
| Idiomas soportados | no disponible (el modelo opera sobre audio y texto; la model card no detalla cobertura lingüística) |
| Licencia | Vidu S3 Community Model License Agreement (acceso restringido) |
| Formato de pesos | safetensors (PyTorch); shards cuantizados con manifiesto de exportación |
| Tamano del repositorio | 820,6 GB |
| Pipeline | image-to-video |
| Resolucion de salida | 1080p en streaming |
| Refiners compartidos | Avatar: 13B INT8; Editing: 6B INT8 |

## Arquitectura y entrenamiento

La arquitectura combina backbones transformer con mezcla de expertos en las variantes Pro y densos en las Mini. El pipeline completo integra un text encoder T5Gemma (9B-9B prefix LM), un video encoder Wan, el decoder LightVAE incluido en el repositorio y, en el caso de Avatar, un Audio VAE propio junto al encoder de voz wav2vec2 de Meta. Cada tarea dispone de un refiner específico compartido entre las variantes Pro y Mini, lo que sugiere una separación entre generación base y refinamiento de detalle.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El informe técnico referenciado (arXiv:2612.05429) es la fuente indicada para los detalles de entrenamiento y del setup de inferencia en tiempo real. La innovación técnica destacable es la capacidad de streaming 1080p en tiempo real sobre múltiples GPU de consumo, junto con el soporte de instrucciones dinámicas durante la sesión (referencias añadidas en caliente, cambio de imágenes de referencia a mitad de sesión).

## Capacidades

- Generación de avatares interactivos con sincronización labial y movimiento corporal a partir de audio de conducción.
- Dirección del avatar mediante voz o texto durante la sesión, incluyendo acciones como leer, coger objetos o bailar.
- Inserción de imágenes de referencia en cualquier momento de la sesión para modificar la apariencia del personaje.
- Edición de vídeo en tiempo real sobre cámara en directo o vídeo grabado, preservando el movimiento de la fuente.
- Edición guiada por prompt de texto, una o dos imágenes de referencia, o combinación de ambas.
- Sustitución de sujeto, props o entorno (por ejemplo, cambiar un blazer, reemplazar un micrófono por un girasol o añadir un efecto de hielo agrietado).
- Generación de prompt de edición y conducción de Avatar mediante el componente auxiliar S3-Director.
- Inferencia offline con línea de comandos, además del modo en tiempo real.
- No se documentan capacidades de tool calling, agentes multi-paso ni razonamiento textual general.

## Casos de uso

- Atención al cliente con avatar en vivo: el modelo Avatar puede generar un personaje interactivo con lip sync a partir del audio del agente o de un TTS, permitiendo conversaciones cara a cara en 1080p sobre infraestructura de GPU de consumo.
- Creación de contenido para redes sociales: el modo Editing transforma un vídeo grabado cambiando vestuario o entorno mediante prompt de texto e imágenes de referencia, manteniendo el movimiento original del sujeto.
- Retransmisión en directo con edición al vuelo: sobre una cámara en directo, el modelo aplica cambios de apariencia o props en tiempo real, útil para streams, presentaciones o eventos virtuales.
- Producción audiovisual con avatares virtuales: generación offline de un presentador sintético sincronizado con un guion de audio, usando la CLI para integrarlo en pipelines de postproducción.
- Prototipado de experiencias interactivas: el soporte de referencias dinámicas durante la sesión permite construir demos donde el usuario cambia el aspecto del personaje o del entorno en mitad de la interacción.
- Publicidad personalizada: sustitución de producto o vestuario en un vídeo base mediante imágenes de referencia, generando variantes por audiencia sin regrabar.
- Formación y simulación: avatares que siguen instrucciones habladas para representar procedimientos, con la posibilidad de modificar el entorno según el escenario formativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 820,6 GB, pero los pesos cuantizados (W4A8 en Pro, INT8 en Mini) reducen la huella por backbone. El informe técnico detalla el setup de inferencia.
- GPU recomendadas: la model card afirma streaming 1080p en tiempo real sobre múltiples GPU de consumo, sin especificar modelos concretos.
- Cabe en GPU de consumo: sí, según la model card, en configuración multi-GPU para las variantes Pro; las Mini (19B y 12.8B en INT8) son las candidatas más ligeras.
- Opciones de despliegue: inferencia mediante el código de GitHub de Shengshu AI (Studio para tiempo real y CLI para offline); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en cifras; la propuesta es streaming 1080p en tiempo real.
- Dependencias adicionales: T5Gemma (requiere aceptar sus términos de acceso), encoder Wan, LightVAE y, en Avatar, Audio VAE y wav2vec2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vidu S3 (Avatar Pro / Editing Pro) | 133B / 125B (24B / 16B activos) | no disponible | Avatar y edición de vídeo en tiempo real 1080p | Comunitaria con acceso restringido | Hugging Face (solicitud) |
| Vidu S3 (Avatar Mini / Editing Mini) | 19B / 12.8B densos | no disponible | Igual, variante ligera | Comunitaria con acceso restringido | Hugging Face (solicitud) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (avatares interactivos y edición de vídeo en tiempo real) en la documentación proporcionada.

## Limitaciones y advertencias

- Acceso restringido: los pesos requieren iniciar sesión en Hugging Face con una cuenta autorizada y aceptar los términos de T5Gemma.
- Licencia comunitaria con condiciones específicas (Vidu S3 Community Model License Agreement); es necesario revisar el texto completo antes de cualquier uso comercial.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de vídeo y audio, puede reproducir sesgos de los datos de entrenamiento en apariencia, voz y movimiento.
- Riesgo de alucinación visual: la edición guiada por prompt puede introducir artefactos o alterar elementos no solicitados del vídeo fuente.
- Cobertura lingüística no documentada; no se especifican idiomas soportados para el texto o el audio.
- Longitud de contexto no disponible, lo que dificulta planificar sesiones largas o prompts extensos.
- Requisitos de hardware elevados: el repositorio completo ocupa 820,6 GB y el streaming 1080p exige múltiples GPU.
- Dependencia de componentes externos (T5Gemma, Wan, wav2vec2) con sus propias licencias y condiciones de acceso.
- No se documentan capacidades de razonamiento textual, tool calling ni agentes, por lo que no debe emplearse como modelo de lenguaje general.

## Enlaces

- Hugging Face: https://huggingface.co/ml-resources/Vidu-S3
- Repositorio del autor en Hugging Face: https://huggingface.co/GensPI/Vidu-S3
- Informe técnico (arXiv): https://arxiv.org/abs/2612.05429
- Código de inferencia (GitHub): https://github.com/shengshu-ai/Vidu-S3
- Licencia: https://huggingface.co/GensPI/Vidu-S3/blob/main/LICENSE
- Web de Avatar: https://www.vidu.com/vidu-stream/avatar
- Web de Editing: https://www.vidu.com/vidu-stream/editing
- Documentación API Avatar: https://platform.vidu.com/vidu-stream/doc/s2-avatar/realtime/quick-start
- Documentación API Editing: https://platform.vidu.com/vidu-stream/doc/s2-editing/quick-start
- T5Gemma (encoder de texto): https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
- ModelScope: enlace pendiente según la model card
