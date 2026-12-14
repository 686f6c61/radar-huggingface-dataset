# AI-KSK/ksk-video-77-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA, sino la documentación del episodio 77 de la serie AI-KSK, titulado "Wan 2.2 0928: a 28.6GB base and four steps, and why text-to-video gained most". Se trata de un registro escrito de un tutorial sobre generación de vídeo con ComfyUI, que documenta el flujo de trabajo, los ajustes empleados, los puntos de fallo y algunos fotogramas estáticos del resultado.

El autor, AI-KSK, no ha entrenado ningún modelo ni redistribuye pesos: el repositorio contiene únicamente notas, enlaces y capturas. Los modelos de terceros mencionados (la familia Wan 2.2 en su versión 0928) se ejecutan a través de ComfyUI y nodos personalizados, pero no se incluye ningún grafo ejecutable ni checkpoint.

Es relevante como material de referencia para quienes reproducen pipelines de texto-a-vídeo en ComfyUI, ya que documenta de forma explícita las dependencias de versión y los fallos encontrados, en lugar de presentar una demo idealizada. No debe confundirse con un modelo desplegable: no hay pesos, no hay pipeline y no hay benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; documenta el uso de modelos de terceros en ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación del repositorio) |
| Licencia | apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no define ni entrena una arquitectura de modelo. El contenido es documentación de un episodio de la serie AI-KSK en el que se probó un brief fijo sobre un stack abierto de vídeo e imagen basado en ComfyUI y en modelos de terceros (la familia Wan 2.2, versión 0928, según el título del episodio).

El autor indica explícitamente que no ha entrenado los modelos, que no redistribuye sus pesos y que no reclama autoría sobre ellos. Lo que añade el repositorio es el registro del proceso: qué stack se usó, cómo se cableó el pipeline y en qué punto dejó de funcionar. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO, porque no hay modelo propio.

## Capacidades

- Documentación de un flujo de trabajo de generación de vídeo con ComfyUI y modelos Wan 2.2 0928.
- Registro de ajustes concretos: base de 28,6 GB y configuración de cuatro pasos según el título del episodio.
- Documentación de puntos de fallo y problemas conocidos del pipeline.
- Publicación de fotogramas estáticos del resultado del episodio.
- Enlaces a walkthrough en vídeo (Bilibili y YouTube) y a un artículo complementario en DEV.to.
- No incluye grafo ejecutable, checkpoints, nodos personalizados ni scripts de instalación.
- No ofrece tool calling, agentes, razonamiento multi-paso ni capacidades de texto o código propias.

## Casos de uso

- Reproducción de un pipeline de texto-a-vídeo en ComfyUI: el repositorio sirve como guía escrita para reconstruir el flujo mostrado en el walkthrough, ajustando rutas de modelos y versiones de nodos según el entorno local.
- Diagnóstico de fallos en stacks de vídeo generativo: los "known issues" documentados actúan como atajos para identificar problemas habituales de deriva de versiones entre checkpoints y node packs.
- Referencia de configuración para ejecuciones de cuatro pasos con una base de 28,6 GB: útil para comparar tiempos y calidad frente a configuraciones con más pasos.
- Formación y documentación interna: el episodio puede usarse como material didáctico sobre cómo estructurar un brief fijo y registrar resultados sin limpiar los fallos.
- Evaluación de deriva de versiones: el propio autor advierte que cualquier resultado mostrado depende del hardware y de las versiones, por lo que el repositorio sirve para planificar pruebas de regresión al actualizar ComfyUI o los nodos.
- Punto de partida para experimentos propios de vídeo generativo: los enlaces al walkthrough permiten replicar el montaje nodo a nodo en una instancia local de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que no publica ningún benchmark de tiempo de reloj porque el rendimiento depende de la GPU, la resolución, el número de pasos y la configuración de offload, y que una cifra sin esos parámetros carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El título menciona una base de 28,6 GB, pero el repositorio no especifica requisitos de VRAM ni configuración de offload.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor señala que los resultados dependen del hardware y de las versiones.
- Opciones de despliegue: ComfyUI con nodos personalizados, según el walkthrough. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponible; el autor descarta publicar cifras sin los parámetros de ejecución.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo propio que pueda compararse con alternativas; documenta el uso de modelos de terceros (Wan 2.2 0928) sin aportar métricas comparativas frente a otras familias de generación de vídeo.

## Limitaciones y advertencias

- El repositorio no es ejecutable: no incluye grafo de ComfyUI, checkpoints ni scripts, por lo que no puede diffearse contra una instalación local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de ComfyUI y de los nodos; la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.
- Las direcciones de vídeo, discos y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre únicamente el contenido del repositorio (notas y fotogramas); los modelos y herramientas de terceros se rigen por sus propios términos y el repositorio no redistribuye pesos.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; conviene tenerlo en cuenta al evaluar su independencia.
- No hay información sobre sesgos, alucinación o limitaciones de idioma del modelo subyacente, porque el repositorio no documenta el modelo en sí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-77-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1GKHHZSETH/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=BEuA8X_lkSI
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/wan-22-0928-a-286gb-base-and-four-steps-and-why-text-to-video-gained-most-3k7k
- Plataforma de API enlazada como afiliado (88API): https://88api.ai/sign-up?aff=usx3
