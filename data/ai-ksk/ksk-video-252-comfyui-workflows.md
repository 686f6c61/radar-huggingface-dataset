# AI-KSK/ksk-video-252-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-252-comfyui-workflows` no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI que implementan el decodificador de difusión de píxeles PiD (Pixel Diffusion Decoder). El autor, AI-KSK, publica cuatro grafos que combinan modelos base de generación de imágenes (FLUX.1 Dev, FLUX.2 Dev, SD3.5 Large y Z Image Turbo) con una cadena de nodos PiD que decodifica una latente de aproximadamente 1 megapíxel directamente a resoluciones de 2K o 4K, sin necesidad de un upscaler separado.

La relevancia técnica del repositorio reside en el factor de decodificación de aproximadamente 16x: una primera pasada generativa a ~1 MP se transforma en una salida cercana a 4K mediante el decodificador PiD, lo que evita el coste computacional de generar directamente a alta resolución y elimina la dependencia de modelos de superresolución externos. Es un recurso práctico para pipelines de generación de imágenes en producción que necesitan alta resolución con un coste de muestreo reducido.

El repositorio tiene un tamaño de 0.0 GB (no contiene pesos de modelo, solo grafos y documentación), está etiquetado en inglés y su licencia es "other", lo que obliga a revisar los términos del autor y de los modelos base antes de cualquier uso comercial. No dispone de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows ComfyUI); los grafos combinan modelos de difusión latente con un decodificador de difusión de píxeles (PiD) |
| Parametros totales | No disponible (no se distribuyen pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (documentación y etiquetas) |
| Licencia | other |
| Formato de pesos | No aplica (grafos JSON de ComfyUI; los pesos provienen de los modelos base externos) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo propio. Su arquitectura es la de un pipeline de inferencia en ComfyUI que encadena nodos personalizados de PiD (`PiDPrepare`, `PiDSample`, `PiDFinalizex`, `PiDKSamplerCapture`) con el muestreo de un modelo base. El decodificador PiD opera como un decodificador de difusión de píxeles que amplía la latente generada a ~1 MP hasta una salida de 2K/4K con un factor de decodificación de aproximadamente 16x.

Los cuatro grafos incluidos configuran cada modelo base con parámetros de muestreo específicos: FLUX.1 Dev con 28 pasos y CFG 1; FLUX.2 Dev con 50 pasos y CFG 4; SD3.5 Large con 25 pasos y CFG 4.4; y Z Image Turbo con 9 pasos y CFG 1. El flujo recomendado es generar a ~1 MP y dejar que PiD decodifique, cableando la señal sigma de PiD directamente salvo que se requiera control manual. No se documentan datos de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO), ya que el repositorio es puramente de orquestación.

## Capacidades

- Generación de imágenes de alta resolución (2K/4K) a partir de una primera pasada a ~1 MP mediante decodificación PiD.
- Integración con cuatro modelos base de difusión: FLUX.1 Dev, FLUX.2 Dev, SD3.5 Large y Z Image Turbo.
- Decodificación directa a 4K sin upscaler separado, con factor aproximado de 16x.
- Control de muestreo por modelo base (pasos y CFG preconfigurados en cada grafo).
- Cadena de nodos PiD con captura de sigma (`PiDKSamplerCapture`) para ajuste manual opcional.
- Ejecución en ComfyUI mediante importación de grafos e instalación de nodos personalizados.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto.

## Casos de uso

- Producción de arte conceptual en alta resolución: generar a ~1 MP con FLUX.1 Dev o FLUX.2 Dev y decodificar a 4K con PiD para obtener imágenes listas para impresión o composición, reduciendo el coste de muestreo frente a generar directamente a 4K.
- Ilustración editorial y assets para web: usar Z Image Turbo (9 pasos, CFG 1) para iteraciones rápidas a baja resolución y decodificar con PiD las variantes seleccionadas a 2K/4K para su publicación.
- Previsualización y render final en un solo pipeline: mantener el grafo de ~1 MP para exploración y activar la decodificación PiD solo en las imágenes aprobadas, aprovechando el factor 16x.
- Integración en estudios de diseño con SD3.5 Large: emplear el grafo de 25 pasos y CFG 4.4 para composiciones que requieran el estilo del modelo, aceptando que PiD amplía defectos como manos mal formadas.
- Despliegue en infraestructura alquilada: ejecutar los grafos en instancias de 48 GB en la nube (por ejemplo, RunningHub) cuando el hardware local no alcance, según la recomendación del autor.
- Evaluación comparativa de decodificadores: usar los cuatro grafos como banco de pruebas para medir la calidad de PiD frente a upscalers tradicionales con distintos modelos base y configuraciones de sigma.
- Docencia y reproducción de técnicas: los grafos sirven como material didáctico para entender la decodificación de difusión de píxeles en ComfyUI, apoyados en los tutoriales en vídeo del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica; el autor indica que el flujo es intensivo en VRAM y que incluso una instancia de 48 GB puede fallar por OOM.
- GPU recomendadas: el autor sugiere preferentemente una instancia alquilada de 48 GB; no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado; las ejecuciones locales son propensas a OOM según el autor.
- Opciones de despliegue: ComfyUI con los nodos personalizados de PiD instalados; también disponible en RunningHub (China e internacional).
- Latencia y throughput: no disponibles; dependen del modelo base, los pasos configurados y el hardware.

## Comparativa con modelos similares

| Alternativa | Tipo | Resolución de salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| AI-KSK/ksk-video-252-comfyui-workflows (PiD) | Workflows ComfyUI con decodificador PiD | 2K/4K desde ~1 MP | other | Hugging Face, ModelScope, Civitai, RunningHub |
| Upscalers dedicados (p. ej., ESRGAN, Real-ESRGAN) | Modelos de superresolución | 2x/4x sobre imagen generada | Varía por modelo | No disponible en la información proporcionada |
| Generación directa a 4K con FLUX.1 Dev | Modelo de difusión | 4K nativo | No disponible | No disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- PiD amplía los defectos en lugar de corregirlos; el propio autor cita las manos mal formadas de SD3.5 como ejemplo.
- Un valor de sigma alto degrada la calidad de la salida.
- El flujo es intensivo en VRAM y puede fallar por OOM incluso en instancias de 48 GB.
- La licencia "other" exige revisar los términos del autor y de cada modelo base (FLUX.1 Dev, FLUX.2 Dev, SD3.5 Large, Z Image Turbo) antes de uso comercial.
- El repositorio no contiene pesos de modelo (0.0 GB); su utilidad depende de la disponibilidad y licencia de los modelos base externos.
- La documentación está solo en inglés y los tutoriales principales están en Bilibili y YouTube.
- Los enlaces de RunningHub y 88API son de afiliado y pueden beneficiar al autor; no constituyen recomendación técnica independiente.
- No se documentan sesgos, tasas de alucinación ni métricas de calidad objetivas para el decodificador PiD.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-252-comfyui-workflows
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1tsVH6kEBJ/
- Tutorial en YouTube: https://youtu.be/nPt4IJ03Y9Q
- RunningHub (China): https://www.runninghub.cn/post/2059961777689030657/?inviteCode=rh-v1111
- RunningHub (internacional): https://www.runninghub.ai/post/2072998923784200192?inviteCode=rh-v1111
- RunningHub FLUX.1 Dev PiD 4K: https://www.runninghub.ai/post/2059961777689030657/?inviteCode=rh-v1111
- RunningHub FLUX.2 Dev PiD 4K: https://www.runninghub.ai/post/2059961769686294530/?inviteCode=rh-v1111
- RunningHub SD3.5 Large PiD 4K: https://www.runninghub.ai/post/2059961785033256961/?inviteCode=rh-v1111
- RunningHub Z Image Turbo PiD 4K: https://www.runninghub.ai/post/2059961793564471298/?inviteCode=rh-v1111
- Colección Quark del autor: https://pan.quark.cn/s/20c6f6f8d87b
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-252-comfyui-workflows
- Civitai FLUX.1 Dev PiD Direct 4K: https://civitai.com/models/3064889
- Civitai FLUX.2 Dev PiD Direct 4K: https://civitai.com/models/3064890
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
