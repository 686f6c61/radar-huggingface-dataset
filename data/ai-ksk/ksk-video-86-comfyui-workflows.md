# AI-KSK/ksk-video-86-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-86-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita del episodio 86 de la serie AI-KSK, titulado "Next-Scene on 2509: shot prediction that also stabilises faces". El autor publica las notas del episodio, el enlace al videotutorial y algunos fotogramas estáticos, pero no redistribuye pesos ni grafos ejecutables de ComfyUI.

El contenido describe un flujo de trabajo de generación de vídeo e imagen construido sobre modelos abiertos de terceros (como Qwen-Image-Edit, Qwen 2509 y Wan-Animate) y nodos personalizados de ComfyUI. El repositorio sirve como registro reproducible de qué stack se utilizó, cómo se cableó el pipeline y dónde falló, en lugar de presentar una demo limpia.

Es relevante ahora como ejemplo de documentación técnica de workflows de vídeo con IA generativa, pero debe quedar claro que no es un modelo descargable ni ejecutable: no hay arquitectura, parámetros, contexto ni benchmarks propios que evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un repositorio de documentación de un workflow de ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación y del episodio) |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni pesos. Según la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI que AI-KSK no ha entrenado ni redistribuye. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

La única información estructural disponible es la organización del repositorio: `README.md` (registro del episodio), `episode.json` (anclas legibles por máquina con vídeo, companion en DEV y brief original) y `covers/cover.webp` (fotograma de portada). El grafo de ComfyUI no se distribuye y se muestra únicamente en el videotutorial.

## Capacidades

- Documentación de un flujo de trabajo de predicción de siguiente plano ("next-scene") con estabilización de rostros sobre Qwen 2509.
- Registro de la pila de modelos de terceros utilizada: Qwen-Image-Edit-Rapid-AIO, SecNodes (extracción de máscaras de vídeo e imagen), Qwen2509 con Next Scene y Wan-Animate-SecNodes para sustitución de personajes.
- Notas de fallos y puntos de ruptura del pipeline, en lugar de una demo idealizada.
- Publicación de fotogramas estáticos y enlaces al walkthrough en vídeo.
- No incluye inferencia ejecutable, tool calling, agentes, modo de razonamiento ni capacidades multilingües propias del modelo.

## Casos de uso

- Reproducción de un pipeline de vídeo con IA: un desarrollador puede seguir el videotutorial y reconstruir en su propia instancia de ComfyUI el flujo de predicción de siguiente plano, ajustando rutas de modelos y versiones de nodos.
- Estudio de fallos en workflows de vídeo generativo: las notas de "known issues" sirven como atajos para diagnosticar problemas de deriva de versiones o dependencias de hardware.
- Documentación de referencia para integración de Qwen-Image-Edit y Wan-Animate en ComfyUI: el repositorio enumera los nodos y modelos empleados, útil para montar un stack similar.
- Formación y divulgación técnica: el material en inglés y chino (README, vídeo en Bilibili y companion en DEV.to) sirve como caso práctico documentado de un episodio de la serie AI-KSK.
- Comparación de enfoques de estabilización de rostros en generación de vídeo: el episodio documenta el brief y los resultados observados, útil para evaluar alternativas.
- Punto de partida para auditoría de licencias de terceros: el repositorio aclara qué se redistribuye (notas y fotogramas, Apache-2.0) y qué no (pesos y grafos de terceros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica expresamente que no se publica ningún benchmark de tiempo de ejecución ("wall-clock") porque el rendimiento depende de la GPU, la resolución, el número de pasos y la configuración de offload, y que un número sin esos parámetros sería engañoso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no incluye el grafo ni los modelos, por lo que no se puede calcular.
- GPU recomendadas: no disponible en la model card. El material promocional menciona el alquiler de GPU 4090 en una plataforma externa (优云智算), pero no es una recomendación técnica del repositorio.
- Cabe en GPU de consumo: no disponible como dato verificado; el brief original menciona 4090 en contexto promocional.
- Opciones de despliegue: ComfyUI con nodos personalizados (SecNodes, entre otros) mostrados en el videotutorial. No hay grafo ejecutable distribuido.
- Latencia y throughput: no disponible. La model card descarta explícitamente publicar cifras sin parámetros de hardware y configuración.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino documentación de un workflow; no hay parámetros, contexto ni benchmarks propios que comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo: no hay pesos, arquitectura ni inferencia ejecutable; no se puede descargar ni ejecutar.
- No se distribuye el grafo de ComfyUI, por lo que la página no puede ejecutarse ni compararse directamente con una configuración local.
- Todo lo mostrado en el videotutorial depende del hardware y de las versiones de modelos y nodos; la deriva de versiones es la explicación por defecto ante comportamientos distintos al reconstruir.
- Los enlaces a vídeo, discos y espejos se mantienen dinámicamente y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse.
- El contenido incluye enlaces de afiliado y promocionales (RunningHub, 88API, 优云智算) con códigos de invitación; conviene tratarlos como publicidad, no como recomendaciones técnicas.
- La licencia Apache-2.0 cubre solo las notas y fotogramas del repositorio; los modelos y herramientas de terceros discutidos se rigen por sus propios términos y el autor no reclama autoría sobre ellos.
- No hay información sobre sesgos, alucinación o limitaciones de idioma del modelo, porque no hay modelo propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-86-comfyui-workflows
- Videotutorial en Bilibili (chino): https://www.bilibili.com/video/BV1wN42zDEDK/
- Companion escrito en DEV.to: https://dev.to/ai-ksk/next-scene-on-2509-shot-prediction-that-also-stabilises-faces-5455
- Recursos promocionales en RunningHub (enlaces de afiliado): https://www.runninghub.cn/?inviteCode=rh-v1111
- Perfil de usuario en RunningHub: https://www.runninghub.cn/user-center/1892566146468511746/?inviteCode=rh-v1111
- Workflow Qwen-Image-Edit-Rapid-AIO: https://www.runninghub.cn/post/1977650991560577025/?inviteCode=rh-v1111
- Workflow SecNodes de extracción de máscaras de vídeo: https://www.runninghub.cn/post/1977650345428045825/?inviteCode=rh-v1111
- Workflow Qwen2509 & Next Scene: https://www.runninghub.cn/post/1977629873571287042/?inviteCode=rh-v1111
- Workflow SecNodes de extracción de máscaras de imagen: https://www.runninghub.cn/post/1977717880332636162/?inviteCode=rh-v1111
- Workflow Wan-Animate-SecNodes de sustitución de personajes: https://www.runninghub.cn/post/1977718983715606530/?inviteCode=rh-v1111
- Enlace promocional de 88API (afiliado): https://88api.ai/sign-up?aff=usx3
- Enlace promocional de 优云智算: https://passport.compshare.cn/reg
