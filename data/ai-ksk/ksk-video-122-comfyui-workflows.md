# AI-KSK/ksk-video-122-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA, sino la documentación escrita del episodio 122 de la serie AI-KSK, titulado "FLUX.2 quantised to Q6: running and editing on low VRAM". El autor, AI-KSK, publica aquí las notas, enlaces y fotogramas supervivientes de un flujo de trabajo con ComfyUI y modelos de terceros, sin redistribuir pesos ni grafos ejecutables. El objetivo declarado es documentar qué stack se usó, cómo se cableó el pipeline y dónde dejó de funcionar, en lugar de presentar una demo limpia.

El repositorio es relevante para desarrolladores e investigadores que siguen la serie AI-KSK o que necesitan referencias prácticas sobre ejecución de modelos de imagen y vídeo cuantizados en VRAM reducida. No incluye checkpoints, nodos personalizados ni archivos de pesos: solo un `README.md` y un `episode.json` con anclas legibles por máquina (vídeo, companion en DEV.to y serie). No hay información sobre arquitectura, parámetros ni contexto porque no es un modelo entrenado, sino un registro documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es documentación de un episodio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el título menciona Q6 para FLUX.2, pero el repositorio no distribuye pesos) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (solo para el contenido del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se incluyen pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni pesos. Según la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI; AI-KSK no los entrenó, no redistribuye sus pesos y no reclama autoría sobre ellos. Lo que se añade es el registro del episodio: qué stack se usó, cómo se cableó el pipeline y dónde dejó de funcionar.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF, DPO) porque el repositorio no entrena ningún modelo. Tampoco se describen innovaciones técnicas propias más allá de la estructura documental del episodio (notas, enlaces y fotogramas).

## Capacidades

- Documentación de un flujo de trabajo con ComfyUI y modelos de terceros para imagen y vídeo.
- Registro de la configuración usada, los puntos de fallo y los fotogramas supervivientes.
- Publicación de anclas legibles por máquina en `episode.json` (vídeo, companion en DEV.to, serie).
- Enlaces a tutoriales en Bilibili (chino) y YouTube, y a un artículo companion en DEV.to.
- No se distribuye ningún grafo ejecutable ni nodos personalizados.
- No se incluyen pesos, checkpoints ni archivos de modelo.
- No hay capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, porque no es un modelo.

## Casos de uso

- Seguimiento del episodio 122 de AI-KSK: leer el `README.md` y el `episode.json` para localizar el vídeo, el companion en DEV.to y los fotogramas del episodio, y reconstruir el flujo en una instancia propia de ComfyUI.
- Referencia para reproducir un pipeline de FLUX.2 cuantizado a Q6 en VRAM reducida: usar las notas del episodio como guía de configuración y los puntos de fallo documentados como atajos de depuración.
- Formación y documentación interna: citar el episodio como caso práctico de ejecución de modelos de imagen y vídeo cuantizados en hardware limitado, con enlaces verificables a los tutoriales.
- Comparación de stacks de ComfyUI: consultar qué checkpoints y packs de nodos se muestran en el walkthrough para contrastar versiones y detectar deriva de versiones.
- Archivo de referencia de la serie AI-KSK: mantener el `episode.json` como índice legible por máquina de los episodios y sus recursos asociados.
- Punto de partida para experimentación con cuantización Q6: usar el episodio como inspiración para probar configuraciones similares en un entorno propio, asumiendo que los resultados dependen del hardware y de las versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de reloj con este repositorio, porque el rendimiento depende de la GPU, la resolución, el número de pasos y los ajustes de offload, y un número sin esos parámetros sería engañoso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El título menciona ejecución en VRAM reducida con FLUX.2 cuantizado a Q6, pero no se publican cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica al repositorio (no hay grafo ejecutable). El episodio muestra ComfyUI y nodos personalizados en el walkthrough.
- Latencia y throughput estimados: no disponible; la model card descarta publicar números sin parámetros de contexto.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino documentación de un episodio, por lo que no hay alternativas comparables en la misma categoría (parámetros, contexto, rendimiento, licencia y disponibilidad de pesos).

## Limitaciones y advertencias

- No se distribuye ningún grafo, por lo que la página no se puede ejecutar ni comparar con un entorno local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de ComfyUI y de los nodos personalizados; la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.
- Las direcciones de vídeo, disco y espejo se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre solo el contenido del repositorio (notas y fotogramas); los modelos y herramientas comentados son lanzamientos de terceros bajo sus propios términos.
- El repositorio no redistribuye pesos ni reclama autoría sobre los modelos de terceros.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; no forma parte del contenido técnico.
- No hay información sobre sesgos, alucinación, limitaciones de contexto o idioma, porque no es un modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-122-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1D9SqByEc9/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=YnljtAxqnjg
- Companion escrito en DEV.to: https://dev.to/ai-ksk/flux2-quantised-to-q6-running-and-editing-on-low-vram-2jeg
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
