# AI-KSK/ksk-video-151-comfyui-workflows

## Resumen

AI-KSK/ksk-video-151-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de ficheros de flujo de trabajo (workflows) para ComfyUI publicados como companion del episodio 151 del canal de YouTube y Bilibili de AI-KSK. El repositorio contiene seis ficheros JSON que orquestan grafos de nodos para generación y comparación de imágenes con distintos modelos de difusión (Qwen-Image-2512, Z-Image, Flux 2), incluyendo variantes de aceleración como LightX2V y TurboV2.

El contenido se orienta a la reproducción de un tutorial: el autor compara tres modelos de generación de imagen sobre 18 prompts de prueba y ofrece grafos separados para aceleración y preview en dos pasos (Z-Image TwinFlow). No hay pesos de modelo en el repositorio (tamaño 0.0 GB); los workflows referencian modelos que deben existir previamente en el entorno de ComfyUI del usuario.

Por tanto, esta ficha documenta un artefacto auxiliar de tutorial, no un modelo entrenado. No dispone de arquitectura, parámetros, contexto ni licencia declarada en la información proporcionada, y su relevancia es la de material didáctico reproducible para quienes experimentan con pipelines de difusión en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; son workflows JSON para ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene ficheros `.json` de workflow, no pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni pesos. Se compone de seis ficheros JSON de grafos de ComfyUI: `2512 vs z image vs flux2.json`, `Flux2 TurboV2加速.json`, `Qwen Image 2512 Wuli.json`, `Qwen Image 2512 lightx2v.json`, `Z Image文生图.json` y `zimage2步出图.json`. Cada grafo define nodos, conexiones y parámetros para ejecutar pipelines de difusión sobre modelos que el usuario debe tener instalados en su entorno.

No hay información sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones de arquitectura propias, porque el artefacto no entrena nada. Las técnicas que sí aparecen son de inferencia: aceleración con LightX2V (variante Lightning de 4 pasos según el mirror en Civitai) y TurboV2 para Flux 2, además de un grafo TwinFlow de dos pasos para Z-Image.

## Capacidades

- Orquestación de pipelines de generación de imagen texto-a-imagen en ComfyUI mediante grafos JSON.
- Comparación lado a lado de tres modelos (Qwen-Image-2512, Z-Image, Flux 2) sobre un mismo prompt.
- Aceleración de inferencia con variantes LightX2V (4 pasos) y Flux2 TurboV2.
- Preview rápido en dos pasos mediante el grafo Z-Image TwinFlow.
- Reproducción de los 18 casos de prueba del episodio 151.
- No incluye tool calling, agentes, capacidades multilingües ni modos de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Reproducción del tutorial: cargar `2512 vs z image vs flux2.json` en ComfyUI para replicar la comparativa de los 18 prompts del vídeo y evaluar diferencias cualitativas entre los tres modelos.
- Evaluación interna de modelos de difusión: usar el grafo comparativo como plantilla para lanzar un mismo prompt contra varios backends y decidir cuál adoptar en un pipeline propio.
- Prototipado rápido de imágenes: emplear `zimage2步出图.json` para generar previews en dos pasos antes de lanzar una generación completa, reduciendo tiempo de iteración.
- Aceleración en producción: adaptar `Flux2 TurboV2加速.json` o `Qwen Image 2512 lightx2v.json` para reducir el número de pasos de muestreo en entornos con GPUs limitadas.
- Formación y divulgación: utilizar los grafos como material didáctico para explicar cómo se estructuran pipelines de difusión en ComfyUI.
- Base para workflows propios: tomar los JSON como punto de partida y sustituir modelos, samplers o resoluciones según las necesidades del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor limita explícitamente sus conclusiones a los 18 casos de prueba del vídeo y no aporta métricas cuantitativas (FID, CLIP score, tiempos de inferencia medidos) en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; dependerá de los modelos referenciados (Qwen-Image-2512, Z-Image, Flux 2) y de la resolución y precisión elegidas en cada grafo.
- GPU recomendadas: no disponible; los modelos de difusión de esta familia suelen requerir GPUs con VRAM suficiente según variante, pero el repositorio no especifica mínimos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Despliegue: ComfyUI es el entorno objetivo; los grafos están pensados para ejecutarse allí con los modelos instalados localmente o mediante servicios externos como RunningHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no procede compararlo con modelos de la misma categoría. Como referencia, los modelos que orquestan sus grafos son Qwen-Image-2512, Z-Image y Flux 2, pero sus especificaciones no se detallan en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni código de inferencia; solo ficheros JSON de workflow.
- Dependencia de terceros: los grafos fallan si los modelos referenciados no están instalados en el entorno de ComfyUI.
- Sin licencia declarada: no se especifica licencia, lo que impide confirmar condiciones de uso comercial.
- Contenido promocional: la model card incluye enlaces de afiliado (RunningHub, 88API) y un código de referido; el autor declara que puede recibir compensación.
- Conclusiones acotadas: el propio autor limita los resultados a los 18 casos de prueba, sin generalización estadística.
- Enlaces externos: buena parte del material (recursos del vídeo, workflows en RunningHub) reside en plataformas de terceros que pueden cambiar o desaparecer.
- Sin benchmarks ni métricas: no hay datos objetivos de calidad o rendimiento que permitan una evaluación rigurosa.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-151-comfyui-workflows
- YouTube (episodio 151): https://youtu.be/CTIWLigZL1E
- Bilibili (episodio 151): https://www.bilibili.com/video/BV1s5iqBNE6F/
- Recursos del vídeo (Quark): https://pan.quark.cn/s/20c6f6f8d87b
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-151-comfyui-workflows
- Mirror en Civitai (Qwen-Image-2512 + LightX2V Lightning 4-step): https://civitai.com/models/3064822
- RunningHub (comparativa 2512 vs z-image vs flux2): https://www.runninghub.ai/post/2072999322477961216?inviteCode=rh-v1111
- RunningHub (Z-Image 2 pasos): https://www.runninghub.ai/post/2072999321983033344?inviteCode=rh-v1111
- RunningHub (Qwen-Image-2512-lightx2v): https://www.runninghub.ai/post/2072999321517465600?inviteCode=rh-v1111
- RunningHub (Qwen-Image-2512-Wuli): https://www.runninghub.ai/post/2072999320716353536?inviteCode=rh-v1111
- RunningHub (Flux2-TurboV2): https://www.runninghub.ai/post/2072999320011710464?inviteCode=rh-v1111
- RunningHub (Z-Image texto a imagen): https://www.runninghub.ai/post/2072999319520976896?inviteCode=rh-v1111
- 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
