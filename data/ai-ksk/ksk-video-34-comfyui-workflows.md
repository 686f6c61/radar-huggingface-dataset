# AI-KSK/ksk-video-34-comfyui-workflows

## Resumen

Este repositorio, `AI-KSK/ksk-video-34-comfyui-workflows`, no contiene un modelo de IA entrenado, sino la documentación escrita del episodio 34 de la serie AI-KSK, titulado "ComfyUI-NAG: dedicated negative guidance across Chroma, Wan, Flux and Kontext". Se trata de un registro de notas, enlaces y fotogramas fijos que documenta una prueba práctica de un flujo de trabajo de generación de vídeo e imagen con ComfyUI y modelos de terceros (Chroma, Wan, Flux y Kontext).

El autor, AI-KSK, no entrena ni redistribuye pesos de modelos: el repositorio solo publica el material de acompañamiento del vídeo, incluyendo los ajustes utilizados, los puntos de fallo y los resultados obtenidos. No se incluye ningún grafo de ComfyUI ejecutable ni archivos de pesos.

Es relevante como referencia documental para desarrolladores que quieran reproducir un pipeline de guiado negativo dedicado (NAG) en ComfyUI, pero debe quedar claro que no es un modelo descargable ni una librería instalable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; documenta el uso de modelos de terceros: Chroma, Wan, Flux y Kontext) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación del repositorio) |
| Licencia | apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | no aplica; no se distribuyen pesos (solo `README.md` y `episode.json`) |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene un modelo entrenado ni pesos. La model card indica explícitamente que AI-KSK no entrenó los modelos utilizados, no redistribuye sus pesos y no reclama autoría sobre ellos. El material publicado se limita a la documentación del episodio y a los fotogramas fijos que se pueden redistribuir.

El contenido técnico del episodio gira en torno a ComfyUI-NAG (negative guidance dedicado) aplicado sobre los modelos Chroma, Wan, Flux y Kontext mediante nodos personalizados de ComfyUI. No se aportan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO), porque el repositorio no describe el entrenamiento de ningún modelo.

## Capacidades

- Documentación de un flujo de trabajo de ComfyUI para generación de vídeo e imagen con guiado negativo dedicado (NAG).
- Registro de los ajustes utilizados, los puntos de fallo y los fotogramas resultantes del episodio 34.
- Anclas legibles por máquina en `episode.json` (vídeo, compañero en DEV.to y serie).
- Enlaces a tutoriales en vídeo (Bilibili en chino y YouTube) y a un artículo complementario en DEV.to.
- No incluye grafo ejecutable, nodos, pesos ni scripts de instalación.
- No ofrece capacidades de inferencia propias: no es un modelo que se pueda ejecutar.

## Casos de uso

- Reproducción de un pipeline de guiado negativo en ComfyUI: un desarrollador puede seguir el walkthrough para reconstruir el flujo con NAG sobre Chroma, Wan, Flux o Kontext, usando las notas y los ajustes documentados como referencia y esperando tener que ajustar rutas de modelos y versiones de nodos.
- Estudio de puntos de fallo en flujos de generación de vídeo: el repositorio conserva explícitamente los fallos y las configuraciones que no funcionaron, lo que sirve para anticipar problemas de versiones o de hardware antes de invertir tiempo en un montaje propio.
- Referencia para documentar experimentos propios: el formato de `episode.json` y la estructura de la model card pueden servir como plantilla para registrar episodios o pruebas técnicas con enlaces y anclas.
- Formación o divulgación técnica: el material enlazado (Bilibili, YouTube, DEV.to) es adecuado para explicar qué es el guiado negativo dedicado y cómo se integra en ComfyUI.
- Comparación de stacks de imagen y vídeo: las notas permiten contrastar el comportamiento de Chroma, Wan, Flux y Kontext bajo el mismo brief, siempre que se tenga en cuenta la deriva de versiones.
- Localización de recursos complementarios: los enlaces a los vídeos y al artículo de DEV.to permiten acceder al walkthrough completo cuando se necesita el detalle paso a paso que el repositorio no incluye.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se publica ninguna medición de rendimiento (wall-clock) con el repositorio, y que el tiempo de ejecución depende de la GPU, la resolución, el número de pasos y la configuración de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no distribuye modelo ni grafo, por lo que no hay requisitos propios que estimar.
- GPU recomendadas: no disponible en la información proporcionada; el rendimiento depende del modelo de terceros que se use en ComfyUI (Chroma, Wan, Flux o Kontext) y de la configuración de offload.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo de terceros seleccionado y de la resolución y pasos configurados.
- Opciones de despliegue: ComfyUI con los nodos personalizados mostrados en el walkthrough; no hay build ejecutable en el repositorio.
- Latencia y throughput: no disponibles; la model card señala que cualquier cifra sin GPU, resolución, pasos y offload sería engañosa.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino documentación de un episodio, por lo que no hay parámetros, contexto ni rendimiento que comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que la página no se puede ejecutar ni comparar directamente con una instalación local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de ComfyUI y de los nodos personalizados; la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.
- Los modelos y herramientas discutidos son lanzamientos de terceros bajo sus propios términos; este repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- Las direcciones de vídeo, disco y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 del repositorio cubre únicamente las notas y los fotogramas fijos, no los modelos de terceros utilizados.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; debe tenerse en cuenta al evaluar el material.
- No hay datos de sesgos, alucinación ni limitaciones de idioma del modelo, porque no hay modelo propio que evaluar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-34-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1Jnb9z6E6e/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=BM5wXwu1VV4
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/comfyui-nag-dedicated-negative-guidance-across-chroma-wan-flux-and-kontext-3741
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
