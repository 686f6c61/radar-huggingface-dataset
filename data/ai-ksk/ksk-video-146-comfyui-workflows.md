# AI-KSK/ksk-video-146-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-146-comfyui-workflows`, no contiene un modelo de IA entrenado, sino la documentación escrita del episodio 146 de la serie AI-KSK, titulado "Wan 2.2 Stand-In: face consistency, video face swap, and a global-reference edit chain". El autor, AI-KSK, publica aquí las notas del episodio, enlaces y fotogramas estáticos que acompañan a un walkthrough en vídeo sobre un flujo de trabajo de vídeo e imagen generativa construido con ComfyUI y modelos de terceros.

El repositorio no redistribuye pesos de modelos ni grafos de ComfyUI ejecutables; su función es servir de registro del brief probado, la pila de herramientas utilizada, los puntos de fallo encontrados y los fotogramas resultantes. Los modelos reales discutidos en el episodio (Wan 2.2 y nodos personalizados de ComfyUI) son releases de terceros bajo sus propias licencias, y este repositorio no reclama autoría sobre ellos.

Por tanto, esta ficha describe un artefacto documental y no un modelo con arquitectura, parámetros o benchmarks propios. Los campos técnicos que normalmente se rellenan para un modelo quedan como "no disponible" porque no aplican a un repositorio de notas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; repositorio de documentación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación) |
| Licencia | Apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni código de entrenamiento. Según la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI; AI-KSK no los entrenó, no redistribuye sus pesos y no reclama autoría sobre ellos. Lo que el repositorio aporta es el registro del flujo: qué pila se usó, cómo se cableó el pipeline y dónde dejó de funcionar.

El contenido del repositorio se limita a `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por máquina: vídeo, companion en DEV y serie). No se incluye ningún grafo de ComfyUI ni archivos de pesos.

## Capacidades

- Documentación del brief ejecutado en el episodio 146 de AI-KSK.
- Registro de la pila de herramientas y nodos personalizados de ComfyUI empleados.
- Documentación de los puntos de fallo y problemas conocidos del flujo.
- Publicación de fotogramas estáticos resultantes del run.
- Enlaces a walkthrough en vídeo (Bilibili y YouTube) y companion escrito en DEV.to.
- No incluye capacidades de inferencia propias: no hay modelo ejecutable en el repositorio.

## Casos de uso

- Consulta de referencia sobre un flujo de ComfyUI para consistencia facial y face swap en vídeo: el repositorio sirve como companion escrito del walkthrough, útil para seguir el vídeo sin adivinar qué pieza corresponde a cada paso.
- Reproducción parcial de un pipeline de edición con referencia global: un desarrollador puede leer las notas del episodio y reconstruir las partes que necesite en su propia instancia de ComfyUI, ajustando rutas de modelos y versiones de nodos.
- Diagnóstico de problemas conocidos: la sección de known issues actúa como atajo para identificar fallos esperables antes de invertir tiempo en un rebuild.
- Documentación de deriva de versiones: el repositorio advierte de que cualquier comportamiento distinto en un rebuild debe tratarse por defecto como deriva de versiones, lo que ayuda a depurar diferencias entre ejecuciones.
- Referencia para equipos que evalúan stacks de vídeo generativo open source: las notas permiten ver qué modelos de terceros y nodos se combinaron en un caso real.
- Punto de partida para localizar recursos externos: los enlaces a vídeo y al companion en DEV.to permiten acceder al walkthrough completo cuando se necesita el detalle paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún benchmark de wall-clock con el repositorio, y que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload.

## Requisitos de hardware

- No aplica al repositorio en sí: no contiene grafo ejecutable ni pesos, por lo que no tiene requisitos de VRAM propios.
- Para reproducir el flujo del episodio, la model card remite a la build de ComfyUI y los nodos personalizados mostrados en el walkthrough; no se especifican GPU concretas ni cifras de VRAM.
- No se indican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) porque no hay modelo que desplegar.
- No se publican latencias ni throughput; la model card señala que un número sin parámetros de GPU, resolución, pasos y offload sería carente de sentido.

## Comparativa con modelos similares

No disponible. El repositorio es un artefacto documental (notas y fotogramas de un episodio), no un modelo, por lo que no existe una categoría de modelos comparables en la que encajarlo. Los modelos de terceros mencionados en el episodio (Wan 2.2 y nodos de ComfyUI) tienen sus propias fichas y licencias fuera de este repositorio.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que la página no se puede ejecutar ni comparar (diff) contra una configuración local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones concretas utilizadas; la model card recomienda tratar la deriva de versiones como explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, drive y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- El repositorio no redistribuye pesos de modelos de terceros ni reclama autoría sobre ellos; cada modelo y herramienta discutida se rige por sus propios términos.
- La licencia Apache-2.0 cubre únicamente el contenido del repositorio (notas y fotogramas), no los modelos de terceros referenciados.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; debe tenerse en cuenta al evaluar la neutralidad de las recomendaciones.
- No hay resultados medidos de rendimiento ni benchmarks publicados, por lo que no es posible extraer conclusiones cuantitativas sobre calidad o velocidad del flujo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-146-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1uiviBME4g/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=8EezhXCxP8g
- Companion escrito en DEV.to: https://dev.to/ai-ksk/wan-22-stand-in-face-consistency-video-face-swap-and-a-global-reference-edit-chain-294p
- Plataforma de API opcional (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
