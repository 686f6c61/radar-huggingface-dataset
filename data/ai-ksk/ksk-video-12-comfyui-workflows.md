# AI-KSK/ksk-video-12-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-12-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita del episodio 12 de la serie AI-KSK, dedicado a un flujo de trabajo de generación de vídeo con ComfyUI que combina FusioniX Phantom, VACE first-last frame y NAG (negative prompts). El autor, AI-KSK, publica las notas del episodio, los ajustes utilizados, los puntos de fallo y los fotogramas resultantes, pero no redistribuye ni el grafo ejecutable de ComfyUI ni los pesos de los modelos de terceros empleados.

El interés del repositorio es, por tanto, documental y reproducible: sirve como registro de una prueba real de un stack abierto de vídeo/imagen, con enlaces al walkthrough en vídeo (Bilibili y YouTube) y a un artículo complementario en DEV.to. No hay pipeline declarado, no hay archivos de pesos y no se publican benchmarks de rendimiento. La licencia del contenido del repositorio (notas y fotogramas) es Apache-2.0, mientras que los modelos y nodos personalizados mencionados pertenecen a sus respectivos autores y se rigen por sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; documenta un flujo de ComfyUI con modelos de terceros) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos; el repositorio contiene `README.md` y `episode.json`) |

## Arquitectura y entrenamiento

No aplica: el repositorio no define ni entrena una arquitectura de modelo. Según la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI (FusioniX Phantom, VACE first-last frame y NAG para prompts negativos), y AI-KSK declara explícitamente que no los ha entrenado, no redistribuye sus pesos y no reclama autoría sobre ellos. Lo que añade el repositorio es el registro del proceso: qué stack se usó, cómo se cableó el pipeline y dónde dejó de funcionar.

El contenido distribuido se limita a dos activos: `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por máquina con referencias al vídeo, al artículo complementario en DEV.to y a la serie). No se incluye ningún grafo de ComfyUI, por lo que no hay entradas ni salidas declaradas que cablear; el walkthrough en vídeo muestra las entradas que proporcionó el autor y las salidas que produjo la ejecución.

## Capacidades

- Documentación de un flujo de generación de vídeo/imagen en ComfyUI basado en FusioniX Phantom, VACE first-last frame y NAG (negative prompts).
- Registro de ajustes, puntos de fallo y fotogramas supervivientes de una ejecución real, sin presentarlo como demo limpia.
- `episode.json` con anclas legibles por máquina (vídeo, artículo complementario en DEV.to, serie).
- Enlaces a walkthrough en vídeo en chino (Bilibili) y en inglés (YouTube), más artículo escrito en DEV.to.
- Idiomas del contenido: inglés y chino.
- No incluye grafo ejecutable, pesos, tool calling, agentes, visión ni ninguna capacidad de inferencia propia.

## Casos de uso

- Reproducción de un pipeline de vídeo en ComfyUI: un desarrollador puede seguir el walkthrough y reconstruir en su propia instancia de ComfyUI las partes que necesite, ajustando rutas de modelos y versiones de nodos, usando las notas del repositorio como guía de referencia.
- Estudio de fallos en stacks de vídeo abiertos: los "known issues" documentados (dependencia de hardware y versión, direcciones de vídeo/espejo que cambian dinámicamente) sirven como atajos para diagnosticar por qué una reconstrucción se comporta distinto.
- Comparación de técnicas de control de prompt negativo: el episodio documenta el uso de NAG (negative prompts) junto con VACE first-last frame, útil para quien evalúe alternativas de condicionamiento en generación de vídeo.
- Referencia para integración de first-last frame: quien necesite interpolar entre fotograma inicial y final en un pipeline de vídeo puede consultar qué stack y qué ajustes se probaron y dónde fallaron.
- Material de formación o documentación interna: el repositorio sirve como registro citable de una prueba end-to-end con enlaces a vídeo y artículo, útil para equipos que documentan experimentos con modelos abiertos.
- Punto de partida para auditoría de licencias y procedencia: la model card separa explícitamente la licencia del contenido del repositorio (Apache-2.0) de las condiciones de los modelos y nodos de terceros, lo que facilita revisar qué se puede redistribuir y qué no.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se publica ningún benchmark de tiempo de reloj y que el tiempo de ejecución depende de la GPU, la resolución, el número de pasos y los ajustes de offload, de modo que un número sin esos parámetros sería carente de significado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene modelo ni grafo; depende de los modelos de terceros que se usen en ComfyUI).
- GPU recomendadas: no disponible; la model card advierte de que cualquier resultado mostrado en el walkthrough depende del hardware y de la versión.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: ComfyUI con los nodos personalizados mostrados en el walkthrough; no se distribuye grafo ejecutable ni se indica ningún otro runtime.
- Latencia y throughput estimados: no disponibles; la card señala explícitamente que el runtime depende de GPU, resolución, step count y offload.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino un registro documental de un episodio sobre un stack de ComfyUI; no hay parámetros, contexto ni rendimiento que comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se distribuye grafo de ComfyUI: la página no se puede ejecutar ni comparar con un setup local.
- Todo lo mostrado en el walkthrough depende del hardware y de la versión; la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta distinto.
- Las direcciones de vídeo, drive y espejo se mantienen dinámicamente y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- No se redistribuyen pesos ni se reclama autoría sobre los modelos de terceros (FusioniX Phantom, VACE, NAG y nodos personalizados); cada uno se rige por sus propias condiciones, que deben revisarse antes de uso comercial.
- La licencia Apache-2.0 cubre únicamente el contenido del repositorio (notas y fotogramas), no los modelos ni herramientas de terceros discutidos.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; no forma parte del contenido técnico.
- No hay pipeline declarado, ni entradas/salidas, ni benchmarks de rendimiento; cualquier expectativa de rendimiento debe validarse en el hardware propio.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-12-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV12XMIZSEDG/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=1WCFn4XHE8o
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/fusionix-phantom-plus-vace-first-last-frame-and-nag-negative-prompts-50di
- Plataforma de API mencionada (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
