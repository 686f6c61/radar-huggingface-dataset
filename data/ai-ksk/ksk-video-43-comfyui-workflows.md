# AI-KSK/ksk-video-43-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA entrenado, sino la documentación escrita del episodio 43 de la serie AI-KSK, titulado "Qwen-Image Lightning at eight steps, and the weak early Wan 2.2 Fun path". Lo publica el usuario AI-KSK en Hugging Face bajo licencia Apache-2.0 y recoge las notas, los enlaces y los fotogramas fijos de un tutorial en vídeo sobre generación de imagen y vídeo con modelos abiertos de terceros dentro de ComfyUI.

El contenido se centra en dos pruebas concretas: ejecutar Qwen-Image Lightning en ocho pasos de muestreo y evaluar la ruta temprana de Wan 2.2 Fun, que el autor describe como débil. El repositorio no redistribuye pesos, no incluye grafos de ComfyUI ejecutables ni publica benchmarks de rendimiento; su valor es el registro de configuración, puntos de fallo y resultados visuales de un flujo de trabajo real.

Es relevante como material de referencia para quienes reproducen pipelines de vídeo e imagen generativa en ComfyUI, pero no debe tratarse como un modelo desplegable: no hay artefactos de inferencia, no hay arquitectura propia y no hay parámetros que cargar. Cualquier evaluación técnica del "modelo" en sí debe dirigirse a Qwen-Image Lightning y Wan 2.2, que son los modelos de terceros efectivamente probados en el episodio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no define arquitectura de modelo; documenta el uso de modelos de terceros en ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación y del tutorial) |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: el repositorio no entrena ni publica un modelo. La model card indica explícitamente que AI-KSK trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI, que no los ha entrenado, no redistribuye sus pesos y no reclama autoría sobre ellos.

Lo que el repositorio documenta es la estructura de un flujo de trabajo: el brief ejecutado, la pila de modelos y nodos empleada, y los puntos donde el pipeline dejó de funcionar. La model card advierte de que no se incluye ningún grafo y que la deriva de versiones (modelos, checkpoints, packs de nodos) es la explicación por defecto cuando una reconstrucción se comporta de forma distinta a la del vídeo. No se detallan números de tokens de entrenamiento, composición de dataset ni técnicas de alineación como RLHF o DPO, porque no hay entrenamiento propio que describir.

## Capacidades

- Documentación de un flujo de generación de imagen con Qwen-Image Lightning configurado a ocho pasos de muestreo.
- Registro de una evaluación de la ruta temprana de Wan 2.2 Fun para generación de vídeo, señalada como débil por el autor.
- Publicación de fotogramas fijos ("still frames") que sobrevivieron al proceso, junto con las notas del episodio.
- Enlaces a tutoriales en vídeo (Bilibili y YouTube) y a un artículo complementario en DEV.to.
- Fichero `episode.json` con anclas legibles por máquina (vídeo, companion en DEV, serie).
- No incluye tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales propias: esas capacidades pertenecen a los modelos de terceros usados en el tutorial, no a este repositorio.

## Casos de uso

- Reproducción de un pipeline de imagen en ComfyUI: sirve como guía para configurar Qwen-Image Lightning con ocho pasos y comparar el resultado con la configuración por defecto del modelo.
- Evaluación de la ruta temprana de Wan 2.2 Fun: útil para quien quiera contrastar la calidad de esa ruta frente a alternativas antes de invertir tiempo en un pipeline de vídeo.
- Diagnóstico de fallos en flujos de ComfyUI: las notas documentan puntos de rotura concretos, lo que ayuda a anticipar problemas de versiones de nodos y checkpoints.
- Referencia para creadores de contenido técnico: el formato de registro (brief, pila, fallos, fotogramas) puede servir de plantilla para documentar pruebas de modelos generativos.
- Formación y divulgación: los enlaces a Bilibili y YouTube permiten seguir el tutorial paso a paso en chino o en inglés.
- Trazabilidad de versiones: el aviso sobre deriva de versiones ayuda a equipos que mantienen entornos ComfyUI a entender por qué una reconstrucción difiere del vídeo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se publica ningún benchmark de tiempo de reloj y que el tiempo de ejecución depende de la GPU, la resolución, el número de pasos y la configuración de offload, de modo que una cifra sin esos parámetros carecería de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no especifica requisitos, ya que no distribuye un grafo ejecutable.
- GPU recomendadas: no disponible. La model card remite a la GPU y configuración mostradas en el tutorial en vídeo.
- Compatibilidad con GPU de consumo: no disponible; depende de los modelos de terceros (Qwen-Image Lightning y Wan 2.2) y de la resolución y pasos elegidos.
- Opciones de despliegue: ComfyUI con los nodos personalizados mostrados en el tutorial. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este contenido.
- Latencia y throughput: no disponibles; la model card descarta publicar cifras sin parámetros de contexto.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no existen alternativas directamente comparables en la misma categoría (registros de episodios de tutoriales). Si se quisiera comparar los modelos efectivamente probados, habría que acudir a las fichas de Qwen-Image Lightning y Wan 2.2, fuera del alcance de esta información.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que el repositorio no se puede ejecutar ni comparar por diferencias con una instalación local.
- Todo lo mostrado en el tutorial depende del hardware y de las versiones concretas de modelos y nodos; la deriva de versiones es la causa más probable de discrepancias.
- Las direcciones de vídeo, disco y espejo se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- No hay pesos, checkpoints ni artefactos de inferencia: no es un modelo desplegable en producción.
- La licencia Apache-2.0 cubre únicamente los contenidos del repositorio (notas y fotogramas); los modelos y herramientas discutidos tienen sus propias licencias y condiciones.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgación de comisión; conviene tenerlo en cuenta al evaluar su independencia editorial.
- No se han publicado métricas objetivas de calidad, latencia ni consumo de VRAM, por lo que no es posible validar las afirmaciones del autor sobre el rendimiento de las rutas probadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-43-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1VHBLZSEAV/
- Tutorial en YouTube: https://www.youtube.com/watch?v=G5VvQ55_1Ho
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/qwen-image-lightning-at-eight-steps-and-the-weak-early-wan-22-fun-path-1ej3
- Plataforma 88API (enlace de afiliado declarado): https://88api.ai/sign-up?aff=usx3
