# AI-KSK/ksk-video-52-comfyui-workflows

## Resumen

AI-KSK/ksk-video-52-comfyui-workflows no es un modelo de IA, sino un repositorio de documentación publicado por AI-KSK que recoge el episodio 52 de su serie sobre flujos de trabajo con ComfyUI. El episodio se titula "CineScale on Wan 2.2: high-resolution gain, six-step Sigma tuning and block swap" y documenta una prueba de extremo a extremo de un stack abierto de vídeo e imagen sobre el modelo Wan 2.2, sin redistribuir grafos ejecutables ni pesos.

El repositorio contiene únicamente notas, enlaces y fotogramas estáticos (still frames), junto con un fichero `episode.json` con anclas legibles por máquina. No incluye checkpoints, nodos personalizados ni un grafo de ComfyUI ejecutable; el autor indica explícitamente que no entrena ni redistribuye los modelos de terceros que se discuten.

Por tanto, esta ficha describe un artefacto documental, no un modelo con parámetros, contexto o benchmarks propios. Es relevante para quienes siguen la serie AI-KSK o quieren reproducir el flujo mostrado en el vídeo, pero no ofrece capacidades de inferencia por sí mismo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; repositorio de documentación) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Según la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI, y AI-KSK no los entrena, no redistribuye sus pesos y no reclama autoría sobre ellos. Lo que aporta el repositorio es el registro: qué stack se usó, cómo se cableó el pipeline y en qué puntos dejó de funcionar.

El contenido distribuido se limita a `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por máquina con vídeo, companion en DEV y serie). No hay datos de entrenamiento, tokens, RLHF ni innovaciones de arquitectura que documentar en este artefacto.

## Capacidades

- Documentación del episodio 52: registra el brief ejecutado, el stack nombrado en el título y los puntos de fallo.
- Enlaces a recursos externos: walkthrough en Bilibili (chino), YouTube y companion escrito en DEV.to.
- Fotogramas estáticos: se publican las imágenes que sobrevivieron a la prueba, sin vídeo de salida embebido.
- Anclas legibles por máquina: `episode.json` con referencias al vídeo, al companion y a la serie.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades de inferencia: no hay grafo ejecutable.
- Idiomas de la documentación: inglés y chino.

## Casos de uso

- Reproducción del flujo de Wan 2.2: seguir el walkthrough para reconstruir en una instancia propia de ComfyUI los nodos y ajustes mostrados, ajustando rutas de modelos y versiones de nodos.
- Estudio de CineScale en vídeo de alta resolución: usar las notas del episodio para entender la ganancia de resolución y el ajuste de Sigma en seis pasos descritos en el título.
- Referencia de block swap: consultar los puntos de fallo documentados para anticipar problemas de memoria y offload en GPUs con VRAM limitada.
- Seguimiento de la serie AI-KSK: usar `episode.json` para enlazar este episodio con el resto de la serie y el companion en DEV.to.
- Diagnóstico de deriva de versiones: emplear los "known issues" como atajos cuando una reconstrucción se comporte distinto a lo mostrado en el vídeo.
- Material didáctico: usar los fotogramas estáticos y las notas como apoyo en formación sobre pipelines de vídeo generativo con ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica expresamente que no se publica ningún benchmark de wall-clock con este repositorio, porque el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible (no se distribuye grafo ni pesos; depende del stack de terceros mostrado en el walkthrough).
- GPU recomendadas: no disponible en la información proporcionada; el autor remite al vídeo para ver el hardware empleado.
- Compatibilidad con GPU de consumo: no determinada; el episodio menciona block swap y offload como mecanismos relevantes, lo que sugiere restricciones de memoria, pero sin cifras publicadas.
- Opciones de despliegue: ComfyUI con los nodos personalizados mostrados en el walkthrough; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor señala que un número sin los parámetros de GPU, resolución, pasos y offload sería engañoso.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo y no existen alternativas comparables de la misma categoría (documentación de episodios de una serie sobre ComfyUI). Los modelos de terceros que se discuten en el episodio (Wan 2.2 y los checkpoints mostrados en pantalla) tienen sus propias fichas y licencias, ajenas a este repositorio.

## Limitaciones y advertencias

- No es ejecutable: no se distribuye ningún grafo, por lo que la página no se puede ejecutar ni comparar por diferencias con una configuración local.
- Dependencia de hardware y versión: todo lo mostrado en el walkthrough depende del hardware y de las versiones concretas de ComfyUI y de los nodos.
- Enlaces volátiles: las direcciones de vídeo, disco y espejo se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- Sin pesos ni checkpoints: no se pueden descargar modelos desde este repositorio; hay que acudir a las fuentes de terceros bajo sus propios términos.
- Sin reclamación de autoría: AI-KSK no reclama autoría sobre los modelos y herramientas de terceros discutidos.
- Licencia del repositorio: Apache-2.0 para las notas y fotogramas; los modelos y herramientas discutidos quedan bajo sus propias licencias.
- Enlace de afiliado: la model card incluye un enlace de afiliado a la plataforma 88API con divulgación de comisión; conviene tenerlo en cuenta al evaluar el contenido.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-52-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1ZUEDZDE1B/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=vwD7N-98Rko
- Companion escrito en DEV.to: https://dev.to/ai-ksk/cinescale-on-wan-22-high-resolution-gain-six-step-sigma-tuning-and-block-swap-23nb
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
