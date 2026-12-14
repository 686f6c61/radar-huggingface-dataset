# AI-KSK/ksk-video-103-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA, sino la documentación escrita del episodio 103 de la serie AI-KSK, titulado "AllInOne Wan V11: seven workflows, multi-image first-last frame, and a VL prompt writer". Se trata de un registro de notas, enlaces y fotogramas fijos que acompañan a un tutorial en vídeo sobre un flujo de trabajo de generación de vídeo e imagen construido con ComfyUI y modelos abiertos de terceros.

El autor, AI-KSK, no ha entrenado ningún modelo ni redistribuye pesos: el repositorio recoge qué stack se utilizó, cómo se cableó el pipeline y en qué puntos falló, sin presentar un grafo ejecutable. La licencia Apache-2.0 se aplica únicamente a los contenidos del repositorio (notas y fotogramas), no a los modelos y nodos de terceros mencionados en el tutorial.

Es relevante como material de referencia para desarrolladores que quieran reproducir el flujo de trabajo mostrado en el vídeo, pero no debe evaluarse como un modelo desplegable. No hay arquitectura, parámetros, contexto ni benchmarks que analizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación) |
| Licencia | Apache-2.0 (solo para notas y fotogramas del repositorio) |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Según la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI que AI-KSK no ha entrenado ni redistribuye. Lo que el repositorio aporta es el registro del brief ejecutado, el stack empleado, el cableado del pipeline y los puntos de fallo observados.

Los únicos activos distribuidos son `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por máquina: vídeo, compañero en DEV y serie). No se incluye ningún grafo de ComfyUI ni nombres de ficheros de pesos, ya que el grafo se muestra únicamente en el vídeo del tutorial.

## Capacidades

- Documentación de un flujo de trabajo de vídeo e imagen con ComfyUI (siete workflows según el título del episodio).
- Registro de configuración de "multi-image first-last frame" (primer y último fotograma con múltiples imágenes).
- Registro de un "VL prompt writer" (generador de prompts basado en modelo visión-lenguaje).
- Notas de fallos y puntos de ruptura del pipeline, en lugar de una demo limpia.
- Enlaces a tutoriales en vídeo (Bilibili y YouTube) y a un artículo complementario en DEV.to.
- Anclas legibles por máquina en `episode.json` para enlazar vídeo, artículo y serie.
- No incluye capacidades de inferencia: no hay grafo ejecutable ni pesos.

## Casos de uso

- Reproducción de un pipeline de vídeo en ComfyUI: un desarrollador puede seguir el vídeo y el artículo complementario para reconstruir los siete workflows mostrados, ajustando rutas de modelos y versiones de nodos a su propia instalación.
- Estudio de fallos en flujos de generación de vídeo: las notas de "known issues" sirven como atajos para diagnosticar problemas similares (deriva de versiones, dependencias de hardware, rutas de modelos).
- Referencia para técnicas de "first-last frame" multi-imagen: el episodio documenta cómo se configuró esta técnica con modelos abiertos de terceros, útil para quien quiera replicar la interpolación entre fotogramas.
- Integración de un "VL prompt writer": sirve como punto de partida para montar un generador de prompts con un modelo visión-lenguaje dentro de ComfyUI.
- Material docente o de formación: el repositorio funciona como acompañamiento escrito de un tutorial en vídeo, con anclas en `episode.json` para enlazar recursos.
- Evaluación de stack de terceros: permite ver qué checkpoints, node packs y versiones se usaron en el episodio antes de decidir si conviene adoptarlos en un proyecto propio.
- Seguimiento de la serie AI-KSK: `episode.json` facilita enlazar este episodio con el resto de la serie y con el artículo de DEV.to.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que no se publica ningún benchmark de tiempo de reloj ("wall-clock") con este repositorio, y que el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, de modo que un número sin esos parámetros carecería de sentido.

## Requisitos de hardware

- No aplica al repositorio en sí: solo contiene documentación y fotogramas, no un grafo ejecutable.
- Para reproducir el pipeline mostrado en el vídeo, los requisitos dependen del stack de ComfyUI y de los modelos de terceros empleados, que no se detallan en la información disponible.
- La model card advierte de que cualquier resultado mostrado en el tutorial depende del hardware y de las versiones concretas utilizadas.
- No se especifican GPU recomendadas, VRAM estimada, opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencia o throughput.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, por lo que no hay comparación posible con alternativas de la misma categoría. Como material de documentación de tutoriales de ComfyUI, no se dispone de datos de otros repositorios comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no puede ejecutarse ni compararse con pesos de IA; el repositorio solo contiene notas y fotogramas.
- No se distribuye ningún grafo de ComfyUI, por lo que no se puede ejecutar ni diferenciar contra una instalación local.
- Todo lo mostrado en el tutorial depende del hardware y de las versiones de modelos y nodos; la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.
- Las direcciones de vídeo, disco y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre únicamente las notas y los fotogramas del repositorio; los modelos y herramientas de terceros discutidos tienen sus propios términos y el autor no reclama autoría sobre ellos.
- El repositorio incluye una sección promocional con un enlace de afiliado a la plataforma 88API; conviene tenerlo en cuenta al evaluar su contenido.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma del modelo, porque no hay modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-103-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1NV1EB3EWF/
- Tutorial en YouTube: https://www.youtube.com/watch?v=angbT9cjPrw
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/allinone-wan-v11-seven-workflows-multi-image-first-last-frame-and-a-vl-prompt-writer-2hf0
- Plataforma 88API (enlace de afiliado mencionado en la model card): https://88api.ai/sign-up?aff=usx3
