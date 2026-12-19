# AI-KSK/ksk-video-149-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-149-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita del episodio 149 de la serie AI-KSK, titulado "Training a Qwen-Image-Edit-2511 LoRA from scratch: the AI Toolkit route, start to finish". El repositorio actúa como cuaderno de notas del episodio: recoge el brief que se ejecutó, las herramientas empleadas, los puntos de fallo encontrados y los fotogramas supervivientes, pero no redistribuye ningún grafo de ComfyUI ni pesos de modelo.

El interés de este material es documental y pedagógico: sirve como acompañamiento escrito de un tutorial en vídeo sobre cómo entrenar un LoRA de Qwen-Image-Edit-2511 desde cero con AI Toolkit. No es un artefacto desplegable ni un modelo evaluable. Los modelos y nodos que se discuten en el episodio son releases de terceros bajo sus propias licencias, y el repositorio no reclama autoría sobre ellos.

La licencia del contenido del repositorio (notas y fotogramas) es Apache-2.0, con autoría de AI-KSK. El repositorio está etiquetado con los idiomas inglés y chino, y las etiquetas `comfyui`, `ai-video` y `episode-notes`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de documentación, no un modelo) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | No aplica (no se distribuyen pesos; el repositorio contiene `README.md` y `episode.json`) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir: el repositorio no contiene pesos, grafos ejecutables ni código de entrenamiento. Lo que documenta es el flujo de trabajo seguido en el episodio para entrenar un LoRA sobre Qwen-Image-Edit-2511 mediante la ruta de AI Toolkit. El episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI; el autor no los entrenó ni redistribuye sus pesos.

El repositorio incluye dos activos: `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por máquina con el vídeo, el companion de DEV y la serie). No se embebe ningún grafo de ComfyUI ni ficheros de checkpoint. La model card advierte explícitamente de que la deriva de versiones (version drift) es la explicación por defecto cuando una reconstrucción se comporta de forma distinta a la mostrada en el vídeo.

## Capacidades

- Registro documental de un episodio de la serie AI-KSK: recoge el brief ejecutado, el stack nombrado en el título y los puntos donde falló.
- Publicación de notas, enlaces y fotogramas que pueden redistribuirse, dejando el grafo para el walkthrough en vídeo.
- Acompañamiento escrito de un tutorial en vídeo (Bilibili y YouTube) y de un artículo en DEV.to.
- No incluye capacidades de inferencia, generación de texto, código, visión ni tool calling, porque no es un modelo.
- No incluye grafo ejecutable ni inputs/outputs declarados que se puedan cablear.
- El contenido está disponible en inglés y chino (idiomas declarados en los metadatos).

## Casos de uso

- Seguimiento de un tutorial de entrenamiento de LoRA: el repositorio sirve como cuaderno de lectura paralela al vídeo, permitiendo al lector identificar qué stack se usó y en qué paso se rompió el flujo antes de reproducirlo en su propia instancia de ComfyUI.
- Reconstrucción parcial del pipeline: un desarrollador puede leer el brief y las notas de fallos para anticipar problemas de versiones de nodos y rutas de modelos al montar su propio grafo, ajustando las rutas y versiones a su entorno.
- Referencia de depuración: los "known issues" documentados actúan como atajos para diagnosticar discrepancias entre una reconstrucción local y lo mostrado en el vídeo, especialmente por deriva de versiones.
- Documentación de decisiones técnicas: el registro del brief y de los puntos de fallo sirve como plantilla para documentar otros experimentos de la serie AI-KSK con el mismo formato (`README.md` + `episode.json`).
- Enlace a recursos externos: el repositorio centraliza los enlaces al walkthrough en Bilibili, YouTube y el artículo de DEV.to, útil como punto de entrada para lectores que buscan el material original.
- Integración en catálogos de contenido: `episode.json` permite indexar automáticamente el episodio dentro de un sistema de gestión de contenido o de una base de datos de tutoriales de la serie.
- Referencia de licencias y procedencia: el repositorio aclara qué parte del material es redistribuible (notas y fotogramas bajo Apache-2.0) y qué parte pertenece a terceros, útil para equipos que necesiten verificar el cumplimiento antes de reutilizar contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de wall-clock con el repositorio, y que el tiempo de ejecución depende de la GPU, la resolución, el número de pasos y los ajustes de offload; un número sin esos parámetros sería carente de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene un modelo ni un grafo ejecutable).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica; el repositorio solo contiene documentación y fotogramas. Para seguir el tutorial se usa la build de ComfyUI y los nodos personalizados mostrados en el walkthrough.
- Latencia y throughput estimados: no disponibles; la model card señala que dependen de GPU, resolución, paso y offload.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, sino un registro documental de un episodio de tutorial; no existen alternativas comparables en la misma categoría dentro de la información proporcionada.

## Limitaciones y advertencias

- No se distribuye ningún grafo, por lo que la página no puede ejecutarse ni compararse (diff) contra una configuración local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de nodos y modelos; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, disco y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- El repositorio no redistribuye pesos de modelos de terceros ni reclama autoría sobre ellos; los modelos y herramientas discutidos están bajo sus propios términos.
- El contenido del repositorio (notas y fotogramas) está bajo Apache-2.0, con autoría de AI-KSK; el uso comercial de los modelos de terceros mencionados debe verificarse contra sus licencias respectivas.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; no forma parte del contenido técnico del episodio.
- No hay resultados de rendimiento medidos ni benchmarks publicados, por lo que no es posible evaluar el modelo resultante del tutorial a partir de este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-149-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1nKiKBgED8/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=8ibzwThtdxg
- Artículo companion en DEV.to: https://dev.to/ai-ksk/training-a-qwen-image-edit-2511-lora-from-scratch-the-ai-toolkit-route-start-to-finish-44fd
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
