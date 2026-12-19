# AI-KSK/ksk-video-138-comfyui-workflows

## Resumen

AI-KSK/ksk-video-138-comfyui-workflows no es un modelo de inteligencia artificial, sino un repositorio de documentación publicado por el autor AI-KSK como registro escrito del episodio 138 de su serie sobre flujos de trabajo abiertos de vídeo e imagen. El episodio lleva por título "Z-Image union ControlNet 2.0: the LoRA conflict, and repaint done as a proper flow" y documenta una prueba de extremo a extremo con un stack de terceros sobre ComfyUI, incluyendo los ajustes empleados, los puntos de fallo y los fotogramas supervivientes del proceso.

El repositorio no redistribuye pesos, grafos de ComfyUI ni el vídeo de salida: solo contiene un README con notas del episodio y un fichero `episode.json` con anclas legibles por máquina (vídeo, companion en DEV.to y serie). Por tanto, no existe arquitectura, número de parámetros, longitud de contexto ni benchmarks que reportar; la ficha refleja esta naturaleza documental y advierte de que no debe confundirse con un modelo ejecutable.

Su relevancia es acotada: sirve como referencia reproducible de un caso real de uso de Z-Image, ControlNet 2.0 y LoRA en ComfyUI, con enlaces a los tutoriales en Bilibili, YouTube y DEV.to. Para desarrolladores e investigadores, el valor está en las notas de conflicto y en el flujo de repintado descrito, no en un artefacto de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; documenta un flujo de ComfyUI con Z-Image y ControlNet 2.0 de terceros) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación del repositorio) |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: el repositorio no entrena ni publica un modelo. El material describe un flujo montado sobre ComfyUI con nodos personalizados y modelos abiertos de terceros (Z-Image, ControlNet 2.0 y LoRA), según se muestra en el walkthrough en vídeo. La model card indica explícitamente que AI-KSK no entrenó esos modelos, no redistribuye sus pesos y no reclama autoría sobre ellos.

El único artefacto técnico propio es la documentación del episodio: el README con el brief ejecutado, los puntos de fallo y los fotogramas, más `episode.json` con anclas de vídeo, companion en DEV.to y serie. No se documenta número de tokens de entrenamiento, composición de dataset, RLHF/DPO ni innovaciones de arquitectura, porque el repositorio no cubre esa capa.

## Capacidades

- Registro reproducible de un brief concreto de generación de imagen y vídeo con Z-Image, ControlNet 2.0 y LoRA sobre ComfyUI.
- Documentación de un conflicto de LoRA detectado durante el episodio y del flujo de repintado ("repaint done as a proper flow").
- Notas de fallo y de deriva de versiones: la model card advierte de que la versión de nodos y checkpoints puede explicar diferencias al reconstruir.
- Enlaces a tutoriales en vídeo (Bilibili en chino, YouTube) y a un companion escrito en DEV.to.
- Fichero `episode.json` con anclas legibles por máquina para enlazar vídeo, companion y serie.
- No incluye grafo de ComfyUI ejecutable, pesos, pipeline de inferencia ni API desplegable.

## Casos de uso

- Reproducción de un flujo de repintado con ControlNet 2.0: el lector puede seguir el walkthrough y reconstruir en su instancia local de ComfyUI el flujo de repintado descrito, usando las notas como guía de ajustes y los fotogramas como referencia visual.
- Diagnóstico de conflictos de LoRA: las notas del episodio documentan un conflicto concreto de LoRA con Z-Image y ControlNet 2.0; sirven como punto de partida para depurar problemas equivalentes en pipelines propios.
- Formación interna de equipos de vídeo generativo: el repositorio agrupa en un único lugar el brief, los ajustes, los fallos y los fotogramas, útil como material de onboarding para quien se inicie en ComfyUI con estos modelos.
- Referencia de deriva de versiones: la advertencia sobre cambios de nodos y checkpoints ayuda a equipos que mantienen flujos de ComfyUI en producción a anticipar roturas al actualizar.
- Base para comparativas de episodios: el formato de `episode.json` con anclas de vídeo, companion y serie permite indexar episodios de la serie AI-KSK y construir un catálogo navegable.
- Documentación de trazabilidad para auditoría de flujos: al separar notas y fotogramas de los pesos de terceros, el repositorio sirve como registro de qué stack se probó y con qué licencias ajenas (Apache-2.0 solo cubre los contenidos propios).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de wall-clock porque el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, y que un número sin esos parámetros sería engañoso.

## Requisitos de hardware

- No aplica al repositorio en sí: contiene documentación y fotogramas, no un grafo ejecutable ni pesos.
- Para seguir el walkthrough se necesita una instalación de ComfyUI con los nodos personalizados y los checkpoints mostrados en el vídeo; la model card no detalla versiones concretas.
- VRAM, GPU recomendadas, latencia y throughput: no disponibles en la información proporcionada. La model card remite al vídeo y advierte de que el rendimiento depende de GPU, resolución, pasos y offload.
- Opciones de despliegue: no hay pipeline de inferencia en el repositorio; el despliegue se hace en la instancia local de ComfyUI del lector.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han identificado alternativas equivalentes de documentación de episodios de ComfyUI en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, grafo de ComfyUI ejecutable ni pipeline de inferencia; no puede ejecutarse ni compararse contra un setup local.
- La model card reconoce que nada de lo mostrado en el walkthrough es independiente del hardware ni de las versiones de nodos y checkpoints.
- Las direcciones de vídeo, disco y espejos se mantienen dinámicamente y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- La licencia Apache-2.0 cubre solo los contenidos del repositorio (notas y fotogramas); los modelos y herramientas discutidos son releases de terceros con sus propios términos y el repositorio no redistribuye sus pesos.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; conviene tenerlo en cuenta al evaluar el material.
- No hay benchmarks, métricas de rendimiento ni evaluación de calidad de los resultados del episodio.
- Los idiomas de la documentación son inglés y chino; no hay versión en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-138-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1d5qYBkE5B/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=7AMi5HRu1hk
- Companion escrito en DEV.to: https://dev.to/ai-ksk/z-image-union-controlnet-20-the-lora-conflict-and-repaint-done-as-a-proper-flow-4mhf
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
