# AI-KSK/ksk-video-47-comfyui-workflows

## Resumen

Este repositorio, AI-KSK/ksk-video-47-comfyui-workflows, no contiene un modelo de IA entrenado, sino la documentación escrita del episodio 47 de la serie AI-KSK, titulado "Wan 2.2 production suite: ten flows, SageAttention 2.1 and model compilation". Se trata de un registro de notas, enlaces y fotogramas estáticos sobre un flujo de trabajo de generación de vídeo e imagen construido con ComfyUI y modelos de terceros (Wan 2.2), sin redistribuir pesos ni grafos ejecutables.

El repositorio documenta qué stack se utilizó, cómo se cableó el pipeline y en qué puntos falló, con el objetivo de servir como acompañamiento escrito de un vídeo tutorial alojado en Bilibili y un artículo en DEV.to. No incluye ningún grafo de ComfyUI, ni checkpoints, ni código ejecutable; únicamente el README, un fichero episode.json con anclas y fotogramas.

Su relevancia es documental: para desarrolladores que quieran reproducir el flujo mostrado en el vídeo, este repositorio actúa como índice de referencia, aunque la reconstrucción real debe hacerse siguiendo el walkthrough y ajustando rutas de modelos y versiones de nodos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; documenta un pipeline de ComfyUI sobre Wan 2.2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación del repositorio) |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: este repositorio no contiene un modelo entrenado. Documenta un flujo de trabajo de generación de vídeo e imagen con ComfyUI que emplea modelos de terceros, en concreto la familia Wan 2.2, junto con nodos personalizados de ComfyUI. El episodio aborda diez flujos ("ten flows"), la atención SageAttention 2.1 y la compilación de modelos como técnicas de optimización del pipeline.

El autor indica explícitamente que no ha entrenado los modelos, no redistribuye sus pesos y no reclama autoría sobre ellos. Lo que aporta el repositorio es el registro del brief ejecutado, el stack utilizado, el cableado del pipeline y los puntos de fallo encontrados. No se publican datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO, porque no hay un modelo propio.

## Capacidades

- Documentación de un pipeline de generación de vídeo e imagen con ComfyUI sobre Wan 2.2.
- Registro de diez flujos de trabajo ("ten flows") probados en el episodio.
- Notas sobre el uso de SageAttention 2.1 como mecanismo de atención optimizada.
- Notas sobre compilación de modelos para acelerar la inferencia.
- Publicación de fotogramas estáticos resultantes del run documentado.
- Enlaces al walkthrough en vídeo (Bilibili) y al artículo complementario en DEV.to.
- Fichero episode.json con anclas legibles por máquina (vídeo, companion en DEV, serie).
- No incluye grafo de ComfyUI ejecutable, ni entradas/salidas declaradas, ni pesos.

## Casos de uso

- Reproducción guiada del flujo de Wan 2.2: un desarrollador puede seguir el walkthrough en Bilibili usando este README como índice de pasos y comprobar qué nodos y checkpoints se usaron en cada etapa del episodio.
- Aprendizaje de optimizaciones de inferencia en ComfyUI: las notas sobre SageAttention 2.1 y compilación de modelos sirven para entender qué técnicas aplicó el autor y en qué orden, antes de probarlas en un entorno propio.
- Diagnóstico de fallos en pipelines de vídeo: la sección de "Known issues" documenta puntos de rotura reales (dependencias de hardware y versión, enlaces dinámicos), útil como lista de comprobación al depurar un flujo similar.
- Referencia para creadores de contenido técnico: el formato (brief, stack, fallos, fotogramas) sirve como plantilla para documentar episodios propios de experimentación con modelos abiertos.
- Evaluación de viabilidad de un stack antes de invertir tiempo: al no haber grafo ejecutable, el repositorio ayuda a decidir si merece la pena reconstruir el pipeline a partir del vídeo, consultando primero qué se rompió y por qué.
- Punto de entrada a la serie AI-KSK: episode.json y los enlaces permiten navegar a episodios relacionados y al companion escrito en DEV.to para ampliar contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El propio autor indica que no publica ninguna medida de wall-clock porque el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, y que un número sin esos parámetros carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay modelo ni grafo en el repositorio; depende del stack Wan 2.2 y de la configuración mostrada en el vídeo).
- GPU recomendadas: no disponible en la información proporcionada; el autor señala que los resultados del walkthrough dependen del hardware y de las versiones.
- Compatibilidad con GPU de consumo: no disponible; debe consultarse el walkthrough para ver el hardware empleado.
- Opciones de despliegue: ComfyUI con nodos personalizados, según lo mostrado en el vídeo; no se distribuye grafo ejecutable.
- Latencia y throughput estimados: no disponibles; el autor descarta publicar cifras sin parámetros de resolución, pasos y offload.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, sino documentación de un pipeline sobre modelos de terceros (Wan 2.2), por lo que no procede compararlo con modelos de la misma categoría. Como referencias del ecosistema documental de ComfyUI, podrían citarse repositorios de workflows de la comunidad, pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI: la página no se puede ejecutar ni comparar con un entorno local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de nodos y checkpoints; el autor recomienda tratar la deriva de versiones como explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, disco y espejos se mantienen dinámicamente y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- Los modelos y herramientas comentados son releases de terceros con sus propios términos; el repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- La licencia Apache-2.0 cubre únicamente los contenidos del repositorio (notas y fotogramas), no los modelos de terceros referenciados.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación explícita de comisión; conviene tenerlo en cuenta al evaluar el contenido.
- No hay datos de benchmarks ni de rendimiento medido, por lo que no es posible validar afirmaciones de rendimiento del stack a partir de este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-47-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1EhewzzEV6/
- Companion escrito en DEV.to: https://dev.to/ai-ksk/wan-22-production-suite-ten-flows-sageattention-21-and-model-compilation-4apc
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
