# AI-KSK/ksk-video-23-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-23-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita del episodio 23 de la serie AI-KSK: "Dual-speaker MultiTalk on WanVideo: split masks, split audio, control timing". El autor, AI-KSK, publica las notas, enlaces y fotogramas estáticos de un flujo de trabajo de generación de vídeo con dos hablantes construido sobre ComfyUI y modelos de terceros, sin redistribuir pesos ni grafos ejecutables.

El repositorio resuelve un problema de documentación y reproducibilidad: registra qué stack se utilizó, cómo se cableó el pipeline y en qué puntos falló, en lugar de presentar una demo limpia. Es relevante para desarrolladores que trabajan con generación de vídeo open source en ComfyUI (WanVideo, MultiTalk) y necesitan referencias prácticas sobre máscaras divididas, audio separado y control de tiempos en escenarios de dos hablantes.

No hay arquitectura, parámetros, contexto ni datos de entrenamiento propios que reportar, ya que el repositorio no es un modelo. Toda la información técnica disponible se limita a los metadatos del repositorio y a la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de documentación, no es un modelo) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni pesos. Según la model card, el episodio trabaja sobre modelos open source de terceros y nodos personalizados de ComfyUI (WanVideo, MultiTalk), y AI-KSK declara explícitamente que no los entrenó, no redistribuye sus pesos y no reclama autoría sobre ellos.

El contenido del repositorio se limita a dos activos documentales: `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por máquina con vídeo, companion en DEV y serie). No se incluye ningún grafo de ComfyUI ejecutable ni ficheros de pesos.

## Capacidades

- Registro documental del brief ejecutado en el episodio 23: "Dual-speaker MultiTalk on WanVideo: split masks, split audio, control timing".
- Documentación de la pila utilizada (ComfyUI, nodos personalizados, checkpoints) y de los puntos de fallo encontrados.
- Publicación de notas, enlaces y fotogramas estáticos que sí pueden redistribuirse.
- Referencia cruzada con el walkthrough en vídeo (Bilibili en chino y YouTube) y con el companion escrito en DEV.to.
- No incluye capacidades de inferencia, generación, tool calling, agentes ni multilingüismo propias, porque no es un modelo.

## Casos de uso

- Reproducción guiada de un pipeline de vídeo con dos hablantes en ComfyUI: el lector sigue el walkthrough nodo a nodo y usa las notas del repositorio como acompañamiento escrito para reconstruir máscaras divididas, audio separado y control de tiempos en su propia instancia.
- Diagnóstico de fallos en flujos MultiTalk sobre WanVideo: la sección de "known issues" sirve como atajo para identificar problemas de deriva de versiones de nodos y checkpoints antes de invertir tiempo en depuración.
- Referencia para documentar experimentos de generación de vídeo open source: el formato de episodio (brief, stack, fallos, fotogramas) puede adoptarse como plantilla para registrar pruebas propias con trazabilidad.
- Formación y divulgación técnica: el repositorio y los vídeos asociados sirven como material didáctico para entender cómo se estructura un pipeline de vídeo con dos hablantes en ComfyUI.
- Evaluación de viabilidad de stacks de terceros: antes de adoptar WanVideo o MultiTalk en un proyecto, el lector puede revisar los puntos de fallo documentados para calibrar expectativas sobre estabilidad y mantenimiento.
- Localización de recursos externos: `episode.json` y los enlaces del README facilitan el acceso programático a los vídeos y al companion de DEV.to para integrarlos en índices o catálogos de contenido técnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de reloj en el repositorio, y que el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, por lo que un número sin esos parámetros sería engañoso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no ejecuta inferencia).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica; no hay grafo ejecutable. Para seguir el episodio se utiliza una instalación de ComfyUI con los nodos personalizados mostrados en el walkthrough.
- Latencia y throughput estimados: no disponible; la model card señala que dependen de GPU, resolución, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no existe una categoría de comparación directa por parámetros, contexto o rendimiento. Como referencia de formato documental, podría compararse con otros repositorios de notas de episodios de la misma serie AI-KSK, pero no se dispone de datos de esos repositorios en la información proporcionada.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que el repositorio no puede ejecutarse ni compararse directamente con una instalación local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones concretas de nodos y checkpoints; la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.
- Las direcciones de vídeo, disco y espejos se mantienen dinámicamente y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre únicamente los contenidos del repositorio (notas y fotogramas); los modelos y herramientas discutidos son releases de terceros bajo sus propios términos.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgación explícita de comisión; conviene tenerlo en cuenta al evaluar su neutralidad.
- No hay datos de sesgos, alucinación ni restricciones de uso comercial propias, porque no es un modelo; dichas consideraciones aplican a los modelos de terceros utilizados en el episodio, cuyos términos no se detallan aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-23-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1rA3izjEbG/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=pt8bdWL-tq0
- Companion escrito en DEV.to: https://dev.to/ai-ksk/dual-speaker-multitalk-on-wanvideo-split-masks-split-audio-control-timing-3h53
- Plataforma 88API (enlace de afiliado declarado en la model card): https://88api.ai/sign-up?aff=usx3
