# AI-KSK/ksk-video-317-comfyui-workflows

## Resumen

Este repositorio, `AI-KSK/ksk-video-317-comfyui-workflows`, no contiene un modelo de IA entrenado, sino la documentación escrita del episodio 317 de la serie AI-KSK, titulado "ComfyStreamerH3: Near-Real-Time MiniMax H3 Video on a Single 5090 (4-Step VSA)". Se trata de un registro editorial que recoge el brief original, las notas del episodio y los fotogramas supervivientes de una prueba de generación de vídeo con MiniMax H3 sobre una única GPU RTX 5090.

El repositorio no redistribuye pesos, grafos de ComfyUI ni código ejecutable: solo incluye `README.md` y `episode.json` con anclas legibles por máquina. Los modelos y nodos personalizados mencionados (MiniMax H3, ComfyUI custom nodes) son de terceros y se rigen por sus propias licencias; AI-KSK no reclama autoría sobre ellos.

Su relevancia es documental: sirve como acompañamiento escrito de un walkthrough en vídeo (Bilibili y YouTube) y de un artículo en DEV.to, con el objetivo de que un lector pueda reproducir el flujo de trabajo en su propia instancia de ComfyUI asumiendo la deriva de versiones y las dependencias de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene un modelo; documenta el uso de MiniMax H3, de terceros) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 (solo para el contenido del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: este repositorio no contiene un modelo entrenado ni pesos. La model card indica explícitamente que AI-KSK no entrenó los modelos utilizados, no redistribuye sus pesos y no reclama autoría sobre ellos. Lo que el repositorio aporta es el registro del episodio: qué stack se usó, cómo se cableó el pipeline y dónde dejó de funcionar.

El flujo documentado gira en torno a MiniMax H3 ejecutado en ComfyUI con una configuración de 4 pasos y VSA (según el título del episodio), orientada a generación de vídeo casi en tiempo real sobre una única RTX 5090. No se publican detalles de arquitectura interna del modelo de vídeo, ni datos de entrenamiento, ni innovaciones técnicas propias del repositorio, porque el repositorio no es un modelo sino una nota de episodio.

## Capacidades

- El repositorio no implementa capacidades de inferencia propias: no hay grafo ejecutable ni pesos.
- Documenta un flujo de generación de vídeo con MiniMax H3 en ComfyUI (4 pasos, VSA) sobre una RTX 5090.
- Incluye notas del episodio, brief original, enlaces a walkthroughs en vídeo y fotogramas de muestra.
- Proporciona un `episode.json` con anclas legibles por máquina (vídeo, companion en DEV, serie).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso, al no ser un modelo.
- Capacidades multilingües limitadas al idioma de la documentación: inglés y chino.

## Casos de uso

- Reproducción de un pipeline de vídeo en ComfyUI: un desarrollador puede seguir el walkthrough y reconstruir el grafo en su propia instancia, usando las notas como referencia de configuración y los "known issues" como atajos ante fallos conocidos.
- Estudio de rendimiento en hardware consumer: el episodio documenta el comportamiento de MiniMax H3 con 4 pasos y VSA sobre una RTX 5090, útil para quien evalúe si su GPU puede sostener un flujo de vídeo casi en tiempo real.
- Referencia de depuración: la lista de "known issues" (deriva de versiones, dependencias de hardware, enlaces dinámicos) sirve como checklist para diagnosticar por qué una reconstrucción se comporta distinto del episodio.
- Aprendizaje de cableado de nodos ComfyUI: el walkthrough muestra nodo a nodo cómo se conecta el stack, útil para quienes se inician en flujos de vídeo con modelos de terceros.
- Documentación de series y trazabilidad editorial: el `episode.json` permite a herramientas y lectores enlazar el episodio con su vídeo y su companion escrito, útil para indexar contenido técnico.
- Evaluación de licencias y procedencia: el repositorio deja claro qué se redistribuye (notas y fotogramas, Apache-2.0) y qué no (pesos de terceros), lo que sirve como modelo de buenas prácticas de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de wall-clock con el repositorio, y que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload; un número sin esos parámetros sería engañoso.

## Requisitos de hardware

- El episodio se grabó sobre una única NVIDIA RTX 5090, según el título y la model card.
- VRAM estimada para inferencia: no disponible (no se publican cifras).
- GPU recomendadas: no disponible; el único hardware documentado es la RTX 5090.
- Compatibilidad con GPU consumer: sí, al menos la RTX 5090 según el episodio; no se documentan otras.
- Opciones de despliegue: ComfyUI con nodos personalizados, según el walkthrough; no se distribuye grafo ejecutable.
- Latencia y throughput estimados: no disponibles; la model card advierte que dependen de GPU, resolución, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino una nota de episodio sobre un stack de terceros (MiniMax H3 + ComfyUI), por lo que no hay parámetros, contexto ni rendimiento propios que comparar con alternativas.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI: la página no se puede ejecutar ni comparar con una instalación local.
- No se redistribuyen pesos de MiniMax H3 ni de otros modelos de terceros; cada uno se rige por sus propios términos.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de nodos y modelos; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, drive y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre solo el contenido del repositorio (notas y fotogramas), no los modelos discutidos.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; conviene tenerlo en cuenta al evaluar su neutralidad.
- No hay benchmarks publicados ni métricas de rendimiento verificables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-317-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV12MpZ6aEB4/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=5sJvlKqFOAk
- Companion escrito en DEV.to: https://dev.to/ai-ksk/comfystreamerh3-near-real-time-minimax-h3-video-on-a-single-5090-4-step-vsa-5n
