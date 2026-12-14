# AI-KSK/ksk-video-4-comfyui-workflows

## Resumen

Este repositorio, publicado por AI-KSK bajo el identificador `AI-KSK/ksk-video-4-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita del episodio 4 de la serie AI-KSK titulado "Phantom 14B on Wan 2.1: subject reference, AccVideo, and GGUF native VACE". Se trata de un registro de notas, enlaces y fotogramas fijos que documenta una prueba end-to-end sobre modelos de vídeo e imagen de terceros dentro de ComfyUI.

El repositorio no redistribuye pesos, grafos ejecutables ni checkpoints: únicamente incluye el `README.md` y un fichero `episode.json` con anclas legibles por máquina (vídeo, companion en DEV y serie). El autor declara explícitamente que no entrena los modelos discutidos ni reclama autoría sobre ellos, y que el grafo ComfyUI se muestra en el walkthrough en vídeo, no en el repositorio.

Su relevancia es documental: sirve como acompañamiento escrito de un tutorial en vídeo sobre un stack concreto (Phantom 14B sobre Wan 2.1, con referencia de sujeto, AccVideo y VACE nativo en GGUF), incluyendo los puntos de fallo encontrados, en lugar de presentar una demo limpia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; documenta un stack de terceros) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el título menciona GGUF como formato empleado en el stack documentado) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene un modelo entrenado. La model card indica que el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI, y que AI-KSK no los entrenó, no redistribuye sus pesos y no reclama autoría sobre ellos. Lo que el repositorio aporta es el registro: qué stack se usó, cómo se cableó el pipeline y dónde dejó de funcionar.

El stack nombrado en el título del episodio es Phantom 14B sobre Wan 2.1, con referencia de sujeto, AccVideo y VACE nativo en GGUF. No se proporcionan detalles de arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO para ninguno de esos componentes. Tampoco se documentan innovaciones técnicas propias, ya que el autor no desarrolla los modelos.

## Capacidades

- Documentación de un pipeline de vídeo e imagen en ComfyUI basado en modelos de terceros.
- Registro del brief ejecutado, del stack empleado y de los puntos de fallo observados.
- Publicación de notas, enlaces y fotogramas fijos redistribuibles.
- Anclas legibles por máquina en `episode.json` (vídeo, companion en DEV, serie).
- No incluye grafo ComfyUI ejecutable, ni entradas/salidas declaradas, ni pesos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento, porque el repositorio no es un modelo.

## Casos de uso

- Seguimiento de un tutorial en vídeo: un lector puede consultar el `README.md` como companion escrito del walkthrough (Bilibili o YouTube) para identificar qué pieza del pipeline corresponde a cada paso sin adivinar.
- Reconstrucción parcial de un pipeline de vídeo en ComfyUI: el lector puede rehacer en su propia instancia las partes que necesite, ajustando rutas de modelos y versiones de nodos, tal como sugiere la model card.
- Diagnóstico de fallos conocidos: la sección de known issues sirve como atajo para anticipar problemas de deriva de versiones, dependencias de hardware y enlaces caídos antes de invertir tiempo en un rebuild.
- Referencia de stack para experimentos de vídeo con referencia de sujeto: el episodio documenta el uso de Phantom 14B sobre Wan 2.1 con AccVideo y VACE nativo en GGUF, útil como punto de partida para quien quiera reproducir ese stack concreto.
- Consulta de anclas de la serie: `episode.json` permite a herramientas o scripts localizar el vídeo, el companion en DEV y la serie asociada a este episodio.
- Material de estudio sobre reproducibilidad en tutoriales: el repositorio ejemplifica una práctica de documentar puntos de fallo y deriva de versiones en lugar de publicar solo demos exitosas.
- Archivo de fotogramas fijos: los still frames publicados pueden reutilizarse como referencia visual de los resultados obtenidos en el episodio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de wall-clock con este repositorio, y que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload, por lo que una cifra sin esos parámetros sería carente de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no contiene un modelo ni publica mediciones de memoria.
- GPU recomendadas: no disponible. La model card señala que cualquier resultado mostrado en el walkthrough depende del hardware y de las versiones empleadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica al repositorio en sí (no hay grafo ejecutable). El stack documentado se ejecuta en ComfyUI con nodos personalizados, según el walkthrough.
- Latencia y throughput estimados: no disponible; la model card descarta publicar cifras sin parámetros de contexto.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, sino documentación de un episodio sobre un stack de terceros, por lo que no hay una categoría de modelos comparables directa. Los componentes mencionados en el título (Phantom 14B, Wan 2.1, AccVideo, VACE) son releases de terceros con sus propias fichas y licencias, que no se detallan en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un grafo ComfyUI ejecutable, por lo que no puede ejecutarse ni compararse por diff con una instalación local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de nodos y modelos; la model card recomienda tratar la deriva de versiones como explicación por defecto ante comportamientos distintos en un rebuild.
- Las direcciones de vídeo, drive y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- Los modelos y herramientas discutidos son releases de terceros bajo sus propios términos; el repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- La licencia Apache-2.0 del repositorio cubre únicamente las notas y los fotogramas fijos, no los pesos de los modelos de terceros.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; conviene tenerlo en cuenta al evaluar la independencia del material.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de contexto o idioma del modelo, porque el repositorio no es un modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-4-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1NW7GZTEQI/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=LKmilBMNL7M
- Companion escrito en DEV.to: https://dev.to/ai-ksk/phantom-14b-on-wan-21-subject-reference-accvideo-and-gguf-native-vace-3nh8
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
